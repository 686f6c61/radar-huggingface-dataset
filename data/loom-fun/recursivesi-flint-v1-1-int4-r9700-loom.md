# loom-fun/RecursiveSI-flint-v1.1-int4-R9700-loom

## Resumen
RecursiveSI-flint-v1.1-int4-R9700-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint safetensors `RecursiveSI/flint-v1.1-int4`, publicado por el usuario loom-fun. No se trata de un modelo entrenado desde cero, sino de un empaquetado optimizado del checkpoint original para ejecutarse sobre GPU AMD mediante el runtime `hrx-loom` (parte del ecosistema ROCm/hrx-system). El paquete se genero en una AMD Radeon AI PRO R9700 con el flujo de trabajo loom-skills.

El modelo base es un modelo de mezcla de expertos (MoE), segun se deduce de la metodologia de roofline de la model card, cuantizado a int4. Su contexto nativo es de 262.144 tokens, aunque el paquete Loom limita el servicio a 36.864 tokens por peticion con el presupuesto de memoria configurado para la R9700 (34 GB). La relevancia de este paquete es que demuestra una via de inferencia alternativa a llama.cpp sobre hardware AMD, con incrementos de rendimiento medidos de entre el 34 % y el 98 % segun la metrica.

La licencia es MIT y el modelo incluye soporte de tool calling estilo OpenAI, razonamiento siempre activo y una API compatible con `/v1/chat/completions`. No se dispone de informacion sobre el desarrollador original del checkpoint base ni sobre sus datos de entrenamiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la metodologia de roofline de la model card; detalles del transformer no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; 36.864 tokens por peticion en el paquete Loom con `--memory_bytes=34000000000` |
| Tipos de cuantizacion | int4 (checkpoint base `flint-v1.1-int4`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model-00000.safetensors`) empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento
El checkpoint base es `RecursiveSI/flint-v1.1-int4`, una cuantizacion int4 de un modelo de mezcla de expertos. La model card del paquete Loom no documenta el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO. La referencia a "mixture-of-experts" aparece en la seccion de roofline, donde se asume que las cuatro secuencias concurrentes enrutan a los mismos expertos para calcular el techo teorico de rendimiento.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `hrx-loom` genera kernels especificos para la GPU destino (gfx1201 en la R9700) y los valida contra implementaciones de referencia (51/51 tests de kernel superados), ademas de comparar la salida greedy token a token contra llama.cpp como referencia dorada. El paquete no incluye cabeza MTP ni drafter, por lo que la decodificacion especulativa no esta disponible.

## Capacidades
- Generacion de texto y razonamiento con modo thinking siempre activo (etiquetas think gestionadas por el runtime).
- Tool calling estilo OpenAI: acepta el campo `tools` y devuelve `tool_calls`.
- API compatible con `/v1/chat/completions` de OpenAI.
- Muestreo configurable con `temperature`, `top_p`, `top_k` y `seed`.
- Concurrencia de hasta 4 peticiones simultaneas con consistencia verificada (las peticiones concurrentes producen la misma salida que ejecutadas por separado).
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Sin soporte de imagen ni audio (marcado como no aplicable en la model card).
- Capacidades multilingues: no disponible.

## Casos de uso
- Despliegue de inferencia sobre GPU AMD en produccion: el paquete permite servir el modelo con `loom-serve` sobre una Radeon AI PRO R9700 usando la API de OpenAI, util para equipos con hardware AMD que quieren evitar la dependencia de CUDA.
- Asistentes con tool calling: la integracion de `tools` y `tool_calls` permite construir agentes que invocan funciones externas (consultas a bases de datos, APIs internas) sobre un endpoint compatible con OpenAI.
- Procesamiento de documentos largos: con 36.864 tokens por peticion en la R9700 y un prefill medido de 4.479 tok/s en documentos de 32k, es adecuado para resumir o extraer informacion de contratos, informes o expedientes extensos.
- Razonamiento multi-paso con thinking activo: tareas de analisis que se benefician de cadenas de razonamiento internas, como depuracion logica o planificacion, sin necesidad de configurar el modo manualmente.
- Evaluacion comparativa de motores de inferencia: util como banco de pruebas para medir Loom frente a llama.cpp ROCm con el mismo GGUF y la misma maquina, gracias a los datos de rendimiento publicados.
- Servicio de chat concurrente de baja escala: con 4 peticiones simultaneas y 424,4 tok/s agregados en decodificacion, encaja en equipos pequenos o entornos de desarrollo interno.
- Prototipado de agentes con contexto largo: la ventana nativa de 262.144 tokens permite experimentar con prompts muy largos, aunque el paquete limite el servicio a 36.864 en la R9700.

## Benchmarks y rendimiento
Los datos publicados comparan Loom con llama.cpp ROCm b1396 sobre el mismo GGUF, misma maquina (Intel Core i9-14900KF, AMD Radeon AI PRO R9700, Ubuntu 26.04) y mismos prompts.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 167,2 | +70 % | 45 % |
| Decodificacion tok/s, contexto 2k | 152,8 | +64 % | 44 % |
| Decodificacion tok/s, contexto 32k | 111,7 | +34 % | 48 % |
| Prefill tok/s, documento 1k | 5.062,6 | +50 % | 11 % |
| Prefill tok/s, documento 2k | 6.923,0 | +95 % | 16 % |
| Prefill tok/s, documento 8k | 6.946,6 | +93 % | 18 % |
| Prefill tok/s, documento 16k | 6.298,1 | +98 % | 19 % |
| Prefill tok/s, documento 32k | 4.479,1 | +67 % | 18 % |
| 4 streams, decodificacion agregada tok/s | 424,4 | +46 % | 30 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el paquete se sirve con un presupuesto de memoria de 34 GB (`--memory_bytes=34000000000`) en la Radeon AI PRO R9700, que tiene 32 GB. El checkpoint es int4, pero el presupuesto incluye estado y pesos.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB, 2,35 GHz, 613 GB/s, 214 TFLOP/s) es la plataforma de referencia. No hay datos de otras GPU.
- Cabe en GPU de consumo: no disponible; el unico hardware documentado es una GPU profesional AMD.
- Opciones de despliegue: `hrx-loom` 0.2.0 (instalacion con `pipx install "hrx-loom[hf]==0.2.0"`), servidor `loom-serve` con API OpenAI. La comparativa se hace contra llama.cpp ROCm, que tambien puede servir el mismo GGUF.
- Latencia y throughput: decodificacion de 167,2 tok/s en prompt corto y 111,7 tok/s con 32k de contexto; prefill de hasta 6.946,6 tok/s en documentos de 8k. El margen frente a llama.cpp oscila entre +34 % y +98 % segun la metrica.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RecursiveSI-flint-v1.1-int4-R9700-loom | no disponible (MoE int4) | 262.144 nativos; 36.864 en R9700 | 167,2 tok/s decodificacion corta; 6.946,6 tok/s prefill 8k | MIT | Hugging Face (paquete Loom) |
| RecursiveSI/flint-v1.1-int4 (base) | no disponible (MoE int4) | no disponible | no disponible | no disponible | Hugging Face |
| llama.cpp ROCm b1396 sirviendo el mismo GGUF | mismo checkpoint | 35.024 tokens configurados (`-c 35024`) | Inferior en todas las filas medidas (margen +34 % a +98 % para Loom) | MIT (llama.cpp) | Codigo abierto |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La model card no documenta sesgos, composicion del dataset ni evaluaciones de seguridad; no hay base para estimar el riesgo de alucinacion mas alla de lo habitual en modelos generativos.
- El contexto efectivo en la R9700 se limita a 36.864 tokens por peticion, muy por debajo de los 262.144 nativos; para aprovechar la ventana completa se necesitaria mas memoria o otro hardware.
- Solo se soportan 4 peticiones concurrentes y 4.096 tokens de salida por peticion con el preset actual.
- No hay soporte de vision ni audio, y la decodificacion especulativa no esta disponible (sin cabeza MTP ni drafter publicado).
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- El paquete esta atado al runtime `hrx-loom` 0.2.0 y a la GPU AMD Radeon AI PRO R9700; los archivos del paquete son los mismos en cualquier GPU, pero el rendimiento y los limites de memoria dependen del hardware.
- La licencia MIT del paquete no aclara las condiciones del checkpoint base; conviene verificar la licencia de `RecursiveSI/flint-v1.1-int4` antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye informacion del autor original ni evaluaciones independientes.

## Enlaces
- Paquete en Hugging Face: https://huggingface.co/loom-fun/RecursiveSI-flint-v1.1-int4-R9700-loom
- Checkpoint base: https://huggingface.co/RecursiveSI/flint-v1.1-int4
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/

# loom-draft/unsloth-Qwen3-Next-80B-A3B-Thinking-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje entrenado, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3-Next-80B-A3B-Thinking-UD-Q4_K_XL.gguf` de Unsloth. El autor, `loom-draft`, lo publica bajo licencia MIT y lo orienta al runtime Loom de AMD (ROCm/hrx-system), con soporte específico para el acelerador Strix Halo.

El modelo subyacente es Qwen3-Next-80B-A3B-Thinking, un modelo Mixture-of-Experts de 80.000 millones de parámetros totales y unos 3.000 millones activos por token (de ahí el sufijo A3B), en variante "Thinking" con etiquetas think. El paquete permite servir ese GGUF cuantizado en UD-Q4_K_XL mediante `loom-serve` o Lemonade, con una API compatible con OpenAI.

Su relevancia es de infraestructura más que de modelado: documenta el rendimiento de un motor de inferencia alternativo (Loom) frente a llama.cpp ROCm sobre hardware AMD Strix Halo, con métricas de decodificación y prefill medidas en runners de AMD DevLab. Es un artefacto en estado de borrador ("Draft runtime"), por lo que no debe tratarse como un despliegue estable de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Qwen3-Next); el paquete Loom no documenta detalles propios de arquitectura |
| Parametros totales | 80B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantización dinámica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El artefacto publicado es un paquete de despliegue, no un entrenamiento nuevo: se genera con la herramienta `loom-port` (commit `85a695125d`) a partir del GGUF sin modificar de Unsloth, sin LLM en el bucle de generación. `loom-port` compila los kernels y programas `.loom` que `loom-serve` ejecuta sobre el backend ROCm/hrx-system (`cffb8e5e85`, con backports propios del runtime).

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. Tampoco se documenta en este repositorio ninguna innovación de arquitectura más allá de lo que implica el modelo base Qwen3-Next (MoE con 3B activos). Las innovaciones relevantes aquí son de runtime: el preset Loom fija un pool de memoria (`--pool_backing=fixed`), permite espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y expone una API OpenAI-compatible. La decodificación especulativa aparece como "not applicable": el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional a través de `/v1/chat/completions` con esquema OpenAI.
- Modo razonamiento del modelo base (variante Thinking, con etiquetas think); el estado en el runtime Loom figura como "not determined".
- Tool calling / function calling: estado "not determined" en la tabla de características del paquete.
- Contexto de hasta 40.960 tokens por petición según el preset.
- Concurrencia de 1 petición simultánea (el benchmark de 4 streams se midió con ambos motores sin drafting, pero el preset sirve 1 slot).
- Límite de salida de 4.096 tokens (`max_tokens` del preset).
- Entrada de imagen y audio: no aplicable.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de motores de inferencia en AMD: el paquete sirve para comparar Loom frente a llama.cpp ROCm sobre el mismo GGUF y las mismas prompts en Strix Halo, con métricas reproducibles de decode y prefill.
- Prototipado de asistentes de razonamiento en hardware de escritorio AMD: con 80B totales y 3B activos en Q4_K_XL, el modelo cabe en la memoria unificada de un Strix Halo y ofrece decodificación de ~45 tok/s en contexto corto.
- Procesado de documentos largos: el contexto de 40.960 tokens permite resumir o extraer información de documentos de hasta ~32k tokens, con prefill medido de 715,8 tok/s a 32k.
- Integración en pipelines con API OpenAI: el endpoint `/v1/chat/completions` permite sustituir clientes existentes sin cambiar el código de aplicación, útil para pruebas de regresión de prompts.
- Investigación de cuantizaciones dinámicas: permite validar el comportamiento de UD-Q4_K_XL de Unsloth en un runtime distinto de llama.cpp.
- Desarrollo de kernels y compiladores: los programas `.loom` generados por `loom-port` sirven como caso de prueba para el compilador y el runtime hrx-system en GPUs AMD.
- Despliegue local con Lemonade: `lemonade pull` descarga el paquete y lo expone como servidor local para experimentación sin GPU NVIDIA.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF, en AMD DevLab Dispatch Strix Halo a 85 W (medido el 2026-12-20, mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 45,4 | -18 % |
| Decode tok/s, contexto 2k | 44,2 | -20 % |
| Decode tok/s, contexto 32k | 34,4 | -26 % |
| Prefill tok/s, documento 1k | 808,4 | -18 % |
| Prefill tok/s, documento 2k | 873,6 | -15 % |
| Prefill tok/s, documento 8k | 812,7 | -21 % |
| Prefill tok/s, documento 16k | 815,7 | -16 % |
| Prefill tok/s, documento 32k | 715,8 | -17 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible. Las puertas de corrección del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.

## Requisitos de hardware

- VRAM/memoria: el GGUF en UD-Q4_K_XL de un modelo de 80B ocupa aproximadamente 40-45 GB; la información disponible no da la cifra exacta. El preset Loom usa un pool de memoria fijo (`--pool_backing=fixed`).
- GPU recomendadas: AMD Strix Halo (memoria unificada), único dispositivo con mediciones publicadas (runner X2-LA03-S03-D07).
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos; requiere memoria unificada o varias GPU.
- Opciones de despliegue: `loom-serve` desde `hrx-loom[hf]==0.3.0` (o compilado desde el commit de `loom-port` `85a695125d`), Lemonade (`lemonade pull`), y llama.cpp ROCm como referencia.
- Latencia y throughput: 45,4 tok/s de decode en contexto corto, 34,4 tok/s a 32k, y 715,8-873,6 tok/s de prefill según longitud, en Strix Halo a 85 W.
- Advertencia de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3-Next-80B-A3B-Thinking, UD-Q4_K_XL, Loom) | 80B totales / 3B activos | 40.960 tokens (preset) | 45,4 tok/s decode, 873,6 tok/s prefill (Strix Halo) | MIT | Hugging Face, runtime Loom en borrador |
| Qwen3-Next-80B-A3B-Thinking (unsloth GGUF) | 80B totales / 3B activos | no disponible | Referencia llama.cpp ROCm: ~18-26 % más rápido que Loom en las mismas pruebas | MIT (según este paquete) | Hugging Face |
| llama.cpp ROCm `b1413` sobre el mismo GGUF | 80B totales / 3B activos | 65.536 tokens configurados en el benchmark (`-c 65536`) | Mejor que Loom en todas las filas medidas | MIT | GitHub, compilación local |

No hay comparativas con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de un commit de `loom-port` no incluido en hrx-loom 0.3.0 ni en Lemonade; requiere compilación manual de `loom-serve`.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen resultados; no hay verificación de que la salida coincida con la referencia de llama.cpp.
- Rendimiento inferior a llama.cpp ROCm en todas las métricas medidas (entre un 15 % y un 26 % por debajo).
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens en el preset.
- Tool calling, modo razonamiento y muestreo figuran como "not determined" en el runtime.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado.
- Sin soporte de imagen ni audio.
- Idiomas soportados no documentados.
- El repositorio ocupa 0,0 GB según Hugging Face, lo que sugiere que los pesos no están alojados aquí y se descargan del modelo base.
- Riesgo de alucinación y sesgos del modelo base: no evaluados en la información disponible.
- Licencia MIT declarada, pero conviene verificar las condiciones del modelo base Qwen3-Next antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-Next-80B-A3B-Thinking-loom
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3-Next-80B-A3B-Thinking-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50672117346

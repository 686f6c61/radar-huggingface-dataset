# loom-fun/unsloth-Qwen3-VL-8B-Instruct-loom

## Resumen

`loom-fun/unsloth-Qwen3-VL-8B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3-VL-8B-Instruct-Q4_K_M.gguf` de Unsloth, derivado a su vez del modelo Qwen3-VL-8B-Instruct de Alibaba. No es un modelo nuevo ni un fine-tuning: es una distribucion optimizada del mismo peso para GPUs AMD concretas, generada con el flujo de trabajo loom-skills. El modelo subyacente es un transformer multimodal de 8 mil millones de parametros orientado a tareas image-text-to-text, es decir, razonamiento sobre imagenes y texto combinados.

La relevancia de este paquete es de infraestructura, no de investigacion: proporciona presets de memoria y comandos de servicio (`loom-serve`) afinados para el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la AMD Radeon AI PRO R9700 (gfx1201, 32 GB), dos plataformas donde el ecosistema de inferencia esta menos maduro que en CUDA. El autor publica mediciones comparativas frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF, con margenes de mejora de entre el 3 % y el 46 % segun la metrica.

El contexto maximo del modelo base no se especifica en la informacion disponible; las pruebas de rendimiento del paquete llegan hasta 32k tokens de contexto y 32k de documento en prefill, lo que sugiere soporte efectivo al menos hasta esa longitud. La licencia es MIT y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), modelo base Qwen3-VL-8B-Instruct |
| Parametros totales | 8 mil millones (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; probado hasta 32k tokens en prefill y decodificacion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-VL-8B-Instruct-Q4_K_M.gguf) |
| Formato del paquete | Loom (`.loom` + `model.json`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Version de runtime | hrx-loom 0.3.0 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-8B-Instruct, un transformer multimodal de la familia Qwen3-VL que procesa entradas de imagen y texto y genera texto. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF o DPO; estos datos corresponden a la model card original de Qwen y no se reproducen en el paquete Loom.

La innovacion tecnica de este paquete no esta en el modelo sino en el runtime: `loom-serve` con `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecer de forma elastica, y `completion_spin_ns=4294967295` activa espera activa en las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo). Segun las mediciones del autor, esta configuracion alcanza el 98-100 % del limite roofline en decodificacion sobre Strix Halo (216 GB/s de ancho de banda y 59 TFLOP/s), lo que indica que el cuello de botella es memoria y el runtime lo aprovecha casi por completo. No se menciona decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa pares imagen-texto y responde en lenguaje natural (pipeline image-text-to-text).
- Comprension de imagenes: el modelo base Qwen3-VL esta disenado para tareas de vision-lenguaje como descripcion, VQA y extraccion de informacion de documentos visuales.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen3-VL-8B-Instruct, aunque no se detallan en la informacion disponible.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Servicio via API compatible con OpenAI: el paquete expone `/v1/chat/completions` mediante `loom-serve`.
- Multiples streams concurrentes: medido con 4 peticiones paralelas (169,1 tok/s agregados en Strix Halo).

## Casos de uso

- Inferencia multimodal en hardware AMD de escritorio o estacion de trabajo: el paquete permite servir Qwen3-VL-8B en una Radeon AI PRO R9700 o en un Ryzen AI Max+ 395 sin depender de CUDA, usando `loom-serve` con presets ya ajustados.
- Analisis de documentos escaneados en local: con contexto probado hasta 32k tokens y prefill de 962,7 tok/s en documentos de 32k sobre Strix Halo, es viable procesar facturas, contratos o informes extensos por lotes.
- Asistentes de soporte con imagenes: un chatbot que recibe capturas de pantalla o fotos del usuario y responde en texto, desplegado en una unica GPU de 32 GB.
- Prototipado de aplicaciones de vision-lenguaje en entornos ROCm: util para equipos que quieren validar pipelines image-text-to-text antes de migrar a hardware con CUDA.
- Servicio multi-usuario ligero: con 4 streams agregando 169,1 tok/s en Strix Halo, puede atender varias conversaciones concurrentes de baja latencia en un solo equipo.
- Integracion con Lemonade: `lemonade pull loom-fun/unsloth-Qwen3-VL-8B-Instruct-loom` permite incorporar el modelo a un stack de servidor local compatible con la API de OpenAI, simplificando la integracion con clientes existentes.
- Evaluacion comparativa de runtimes: el paquete incluye datos de rendimiento frente a llama.cpp ROCm y Vulkan, lo que lo hace util como referencia para decidir el motor de inferencia en AMD.

## Benchmarks y rendimiento

Rendimiento medido por el autor sobre AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), GGUF Q4_K_M, Loom 0.3.0 frente al mejor llama.cpp (ROCm b1374 o Vulkan b12211):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode, prompt corto | 45,0 | +7 % | 98 % |
| Decode, contexto 2k | 41,0 | +4 % | 94 % |
| Decode, contexto 32k | 23,0 | +3 % | 100 % |
| Prefill, documento 1k | 1667,8 | +37 % | 40 % |
| Prefill, documento 2k | 1719,5 | +43 % | 42 % |
| Prefill, documento 8k | 1497,3 | +42 % | 41 % |
| Prefill, documento 16k | 1250,2 | +42 % | 39 % |
| Prefill, documento 32k | 962,7 | +46 % | 38 % |
| 4 streams, decode agregado | 169,1 | +22 % | 98 % |
| Decodificacion especulativa | no aplica | no aplica | no aplica |

Los datos de la Radeon AI PRO R9700 aparecen truncados en la informacion disponible; no se reproducen cifras que no se hayan podido leer completas. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un modelo de 8B ocupa aproximadamente 5-6 GB de pesos; el pool fijo debe reservar ademas espacio para cache KV hasta el contexto configurado (las pruebas usan hasta 32k tokens).
- GPU objetivo declaradas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- Cabe en GPU de consumo: si, en GPUs AMD con al menos 8-12 GB de VRAM efectiva para contexto moderado, aunque el paquete solo trae presets validados para las dos plataformas citadas.
- Despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull`). La API expuesta es compatible con OpenAI en `/v1/chat/completions`.
- Latencia y throughput: 45 tok/s en decodificacion de prompt corto y 1667,8 tok/s en prefill de 1k sobre Strix Halo; 169,1 tok/s agregados con 4 streams.
- No se proporcionan requisitos para CUDA ni para GPUs NVIDIA en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| loom-fun/unsloth-Qwen3-VL-8B-Instruct-loom | 8B | hasta 32k probado | GGUF Q4_K_M empaquetado en Loom | MIT | Despliegue optimizado en AMD |
| unsloth/Qwen3-VL-8B-Instruct-GGUF | 8B | no disponible | GGUF | MIT (heredada) | Checkpoint GGUF generico |
| Qwen3-VL-8B-Instruct (original) | 8B | no disponible | safetensors (previsible) | no disponible | Modelo base multimodal |
| llama.cpp (ROCm/Vulkan) sirviendo el mismo GGUF | 8B | configurable | GGUF | MIT | Runtime generico comparado en las mediciones |

La comparativa relevante es de runtime, no de modelo: Loom supera a llama.cpp entre un 3 % y un 46 % en las metricas publicadas sobre el mismo GGUF y el mismo hardware. No se dispone de datos para comparar con otros modelos multimodales de tamano similar.

## Limitaciones y advertencias

- El paquete solo incluye presets validados para Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); en otras GPUs AMD o en NVIDIA habria que adaptar la configuracion y no hay garantias de rendimiento.
- Las mediciones comparativas se tomaron en sesiones distintas (llama.cpp el 2026-11-13, Loom el 2026-12-01) y con runners distintos; el propio autor advierte que los runners varian entre sesiones y que llama.cpp no se re-midio para este paquete.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original; no se han publicado evaluaciones de calidad para esta cuantizacion concreta.
- No hay informacion sobre sesgos, tasas de alucinacion ni rendimiento multilingue en la documentacion disponible; deben asumirse los del modelo base Qwen3-VL-8B-Instruct.
- La licencia MIT del paquete no sustituye a la licencia del modelo base; conviene verificar las condiciones de Qwen3-VL-8B-Instruct antes de uso comercial.
- El contexto maximo real no esta documentado; las pruebas llegan a 32k y no se debe asumir mas sin verificacion.
- No hay decodificacion especulativa disponible para este modelo (sin cabeza MTP en el GGUF ni drafter publicado), lo que limita la mejora de latencia en decodificacion.
- El uso de espera activa (`completion_spin_ns=4294967295`) consume CPU de forma continua mientras hay trabajo en GPU; en servidores compartidos puede ser contraproducente.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen3-VL-8B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Medicion Loom (DevLab run 46565031734): https://github.com/loom-fun/loom-skills/actions/runs/46565031734
- Medicion llama.cpp (DevLab run 43390795404): https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975696

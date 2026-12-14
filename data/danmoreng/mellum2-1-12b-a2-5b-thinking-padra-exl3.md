# danmoreng/Mellum2.1-12B-A2.5B-Thinking-Padra-EXL3

## Resumen

Mellum2.1-12B-A2.5B-Thinking-Padra-EXL3 es una cuantizacion nativa para el motor Padra del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 12.000 millones de parametros totales y 2.500 millones activos por token. La publica el desarrollador independiente danmoreng y se distribuye bajo licencia Apache 2.0. El modelo base esta orientado a generacion de texto con modo de razonamiento (etiquetas think) y fue entrenado por JetBrains.

El artefacto proporciona tres niveles de cuantizacion EXL3 (K3, K4 y K6) para las matrices de expertos, junto con un cabezal de salida Q8 compartido con el borrador MTP (Multi-Token Prediction) para decodificacion especulativa. Su relevancia radica en que permite ejecutar el modelo con ventanas de contexto de 131.072 tokens en GPUs de consumo, reduciendo el peso de los expertos a entre 3 y 6 bits por peso, a costa de requerir un motor especifico (Padra) en lugar de los formatos estandar de Transformers, GGUF o ExLlamaV3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con MTP (Multi-Token Prediction) |
| Parametros totales | 12B (aproximadamente 12.000 millones) |
| Parametros activos | 2.5B (aproximadamente 2.500 millones) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | EXL3 K3 (3 bits), K4 (4 bits) y K6 (6 bits) para expertos; FP8 para proyecciones de atencion; Q8 block32 para cabezal de salida; BF16 para routers, normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos nativos de Padra (manifest.json + payload); no son paquetes estandar de ExLlamaV3, Transformers ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 12B de parametros totales y 2.5B activos, entrenado por JetBrains con un modo de razonamiento explicito (etiquetas think). La distribucion de danmoreng no reentrena el modelo, sino que cuantiza los pesos: las matrices de expertos se almacenan en EXL3 K3/K4/K6 con vectores de escalado suh y svh en FP16 (32.8125 MiB por paquete objetivo), las proyecciones de atencion en FP8 con escalas BF16, y routers, normas y embeddings en BF16. El cabezal de salida se cuantiza a bloques INT8 con signo de 32 valores y escalas BF16, compartido con el borrador MTP.

El borrador MTP (263.747.584 bytes) emplea expertos EXL3 K4 con vectores FP16 y 13 tensores adicionales en BF16/F32 originales, y funciona con los tres paquetes objetivo (K3, K4 y K6). La decodificacion especulativa MTP esta habilitada por defecto (D1) y puede desactivarse con `--ordinary`. El peso de los expertos, incluyendo los sidecars FP16, es de aproximadamente 3.0248, 4.0248 o 6.0248 bits por peso para K3, K4 y K6 respectivamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto con modo de razonamiento (etiquetas think).
- Razonamiento multi-paso y cadenas de pensamiento.
- Decodificacion especulativa mediante MTP (Multi-Token Prediction) con borrador EXL3 K4.
- Ventana de contexto de 131.072 tokens, adecuada para tareas de recuperacion y contexto largo.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Razonamiento sobre documentos largos: con 131.072 tokens de contexto, el modelo puede procesar contratos, informes o bases de codigo extensas en una sola pasada, manteniendo el modo de razonamiento para tareas de analisis.
- Asistencia de programacion en local: el modelo puede integrarse en editores o pipelines de desarrollo para generar y revisar codigo, ejecutandose en GPUs de consumo con los paquetes K3 o K4.
- Investigacion sobre cuantizacion: los tres niveles K3/K4/K6 permiten estudiar el compromiso entre precision, memoria y calidad de generacion en un MoE de 12B, comparando con el modelo base en BF16.
- Despliegue en entornos con VRAM limitada: el perfil de 8 GiB (K3, KV Q8_0) y el de 12 GiB (K4/K6) permiten servir el modelo en equipos con 8-16 GB de VRAM, aunque la cualificacion oficial se realizo en una RTX 5080 Laptop de 16 GB.
- Evaluacion de decodificacion especulativa: el borrador MTP compartido con el cabezal Q8 permite medir el impacto de MTP en latencia y throughput frente a la decodificacion ordinaria (`--ordinary`).
- Generacion de texto con razonamiento en servidor local: mediante `padra-server` se puede exponer una API de generacion de texto para aplicaciones internas, con verificacion de hashes de pesos antes de la carga en GPU.
- Comparacion de cabezales cuantizados: el diagnostico de cabezal Q8 frente a BF16 (99,64-99,72% de acuerdo top-1 en 19.657 posiciones de un corpus local de codigo) sirve como referencia para validar conversiones de cabezal en otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones originales de JetBrains no se han vuelto a medir para estos paquetes. El unico dato de calidad disponible es el diagnostico del cabezal Q8 compartido: 99,64-99,72% de acuerdo top-1 con el cabezal BF16 sobre 19.657 posiciones de token en un corpus local de codigo, sin casos fallidos adicionales en comprobaciones de codigo ejecutable.

## Requisitos de hardware

- VRAM estimada: los perfiles de admision son de 8 GiB (K3, chunk256, KV Q8_0), 12 GiB (K4, chunk2048, KV BF16) y memoria real del dispositivo (K6, chunk2048, KV BF16), o 12 GiB con `--profile 12gb` (K6, chunk256, KV Q8_0).
- GPU recomendadas: el motor CUDA solo soporta SM120/SM120a. La cualificacion se realizo en una RTX 5080 Laptop GPU con 16 GB de VRAM. No hay soporte para Pascal (GTX 1070) sin portar el backend.
- Cabe en GPU de consumo: si, en GPUs SM120/SM120a con al menos 8-16 GB de VRAM segun el perfil; las GPUs fisicas de 8/12 GB no estan cualificadas oficialmente.
- Opciones de despliegue: motor Padra (commit 95daba2 o posterior), con `padra-server` y lanzadores `launch.py` por paquete; no compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni ExLlamaV3.
- Latencia y throughput: no disponible. La ejecucion a plena capacidad se ha comprobado, pero no establece calidad de tarea ni de recuperacion a 131K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-Padra-EXL3 | 12B totales, 2.5B activos | 131.072 | Apache 2.0 | Padra nativo (EXL3 K3/K4/K6) |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking | 12B totales, 2.5B activos | no disponible | Apache 2.0 | BF16 (modelo base) |
| Borrador MTP-EXL3-K4 | no disponible | no disponible | Apache 2.0 | Padra nativo (EXL3 K4) |

No se dispone de datos de rendimiento comparativo entre estos paquetes ni frente a alternativas de otros autores.

## Limitaciones y advertencias

- El motor CUDA solo soporta SM120/SM120a; no hay soporte para Pascal ni para GPUs no cualificadas.
- Los perfiles de 8 y 12 GB son configuraciones de memoria probadas en una RTX 5080 Laptop de 16 GB, no en GPUs fisicas de 8/12 GB.
- Los artefactos son especificos de Padra y no son compatibles con Transformers, GGUF, ExLlamaV3, vLLM, llama.cpp ni Ollama.
- La ejecucion a plena capacidad (131K) no garantiza calidad de tarea ni de recuperacion.
- El diagnostico del cabezal Q8 no es un benchmark representativo ni garantiza texto generado identico al cabezal BF16.
- No se han vuelto a medir los benchmarks originales de JetBrains para estos paquetes.
- No se especifican idiomas soportados, sesgos conocidos ni riesgo de alucinacion en la informacion disponible.
- La distribucion es independiente y no implica respaldo de JetBrains.
- El repositorio ocupa 39.3 GB; la descarga debe hacerse en ficheros regulares (se rechazan enlaces simbolicos en manifest/payload).

## Enlaces

- Hugging Face: https://huggingface.co/danmoreng/Mellum2.1-12B-A2.5B-Thinking-Padra-EXL3
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking/tree/92ddae9fc7665e9f801d141d2e5a6b2caf2460c4
- Motor Padra: https://github.com/Danmoreng/padra/tree/95daba218691d1cebed4d7aa20428dd40858adc1
- Informe de calidad del cabezal Q8: https://github.com/Danmoreng/padra/blob/main/docs/performance/shared-head-q8-2026-10-25.txt
- Informe de perfiles GPU: https://github.com/Danmoreng/padra/blob/main/docs/performance/gpu-profiles-2026-10-25.txt

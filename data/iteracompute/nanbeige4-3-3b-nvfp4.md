# IteraCompute/Nanbeige4.3-3B-NVFP4

## Resumen

Nanbeige4.3-3B-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo Nanbeige4.3-3B, desarrollada por IteraCompute sobre el checkpoint original de Nanbeige (licencia Apache-2.0). El modelo base es un transformer de 3B parametros orientado a generacion de texto, conversacion y razonamiento, con soporte para ingles y chino. Esta version comprime las 154 matrices lineales del transformer a NVFP4 manteniendo embeddings, `lm_head` y capas de normalizacion en BF16 nativo.

El checkpoint resultante ocupa 3.55 GiB (3.81 GB), un 54.3% menos que los 7.77 GiB del modelo BF16 original, con un SQNR medio de reconstruccion de 20.446 dB. El formato es `compressed-tensors` con esquema `nvfp4-pack-quantized` (W4A16, `group_size=16`, escalas de bloque FP8-E4M3 y escalas globales compartidas FP32), pensado para ejecutarse en vLLM sobre GPUs Blackwell con soporte de FP4 nativo.

La relevancia de esta ficha radica en que permite desplegar un modelo de razonamiento de 3B en tarjetas graficas consumer de 4-6 GB de VRAM, algo imposible con el checkpoint BF16. El numero de parametros real del safetensors es de 4.169.800.704 (el nombre comercial "3B" no coincide con el conteo exacto). La cuantizacion es reciente (diciembre de 2026) y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16, `group_size=16`, escalas de bloque FP8-E4M3, escalas globales FP32 compartidas; embeddings, `lm_head` y norms en BF16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (1 shard, 509 tensores) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer denso (no MoE) orientado a generacion de texto y razonamiento. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia al modelo base y no se incluye en la informacion disponible.

La innovacion tecnica de esta version es el pipeline de cuantizacion NVFP4: las 154 matrices lineales del transformer se comprimen a 4 bits con cuantizacion por bloques de tamano 16, usando escalas de bloque en FP8-E4M3 y escalas globales compartidas en FP32 compatibles con vLLM. El SQNR medio de reconstruccion es de 20.446 dB (minimo 20.43 dB, RMSE relativo aproximado del 9.50%). Los subsistemas mas sensibles (embeddings, `lm_head` y normalizaciones) se mantienen en BF16 nativo (1.90 GiB del total), mientras que las matrices cuantizadas suman 1.65 GiB. El checkpoint incluye verificacion SHA256SUMS y requiere `--trust-remote-code` en vLLM por el uso de codigo personalizado.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento (tag `reasoning` en el modelo base), incluyendo modos de pensamiento extendido si el modelo base los soporta.
- Generacion de codigo y matematicas (capacidad heredada del modelo base, sin benchmarks publicados en esta ficha).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a ingles y chino.
- Sin vision ni audio: el pipeline es exclusivamente text-generation.
- Inferencia eficiente en GPUs Blackwell gracias al formato FP4 nativo.

## Casos de uso

- Despliegue en GPUs consumer de gama media: con 3.55 GiB de pesos, el modelo cabe en tarjetas de 4-6 GB de VRAM, lo que permite ejecutar un modelo de razonamiento en equipos de escritorio sin GPU de datacenter.
- Asistentes conversacionales en ingles o chino: el modelo gestiona dialogos multi-turno y puede servir como backend de chatbots ligeros en entornos con recursos limitados.
- Prototipado rapido de pipelines de razonamiento: util para validar flujos de chain-of-thought y generacion estructurada antes de escalar a modelos mayores.
- Generacion de codigo en local: adecuado para autocompletado y generacion de fragmentos en editores o herramientas de desarrollo que corren en estaciones de trabajo sin GPU dedicada de gran capacidad.
- Inferencia de alto throughput en vLLM: al reducir el peso a la mitad, permite mayor numero de peticiones concurrentes por GPU en comparacion con el checkpoint BF16.
- Educacion e investigacion: modelo pequeno y ligero para experimentar con cuantizacion FP4, tecnicas de decodificacion y evaluacion de calidad tras compresion.
- Servicios edge o embebidos: el tamano reducido facilita el despliegue en dispositivos con memoria limitada que requieran capacidades de razonamiento en ingles o chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica de calidad reportada es el SQNR de reconstruccion de la cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de reconstruccion lineal | 20.446 dB |
| SQNR minimo | 20.43 dB |
| RMSE relativo | ~9.50% |
| Reduccion de tamano | -54.3% (7.77 GiB a 3.55 GiB) |
| Matrices cuantizadas | 154 |
| Tensores totales | 509 |

## Requisitos de hardware

- VRAM estimada para inferencia: 4-6 GB con el checkpoint NVFP4 (3.55 GiB de pesos mas overhead de KV cache y activaciones).
- GPUs recomendadas: NVIDIA Blackwell (B100, B200, RTX 50xx) por soporte nativo de FP4; el formato esta pensado para vLLM sobre estas arquitecturas.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo RTX 4060, RTX 5060) siempre que la arquitectura soporte FP4; en GPUs sin soporte FP4 el rendimiento puede degradarse o no ser compatible.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors --trust-remote-code`; otros motores (llama.cpp, Ollama, TGI) no estan confirmados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-NVFP4 (este) | 4.17B | no disponible | NVFP4 W4A16 | Apache-2.0 | Hugging Face, vLLM |
| Nanbeige4.3-3B (BF16) | 4.17B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Nanbeige4.3-3B-MXFP4 (twin) | 4.17B | no disponible | MXFP4 | Apache-2.0 | Hugging Face |

La alternativa directa es el checkpoint BF16 original (7.77 GiB) y la variante MXFP4 del mismo autor, orientada a plataformas OCP MXFP4. No se dispone de datos de benchmarks para comparar rendimiento entre variantes.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: SQNR de 20.446 dB y RMSE relativo del 9.50% pueden degradar tareas sensibles como matematicas o razonamiento complejo frente al BF16.
- Requiere GPUs con soporte FP4 (Blackwell) y vLLM con `compressed-tensors`; no es portable a motores o hardware sin ese soporte.
- `--trust-remote-code` es necesario, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- No hay benchmarks publicados que validen la calidad tras la cuantizacion; se recomienda evaluar en el caso de uso concreto antes de desplegar.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- El numero de descargas y likes es cero en el momento de la ficha; el repositorio es reciente y su mantenimiento futuro no esta garantizado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y la cuantizacion deben citarse adecuadamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Nanbeige4.3-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante MXFP4: https://huggingface.co/IteraCompute/Nanbeige4.3-3B-MXFP4
- Coleccion NVFP4 y MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantizacion en GitHub: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/

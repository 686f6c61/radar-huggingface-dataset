# FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ4e-mtp es una cuantizacion de 4 bits en formato MLX (oQ4e, cuantizacion mixta mejorada de oMLX con MTP) del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, que a su vez es un finetune de Qwen/Qwen4-35B-A3B. Lo publica el usuario FoxSleeper y esta pensado para ejecucion local en Apple Silicon mediante la libreria MLX, con un pipeline image-text-to-text que indica soporte de vision.

El modelo base es un MoE de 35B parametros totales con 3B activos (de ahi la nomenclatura A3B), lo que permite una inferencia mucho mas ligera que un denso de 35B. La variante Unbound elimina la capa de rechazo del modelo original (uncensored) y anade ajuste ligero de preferencias para uso agentico con herramientas, pureza de idioma, codigo y roleplay. La cuantizacion oQ4e reduce el peso en memoria a 35,2 GB (32,8 GiB) con la tabla n-gram PLE en memoria, o 22,4 GB (20,9 GiB) activando SSD N-gram Offload en oMLX.

Su relevancia actual radica en que demuestra una tecnica de despliegue practica para modelos MoE grandes en hardware de consumo: separar la tabla PLE n-gram (12,8 GB en 4 bits) en shards independientes permite intercambiarla por otra precision sin tocar el backbone, y el offload a SSD reduce el requisito de memoria a unos 21 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP y tabla PLE n-gram |
| Parametros totales | 35B (35B-A3B, segun nomenclatura del modelo base) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (RULER-32K al 100% segun la model card) |
| Tipos de cuantizacion | oQ4e (4 bits, cuantizacion mixta mejorada), affine 4-bit group 32 para la tabla n-gram |
| Idiomas soportados | en, zh, multilingue (0,0% de fugas de chino en 18 idiomas segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), shards model-00001..00005 y model-ngram-00001..00003 |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B parametros totales y 3B activos, derivado de Qwen/Qwen4-35B-A3B. Incluye una cabeza MTP (multi-token prediction) y una tabla PLE n-gram de 20B parametros que, segun la model card, no fue entrenada por el finetune Unbound: sus pesos son bit a bit identicos a los del Qwen4-35B-A3B original, lo que permite intercambiar esa tabla entre checkpoints compatibles de 128 shards.

El finetune Unbound v1.3 (11 de diciembre de 2026) parte de la cabeza de salida v1.0 sobre el cuerpo v1.2, con ajuste ligero de preferencias para uso agentico con herramientas, pureza de idioma, codigo y roleplay. La cuantizacion oQ4e se reconstruyo con omlx (commit 5872dbca), anadiendo cobertura completa de language_model.lm_head y del hyper_connection_mixer final tanto en la calibracion imatrix (0 entradas sin cubrir, 788 capturadas / 747 aplicadas) como en el refinamiento de redondeo MACaQ (725 tensores refinados). La tabla PLE n-gram se separo en 128 shards dedicados (385 tensores, affine 4-bit group 32, 12,8 GB) para permitir su intercambio por otra precision sin modificar el backbone.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Capacidades de vision (pipeline image-text-to-text, encoder de vision incluido en el backbone).
- Generacion de codigo (ajuste de preferencias especifico para coding en v1.3).
- Uso agentico con herramientas (tool calling) y razonamiento multi-paso.
- Roleplay y escritura creativa (RP-Bench R4 con puntuacion 4,19 segun la model card).
- Multilingue con soporte verificado de 18 idiomas y 0,0% de fugas de chino.
- Contexto largo: 100% en RULER-32K segun la model card.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Modelo uncensored: sin capa de rechazo, orientado a uso sin filtros.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (RULER-32K al 100%) y puede ejecutarse en local en Apple Silicon con 21-33 GiB de memoria, lo que permite desplegar asistencia sin enviar datos a la nube.
- Generacion de codigo en produccion: el ajuste v1.3 incluye preferencias para coding y soporte de tool calling, por lo que puede integrarse en pipelines de CI/CD para revision de codigo o generacion de tests.
- Agentes autonomos con herramientas: el entrenamiento agentico de v1.3 y la prediccion multi-token (MTP) facilitan bucles de razonamiento multi-paso con llamadas a funciones y menor latencia por token.
- Roleplay y escritura creativa: la variante Unbound elimina la capa de rechazo y el ajuste de roleplay alcanza 4,19 en RP-Bench R4, adecuado para narrativa interactiva y personajes.
- Analisis de imagenes con texto: el pipeline image-text-to-text permite describir, resumir o extraer informacion de imagenes en local, util para catalogacion de documentos o accesibilidad.
- Traduccion y procesamiento multilingue: soporte de 18 idiomas con 0,0% de fugas de chino, util para localizacion de contenido y atencion multilingue.
- Despliegue en estaciones de trabajo Apple Silicon: la separacion de la tabla PLE n-gram y el SSD N-gram Offload de oMLX permiten ejecutar un MoE de 35B en equipos con 32 GB de memoria unificada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| RULER-32K | 100% | Segun la model card de v1.3 |
| RP-Bench R4 | 4,19 | Segun la model card de v1.3 |
| Fugas de chino en 18 idiomas | 0,0% | Segun la model card de v1.3 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 35,2 GB (32,8 GiB) con la tabla n-gram PLE en memoria; 22,4 GB (20,9 GiB) con SSD N-gram Offload activado en oMLX. El KV cache y los buffers de runtime se suman a estas cifras.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 32 GB para el modo con offload; 48 GB o mas para el modo completo en memoria. No hay datos de despliegue en GPU NVIDIA porque el formato es MLX.
- Cabe en consumer GPU: si, en equipos Apple Silicon de 32 GB o superiores con SSD N-gram Offload.
- Opciones de despliegue: oMLX (con SSD N-gram Offload), mlx-vlm, mlx-lm y LM Studio. Requiere Trust Remote Code por el tokenizer y el chat rendering en Python del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp | 35B totales / 3B activos | no disponible (RULER-32K 100%) | apache-2.0 | MLX safetensors 4-bit | Uncensored, MTP, tabla PLE intercambiable |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible | apache-2.0 | BF16 | Modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | apache-2.0 | BF16/FP8 | Modelo original con capa de rechazo |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | 35B totales / 3B activos | no disponible | apache-2.0 | MLX 8-bit | Mayor precision, tabla n-gram de 23,04 GB |

## Limitaciones y advertencias

- Modelo uncensored: no tiene capa de rechazo, por lo que puede generar contenido sensible o inapropiado sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion propio de modelos de lenguaje; no hay datos de benchmarks de fidelidad en la informacion disponible.
- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan codigo Python del repositorio (tokenization_qwen4.py, processing_qwen4.py, encoding_qwen4.py), lo que implica revisar ese codigo antes de cargarlo.
- Restriccion de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es directamente desplegable en GPU NVIDIA.
- La tabla PLE n-gram en 4 bits (12,8 GB) puede degradar la calidad frente a BF16 o 8 bits; es intercambiable por shards de mayor precision si se dispone de mas memoria.
- El contexto maximo no se especifica en la informacion disponible; el dato de RULER-32K al 100% solo acredita rendimiento hasta 32K.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen4-35B-A3B y del finetune Unbound.

## Enlaces

- Hugging Face: https://huggingface.co/FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp
- Modelo base (finetune): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 del original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- oMLX (herramienta de cuantizacion y offload): https://github.com/jundot/omlx
- Variante oQ8e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Variante oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Variante MLX 8-bit de Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Variante MLX 6-bit de Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Variante MLX 4-bit de Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Changelog de Unbound v1.3: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/main/docs/CHANGELOG.md

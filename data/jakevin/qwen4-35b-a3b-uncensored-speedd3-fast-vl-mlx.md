# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX es una distribucion cuantizada en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario Jakevin. Se trata de un modelo de lenguaje con arquitectura Mixture-of-Experts (MoE) que incorpora un codificador de vision en BF16, lo que le permite procesar entradas de imagen y texto (pipeline image-text-to-text). La variante "uncensored" se ha obtenido mediante una ablacion de rechazos (abliteration) aplicada sobre las capas L20 con alpha=1.5, reduciendo las negativas de seguridad del modelo base.

El modelo emplea una receta de cuantizacion mixta denominada Speed-D3, que asigna distintos niveles de precision a cada componente: expertos enrutados en 4 bits, cabezal de salida (lm_head) en 6 bits, conexiones hiper (hc_*) y embeddings en 8 bits, y una tabla n-gram PLE de 20B parametros en 2 bits. El codificador de vision se mantiene sin cuantizar en BF16. El resultado es un payload de 27,62 GB distribuido en 7 shards de safetensors.

Con 55.964.573.296 parametros totales (segun los safetensors reales), este modelo esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX, concretamente con una version modificada de mlx-lm (PR #2141) para soporte de vision. Su relevancia actual radica en ofrecer capacidades multimodales y un modo de razonamiento sin censura en un tamano manejable para estaciones de trabajo Mac de gama alta, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision encoder BF16 |
| Parametros totales | 55.964.573.296 |
| Parametros activos | No disponible (etiqueta A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 4-bit (expertos, DeltaNet, QSA, shared experts), 6-bit (lm_head), 8-bit (hc_*, in_proj_a/b, embed_tokens), 2-bit (tabla PLE de 20B n-gram), BF16 (vision tower, routers, norms, conv1d, QSA indexer) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 27,62 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts. La receta Speed-D3 emplea cuantizacion de precision mixta con `group_size=64` y `mode=affine`, optimizada para ancho de banda de memoria. Los expertos enrutados y los expertos compartidos se cuantizan a 4 bits, mientras que el lm_head sube a 6 bits y las capas de conexiones hiper (hc_*) y los embeddings a 8 bits. La tabla PLE (probablemente "Parallel Layer Experts" o similar) de 20B parametros n-gram se comprime a 2 bits, reduciendo su huella de 11,52 GB a 6,40 GB. El codificador de vision (333 tensores, +0,89 GB) se conserva integro en BF16.

La componente "uncensored" proviene de una ablacion de rechazos aplicada en la capa L20 con alpha=1.5, usando el mismo overlay BF16 que el modelo Jakevin/Qwen4-35B-A3B-uncensored-MLX. Los pesos del codificador de vision no se modifican. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La model card menciona soporte de MTP (Multi-Token Prediction) en variantes GGUF hermanas, pero esta version MLX no incluye pesos MTP.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagen y texto combinados (image-text-to-text) mediante el codificador de vision BF16.
- Descripcion y verificacion de contenido visual: la model card reporta que reconoce formas de test y genera texto "QWEN4 VL OK" con precision.
- Razonamiento multi-paso (la model card menciona "thinking off" como modo de evaluacion, lo que implica un modo de razonamiento activable).
- Reduccion de rechazos de seguridad: 1 de 32 prompts (3,1%) de contenido danino fueron rechazados en la prueba de spot-check con thinking desactivado y decodificacion greedy.
- Compatibilidad con mlx-lm estandar para uso solo de texto (ignora el vision tower) y con mlx-lm#2141 para vision + texto.
- No requiere `trust_remote_code`.

## Casos de uso

- Descripcion automatica de imagenes en ingles o chino: el modelo acepta una imagen junto con un prompt de texto y genera una descripcion, util para catalogacion de contenido visual o accesibilidad.
- Asistente conversacional multimodal en local sobre Mac: con 27,62 GB de payload y 28,5 GB de pico de memoria MLX, puede ejecutarse en un Mac con 32 GB o mas de RAM unificada para conversaciones que alternan texto e imagen.
- Investigacion sobre alineacion y censura: la ablacion L20 alpha=1.5 permite estudiar el comportamiento del modelo ante prompts sensibles, con una tasa de rechazo medida del 3,1%.
- Prototipado de pipelines image-text-to-text sin conexion: al ejecutarse con MLX en Apple Silicon, no requiere GPU dedicada ni servicios en la nube.
- Generacion de texto en ingles y chino en entornos con recursos limitados: la cuantizacion mixta reduce el payload a 27,62 GB frente a los ~112 GB que ocuparia en BF16.
- Evaluacion comparativa de recetas de cuantizacion: la familia Speed-D3 incluye variantes GGUF, MLX y de menor tamano, lo que permite comparar PPL y velocidad entre formatos.
- Fine-tuning o experimentacion sobre un modelo base Apache-2.0 con capacidades multimodales y sin restricciones de uso comercial.

## Benchmarks y rendimiento

Resultados medidos en Apple M4 Pro segun la model card:

| Metrica | Valor |
|---|---|
| Payload safetensors | 27,620 GB (27.619.679.254 bytes, 7 shards) |
| Bytes activos por token (decodificacion de texto) | 2232,6 MB |
| PPL (WikiText-2, chunks 0-19, c=512, 5.100 tokens) | 7,7882 |
| KL medio vs referencia | 0,176094 |
| Same Top-1 | 83,35% |
| Prefill (512 tokens de texto) | 657,31 tok/s |
| Decodificacion (128 tokens de texto) | 47,02 tok/s |
| Verificacion VL (mlx-lm#2141) | Carga estricta 7,97 s; 232 prompt tokens a 444,86 tok/s; decodificacion 58,35 tok/s; pico de memoria MLX 28,548 GB |
| Rechazo de contenido danino (32 prompts, thinking off, greedy) | 1/32 (3,1%) |

La PPL de referencia del modelo base es 7,2751, por lo que la cuantizacion Speed-D3 introduce un incremento de PPL de aproximadamente 0,51 puntos.

## Requisitos de hardware

- VRAM/RAM unificada: pico medido de 28,548 GB en MLX durante la verificacion VL; se recomienda un Mac con al menos 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M4 Pro medido; se espera funcionamiento en M3/M4 Max y Ultra con mayor throughput). No es compatible con CUDA de forma nativa en este formato.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas de memoria unificada. No esta pensado para GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: `mlx-lm` estandar (solo texto) y `mlx-lm#2141` (vision + texto). Para llama.cpp existen variantes GGUF hermanas de la misma familia.
- Latencia y throughput: prefill de 657,31 tok/s y decodificacion de 47,02 tok/s en texto; 58,35 tok/s de decodificacion en tarea VL sobre M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | PPL / Velocidad |
|---|---|---|---|---|---|---|
| Este modelo (Fast-VL-MLX) | 55,96B totales | No disponible | Si (BF16) | Apache-2.0 | MLX safetensors, 27,62 GB | PPL 7,79; 47,0 tok/s texto |
| Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX | No disponible | No disponible | Si (BF16) | Apache-2.0 | MLX, 30,53 GB | PPL 7,52; 43,8 tok/s texto |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | No disponible | No disponible | Si (mmproj) | Apache-2.0 | GGUF, 19,52 GB + 0,90 GB | PPL 7,79; 55,6 tok/s con MTP |
| Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF | No disponible | No disponible | Si (mmproj) | Apache-2.0 | GGUF, 15,74 GB + 0,90 GB | PPL EN 8,47; 57,4 tok/s con MTP |

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion reduce los rechazos de seguridad a un 3,1%, lo que implica un riesgo elevado de generar contenido danino si se usa sin supervision.
- Uso exclusivo para investigacion segun la model card ("Research use only"), aunque la licencia sea Apache-2.0.
- Solo soporta ingles y chino; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- La cuantizacion mixta degrada la perplejidad (7,79 frente a 7,2751 del modelo base) y la coincidencia Top-1 es del 83,35%.
- Requiere una version modificada de mlx-lm (PR #2141) para vision; con mlx-lm estandar solo funciona en modo texto.
- No incluye pesos MTP en esta variante MLX, a diferencia de las variantes GGUF.
- No hay informacion publicada sobre la longitud de contexto soportada.
- El modelo base Qwen4-35B-A3B no esta verificado de forma independiente en la informacion disponible; los datos de arquitectura y entrenamiento son escasos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Hermano solo texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- PR de mlx-lm para vision: https://github.com/ml-explore/mlx-lm/pull/2141
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF v2 <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF v2 <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX v2 <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Variante MLX v2 <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Variante MLX Balanced VL uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX

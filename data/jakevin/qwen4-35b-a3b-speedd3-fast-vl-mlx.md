# Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX es una cuantizacion mixta de precision publicada por el usuario Jakevin sobre los pesos oficiales de Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. El repositorio ofrece una version optimizada en ancho de banda para Apple Silicon mediante la libreria MLX, manteniendo el codificador visual completo en BF16 sin cuantizar, de modo que el modelo puede procesar imagenes y texto de forma nativa.

La propuesta del autor es reducir el coste de memoria y aumentar la velocidad de decodificacion aplicando una receta de cuantizacion por capas (4, 6 y 8 bits) en lugar de una cuantizacion uniforme, con especial atencion a la tabla n-gram PLE de 20B parametros, que se comprime a 2 bits. El resultado es un payload de safetensors de 27,62 GB que, segun las mediciones del autor en un Apple M4 Pro, alcanza 46,90 tok/s en decodificacion de texto con una perplexity de 7,6974 sobre WikiText-2.

Es relevante porque demuestra que un MoE de ~56B parametros totales con vision puede ejecutarse en hardware de consumo Apple con perdida de calidad medible y controlada, y porque establece un punto de referencia reproducible (KL medio de 0,176 y 84,29% de coincidencia en top-1) frente a los logits del modelo original. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + QSA), Hyper-Connections, shared experts y vision tower |
| Parametros totales | 55.964.573.296 (~56B) |
| Parametros activos | 35B nominales (A3B); bytes activos medidos: 2232,6 MB por token en decodificacion de texto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit (expertos enrutados, shared experts, Gated DeltaNet, QSA), 6-bit (lm_head), 8-bit (Hyper-Connections, in_proj_a/b, embed_tokens), 2-bit (tabla n-gram PLE de 20B), BF16/F32 (routers, norms, conv1d, indexer QSA y vision tower completo) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, MLX, group_size=64, mode=affine) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con aproximadamente 56B parametros totales y 35B activos por token, disenado por Alibaba Qwen. La arquitectura combina capas de atencion Gated DeltaNet y QSA (Qwen Sparse Attention), junto con mecanismos de Hyper-Connections, expertos compartidos y una tabla n-gram PLE (Probabilistic Lookup Embedding) de 20B parametros que actua como memoria de n-gramas. Incluye ademas un vision tower para entrada image-text-to-text. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

Esta publicacion concreta no reentrena el modelo: parte de los pesos BF16 oficiales y aplica una receta de cuantizacion por capas orientada a minimizar el ancho de banda de memoria en Apple Silicon. Las innovaciones tecnicas destacables son la preservacion del codificador visual en BF16 (333 tensores, +0,89 GB), la compresion de la tabla PLE a 2 bits (6,40 GB frente a 11,52 GB a 4 bits) y el uso de 8 bits en las capas mas sensibles (Hyper-Connections, embeddings y proyecciones DeltaNet). El autor reporta compatibilidad tanto con la PR mlx-lm#2141 (imagen + texto) como con mlx-lm estandar (solo texto, ignorando el vision tower), sin necesidad de trust_remote_code y sin pesos MTP.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y respuesta image-text-to-text mediante el vision tower en BF16.
- Razonamiento multi-paso y generacion de codigo (capacidades heredadas del modelo base Qwen4, no verificadas de forma independiente en esta publicacion).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante cuantizada.
- Capacidades de agente: no confirmadas en la informacion disponible.
- Modo thinking: la model card no detalla etiquetas think para esta variante.
- Inferencia local en Apple Silicon mediante MLX, con soporte de carga estricta verificada (7,98 s, has_vision_tower=True en M4 Pro).

## Casos de uso

- Asistente visual local en Mac: procesar capturas de pantalla, fotografias o documentos escaneados y responder preguntas sobre ellos usando el vision tower BF16, sin enviar datos a la nube.
- Prototipado de aplicaciones multimodales en Apple Silicon: validar pipelines image-text-to-text con mlx-lm#2141 antes de desplegar en infraestructura mayor, gracias a los 27,62 GB de payload que caben en equipos con memoria unificada de 32 GB o mas.
- Analisis de documentos con OCR asistido: extraer y resumir contenido de imagenes de facturas, formularios o graficos combinando entrada visual y contexto textual.
- Generacion de descripciones de imagenes para accesibilidad: producir alt-text y descripciones detalladas en ingles o chino con latencia de decodificacion de ~47 tok/s en M4 Pro.
- Investigacion sobre cuantizacion mixta: usar el repositorio como referencia reproducible (PPL 7,6974, KL 0,176, top-1 84,29%) para estudiar el impacto de recetas por capas en modelos MoE con vision.
- Chat multilingue EN/ZH en local: atender conversaciones en ingles y chino en entornos con requisitos de privacidad, aprovechando la licencia Apache-2.0 para integracion en productos.
- Evaluacion comparativa de variantes: contrastar esta version Fast (PPL 7,70, 46,9 tok/s) con la Balanced (PPL 7,43, 43,7 tok/s) del mismo autor para elegir el equilibrio calidad/velocidad adecuado.

## Benchmarks y rendimiento

Mediciones del autor en Apple M4 Pro sobre WikiText-2 (chunks 0-19, c=512, 5.100 tokens puntuados, referencia ppl_ref=7,2608):

| Metrica | Valor |
|---|---|
| Payload safetensors | 27,620 GB (27.619.679.254 bytes, 7 shards) |
| Bytes activos por token (decodificacion texto) | 2232,6 MB |
| Perplexity (PPL) | 7,6974 |
| KL medio vs referencia | 0,176089 |
| Coincidencia top-1 | 84,29% |
| Prefill (512 tokens texto) | 658,69 tok/s |
| Decodificacion (128 tokens texto) | 46,90 tok/s |
| Carga VL verificada (mlx-lm#2141) | 7,98 s, has_vision_tower=True |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~27,6 GB solo para pesos; con overhead de MLX se recomienda un equipo con 32 GB o mas de memoria unificada.
- Hardware medido: Apple M4 Pro (resultados de la model card).
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no se reportan pruebas en A100, H100 ni RTX 4090, y MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple con 32 GB o mas; no aplica a GPU NVIDIA consumer por el formato MLX.
- Opciones de despliegue: mlx-lm (estandar para texto) y mlx-lm#2141 para imagen + texto; el autor ofrece variantes GGUF equivalentes para llama.cpp en el mismo ecosistema.
- Latencia y throughput: 658,69 tok/s en prefill y 46,90 tok/s en decodificacion de texto en M4 Pro; la carga del modelo VL tarda 7,98 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | PPL (WikiText-2) | Throughput texto | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX (este) | ~56B totales / 35B activos | no disponible | Si (BF16) | 7,6974 | 46,9 tok/s (M4 Pro) | Apache-2.0 |
| Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX | ~56B totales / 35B activos | no disponible | Si (BF16) | 7,43 | 43,7 tok/s (M4 Pro) | Apache-2.0 |
| Qwen4-35B-A3B-SpeedD3-GGUF (Original) | ~56B totales / 35B activos | no disponible | Si (mmproj) | 7,81 | 55,8 tok/s (con MTP) | Apache-2.0 |
| Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | ~56B totales / 35B activos | no disponible | No (texto) | 9,89 (EN) / 12,76 (ZH) | 53,2 tok/s | Apache-2.0 |

## Limitaciones y advertencias

- Perdida de calidad medible frente al modelo original: PPL 7,6974 frente a 7,2608 de referencia y solo 84,29% de coincidencia top-1, lo que puede afectar tareas sensibles a la precision.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- La cuantizacion a 2 bits de la tabla PLE y a 4 bits de expertos puede degradar el conocimiento factual y aumentar el riesgo de alucinacion en dominios especializados.
- No se han publicado evaluaciones de sesgo ni de seguridad para esta variante cuantizada.
- Longitud de contexto no documentada en la informacion disponible; conviene verificarla antes de usos con ventanas largas.
- Requiere instalar una PR no fusionada (mlx-lm#2141) para el modo imagen + texto; con mlx-lm estandar solo funciona en modo texto.
- El rendimiento esta medido exclusivamente en Apple M4 Pro; no hay datos para otros chips ni para GPU NVIDIA.
- Aunque la licencia es Apache-2.0, conviene revisar los terminos del modelo base Qwen/Qwen4-35B-A3B por si imponen condiciones adicionales.
- Repositorio con muy poca traccion (96 descargas, 0 likes) y creado recientemente; no hay validacion independiente de las metricas reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano solo texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX
- Variante Balanced VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- PR mlx-lm con soporte vision: https://github.com/ml-explore/mlx-lm/pull/2141
- Coleccion del autor: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346

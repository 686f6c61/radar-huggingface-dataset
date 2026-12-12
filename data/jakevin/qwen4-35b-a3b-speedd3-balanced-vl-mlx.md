# Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX es una cuantizacion mixta de precision del modelo vision-lenguaje Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Jakevin para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35B parametros nominales y aproximadamente 3B parametros activos por token, disenado para generacion de texto e imagen-a-texto en ingles y chino.

Esta variante concreta aplica la receta propietaria "Speed-D3 Balanced", que combina pesos de 4, 6 y 8 bits en funcion del rol de cada tensor (expertos enrutados a 4-bit, proyecciones de atencion y lm_head a 6-bit, embeddings y conexiones residuales a 8-bit) y mantiene el codificador visual completo en BF16. El resultado es un repositorio de 30,5 GB con 8 shards en safetensors que conserva capacidades multimodales y puede cargarse tanto con la rama de mlx-lm que soporta vision como con el mlx-lm estandar (que ignora el vision tower).

Su relevancia actual reside en que permite ejecutar un modelo MoE multimodal de 35B en un Mac con 48 GB de memoria unificada, con un rendimiento medido de 43,67 tok/s en decodificacion de texto y 53,12 tok/s en decodificacion de imagen, sin necesidad de GPU dedicada ni de codigo remoto (no requiere trust_remote_code). Es una opcion practica para desarrolladores que trabajan en ecosistema Apple y necesitan inferencia local de un VLM de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision tower; incluye modulos Gated DeltaNet, QSA y Hyper-Connections segun la receta de cuantizacion |
| Parametros totales | 55.964.573.296 (~56B en safetensors, incluyendo vision tower y tabla PLE) |
| Parametros activos | ~3B por token (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit (expertos enrutados y compartidos), 6-bit (Gated DeltaNet, QSA, lm_head), 8-bit (Hyper-Connections, DeltaNet in_proj_a/b, embed_tokens), 3-bit (tabla n-gram PLE de 20B), BF16 (vision tower, routers, norms, conv1d, QSA indexer); group_size=64, mode=affine |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (8 shards), libreria MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con aproximadamente 35B parametros y unos 3B activos por token. Segun la receta de cuantizacion del autor, la arquitectura incorpora componentes especificos: capas Gated DeltaNet (con proyecciones in_proj_qkv, in_proj_z, in_proj_a/b y out_proj), modulos QSA (con q/k/v/o_proj e indexer), Hyper-Connections (tensores hc_*) y una tabla n-gram PLE (Positional Language Embedding) de 20B parametros. El codificador visual se compone de 333 tensores bajo el prefijo model.vision_tower.*.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del autor solo documenta el proceso de cuantizacion sobre los pesos BF16 oficiales de Qwen. La innovacion tecnica destacable de esta variante es la asignacion diferenciada de precision por tipo de tensor: los expertos enrutados se cuantizan a 4-bit para reducir el ancho de banda de memoria, mientras que las proyecciones criticas para la calidad (atencion, lm_head, embeddings) se mantienen a 6 u 8 bits, y el vision tower permanece integro en BF16. La tabla PLE se comprime a 3-bit (8,96 GB frente a 11,52 GB a 4-bit). El autor reporta una perplejidad de 7,4288 frente a la referencia de 7,2608 y un KL medio de 0,0978 respecto a los logits originales.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y respuesta a preguntas sobre contenido visual (pipeline image-text-to-text).
- Razonamiento de multiples pasos y conversacion multi-turno.
- Soporte de tool calling y function calling heredado del modelo base Qwen4 (segun capacidades estandar de la familia Qwen4; no detallado explicitamente en la model card).
- Capacidades de agente y razonamiento iterativo propias del modelo base.
- Procesamiento de imagenes con prompt estructurado mediante tokens especiales de vision (vision_start, image_pad, vision_end).
- Compatibilidad con mlx-lm estandar en modo solo texto (ignora el vision tower automaticamente).
- No incluye pesos MTP (Multi-Token Prediction) en este repositorio.

## Casos de uso

- Asistente multimodal local en Mac: con 30,5 GB de pesos y 31,4 GB de pico de memoria medido, se puede ejecutar en un Mac con 48 GB de memoria unificada para tareas de descripcion de imagenes, OCR y respuesta a preguntas visuales sin enviar datos a la nube.
- Analisis de documentos escaneados: el modelo recibe la imagen de un documento y genera resumenes o extrae informacion estructurada, aprovechando el codificador visual BF16 sin perdida de calidad por cuantizacion.
- Atencion al cliente bilingue (ingles/chino): gestiona conversaciones multi-turno en ambos idiomas, adecuado para empresas con clientela en mercados angloparlantes y sinofonos.
- Prototipado de agentes con tool calling: al heredar las capacidades del modelo base Qwen4, puede integrarse en flujos de agente que consultan APIs o bases de datos, ejecutandose localmente para evitar costes de inferencia en la nube.
- Desarrollo de aplicaciones MLX nativas: sirve como backend de inferencia en apps macOS o iOS que usan el framework MLX, con la ventaja de no requerir trust_remote_code y de funcionar con el mlx-lm estandar para casos solo texto.
- Evaluacion e investigacion de cuantizacion mixta: util como referencia para estudiar el impacto de la precision diferenciada por tensor en modelos MoE multimodales, dado que el autor publica metricas de PPL y KL frente a los logits originales.
- Generacion de codigo asistida en local: aunque no es su especialidad declarada, el modelo base Qwen4 incluye capacidades de codigo que se conservan en esta cuantizacion, permitiendo autocompletado y explicacion de fragmentos en un entorno de desarrollo sin conexion.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Pro (WikiText-2, chunks 0-19, c=512, 5.100 tokens evaluados, referencia ppl_ref=7,2608):

| Metrica | Valor |
|---|---|
| Payload safetensors | 30,503 GB (30.502.821.110 bytes, 8 shards) |
| Bytes activos por token (decodificacion texto) | 2555,7 MB |
| Perplejidad (PPL) | 7,4288 |
| KL medio vs referencia | 0,097781 |
| Same Top-1 | 87,71% |
| Prefill (512 tokens texto) | 656,37 tok/s |
| Decodificacion (128 tokens texto) | 43,67 tok/s |
| Verificacion VL (carga estricta) | 8,81 s |
| Verificacion VL (prompt) | 232 tokens a 240,98 tok/s |
| Verificacion VL (decodificacion) | 53,12 tok/s |
| Pico de memoria MLX | 31,431 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el autor reporta un pico de 31,431 GB de memoria MLX durante la verificacion VL; el payload en disco es de 30,5 GB.
- Hardware de referencia: Apple M4 Pro (mediciones del autor). Se requiere un Mac con al menos 48 GB de memoria unificada para margen comodo; 36 GB podria ser insuficiente por el pico de 31,4 GB mas overhead del sistema.
- No apto para GPU consumer con VRAM dedicada de 24 GB o menos en su formato MLX nativo; para GPUs NVIDIA existen variantes GGUF del mismo autor (19,52 GB con mmproj, 15,74 GB en version 16 GB, 11,03 GB en version 12 GB solo texto).
- Opciones de despliegue: mlx-lm (rama PR #2141 para vision, o version estandar para solo texto). No requiere trust_remote_code.
- Throughput medido: 43,67 tok/s en decodificacion de texto y 53,12 tok/s en decodificacion de imagen sobre M4 Pro; prefill de 656,37 tok/s.
- Latencia de carga: 8,81 s en carga estricta del modelo completo con vision tower.

## Comparativa con modelos similares

| Modelo | Parametros | Vision | Formato | Tamano | PPL (texto) | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (Balanced-VL-MLX) | ~56B totales / ~3B activos | Si (BF16) | MLX safetensors | 30,53 GB | 7,43 | Apache-2.0 |
| Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX (mismo autor) | ~56B / ~3B | Si (BF16) | MLX safetensors | 27,64 GB | 7,79 | Apache-2.0 |
| Qwen4-35B-A3B-SpeedD3-GGUF (mismo autor) | ~56B / ~3B | Si (mmproj) | GGUF | 19,52 GB | 7,81 | Apache-2.0 |
| Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX (mismo autor) | ~56B / ~3B | No (solo texto) | MLX safetensors | 15,83 GB | 7,49 | Apache-2.0 |

No se dispone de datos de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- La cuantizacion mixta introduce una degradacion medible: PPL de 7,4288 frente a 7,2608 del modelo original y 87,71% de coincidencia en Top-1, lo que implica que aproximadamente 1 de cada 8 tokens predichos difiere del modelo BF16.
- No incluye pesos MTP (Multi-Token Prediction), por lo que no se beneficia de la decodificacion especulativa que si ofrecen otras variantes del mismo autor.
- Requiere una rama especifica de mlx-lm (PR #2141) para funcionalidad multimodal; con mlx-lm estandar el vision tower se ignora y el modelo funciona solo con texto.
- El pico de memoria de 31,4 GB limita su ejecucion a equipos Apple con 48 GB o mas de memoria unificada; no cabe en configuraciones de 32 GB.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado especificamente en esta cuantizacion; especialmente relevante en descripcion de imagenes y OCR.
- La model card no documenta sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero al ser una cuantizacion no oficial conviene verificar la procedencia de los pesos base y las condiciones de Qwen/Qwen4-35B-A3B.
- Modelo con 0 likes y 111 descargas en el momento de la ficha: comunidad reducida, sin validacion independiente de los resultados reportados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano solo texto (MLX): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX
- Variante VL sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante VL rapida: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF 16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX 16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Variante MLX 16 GB sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- PR de mlx-lm con soporte de vision: https://github.com/ml-explore/mlx-lm/pull/2141
- Coleccion de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346

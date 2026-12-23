# AMAImediacom/LFM3-Omni-2B-FP16-MLX-4bit

## Resumen

LFM3-Omni-2B-FP16-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo LiquidAI/LFM3-Omni-2B, preparada por AMAImedia (Ilia Bolotnikov) para ejecucion local en Apple Silicon mediante MLX y Metal. El modelo base es un modelo omni de 2.000 millones de parametros de la familia LFM3 de Liquid AI, con arquitectura `Lfm3OmniForConditionalGeneration` y capacidad multimodal (texto, imagen, video y audio, segun los modulos incluidos en el repositorio).

La relevancia de esta publicacion es de empaquetado, no de investigacion: ofrece una conversion lista para `mlx_lm` y `mlx_audio` en macOS, manteniendo en FP16 los pesos no cuantizados, escalas y sesgos, y aplicando cuantizacion afin de grupo (group_size=128) a los pesos cuantizados. El repositorio ocupa 2,0 GB (1,8 GB de carpeta) en un unico shard `model.safetensors`.

Conviene tratarlo con cautela: la model card no documenta evaluaciones, idiomas, licencia explicita ni detalles de entrenamiento, y el recuento de parametros no esta verificado. La licencia se declara heredada del repositorio original como "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3OmniForConditionalGeneration (familia LFM3, multimodal) |
| Parametros totales | 2B segun el nombre del modelo (recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group_size=128 (pesos no cuantizados, escalas y sesgos en FP16) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de LiquidAI/LFM3-Omni-2B; ver LICENSE incluido) |
| Formato de pesos | safetensors (MLX), 1 shard; F16=819 tensores, U32=154 tensores |
| Runtime objetivo | mlx_lm / mlx_audio sobre Apple Silicon (M1 o superior) |
| Tamano del repo | 2,0 GB (carpeta 1,8 GB) |
| Fecha de publicacion | 2026-12-22 (upstream creado 2026-10-21) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM3 de Liquid AI y se expone en el repositorio con la clase `Lfm3OmniForConditionalGeneration`. Los ficheros incluidos (`modeling_lfm3_omni.py`, `modeling_lfm3_vl.py`, `modeling_liquid_codec.py`, `feature_extraction_lfm3_omni.py`, `image_processing_lfm3_vl.py`, `video_processing_lfm3_vl.py`) indican un modelo multimodal con torre de vision, procesamiento de video y un codec de audio (`liquid_codec`), lo que encaja con un modelo omni que cubre texto, imagen, video y audio. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La modificacion de AMAImedia es exclusivamente de cuantizacion y empaquetado: los pesos cuantizados usan almacenamiento entero afin de 4 bits en grupos de 128 con des-cuantizacion al vuelo en MLX, mientras que pesos no cuantizados, escalas y sesgos se conservan en FP16 (`config.json` declara `dtype: float16`). No se documentan innovaciones de inferencia adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento a partir de un modelo de 2B parametros.
- Procesamiento multimodal: imagen (`image_processing_lfm3_vl.py`), video (`video_processing_lfm3_vl.py`) y audio (`modeling_liquid_codec.py`, `feature_extraction_lfm3_omni.py`).
- Soporte de audio y voz segun el runtime `mlx_audio` citado en la model card (pipelines de speech y TTS).
- Plantilla de chat incluida (`chat_template.jinja`) para conversacion multi-turno.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking: no disponible.

## Casos de uso

- Doblaje y traduccion automatica local: el repositorio se publica como parte de la plataforma NOESIS de doblaje multilingue, y la presencia de codec de audio y procesadores de video permite pipelines de transcripcion, traduccion y sintesis en un solo modelo sobre macOS.
- Asistentes de voz en escritorio Apple Silicon: con `mlx_audio` y un modelo omni de 2B en 4 bits, se puede construir un asistente conversacional con entrada de audio y salida de texto o voz sin depender de la nube.
- Analisis de video corto en local: los procesadores `video_processing_lfm3_vl.py` y `image_processing_lfm3_vl.py` habilitan resumenes y descripcion de clips en un Mac con M1 o superior.
- Prototipado de aplicaciones multimodales en macOS: util para desarrolladores que quieran validar flujos imagen+texto en MLX antes de mover el modelo a produccion con el checkpoint original de LiquidAI.
- Clasificacion y etiquetado de contenido audiovisual: el modelo puede procesar audio e imagen conjuntamente para tareas de moderacion o catalogacion en lotes pequenos.
- Evaluacion comparativa de cuantizaciones: al mantener FP16 en pesos no cuantizados y 4-bit en los cuantizados, sirve como referencia para medir la perdida de calidad frente al checkpoint BF16 original en tareas de generacion y comprension.
- Inferencia offline en portatiles: el tamano de 1,8 GB permite cargar el modelo en MacBooks con memoria unificada moderada, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 2-3 GB para los pesos en 4 bits mas overhead de MLX y buffers de atencion; el repositorio ocupa 2,0 GB en disco.
- GPU recomendadas: Apple Silicon M1 o superior (la model card cita M1 Max como referencia). No aplica a GPUs NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con chip M1 o posterior y al menos 8 GB de memoria unificada; en equipos de 16 GB o mas el margen es amplio para contexto largo.
- Opciones de despliegue: `mlx_lm` (`mlx_lm.load` / `generate`) para modelos causales y de traduccion; `mlx_audio` para pipelines de voz y TTS. No se distribuye GGUF ni una segunda copia del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-FP16-MLX-4bit (este) | 2B (no verificado) | no disponible | MLX 4-bit safetensors | other (heredada) | Hugging Face, repo de 2,0 GB |
| LiquidAI/LFM3-Omni-2B | 2B | no disponible | safetensors (upstream) | other | Hugging Face (repositorio original) |
| Alternativas de 2B multimodales en MLX | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas; la unica comparacion fiable es frente al checkpoint original de LiquidAI, del que esta version difiere unicamente en la cuantizacion a 4 bits y en el empaquetado para MLX.

## Limitaciones y advertencias

- La model card no documenta evaluaciones, benchmarks ni comparativas de calidad frente al modelo original; la perdida por cuantizacion a 4 bits no esta medida.
- Licencia "other" heredada del repositorio original: es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial o redistribucion.
- El recuento de parametros de 2B proviene del nombre del modelo y no esta verificado por el autor del repositorio.
- No se declaran idiomas soportados; el rendimiento multilingue es desconocido.
- El repositorio incluye ficheros de codigo personalizado (`custom_code`) que deben auditarse antes de ejecutarlos, ya que `modeling_lfm3_omni.py` y similares se cargan con `trust_remote_code`.
- El repositorio contiene artefactos no tecnicos (`.DS_Store`, banners con enlaces de donacion) y no tiene descargas ni likes, lo que reduce la trazabilidad de su uso en produccion.
- Solo es ejecutable en Apple Silicon con MLX; no hay version GGUF ni soporte para CUDA.
- Riesgo de alucinacion no cuantificado: no hay datos de evaluacion de fidelidad para este checkpoint.
- La fecha de publicacion (2026-12-22) y la del modelo original (2026-10-21) son recientes; el ecosistema de herramientas MLX para arquitecturas omni puede no estar completamente maduro.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/LFM3-Omni-2B-FP16-MLX-4bit
- Repositorio original: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Organizacion AMAImedia: https://www.amaimedia.com
- X (Twitter) del autor: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del autor: https://t.me/AMAImediacom

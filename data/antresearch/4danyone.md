# AntResearch/4DAnyone

## Resumen

4DAnyone es un sistema de generacion de video multivista y reconstruccion 4D de personas desarrollado por AntResearch (equipo de investigacion de Ant Group), presentado en SIGGRAPH Asia 2026. Toma un video monoculo casual, grabado con una camara convencional, y genera videos desde multiples puntos de vista del mismo sujeto, lo que permite reconstruir un modelo 4D (video 3D animado) mediante Gaussian Splatting 4D (4DGS) o sintetizar vistas nuevas.

El modelo resuelve un cuello de botella clasico de la captura de humanos: obtener reconstrucciones 4D de calidad requiere montajes multivista costosos o el uso de volcameras que el usuario no tiene. 4DAnyone lo aborda como un problema de video-to-video condicionado, apoyandose en un pipeline de estimacion de pose y forma corporal (GVHMR + SMPL-X) y en un backbone de generacion de video tipo Wan2.2 con LoRA de turbo-inferencia.

Su relevancia actual radica en que combina reconstruccion 4D y sintesis de vistas nuevas a partir de entrada monocula, con un repositorio que incluye pesos, checkpoints auxiliares, ejemplos curados y modelos 4DGS preentrenados para evaluar el pipeline completo. El repo ocupa 33,1 GB e incluye varios componentes con licencias especificas por activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de video-to-video: backbone de difusion de video con LoRA (Wan2.2 5B Turbo, rank 64, fp16) + VAE Wan2.2 + estimador de pose/forma (GVHMR, ViTPose-H, YOLOv8x) + reconstruccion 4DGS |
| Parametros totales | No disponible de forma global; el backbone principal es Wan2.2 TI2V 5B (5.000 millones) segun el nombre del LoRA |
| Parametros activos | No disponible (no se indica que el backbone sea MoE) |
| Longitud de contexto | No disponible (ejemplos curados de 121 frames) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en fp16 para el LoRA; no se listan variantes GGUF/INT8/INT4) |
| Idiomas soportados | No disponible |
| Licencia | Multiple-licenses (asset-specific); terminos en LICENSE.md y directorio licenses/ |
| Formato de pesos | Safetensors (modelo principal, prompt_context y LoRA), .pth (VAE Wan2.2, ViTPose, YOLOv8x), .pt (SMPL-X a Goliath70), .ckpt (GVHMR), .npz (modelos 4DGS de ejemplo) |

## Arquitectura y entrenamiento

4DAnyone se estructura como un sistema modular en lugar de un unico modelo monolitico. La rama de condicionamiento extrae informacion estructural del video monoculo mediante GVHMR (estimacion global de pose y forma humana) y detectores/estimadores auxiliares (YOLOv8x y ViTPose-H), que alimentan la representacion SMPL-X y su conversion al cuerpo Goliath70. La rama generativa es un backbone de difusion de video basado en Wan2.2 TI2V de 5B parametros, ajustado con un LoRA de rango 64 en fp16 etiquetado como turbo, que acelera la inferencia reduciendo el numero de pasos. La VAE Wan2.2 codifica y decodifica el video, y `prompt_context.safetensors` aporta el contexto textual/condicional del pipeline.

El resultado del pipeline son videos multivista coherentes temporalmente que alimentan la reconstruccion 4DGS, para la que se incluyen seis modelos 4DGS preentrenados en `.npz` como ejemplos de evaluacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF/DPO; la model card tampoco describe innovaciones como decodificacion especulativa o atencion lineal. La contribucion tecnica declarada es el propio planteamiento de generacion de vistas nuevas condicionada por representacion humana explicita, que permite reconstruccion 4D y novel view synthesis desde una unica camara.

## Capacidades

- Generacion de video multivista condicionada por un video monoculo de entrada.
- Reconstruccion 4D de personas (4DGS) a partir de las vistas generadas.
- Sintesis de vistas nuevas (novel view synthesis) del sujeto.
- Tarea declarada de pipeline: video-to-video.
- Integracion de poses y forma corporal via GVHMR, ViTPose-H y YOLOv8x.
- Backbone de difusion de video con LoRA turbo para inferencia acelerada.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio, vision-texto ni capacidades multilingues.

## Casos de uso

- Captura de personas para entornos XR y videojuegos: un creador graba con el movil a un actor y el sistema genera vistas adicionales que se convierten en un modelo 4DGS animado, reduciendo la necesidad de cabinas multivista.
- Efectos visuales y postproduccion: a partir de metraje monoculo de un actor se sintetizan angulos de camara nuevos para insertar al personaje en planos que no se grabaron.
- Telepresencia y avatares personalizados: el video resultante puede alimentar avatar 4D de un usuario para reuniones o experiencias inmersivas, usando los ejemplos de 121 frames como referencia de duracion de clip.
- Investigacion en reconstruccion 4D: los seis modelos 4DGS preentrenados sirven como linea base reproducible para comparar metodos de novel view synthesis.
- Prototipado de contenido para redes sociales: generacion de clips con vista angulada a partir de un unico video, integrable en pipelines de edicion automatizada.
- Creacion de activos para simulacion y robotes: reconstruccion del cuerpo en movimiento para generar datasets sinteticos con vistas controladas.
- Evaluacion de pipelines de difusion de video: el LoRA y la VAE Wan2.2 incluidos permiten experimentar con ajuste y turbo-inferencia sobre el backbone de 5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo pesa 33,1 GB, lo que implica que la descarga completa de pesos y checkpoints auxiliares requiere ese espacio en disco.
- El backbone es Wan2.2 TI2V de 5B en fp16; no se publica VRAM minima ni maxima, aunque un modelo de 5B en fp16 suele necesitar del orden de 10-12 GB solo para pesos, por lo que la informacion disponible no permite dar una cifra fiable.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) en la model card.
- No se especifica si cabe en GPU de consumo; dado que no hay datos oficiales, no se confirma ningun caso.
- Opciones de despliegue: no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; el codigo de inferencia esta en el repositorio GitHub enlazado.
- Latencia y throughput: no disponibles; el LoRA turbo sugiere optimizacion de pasos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 4DAnyone | Video-to-video multivista + 4DGS | backbone 5B + modulos auxiliares | clips de ejemplo de 121 frames | Multiple-licenses | Pesos en Hugging Face + codigo en GitHub |
| Alternativas de reconstruccion 4D humana | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar 4DAnyone con modelos concretos de la misma categoria; se indica "no disponible".

## Limitaciones y advertencias

- La licencia es multiple y especifica por activo; es imprescindible revisar `LICENSE.md` y el directorio `licenses/` antes de cualquier uso comercial, ya que cada componente (backbone, GVHMR, ViTPose, YOLOv8x, VGG perceptual) puede tener condiciones distintas.
- No se documentan sesgos conocidos del modelo ni del dataset de entrenamiento.
- Riesgo de alucinacion visual: al ser un modelo generativo de video, las vistas sintetizadas pueden contener artefactos o geometria inconsistente no presentes en la grabacion original.
- Limitaciones de idioma: no aplica directamente (pipeline de video), pero no hay datos sobre prompts textuales.
- No se especifica el rango de duracion de video soportado mas alla de los ejemplos curados de 121 frames.
- La dependencia de varios modelos auxiliares (GVHMR, ViTPose, YOLOv8x, VAE, perceptual) incrementa la superficie de fallos y las obligaciones de licencia en produccion.
- No se publican benchmarks, por lo que la calidad objetiva frente a alternativas no esta verificada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AntResearch/4DAnyone
- Pagina del proyecto: https://4danyone.github.io/
- Paper en arXiv: https://arxiv.org/abs/2608.20335
- Codigo en GitHub: https://github.com/robbyant-research/4DAnyone
- Licencia: https://huggingface.co/AntResearch/4DAnyone/blob/main/LICENSE.md
- DOI de la publicacion: https://doi.org/10.1145/3829340.3842274

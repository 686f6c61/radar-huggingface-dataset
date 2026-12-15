# KosmoResearch/Kosmo-GFM

## Resumen

Kosmo-GFM es un modelo fundacional de geometria (Geometry Foundation Model) desarrollado por Kosmo Research que predice parametros de camara, profundidad, correspondencias entre vistas y puntos 3D dinamicos a partir de imagenes y videos. A diferencia de los modelos de lenguaje, su dominio es la vision por computador aplicada a reconstruccion multi-vista, estimacion de pose de camara, seguimiento de puntos y flujo de escena.

El modelo se distribuye como una familia de checkpoints PyTorch con un backbone ViT-g compartido y cabezas especificas por tarea: GFM (1.66B parametros) para profundidad, camaras y nubes de puntos; Camera Condition GFM (1.77B) que acepta extrinsecos e intrinsecos de camara como entrada; GFM 4D (1.65B) que anade movimiento entre fotogramas; y GFM + MVLoMA (1.73B) que incorpora una cabeza de matching de 75.9M parametros. El repositorio ocupa 20.6 GB e incluye cuatro checkpoints publicados bajo licencia CC BY-NC 4.0.

Es relevante ahora porque consolida en un unico backbone tareas de geometria que tradicionalmente requerian pipelines separados (SfM, MVS, optical flow, matching), y porque el codigo de inferencia standalone esta disponible publicamente, aunque los pipelines completos de PoseEngine y Gaussian Splatting descritos en el informe tecnico no se incluyen en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-g (Vision Transformer gigante) como backbone compartido con decodificadores especificos por tarea |
| Parametros totales | 1.66B (GFM), 1.77B (Camera Condition GFM), 1.65B (GFM 4D), 1.73B (GFM + MVLoMA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en precision original) |
| Idiomas soportados | Ingles (etiqueta de idioma del repo; el modelo procesa imagenes, no texto) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | PyTorch (.pth): gfm_3d.pth, gfm_3d_camera_cond.pth, gfm_4d.pth, mvloma.pth |

## Arquitectura y entrenamiento

Kosmo-GFM emplea un backbone ViT-g compartido entre todas las configuraciones, sobre el que se montan decodificadores especializados para geometria, movimiento y matching. La configuracion Camera Condition GFM anade condicionamiento por pose de camara (extrinsecos e intrinsecos) para reconstruccion con poses conocidas, mientras que GFM 4D incorpora prediccion de movimiento entre fotogramas para puntos dinamicos y scene flow. La variante GFM + MVLoMA reutiliza el encoder de GFM y anade una cabeza de matching de 75.9M parametros que requiere cargar tanto `gfm_3d.pth` como `mvloma.pth`.

El informe tecnico (arXiv:2611.16840) describe pipelines completos de PoseEngine y Gaussian Splatting, pero el repositorio publico solo incluye inferencia standalone para GFM, Camera Condition GFM, GFM 4D y MVLoMA. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de vision geometrica). Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Prediccion de profundidad a partir de imagenes o fotogramas de video.
- Estimacion de parametros de camara (pose) sin poses conocidas (GFM) o condicionada por poses conocidas (Camera Condition GFM).
- Reconstruccion multi-vista y generacion de nubes de puntos 3D.
- Correspondencias entre vistas y matching de imagenes mediante la cabeza MVLoMA.
- Seguimiento de puntos y scene flow en secuencias dinamicas (GFM 4D).
- Exportacion de resultados a NPZ, PLY y GLB (estos dos ultimos con dependencias opcionales).
- Inferencia standalone mediante scripts de linea de comandos en Python 3.10+ con GPU CUDA.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Reconstruccion 3D de escenas estaticas a partir de conjuntos de imagenes: usar GFM con `tools/infer_3d.py` para obtener profundidad, camaras y nubes de puntos exportables a PLY/GLB, adecuado para fotogrametria y digitalizacion de espacios.
- Reconstruccion con poses de camara conocidas: Camera Condition GFM acepta extrinsecos e intrinsecos en un NPZ y permite reconstruir escenas cuando ya se dispone de calibracion previa, por ejemplo en pipelines de captura controlada.
- Analisis de movimiento en video: GFM 4D predice geometria y movimiento entre fotogramas, util para seguimiento de puntos dinamicos y scene flow en secuencias con objetos en movimiento.
- Matching de imagenes entre vistas: la configuracion GFM + MVLoMA anade una cabeza de matching que permite emparejar puntos entre imagenes, util en tareas de registro y correspondencia densa.
- Generacion de activos 3D para visualizacion: la exportacion opcional a PLY y GLB facilita integrar las reconstrucciones en visores o motores de render.
- Investigacion en vision geometrica: el modelo sirve como baseline reproducible para comparar metodos de estimacion de pose, profundidad y flujo de escena gracias a checkpoints publicos y codigo de inferencia.
- Prototipado de pipelines de captura: con `--chunk-size` en GFM 4D se controla el consumo de memoria durante la decodificacion de consultas, lo que permite ajustar la inferencia a recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU CUDA obligatoria; el repositorio requiere Python 3.10+ y una build compatible de PyTorch/torchvision.
- VRAM estimada: no disponible en la informacion proporcionada. Los checkpoints rondan 1.65B-1.77B parametros, lo que orientativamente situa la inferencia en el orden de varios GB de VRAM, pero no se confirma una cifra oficial.
- GPU recomendadas: no disponible. El modelo usa un backbone ViT-g, habitual en GPUs de gama alta (A100, H100), pero no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible; no se indica soporte para RTX 4090 u otras.
- Opciones de despliegue: scripts de inferencia standalone del repositorio (`tools/infer_3d.py`, `tools/infer_3d_camera_cond.py`, `tools/infer_4d.py`, `tools/infer_3d_with_mvloma.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de reconstruccion multi-vista o geometria fundacional.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion adicional.
- Los pipelines completos de PoseEngine y Gaussian Splatting descritos en el informe tecnico no estan incluidos en el repositorio; solo hay inferencia standalone.
- El archivo `config.json` es un manifiesto de checkpoints para los scripts de GFM, no una configuracion de `AutoModel` de Transformers.
- La cabeza MVLoMA requiere cargar dos checkpoints (`gfm_3d.pth` y `mvloma.pth`); no funciona de forma aislada.
- El modelo procesa imagenes y video, no texto; no debe evaluarse con criterios de LLM (alucinacion textual, sesgos linguisticos, tool calling).
- No se dispone de informacion sobre sesgos, dominios de entrenamiento, robustez ante condiciones de iluminacion o escenas fuera de distribucion.
- El orden de las camaras en Camera Condition GFM sigue el orden alfabetico de nombres de fichero salvo que se proporcione `image_names`; un orden incorrecto produce reconstrucciones erroneas.
- El repositorio pesa 20.6 GB; la descarga completa de todos los checkpoints requiere espacio en disco considerable.

## Enlaces

- Hugging Face: https://huggingface.co/KosmoResearch/Kosmo-GFM
- Informe tecnico: https://arxiv.org/abs/2611.16840
- Proyecto: https://kosmoresearch.github.io/Kosmo-GFM/
- Codigo: https://github.com/KosmoResearch/Kosmo-GFM
- Checkpoints: https://huggingface.co/KosmoResearch/Kosmo-GFM/tree/main
- Guia de descarga de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/download

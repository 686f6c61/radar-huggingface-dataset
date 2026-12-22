# LinzhouLi/GNM-Live

## Resumen

GNM-Live es un paquete de pesos de ejecución publicado por LinzhouLi para un sistema de seguimiento 3D de cabeza en tiempo real a partir de una única cámara RGB o un vídeo. No es un modelo generativo de lenguaje, sino un conjunto de artefactos de visión por computador que combinan un modelo de malla facial (GNM Head v4.0), un predictor de landmarks (GLR Large v4.0), un inicializador de pose (GMR v4.0) y un detector de rostros (FaceBoxesV2). El repositorio agrupa los ocho ficheros de runtime necesarios para que el tracker GNM Live funcione sin depender de los formatos originales de Google.

La relevancia de esta publicación radica en que empaqueta en un único repositorio de 3,7 GB (aproximadamente 3,52 GB de descarga) modelos de Google derivados de LiteRT convertidos a formatos NumPy y PyTorch, junto con texturas, priors de identidad y restricciones anatómicas extraídas del fitter de GNM. Esto simplifica el despliegue de pipelines de head tracking 3D en aplicaciones de captura facial, animación y análisis de vídeo.

El modelo se distribuye bajo licencia Apache 2.0, con avisos adicionales MIT para los meshes de animación de la lengua y para FaceBoxesV2. No se proporcionan datos de idiomas, pipeline de Hugging Face ni métricas de rendimiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos de visión por computador: GNM Head v4.0 (malla facial 3D), GLR Large v4.0 (landmarks), GMR v4.0 (inicialización de cabeza) y FaceBoxesV2 (detección de rostro) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; entrada de imagen/vídeo) |
| Licencia | Apache 2.0 (MIT para meshes de lengua y FaceBoxesV2) |
| Formato de pesos | NPZ (NumPy), PTH (PyTorch), PNG (textura), JSON (metadatos) |

## Arquitectura y entrenamiento

GNM-Live no es un modelo único, sino un runtime que orquesta cuatro componentes preentrenados por Google: GNM Head v4.0 para la representación de malla facial con bases de forma, grupos de vértices y coordenadas UV; GLR Large v4.0 para la predicción de landmarks faciales; GMR v4.0 para la inicialización de la pose de la cabeza; y FaceBoxesV2 para la detección inicial del rostro en la imagen. Los pesos de GLR y GMR han sido convertidos desde LiteRT a NPZ, y se incluyen metadatos con el orden y la conectividad de los landmarks originales.

El paquete añade además una textura edge-flow de 4K (`edgeflow_bw_4k.png`), un fichero de priors de identidad y restricciones anatómicas de contacto (`gnm_fit_constraints.npz`) extraído del fitter de GNM, y un JSON con los pesos por defecto de los términos de ajuste (`gnm_fit_weights.json`). No se han publicado en la información disponible detalles sobre el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO, ya que se trata de modelos de visión y no de lenguaje.

## Capacidades

- Seguimiento 3D de cabeza en tiempo real a partir de una única cámara RGB o de un vídeo.
- Detección de rostro mediante FaceBoxesV2 como etapa de inicialización.
- Predicción de landmarks faciales con GLR Large v4.0.
- Inicialización de pose de cabeza con GMR v4.0.
- Ajuste de malla facial 3D con GNM Head v4.0, incluyendo geometría, bases de forma, grupos de vértices y coordenadas UV.
- Aplicación de priors de identidad y restricciones anatómicas de contacto mediante `gnm_fit_constraints.npz` y `gnm_fit_weights.json`.
- Textura edge-flow de 4K para el renderizado o la visualización de la malla.
- Verificación de instalación mediante el comando `gnm-live doctor --smoke`.
- Integridad de ficheros verificable mediante el listado `SHA256SUMS`.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Captura facial para animación 3D: el tracker procesa un flujo de vídeo RGB y ajusta la malla GNM Head v4.0 en tiempo real, lo que permite driving de avatares o personajes digitales sin hardware de captura dedicado.
- Análisis de atención y pose de cabeza en investigación de comportamiento: GLR Large v4.0 y GMR v4.0 proporcionan landmarks y pose inicial que, combinados con el ajuste de GNM, permiten medir orientación y gestos faciales en estudios de usabilidad o psicología.
- Telepresencia y videollamadas con avatares: el pipeline de detección (FaceBoxesV2) más seguimiento 3D permite sustituir la imagen del usuario por un avatar animado en tiempo real desde una webcam estándar.
- Reconstrucción facial para efectos visuales: la malla con coordenadas UV y la textura edge-flow de 4K facilitan la generación de geometría y mapas de textura utilizables en pipelines de postproducción.
- Control de interfaces por gestos de cabeza: la pose 3D estimada puede mapearse a eventos de navegación o selección en aplicaciones de accesibilidad para usuarios con movilidad reducida.
- Validación de pipelines de visión en producción: el comando `gnm-live doctor --smoke` y el fichero `SHA256SUMS` permiten comprobar la instalación y la integridad de los pesos antes de desplegar el tracker en entornos CUDA.
- Benchmarking de algoritmos de head tracking: al empaquetar versiones concretas de GNM, GLR, GMR y FaceBoxesV2, el repositorio sirve como referencia reproducible para comparar métodos de ajuste facial 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (3,7 GB) incluye pesos, texturas y metadatos, pero no se detalla el consumo en memoria de cada componente.
- GPU recomendadas: no disponible. La model card menciona módulos CUDA del tracker, lo que implica soporte para GPU NVIDIA, pero no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible. No se indica si el tracker cabe en GPUs consumer ni en cuáles.
- Opciones de despliegue: el proyecto GNM Live se instala con sus módulos CUDA y se verifica con `gnm-live doctor --smoke`. Los pesos se descargan con `hf download LinzhouLi/GNM-Live --local-dir models`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible. La model card describe el sistema como de seguimiento en tiempo real, pero no aporta cifras de FPS ni de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. GNM-Live es un paquete de runtime que agrupa modelos de Google (GNM, GLR, GMR) y FaceBoxesV2; no se han incluido en la información datos de alternativas como DECA, EMOCA, 3DDFA u otros trackers de cabeza 3D, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GNM-Live | no disponible | no aplica | no disponible | Apache 2.0 (MIT parcial) | Hugging Face (LinzhouLi/GNM-Live) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No se documentan sesgos de género, edad, tono de piel ni etnia en la información proporcionada, un aspecto crítico en modelos de visión facial.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero el ajuste de malla 3D puede producir reconstrucciones incorrectas ante oclusiones, iluminación adversa o poses extremas; no se detallan métricas de error.
- Limitaciones de contexto o idioma: no aplica; el modelo opera sobre imagen o vídeo, no sobre texto.
- Restricciones de licencia: Apache 2.0 para los modelos de Google, MIT para FaceBoxesV2 y aviso MIT adicional para los meshes de animación de la lengua. Es necesario conservar los ficheros `LICENSE`, `LICENSE-FaceBoxesV2` y `NOTICE` al redistribuir.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria. Los pesos de GLR y GMR han sido convertidos desde LiteRT, por lo que pueden existir diferencias numéricas respecto a los originales. Es obligatorio mantener intactas las carpetas de red (`glr_head_large/` y `gmr_head/`) al descargar manualmente. No se especifican requisitos de versión de CUDA, PyTorch ni del tracker GNM Live.
- El identificador arXiv citado en los tags (2607.23687) corresponde a una fecha futura respecto a la creación del repositorio (2026-12-21); conviene verificar la referencia antes de citarla.

## Enlaces

- Hugging Face: https://huggingface.co/LinzhouLi/GNM-Live
- GNM Head v4.0: https://huggingface.co/google/gnm-v4
- GLR Large v4.0: https://huggingface.co/google/glr-v4
- GMR v4.0: https://huggingface.co/google/gmr-v4
- Repositorio GNM de Google: https://github.com/google/gnm
- Textura edge-flow: https://github.com/google/gnm/blob/main/gnm/shape/data/textures/edgeflow_bw_4k.png
- Citación GNM: https://github.com/google/gnm#citation
- FaceBoxesV2: https://github.com/jhb86253817/FaceBoxesV2
- Paper GNM Head (Ploumpis et al.): https://arxiv.org/abs/2607.23687
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli

# fideus-labs/fidopt-segmentation

## Resumen

fidopt-segmentation es un repositorio de aplicaciones KonfAI que empaqueta las líneas base de segmentación de fidopt, un benchmark de imagen médica que abarca registro, segmentación y síntesis. Desarrollado por fideus-labs, el repositorio reúne en carpetas independientes cada método de segmentación (CT, MR, rayos X y microscopía), reescrito en los términos de KonfAI: la red en `model.py` o en el catálogo de KonfAI, los pesos convertidos desde la publicación original de los autores mediante `convert.py` y validados por SHA-256, y cada etapa previa y posterior como transformadas de KonfAI con los ajustes originales como valores por defecto de `Prediction.yml`.

El paquete cubre modalidades y tareas muy diversas: segmentación de cuerpo completo en TC (CTFM_WholeBody, MONAI_WholeBody, MONAI_WholeBody_Lowres), núcleos en histopatología (Cellpose_cyto3, StarDist_HE, InstanSeg, Otsu_Nuclei), vasos retinianos (LWNet), cerebro neonatal y adulto (FastSurferVINN, MONAI_BraTS, SynthSeg, SynthSeg_v1), pólipos en colonoscopia (FCBFormer), pulmón (Lungmask), lesiones hepáticas (LesionLocator), y modelos promptables como SAM2, SAMMed3D, MedSAM2, MedicalSAM3 y SegVol, además de TXV_PSPNet para radiografía de tórax.

Su relevancia actual radica en que ofrece líneas base reproducibles y comparables dentro de un mismo marco de ejecución (KonfAI), con soporte de ensambles, copias test-time, evaluación (`Evaluation.yml`), incertidumbre (`Uncertainty.yml`) y ajuste fino (`Config.yml`). El repositorio ocupa 44,3 GB y acumula 25.299 descargas. No se dispone de datos sobre arquitectura única, número de parámetros ni longitud de contexto, ya que cada aplicación incluye su propia red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (una red por aplicacion; cada app define la suya en `model.py` o usa el catalogo de KonfAI) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible (modelos de segmentacion de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | per-app (cada app mantiene la licencia de sus autores; lo escrito por fidopt es Apache-2.0; algunos pesos son solo para uso no comercial o investigacion) |
| Formato de pesos | ONNX y pesos KonfAI convertidos desde la publicacion original de los autores (verificados por SHA-256) |

## Arquitectura y entrenamiento

No hay una arquitectura única: el repositorio agrupa múltiples aplicaciones de segmentación, cada una con la red de su método original portada a KonfAI. Entre las arquitecturas representadas se encuentran redes convolucionales y transformers de segmentación (por ejemplo FCBFormer, TXV_PSPNet, LWNet), modelos promptables tipo SAM (SAM2, SAMMed3D, MedSAM2, MedicalSAM3), modelos de segmentación cerebral (SynthSeg, FastSurferVINN, MONAI_BraTS) y modelos de cuerpo completo en TC (CTFM_WholeBody, MONAI_WholeBody). Cada aplicación expone su red en `model.py` o recurre al catálogo de KonfAI.

El entrenamiento no se realiza en este repositorio: los pesos proceden de las publicaciones originales de los autores y se convierten mediante `convert.py`, con verificación por SHA-256 y comparación frente a la red original de los autores. Cada aplicación se valida frente al caso de prueba de sus autores y su `REPORT.md` documenta las cifras, lo que el port omite y las diferencias residuales. No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO, ya que se trata de modelos de imagen médica preentrenados por terceros.

## Capacidades

- Segmentación de imágenes médicas en TC, RM, rayos X y microscopía, con una aplicación por método.
- Segmentación automática y promptable (SAM2, SAMMed3D, MedSAM2, MedicalSAM3, SegVol).
- Segmentación de cuerpo completo en TC y de órganos pediátricos.
- Segmentación de núcleos en histopatología (Cellpose_cyto3, StarDist_HE, InstanSeg, Otsu_Nuclei).
- Segmentación de vasos retinianos (LWNet), pólipos en colonoscopia (FCBFormer), pulmón (Lungmask) y lesiones hepáticas (LesionLocator).
- Segmentación cerebral neonatal y adulta, y glioma (FastSurferVINN, MONAI_BraTS, SynthSeg, SynthSeg_v1).
- Soporte de ensambles y copias test-time.
- Evaluación integrada (`Evaluation.yml`) y estimación de incertidumbre (`Uncertainty.yml`).
- Ajuste fino (`Config.yml`) y configuración por línea de comandos (`--set`).
- Procesamiento por ventanas para casos de cualquier tamaño en GPU de cualquier tamaño; algunas apps compilan por completo y pueden ejecutarse en KonfAI Edge.
- Salida de mapa de etiquetas sobre la rejilla de la imagen de entrada, con identificadores propios nombrados en `app.json` (`terminology`).
- No se dispone de datos sobre capacidades de texto, tool calling, agentes o multilingüismo (no aplica a este tipo de modelo).

## Casos de uso

- Segmentación de cuerpo completo en TC clínica: usar CTFM_WholeBody o MONAI_WholeBody para obtener mapas de órganos sobre la rejilla de la imagen, con procesamiento por ventanas que permite casos de cualquier tamaño en GPU limitada.
- Segmentación promptable de lesiones: emplear SAM2, MedSAM2, SAMMed3D o SegVol con indicaciones del usuario para delimitar estructuras o lesiones en TC y RM, útil en flujos de anotación asistida.
- Análisis histopatológico: aplicar Cellpose_cyto3, StarDist_HE o InstanSeg para contar y delimitar núcleos en imágenes H&E, integrándolo en pipelines de investigación cuantitativa.
- Oftalmología: usar LWNet para segmentar vasos retinianos en imágenes de fondo de ojo y derivar métricas vasculares.
- Oncología digestiva: emplear FCBFormer para segmentar pólipos en colonoscopia y apoyar la revisión de vídeo endoscópico.
- Neuroimagen: aplicar SynthSeg, FastSurferVINN o MONAI_BraTS para parcellation cerebral y segmentación de glioma, con segmentación en RM neonatal o adulta.
- Planificación radioterápica: usar Lungmask para delimitar órganos de riesgo torácicos en TC y alimentar el contorno de planificación.
- Evaluación y comparación de métodos: ejecutar `Evaluation.yml` y `Uncertainty.yml` sobre el corpus de fidopt para comparar apps con métricas e incertidumbre homogéneas.
- Ajuste fino en datos propios: emplear `Config.yml` para adaptar cada app a un conjunto local, manteniendo la configuración original como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Cada aplicación incluye un `REPORT.md` con las cifras de su caso de prueba frente a la publicación original de los autores, pero esos datos no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 44,3 GB en total, pero el tamaño de cada app individual no se detalla).
- GPU recomendadas: no disponible; las apps que procesan por ventanas pueden ejecutarse en una GPU de cualquier tamaño.
- Cabe en GPU de consumo: no disponible de forma explícita; la ejecución en CPU es posible sin `--gpu`, y las apps que compilan por completo pueden correr en KonfAI Edge.
- Opciones de despliegue: KonfAI (`pip install konfai-apps`), inferencia vía `konfai-apps infer`, ejecución en KonfAI Edge para las apps compilables; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fidopt-segmentation | No disponible (una red por app) | No disponible | No disponible (cada app remite a su `REPORT.md`) | per-app; algunos pesos solo investigacion/no comercial | Hugging Face (konfai-apps) |
| MONAI WholeBody | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |
| TotalSegmentator | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |
| SynthSeg | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas fuera del propio repositorio.

## Limitaciones y advertencias

- Licencia `per-app`: cada aplicación conserva la licencia de sus autores y algunos pesos son solo para uso no comercial o investigación; es obligatorio revisar la licencia de cada app en `app.json` y en fidopt.io/methods antes de uso comercial.
- Riesgo de alucinación o segmentación errónea en imágenes fuera de distribución; cada port omite etapas respecto al original y su `REPORT.md` documenta las diferencias residuales, que conviene revisar.
- No hay datos publicados sobre sesgos, idiomas ni contexto en la información proporcionada.
- La salida usa los identificadores de etiqueta propios de cada app; el benchmark los empareja por nombres a través de su vocabulario de estructuras y nunca por identificadores, por lo que integrar resultados requiere mapear terminología.
- La calidad de la segmentación clínica no está garantizada por el repositorio; debe validarse contra casos locales y no usar como dispositivo médico sin las certificaciones correspondientes.
- Algunas apps solo se ejecutan en KonfAI Edge si todas sus etapas compilan; el resto depende de GPU o CPU.

## Enlaces

- [Hugging Face: fideus-labs/fidopt-segmentation](https://huggingface.co/fideus-labs/fidopt-segmentation)
- [fidopt.io](https://fidopt.io)
- [Metodos y licencias de las apps](https://fidopt.io/methods/)
- [TotalSegmentator CT (Zenodo)](https://zenodo.org/records/10047292)
- [NuInsSeg (Zenodo)](https://zenodo.org/records/10518968)
- [Kvasir-SEG (OSF)](https://osf.io/mh9sj/)
- [M-CRIB neonatal brain (OSF)](https://osf.io/4vthr/)
- [Data Science Bowl 2018 (BBBC038)](https://bbbc.broadinstitute.org/BBBC038)
- [FIVES retinal vessels (figshare)](https://figshare.com/articles/figure/FIVES_A_Fundus_Image_Dataset_for_AI-based_Vessel_Segmentation/19688169)
- [Medical Segmentation Decathlon](http://medicaldecathlon.com/)
- [LCTSC (TCIA)](https://www.cancerimagingarchive.net/collection/lctsc/)
- [UTSW-Glioma (TCIA)](https://www.cancerimagingarchive.net/collection/utsw-glioma/)
- [Pediatric-CT-SEG (TCIA)](https://www.cancerimagingarchive.net/collection/pediatric-ct-seg/)
- [HC18 (Zenodo)](https://zenodo.org/records/1327317)
- [AFIDs (OpenNeuro)](https://openneuro.org/datasets/ds004470)
- [Pediatric T1 MRI ADHD (OpenNeuro)](https://openneuro.org/datasets/ds002424/versions/1.2.0)
- [Chest Xray PA (Wikimedia Commons)](https://commons.wikimedia.org/wiki/F)

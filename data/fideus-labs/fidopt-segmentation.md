# fideus-labs/fidopt-segmentation

## Resumen

FidOpt segmentation es un repositorio de aplicaciones KonfAI que empaqueta las líneas base de segmentación del proyecto fidopt, desarrollado por fideus-labs. No es un modelo único, sino una colección de más de veinte aplicaciones de segmentación de imagen médica, cada una con su propia red neuronal, pesos convertidos y configuración de inferencia. El repositorio cubre modalidades como TC, RM, rayos X, microscopía, histología y ecografía, e incluye métodos como TotalSegmentator, FastSurferVINN, SynthSeg, Cellpose, StarDist, MONAI BraTS, lungmask, InstanSeg, FCBFormer y Medical SAM3.

El problema que resuelve es la fragmentación de herramientas de segmentación médica: cada método original tiene su propio entorno, dependencias y formato de pesos. FidOpt los reescribe en términos de KonfAI, una librería de aplicaciones de inferencia, de modo que todos comparten una interfaz común de línea de comandos, soporte de ensambles, evaluación, cuantificación de incertidumbre, ajuste fino y configuración mediante archivos YAML.

Su relevancia actual radica en que facilita la reproducibilidad y el despliegue en producción de pipelines de segmentación médica, con licencias permisivas en la mayoría de las aplicaciones (Apache-2.0, BSD-3-Clause, MIT), aunque algunas quedan sujetas a licencias específicas como la SAM License. El tamaño del repositorio es de 42,8 GB, lo que refleja la acumulación de pesos de todos los modelos incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de redes de segmentación (U-Net, Keras U-Net, transformers de segmentación, redes específicas por aplicación) |
| Parametros totales | No disponible (varía por aplicación; el repositorio agrupa múltiples modelos) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelos de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (repositorio); licencias individuales por aplicación: Apache-2.0, BSD-3-Clause, MIT, LicenseRef-SAM-License |
| Formato de pesos | Pesos convertidos por script `convert.py` con verificación SHA-256; formatos originales de cada método (Keras, PyTorch, etc.); etiqueta `onnx` en el repositorio |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio, sino que porta redes de segmentación existentes a KonfAI. Cada aplicación incluye un archivo `model.py` con la red, un `convert.py` que descarga los pesos originales de los autores mediante URL y SHA-256 y los convierte, y un `Prediction.yml` con la configuración de inferencia. Las etapas previas y posteriores a la red se implementan como transformaciones de KonfAI.

Las arquitecturas subyacentes varían según la aplicación: U-Net de Keras en SynthSeg, redes de TotalSegmentator (basadas en nnU-Net), FastSurferVINN (redes VINN), Cellpose (red de flujo generalista), StarDist (red Keras de polígonos estrellados), FCBFormer (transformer para pólipos), Medical SAM3 (modelo de segmentación promptable por texto), entre otras. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición de los datasets originales, ya que cada método fue entrenado por sus autores con sus propios conjuntos.

Las innovaciones destacables son de infraestructura: ejecución por ventanas que permite procesar casos de cualquier tamaño en GPUs de cualquier tamaño, compilación completa para KonfAI Edge, soporte de ensambles y copias de test-time, evaluación con `Evaluation.yml`, incertidumbre con `Uncertainty.yml` y ajuste fino con `Config.yml`. Cada aplicación incluye un `REPORT.md` con los números del caso de uso de los autores, lo que se omite en el port y las diferencias residuales.

## Capacidades

- Segmentación automática de estructuras anatómicas en TC (cuerpo completo con 117 estructuras de TotalSegmentator v2, 104 estructuras de TotalSegmentator v1, pulmones, lóbulos pulmonares, quistes renales, vasos hepáticos, nódulos pulmonares, vasos pulmonares, estructuras craneofaciales, glándulas y cavidades de la cabeza).
- Segmentación de RM cerebral (32 estructuras en SynthSeg para cualquier contraste y resolución; 95 estructuras en FastSurferVINN incluyendo aseg y 62 regiones corticales DKT).
- Segmentación de tumores cerebrales en RM multiparamétrica (núcleo tumoral no realzado, edema y tumor realzado en T1, T1c, T2 y FLAIR con MONAI BraTS).
- Segmentación de núcleos celulares en imágenes 2D de microscopía e histología (Cellpose cyto3, InstanSeg, StarDist H&E, Otsu).
- Segmentación de pólipos en fotogramas de colonoscopia (FCBFormer).
- Segmentación de vasos retinianos en fotografías de fondo de ojo (LWNet).
- Segmentación promptable por texto en ecografía (Medical SAM3: cabeza fetal, nódulo tiroideo).
- Soporte de ensambles y copias de test-time para mejorar la robustez.
- Cuantificación de incertidumbre por píxel o estructura.
- Evaluación integrada mediante `Evaluation.yml`.
- Ajuste fino con `Config.yml`.
- Configuración por línea de comandos con `--set`.
- Ejecución por ventanas para casos de tamaño arbitrario en GPUs de cualquier tamaño.
- Ejecución en KonfAI Edge cuando todas las etapas compilan.
- Interfaz común de línea de comandos: `konfai-apps infer fideus-labs/fidopt-segmentation:<App> -i imagen -o salida`.
- Terminología de etiquetas declarada en `app.json` para emparejar nombres de estructuras con vocabularios de datasets.

## Casos de uso

- Segmentación de cuerpo completo en TC para planificación radioterápica: la aplicación `CTFM_WholeBody` segmenta 117 estructuras de TotalSegmentator v2 a la resolución nativa del TC, lo que permite generar contornos de órganos de riesgo y volúmenes objetivo sin intervención manual.
- Análisis de tumores cerebrales en RM multiparamétrica: `MONAI_BraTS` segmenta núcleo tumoral no realzado, edema y tumor realzado a partir de T1, T1c, T2 y FLAIR, adecuado para cuantificar volúmenes tumorales en seguimiento de gliomas.
- Morfometría cerebral en estudios de neuroimagen: `FastSurferVINN` produce 95 estructuras (aseg y 62 regiones corticales DKT) en T1, y `SynthSeg` segmenta 32 estructuras en RM de cualquier contraste y resolución, lo que permite pipelines de análisis poblacional sin preprocesado específico de secuencia.
- Cuantificación de núcleos en histología y microscopía: `StarDist_HE`, `Cellpose_cyto3`, `InstanSeg` y `Otsu_Nuclei` detectan y etiquetan cada núcleo de una imagen 2D, útiles para conteo celular, densidad nuclear y análisis de tejido en investigación oncológica.
- Detección de pólipos en colonoscopia: `FCBFormer` segmenta el pólipo en fotogramas de colonoscopia, lo que permite sistemas de apoyo a la detección en tiempo real o revisión retrospectiva de vídeos.
- Segmentación pulmonar y lobular en TC: `Lungmask` y `Lungmask_Lobes` extraen pulmón derecho e izquierdo y los cinco lóbulos, adecuados para cuantificación de volúmenes pulmonares, planificación quirúrgica y análisis de enfermedades respiratorias.
- Segmentación promptable en ecografía: `MedicalSAM3` segmenta cabeza fetal o nódulo tiroideo a partir de texto, lo que simplifica flujos de anotación y análisis en ecografía obstétrica y tiroidea.
- Análisis de vasos retinianos: `LWNet` segmenta vasos en fotografías de fondo de ojo, útil para cribado de retinopatía diabética y cuantificación de calibre vascular.
- Pipelines de investigación reproducibles: al compartir interfaz KonfAI, evaluación, incertidumbre y ajuste fino, el repositorio permite comparar métodos de segmentación bajo un mismo protocolo y desplegar cualquiera de las aplicaciones con el mismo comando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Cada aplicación incluye un `REPORT.md` con los números del caso de uso de los autores y las diferencias del port, pero los valores concretos no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; depende de la aplicación concreta. Las aplicaciones con ejecución por ventanas pueden procesar casos de cualquier tamaño en GPUs de cualquier tamaño, según la model card.
- GPU recomendadas: no disponible. La model card menciona ejecución en GPU de cualquier tamaño mediante ventanas y ejecución en KonfAI Edge para aplicaciones cuyas etapas compilan.
- Cabe en consumer GPU: no disponible de forma explícita; la afirmación de "GPU de cualquier tamaño" sugiere que las aplicaciones con ventanas podrían ejecutarse en GPUs de consumo, pero no se detallan modelos concretos.
- Opciones de despliegue: KonfAI (`pip install konfai-apps`), KonfAI Edge; el repositorio incluye la etiqueta `onnx`, lo que sugiere soporte de exportación a ONNX, aunque no se detalla el flujo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| fidopt-segmentation | Colección de apps KonfAI | TC, RM, rayos X, microscopía, histología, ecografía; más de 20 aplicaciones | Apache-2.0 (repositorio); por app: Apache-2.0, BSD-3-Clause, MIT, SAM License | Hugging Face, 10.316 descargas |
| TotalSegmentator (original) | Modelo único con tareas | TC cuerpo completo y tareas específicas | Apache-2.0 | Repositorio propio, paquete Python |
| MONAI bundles | Colección de bundles | TC cuerpo completo, BraTS, etc. | Apache-2.0 | MONAI Model Zoo |
| Cellpose | Modelo generalista | Núcleos y células en 2D/3D | BSD-3-Clause | Repositorio propio |

La ventaja diferencial de fidopt-segmentation es la interfaz unificada, la evaluación y la incertidumbre integradas, y la ejecución por ventanas; la desventaja es que no es un modelo único y cada aplicación mantiene la licencia de su método original.

## Limitaciones y advertencias

- No es un modelo único: el repositorio agrupa más de veinte aplicaciones con arquitecturas y pesos distintos; el rendimiento y los requisitos varían por aplicación.
- Licencias heterogéneas: aunque el repositorio es Apache-2.0, aplicaciones como `MedicalSAM3` quedan sujetas a `LicenseRef-SAM-License`, `Cellpose_cyto3`, `StarDist_HE` y `Otsu_Nuclei` a BSD-3-Clause, y `LWNet` a MIT; es necesario revisar la licencia de cada aplicación antes de uso comercial.
- Cada aplicación se valida contra el caso de uso de sus autores; el `REPORT.md` documenta lo que el port omite y las diferencias residuales, por lo que no debe asumirse equivalencia exacta con el método original.
- Los modelos de segmentación médica pueden heredar sesgos de sus datasets de entrenamiento (demografía, equipos, protocolos de adquisición); no se dispone de información sobre análisis de sesgo.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la segmentación: la incertidumbre puede cuantificarse con `Uncertainty.yml`, pero no se garantiza calibración.
- La segmentación promptable por texto (`MedicalSAM3`) depende de la calidad del prompt y de la modalidad; no se detalla su robustez fuera de los casos descritos.
- No se dispone de información sobre idiomas soportados ni sobre capacidades de texto, ya que no es un modelo de lenguaje.
- El tamaño del repositorio (42,8 GB) implica requisitos de almacenamiento considerables y descargas largas.
- No se detallan requisitos de hardware por aplicación ni latencias, lo que dificulta la planificación de despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fideus-labs/fidopt-segmentation
- Repositorio fidopt: https://github.com/fideus-labs/fidopt
- Librería KonfAI: no disponible (se menciona `pip install konfai-apps`, sin URL explícita en la información proporcionada)
- Papers, blogs, demos: no disponible

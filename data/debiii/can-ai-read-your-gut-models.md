# Debiii/can-ai-read-your-gut-models

## Resumen

El repositorio `Debiii/can-ai-read-your-gut-models` agrupa un conjunto de modelos de vision artificial para investigacion en endoscopia digestiva, publicados en formato ONNX por el usuario Debiii. Incluye cuatro componentes: un clasificador de imagenes de endoscopia (ResNet-50 o ViT-B/16), un segmentador de polipos (U-Net con encoder ResNet-34), un clasificador de fotogramas de capsula endoscopica (EfficientNet-B0) y un modelo temporal bidireccional LSTM de dos capas para trazar hallazgos a lo largo de videos de capsula. El objetivo declarado es la investigacion metodologica sobre evaluacion sin fuga de datos, calibracion, modelado temporal y entrega de resultados mediante el estandar FHIR R4.

El proyecto se presenta explicitamente como un prototipo de investigacion, no como un dispositivo medico, y no ha sido aprobado ni certificado por ningun regulador. Su relevancia actual reside en la documentacion rigurosa del diseno de evaluacion (agrupacion por hash perceptual y por video para evitar fuga, intervalos de confianza por bootstrap de clusters) y en la integracion con FHIR, aspectos poco frecuentes en modelos academicos de imagen medica.

Los modelos se entrenaron con HyperKvasir (10.662 imagenes etiquetadas en 23 clases y 1.000 imagenes de polipos con mascaras) y Kvasir-Capsule (47.238 fotogramas etiquetados en 14 clases procedentes de 43 videos), ambos del hospital Baerum en Noruega. El tamano total del repositorio es de 0,5 GB y la licencia es MIT, con la etiqueta adicional `research-only`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro modelos: ResNet-50 o ViT-B/16 (clasificador de endoscopia), U-Net con encoder ResNet-34 (segmentador de polipos), EfficientNet-B0 (clasificador de capsula) y LSTM bidireccional de 2 capas (modelo temporal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision; el modelo temporal procesa secuencias de embeddings de fotogramas) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | no disponible (salida basada en clases y etiquetas FHIR) |
| Licencia | MIT, con etiqueta `research-only` |
| Formato de pesos | ONNX, con ficheros sidecar `.json` que incluyen el campo `version` |

Resoluciones de entrada declaradas: 224x224 RGB para el clasificador de endoscopia y el de capsula, y 320x320 RGB para el segmentador. Dimensiones de embedding de salida: 2048/768 para el clasificador de endoscopia y 1280 para el de capsula.

## Arquitectura y entrenamiento

El clasificador de endoscopia emplea un backbone ResNet-50 o ViT-B/16 preentrenado en ImageNet (via timm) y produce probabilidades calibradas por clase junto con un embedding de 2048 o 768 dimensiones. El segmentador de polipos es una U-Net con encoder ResNet-34 que genera una probabilidad de polipo por pixel. El clasificador de capsula usa EfficientNet-B0 y devuelve probabilidades de clase mas un embedding de 1280 dimensiones. El modelo temporal `capsule_temporal` es una LSTM bidireccional de dos capas que opera sobre secuencias de embeddings de fotogramas y produce probabilidades por fotograma.

Los datos de entrenamiento provienen de HyperKvasir (23 clases, 1.000 imagenes con mascaras de polipo) y Kvasir-Capsule (43 videos, 14 clases). El pipeline de preprocesado elimina metadatos EXIF, ICC y XMP, renombra ficheros con SHA-256 con sal y mantiene localmente el mapa de identificadores. Los splits son estratificados por grupo (70/15/15) agrupando imagenes casi duplicadas por hash perceptual (distancia de Hamming <= 6) y fotogramas por video, de modo que ningun grupo aparece a la vez en entrenamiento y test. Las clases con menos de 30 imagenes se fusionan en `rare-finding`. La calibracion se ajusta mediante temperature scaling sobre el split de validacion. No se menciona en la model card el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en modelos discriminativos.

## Capacidades

- Clasificacion de imagenes de endoscopia digestiva en 23 clases de hallazgos y puntos anatomicos de referencia.
- Segmentacion pixel a pixel de polipos en imagenes de colonoscopia.
- Clasificacion de fotogramas individuales de capsula endoscopica en 14 clases.
- Modelado temporal de hallazgos a lo largo de secuencias de fotogramas de capsula.
- Generacion de embeddings (2048/768 y 1280 dimensiones) reutilizables para tareas posteriores.
- Calibracion de probabilidades mediante temperature scaling y evaluacion con ECE.
- Entrega de resultados en formato FHIR R4 `DiagnosticReport` con `status = preliminary` y etiqueta `research-use-only`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al tratarse de modelos discriminativos de vision.

## Casos de uso

- Investigacion metodologica sobre fuga de datos: el diseño de splits por grupo (hash perceptual y agrupacion por video) sirve como referencia para medir cuanto sobreestima un split aleatorio naive las metricas de clasificacion en imagen medica.
- Evaluacion de calibracion en modelos clinicos: el pipeline de temperature scaling y ECE antes y despues permite estudiar la fiabilidad de las probabilidades en tareas de clasificacion endoscopica.
- Segmentacion de polipos en investigacion: la U-Net con encoder ResNet-34 se puede usar como linea base para comparar arquitecturas de segmentacion en el dataset HyperKvasir.
- Modelado temporal de videos de capsula: la LSTM bidireccional sobre embeddings de EfficientNet-B0 permite estudiar deteccion de eventos y falsas alarmas en secuencias de capsula endoscopica.
- Integracion con sistemas de informacion clinica: la salida en FHIR R4 `DiagnosticReport` con estado preliminar facilita prototipos de interoperabilidad entre modelos de IA y sistemas de historia clinica.
- Educacion y formacion: el repositorio y su documentacion de evaluacion sirven como material didactico sobre buenas practicas de machine learning en imagen medica.
- Analisis de dominio cruzado: el test de domain shift (aplicar el clasificador de endoscopia a fotogramas de capsula) permite estudiar la transferibilidad entre modalidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de resultados con campos `[ ]` sin rellenar, que el autor debe completar a partir de `RESULTS.md` tras el entrenamiento real. Las metricas previstas son macro-F1 (primaria), recall por clase, balanced accuracy con intervalos de confianza al 95% por bootstrap de clusters, ECE antes y despues de temperature scaling, Dice/IoU para segmentacion, y recall de eventos y falsas alarmas para la linea temporal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,5 GB en disco, por lo que la inferencia en ONNX deberia caber en GPUs de consumo, pero no se han publicado medidas.
- GPU recomendadas: no disponible. Por el tamano de los backbones (ResNet-50, ViT-B/16, EfficientNet-B0, ResNet-34, LSTM de 2 capas) son modelos ligeros compatibles con GPUs de consumo como RTX 3060 o superiores, aunque no se confirma en la informacion proporcionada.
- Cabe en consumer GPU: previsiblemente si, dado el tamano del repositorio, pero no confirmado.
- Opciones de despliegue: el formato es ONNX, por lo que se puede servir con ONNX Runtime; la model card menciona contenedores de solo lectura no root y gestion de secretos, pero no especifica frameworks de servido como vLLM, llama.cpp, Ollama o TGI (no aplicables a modelos de vision discriminativos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados en la informacion proporcionada para comparar con alternativas como MedMNIST, modelos de clasificacion endoscopica de la literatura o segmentadores de polipos como PraNet o U-Net clasicos. La model card menciona que el propio proyecto incluye como linea base un modelo de arboles con gradient boosting, pero los valores no estan rellenos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `endoscopy_classifier` (este repo) | no disponible | no aplica | no disponible | MIT (research-only) | Hugging Face |
| `polyp_segmenter` (este repo) | no disponible | no aplica | no disponible | MIT (research-only) | Hugging Face |
| `capsule_classifier` (este repo) | no disponible | no aplica | no disponible | MIT (research-only) | Hugging Face |
| `capsule_temporal` (este repo) | no disponible | no aplica | no disponible | MIT (research-only) | Hugging Face |
| Alternativas de la literatura | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Prototipo de investigacion: no es un dispositivo medico y no ha sido aprobado por la FDA ni por ningun otro regulador; no debe usarse para diagnostico ni para decisiones de tratamiento.
- Fuente unica: ambos datasets provienen de un unico sistema hospitalario en Noruega, con endoscopios y una capsula concretos (Olympus EC-S10); se espera degradacion en otros equipos, poblaciones y protocolos de imagen.
- Sin identificadores de paciente en HyperKvasir: la agrupacion por hash perceptual aproxima un split a nivel de paciente pero no lo garantiza.
- Ruido y granularidad de etiquetas: las etiquetas son de un solo lector; los grados de colitis ulcerosa y esofagitis son dificiles incluso para expertos; las clases raras se fusionan y su rendimiento es poco fiable.
- Linea temporal de capsula: entrenada con fotogramas etiquetados no contiguos, con huecos temporales variables; las metricas de eventos se calculan sobre esas secuencias, no sobre videos completos.
- Calibracion no transferible: el temperature scaling se ajusta sobre la validacion de la misma distribucion y no transferira a nuevos centros.
- No probado en: pacientes pediatricos, extremos de calidad de preparacion intestinal, capsulas no Olympus, ni modos NBI u otras cromoendoscopias virtuales.
- Posibles atajos: algunos fotogramas de HyperKvasir contienen recuadros de posicion del endoscopio incrustados en los pixeles que no se eliminan; el autor usa Grad-CAM para detectarlos.
- Restriccion de licencia: aunque la licencia es MIT, la model card y las etiquetas indican `research-only`; cualquier uso comercial o clinico requeriria validacion prospectiva multi-centro, estudio de lectores y revision regulatoria.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el de clasificaciones erroneas con probabilidades mal calibradas fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Debiii/can-ai-read-your-gut-models
- HyperKvasir (Borgli et al., Scientific Data 7, 283, 2020): no se proporciona URL directa en la informacion disponible.
- Kvasir-Capsule (Smedsrud et al., Scientific Data 8, 142, 2021): no se proporciona URL directa en la informacion disponible.
- Documentacion GMLP (FDA / Health Canada / MHRA, 2021): no se proporciona URL directa en la informacion disponible.
- Los resultados de busqueda web proporcionados no guardan relacion con el modelo (tratan sobre masa madre) y no se incluyen.

# hoang12318/vn-mobile-owd

## Resumen

VN-MobileOWD es un modelo de deteccion de objetos de vocabulario abierto (open-vocabulary object detection) y de localizacion guiada por expresiones referenciales (referring expression grounding) orientado a vietnamita, incluyendo jerga de internet (teencode). Lo desarrolla el usuario hoang12318 y se publica en Hugging Face bajo licencia MIT, con un tamano de repositorio de 0,2 GB.

El modelo parte de un backbone ligero de tipo MobileCLIP2-S2 con FastViT-MCI2 (35,7 M de parametros) combinado con un codificador de texto `intfloat/multilingual-e5-small` (118 M de parametros), congelado durante el entrenamiento. Se entrena en dos etapas: una primera sobre COCO-2017 traducido a vietnamita con 80 clases y una segunda conjunta de grounding sobre RefCOCO-VI y deteccion sobre COCO-VI.

Su relevancia actual reside en que cubre un nicho poco atendido: deteccion zero-shot y grounding en vietnamita con un modelo lo bastante pequeno para ejecutarse en GPUs de consumo (el autor lo entrena en una Colab T4 a 320x320), lo que facilita su despliegue en aplicaciones moviles o de borde para mercados vietnamitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion open-vocabulary con backbone FastViT-MCI2 (MobileCLIP2-S2) y codificador de texto multilingual-e5-small; componentes YOLO-World y F-VLM segun las etiquetas del repositorio |
| Parametros totales | 35,7 M en el backbone visual + 118 M en el codificador de texto (congelado); total no disponible de forma explicita |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision y texto por consultas independientes) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en FP16 (~78-86 MB) |
| Idiomas soportados | Vietnamita (vi) e ingles (en), con soporte explicito de teencode vietnamita |
| Licencia | MIT |
| Formato de pesos | PyTorch (`grounding_weights.pt` + `grounding_config.json`) |

## Arquitectura y entrenamiento

El modelo combina un backbone visual FastViT-MCI2 procedente de MobileCLIP2-S2 (35,7 M de parametros) con un codificador de texto `intfloat/multilingual-e5-small` (118 M de parametros) que se mantiene congelado y se descarga automaticamente desde `hoang12318/vietnamese-clip-teacher-v1` al inicializar. Las etiquetas del repositorio mencionan YOLO-World y F-VLM, lo que sugiere un enfoque de deteccion abierta con fusión de caracteristicas de region y puntuacion tipo F-VLM (parametro `fvlm_gamma` en la inferencia). El cuello de unión (neck) tiene una dimension de 192 y la resolucion de entrada es de 320x320.

El entrenamiento se realizo en dos etapas, segun la model card, en una Colab T4. La etapa 1 se centra en deteccion sobre COCO-2017 traducido a vietnamita con 80 clases; la etapa 2 hace un entrenamiento conjunto de grounding sobre RefCOCO-VI y deteccion sobre COCO-VI. Los datasets citados en el repositorio son `detection-datasets/coco`, `tasksource/refcoco-grounding` y `HoagMin/Vietnamese_StreetFood_Dataset`. No se detalla el numero de tokens ni si hubo RLHF o DPO (en un modelo de deteccion no son aplicables en el sentido habitual).

## Capacidades

- Deteccion de objetos zero-shot con vocabulario abierto en vietnamita e ingles: se le pasan consultas en texto libre (por ejemplo, "xe máy", "con chó", "bánh mì") y devuelve cajas con puntuacion.
- Localizacion guiada por expresiones referenciales (referring expression grounding): frases como "người bên trái" se resuelven a una region concreta de la imagen.
- Comprension de teencode vietnamita, jerga habitual en redes sociales y mensajeria.
- Procesamiento por lotes de consultas (`predict_open_vocab_batch`) con umbral de puntuacion configurable y peso de fusion F-VLM (`fvlm_gamma`).
- No dispone de generacion de texto, razonamiento simbolico, tool calling ni capacidades de audio; es un modelo puramente visual-textual de deteccion.
- No se documenta soporte de agentes ni de razonamiento multi-paso.

## Casos de uso

- Moderacion de contenido en plataformas vietnamitas: deteccion zero-shot de categorias no predefinidas en el momento del entrenamiento (por ejemplo, objetos prohibidos en fotos subidas por usuarios) gracias a la consulta en texto libre y al soporte de teencode.
- Comercio electronico y catalogacion automatica: localizar productos en fotos de vendedores usando frases como "bánh mì" o "xe máy"; el dataset de comida callejera vietnamita incluido en el entrenamiento indica afinidad con este dominio.
- Accesibilidad visual en movil: describir o resaltar objetos mediante expresiones referenciales ("la persona de la izquierda") en aplicaciones de asistencia para personas con discapacidad visual, con un modelo de 35,7 M de parametros apto para dispositivos.
- Sistemas de vigilancia y trafico: deteccion de vehiculos y personas en imagenes de camaras vietnamitas, con consultas adaptadas al lexico local.
- Busqueda visual en archivos fotograficos: indexar imagenes por consultas abiertas en vietnamita sin reentrenar el modelo.
- Prototipado rapido de pipelines de anotacion: generar cajas candidatas zero-shot para preetiquetar datasets nuevos antes de la revision humana, aprovechando el bucle de consulta por lotes.
- Integracion en aplicaciones de realidad aumentada o moviles con recursos limitados: el tamanio del checkpoint en FP16 (~78-86 MB) y la entrada de 320x320 permiten inferencia en GPUs de consumo o incluso CPU.

## Benchmarks y rendimiento

Los datos publicados en la model card se resumen a continuacion (entrenamiento y evaluacion en Colab T4, entrada 320x320, `neck_dim=192`):

| Giai đoạn / Etapa | Conjunto de evaluacion | Metrica principal | Otras metricas |
|---|---|---|---|
| Stage 1 (E6 best) | COCO-2017 vietnamita (80 clases) | mAP@50 = 48,02 % | mAP@75 = 33,75 %; mAP@50:95 = 31,78 % |
| Stage 2 (E4 best) | RefCOCO-VI grounding + COCO-VI | RefCOCO-VI Acc@0.5 = 49,03 % | mIoU = 46,13 %; COCO-VI mAP@50 = 44,24 % |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa entre 78 y 86 MB en FP16; con el codificador de texto E5-small (118 M de parametros, tambien en FP16) la huella total ronda unos cientos de MB, por lo que cabe en cualquier GPU con 2-4 GB de VRAM y previsiblemente tambien en CPU.
- GPU recomendadas: el autor lo entrena y evalua en una NVIDIA T4 (Colab); funciona en RTX 3090/4090, A100, H100 y GPUs integradas o moviles por su tamano reducido.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual (GTX 1650, RTX 3060, RTX 4060, etc.) y en CPU para inferencia puntual.
- Opciones de despliegue: el codigo de referencia se distribuye como proyecto PyTorch en GitHub (`ngocha3792/vn-mobile-owd`) con `requirements.txt`; no se documentan integraciones nativas con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un detector).
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| VN-MobileOWD | Deteccion open-vocabulary + grounding | 35,7 M (visual) + 118 M (texto congelado) | vi, en (con teencode) | MIT | Especializado en vietnamita, entrada 320x320 |
| YOLO-World | Deteccion open-vocabulary | No disponible en la informacion proporcionada | Ingles principalmente | No disponible en la informacion proporcionada | Referenciado como inspiracion en las etiquetas del modelo |
| F-VLM | Deteccion open-vocabulary basada en CLIP | No disponible en la informacion proporcionada | Ingles principalmente | No disponible en la informacion proporcionada | Referenciado en las etiquetas del modelo |
| MobileCLIP2-S2 | Backbone vision-lenguaje (zero-shot clasificacion) | 35,7 M (variante FastViT-MCI2) | Ingles principalmente | No disponible en la informacion proporcionada | Backbone base del modelo |

No hay comparativas de rendimiento publicadas frente a estas alternativas en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo pequeno (backbone de 35,7 M) entrenado a 320x320: la precision en objetos pequenos o en imagenes de alta resolucion sera limitada.
- Los resultados de grounding (Acc@0.5 de 49,03 %) y deteccion (mAP@50 de 48,02 %) son moderados y pueden degradarse en dominios distintos de COCO y RefCOCO.
- El codificador de texto se mantiene congelado: la adaptacion al vocabulario vietnamita depende de la calidad del modelo base `multilingual-e5-small` y del dataset de traduccion.
- Riesgo de alucinacion de detecciones (falsos positivos) con consultas ambiguas o poco frecuentes; el umbral `score_threshold` (0,18 en el ejemplo del autor) es un parametro critico que debe calibrarse por caso de uso.
- Soporte limitado a vietnamita e ingles; otros idiomas no estan garantizados.
- Licencia MIT: permite uso comercial y modificacion con atribucion; aun asi, conviene revisar las licencias de los modelos y datasets base (`hoang12318/vietnamese-clip-teacher-v1`, COCO, RefCOCO y el dataset de comida callejera) antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no se han publicado mediciones de latencia ni de robustez; validar en un conjunto propio antes de usarlo en produccion.
- La documentacion esta mayoritariamente en vietnamita, lo que puede dificultar el mantenimiento por parte de equipos no vietnamitas.

## Enlaces

- Hugging Face: https://huggingface.co/hoang12318/vn-mobile-owd
- Modelo base (backbone y codificador de texto): https://huggingface.co/hoang12318/vietnamese-clip-teacher-v1
- Codigo fuente en GitHub: https://github.com/ngocha3792/vn-mobile-owd
- Dataset de comida callejera vietnamita: https://huggingface.co/datasets/HoagMin/Vietnamese_StreetFood_Dataset
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
- Dataset RefCOCO grounding: https://huggingface.co/datasets/tasksource/refcoco-grounding

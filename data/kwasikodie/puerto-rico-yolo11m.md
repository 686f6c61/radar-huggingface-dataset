# KwasiKodie/Puerto-Rico-YOLO11m

## Resumen

Puerto-Rico-YOLO11m es un modelo de segmentación de instancias basado en YOLO11m-seg, ajustado por KwasiKodie (con la colaboración de Eric Akuamoah, Nana Kwabena Kodie, Angela Gyanwaa Antwi y Takyi Yaw Samuel) para identificar edificios residenciales y comerciales y clasificar su nivel de dano a partir de imagenes satelitales de alta resolucion. Forma parte de un proyecto de investigacion en curso sobre evaluacion de danos estructurales tras desastres en Puerto Rico, con un manuscrito cientifico en preparacion.

El modelo resuelve una tarea concreta de teledeteccion: la segmentacion instancia a instancia de edificaciones y su asignacion a cuatro categorias (residencial danado, residencial no danado, comercial no danado y comercial danado). Con 22,36 millones de parametros, entrada de 512 x 512 pixeles y un checkpoint de 43,10 MB, es lo bastante ligero para inferencia en CPU o GPU CUDA, lo que facilita su uso en entornos de investigacion con recursos limitados.

Su relevancia actual radica en la combinacion de un modelo de vision compacto y de codigo abierto con una aplicacion de alto impacto social como es la respuesta ante desastres. No obstante, se trata de un lanzamiento de investigacion sin resultados de benchmarks publicados y con licencia AGPL-3.0, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m-seg (segmentacion de instancias) |
| Parametros totales | 22,36 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 512 x 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), compatible con Ultralytics |
| Framework | Ultralytics / PyTorch |
| Tarea | Segmentacion de instancias (image-segmentation) |
| Clases | 4 categorias de edificacion |
| Hardware de inferencia | CPU y GPU CUDA |
| Tamano del checkpoint | 43,10 MB |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11m-seg de Ultralytics, una red de deteccion y segmentacion de instancias en una sola etapa que combina la prediccion de cajas delimitadoras con mascaras de segmentacion por instancia. La variante "m" (media) de la familia YOLO11 aporta 22,36 millones de parametros, un compromiso entre precision y coste computacional adecuado para imagenes satelitales de 512 x 512 pixeles.

El ajuste fino se realizo sobre el dataset Puerto Rico Building Damage Segmentation (KwasiKodie/Puerto-Rico-Building-Damage-Segmentation), compuesto por imagenes satelitales y anotaciones poligonales de edificios. Las imagenes subyacentes proceden del Maxar Open Data Program y el trabajo original se desarrollo en el marco del EY Open Science Data Challenge 2024: Coastal Resilience. El checkpoint original registra Ultralytics 8.4.173 y la inferencia autonoma se valido con Ultralytics 8.4.260 en CPU. El repositorio incluye la celda de entrenamiento preservada, una implementacion portable de entrenamiento y la configuracion experimental registrada; no obstante, el autor indica que la reproduccion numerica completa mediante reentrenamiento no se ha establecido todavia. No se dispone de datos sobre el numero de tokens, composicion exacta del dataset ni uso de tecnicas de RLHF o DPO (ambas no aplicables a un modelo de vision de este tipo).

## Capacidades

- Segmentacion de instancias de edificios residenciales y comerciales en imagenes satelitales de alta resolucion.
- Clasificacion de cada instancia segmentada en cuatro categorias: edificio residencial danado (clase 0), residencial no danado (clase 1), comercial no danado (clase 2) y comercial danado (clase 3).
- Inferencia tanto en CPU como en GPU CUDA.
- Procesamiento de imagenes de 512 x 512 pixeles, con parametros de prediccion configurables (confianza, IoU, max_det, retina_masks).
- Funcionamiento en escenarios con interferencia de nubes y con imagenes satelitales en escala de grises, segun los ejemplos de la galeria del autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales mas alla de la vision.

## Casos de uso

- Evaluacion rapida de danos tras desastres naturales: el modelo segmenta edificios y asigna categorias de dano sobre ortomosaicos satelitales, lo que permite priorizar zonas afectadas en las primeras horas de una respuesta humanitaria. Es adecuado porque opera sobre imagenes de 512 x 512 y funciona en CPU, facilitando su despliegue en equipos de campo.
- Investigacion en teledeteccion y ciencias de la Tierra: sirve como linea base reproducible para comparar arquitecturas de segmentacion de instancias en tareas de evaluacion de danos estructurales. El repositorio incluye la configuracion de entrenamiento y el dataset asociado.
- Sistemas de informacion geografica (SIG) con extraccion automatica de huellas de edificios: las mascaras de instancia generadas pueden exportarse como poligonos para alimentar bases de datos geoespaciales de inventario de edificaciones residenciales y comerciales.
- Formacion y docencia en vision por computador aplicada: el modelo, con solo 22,36 millones de parametros y 43,10 MB, es util para ensenar ajuste fino de YOLO11, interpretacion de mascaras y metricas de segmentacion en un caso real.
- Prototipos de apoyo a la decision en gestion de emergencias: combinado con umbrales de confianza y una capa de verificacion humana, puede generar mapas preliminares de edificios danados para equipos de proteccion civil.
- Analisis retrospectivo de eventos costeros: al estar entrenado con imagenes del EY Open Science Data Challenge sobre resiliencia costera, permite estudiar patrones de dano en zonas litorales con imagenes historicas archivadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados experimentales detallados, las evaluaciones comparativas de arquitecturas y los hallazgos cientificos estan en preparacion para un manuscrito asociado. Los ejemplos visuales del repositorio son predicciones ilustrativas y no constituyen resultados formales de rendimiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del checkpoint (43,10 MB) y la arquitectura YOLO11m-seg con entrada de 512 x 512, la huella de memoria es reducida y previsiblemente cabe en cualquier GPU con 4 GB o mas, asi como en CPU.
- GPU recomendadas: cualquier GPU CUDA compatible con PyTorch; no se especifican modelos concretos. El autor valida inferencia en CPU y en GPU CUDA sin indicar hardware de referencia.
- GPU de consumo: si, cabe en GPU de consumo; el modelo se ha disenado para inferencia ligera y el checkpoint ocupa 43,10 MB.
- Opciones de despliegue: libreria Ultralytics (Python API y CLI mediante inference.py), con soporte de PyTorch y CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de comparativa con otros modelos en la informacion disponible. Como referencia estructural, el propio autor emplea YOLO11m-seg de Ultralytics como arquitectura base antes del ajuste fino, pero no se publican metricas comparativas frente a otras variantes de YOLO ni frente a modelos de segmentacion como SAM o Mask R-CNN.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Puerto-Rico-YOLO11m | 22,36 M | 512 x 512 px | AGPL-3.0 | Hugging Face |
| YOLO11m-seg (base Ultralytics) | comparable (variante m) | configurable | AGPL-3.0 | Ultralytics |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con imagenes de un contexto geografico y de desastre especifico (Puerto Rico); el rendimiento puede degradarse en otras regiones, tipologias constructivas o tipos de desastre.
- Las predicciones se ven afectadas por la resolucion de la imagen, la cobertura nubosa, la degradacion de la imagen, la variacion geografica y el desequilibrio de clases.
- Puede segmentar ocasionalmente estructuras no edificatorias como si fueran edificios.
- Riesgo de alucinacion entendido como falsos positivos o clasificaciones erroneas de dano; el autor recomienda verificacion humana.
- No se ha establecido que el modelo sea adecuado para decisiones operativas independientes o criticas para la seguridad.
- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de distribucion o de ofrecer el modelo como servicio en red; el uso comercial puede verse condicionado y el propio autor senala que la licencia del modelo y la atribucion de las imagenes satelitales deben confirmarse antes de una publicacion publica.
- No se dispone de resultados de benchmarks ni de evaluacion numerica formal, lo que limita la comparacion objetiva con otras soluciones.
- La reproduccion numerica completa mediante reentrenamiento no se ha establecido todavia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KwasiKodie/Puerto-Rico-YOLO11m
- Dataset asociado: https://huggingface.co/datasets/KwasiKodie/Puerto-Rico-Building-Damage-Segmentation
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- Maxar Open Data Program (origen de las imagenes): no se proporciona enlace en la informacion disponible
- EY Open Science Data Challenge 2024: Coastal Resilience: no se proporciona enlace en la informacion disponible
- Manuscrito cientifico: pendiente de publicacion, sin enlace disponible

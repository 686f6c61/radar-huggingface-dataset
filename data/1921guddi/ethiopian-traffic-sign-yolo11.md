# 1921guddi/ethiopian-traffic-sign-yolo11

## Resumen

Ethiopian Traffic Sign Detection (YOLO11) es un modelo de deteccion de objetos publicado en Hugging Face por el usuario 1921guddi, orientado especificamente a la senaletica vial de Etiopia. Se distribuye como pesos PyTorch (`weights/best.pt`) y una exportacion ONNX, e incluye un fichero `taxonomy.json` con los nombres y significados de las senales en ingles, amharico y afaan oromo, ademas de locuciones de audio generadas con Meta MMS-TTS. El modelo cubre 44 clases de senales de trafico.

La relevancia del proyecto es doble: por un lado, cubre una laguna practica, ya que los detectores genericos de senaletica entrenados con datasets europeos o norteamericanos no reconocen las senales etiopes; por otro, incorpora accesibilidad multilingue con audio, lo que lo hace util en escenarios de asistencia a conductores o formacion vial en un pais con alta diversidad linguistica.

El repositorio es pequeno (0,2 GB) y no registra descargas ni likes en el momento de redactar esta ficha. La informacion publica disponible es muy limitada: la model card se reduce a cuatro puntos y no detalla el dataset de entrenamiento, el numero de imagenes, las metricas de validacion ni los hiperparametros usados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | no disponible (no se especifica la variante: n, s, m, l o x) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se ofrece exportacion ONNX (FP32 por defecto) |
| Idiomas soportados | nombres y reglas en ingles, amharico y afaan oromo (taxonomia y audio) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX |

## Arquitectura y entrenamiento

La arquitectura es YOLO11, la familia de detectores de una etapa mantenida por Ultralytics, que emplea un backbone convolucional con modulos C3k2 y una cabeza de deteccion anclada libre (anchor-free) con asignacion dinamica de etiquetas. Al no indicarse la variante concreta, no es posible determinar el numero de parametros ni el coste computacional exacto. El modelo se distribuye a traves de la libreria `ultralytics`, lo que permite cargarlo con la API estandar de esa libreria y exportarlo a otros formatos.

No se ha publicado informacion sobre el dataset de entrenamiento: se desconoce el numero de imagenes, su procedencia, la composicion por clase, si se aplico aumento de datos o si se partio de pesos preentrenados en COCO. Tampoco hay datos sobre el proceso de validacion ni sobre el regimen de entrenamiento (epocas, tasa de aprendizaje, resolucion de entrada). El unico dato estructural confirmado es la existencia de 44 clases de senales y la generacion de locuciones con Meta MMS-TTS para cada senal en tres idiomas.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica 44 clases de senales de trafico etiopes en una sola pasada.
- Salida con cajas delimitadoras y etiquetas de clase, en el formato estandar de Ultralytics (facilmente convertible a otros formatos).
- Exportacion a ONNX para despliegue en entornos sin PyTorch, incluidos runtimes de inferencia en el borde.
- Taxonomia multilingue: nombres y significados de cada senal en ingles, amharico y afaan oromo.
- Locuciones de audio por senal y por idioma, generadas con Meta MMS-TTS, que permiten construir interfaces de voz.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling; es exclusivamente un modelo de vision.

## Casos de uso

- Asistencia a conductores en Etiopia: el detector identifica la senal en el fotograma de la camara y el sistema reproduce la locucion correspondiente en el idioma del conductor, usando los audios incluidos en el repositorio.
- Formacion y examenes de conducir: una aplicacion puede mostrar imagenes de senales y comprobar la respuesta del alumno, apoyandose en la taxonomia trilingue para presentar el significado correcto.
- Inventario y mantenimiento de senaletica: procesar imagenes o video de carreteras para localizar senales y detectar las que faltan, estan danadas o mal colocadas.
- Navegacion asistida de bajo coste: al exportarse a ONNX, el modelo puede ejecutarse en dispositivos embebidos o moviles sin conexion, util en zonas con cobertura limitada.
- Investigacion en vision por computador aplicada a paises en desarrollo: sirve como punto de partida para ampliar el conjunto de clases o para comparar el rendimiento de detectores genericos frente a uno especifico.
- Accesibilidad para personas con discapacidad visual: combinado con un pipeline de captura y sintesis de voz, puede narrar las senales presentes en el entorno.
- Digitalizacion de material vial: generar catalogos ilustrados de senaletica etiope con descripciones en tres idiomas para administraciones o proyectos de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye valores de mAP, precision, recall ni curvas de entrenamiento, y tampoco se especifica el conjunto de validacion empleado.

## Requisitos de hardware

- VRAM estimada: no disponible, al desconocerse la variante de YOLO11. Como referencia orientativa de la familia, las variantes pequenas caben en menos de 2 GB en FP16, pero este dato no procede de la informacion del modelo.
- GPU recomendadas: no disponibles; cualquier GPU compatible con PyTorch o con el runtime ONNX puede ejecutar el modelo.
- Compatibilidad con GPU de consumo: probable en el caso de variantes ligeras, pero no confirmada por el autor.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, y herramientas que acepten ONNX como OpenCV DNN o TensorRT previa conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ethiopian Traffic Sign Detection (YOLO11) | Deteccion de senales etiopes | 44 | en, am, om | AGPL-3.0 | Hugging Face, pesos .pt y .onnx |
| YOLO11 preentrenado en COCO (Ultralytics) | Deteccion generica | 80 (sin senaletica vial especifica) | no aplica | AGPL-3.0 | Ampliamente disponible |
| Detectores de senaletica tipo GTSRB | Clasificacion de senales alemanas | 43 | no aplica | variable | Multiples repositorios academicos |

La comparacion con GTSRB es solo orientativa por el numero de clases; aquel es un dataset de clasificacion de recortes, no un detector de escena completa, y su ambito es la senaletica alemana. No se dispone de datos de rendimiento que permitan comparar metricas entre estos modelos.

## Limitaciones y advertencias

- Ausencia total de metricas publicadas: no hay forma de verificar la precision del detector sin evaluarlo por cuenta propia.
- Dataset de entrenamiento desconocido: se ignoran la cobertura por clase, la variedad de condiciones de iluminacion y clima, y el posible desequilibrio entre clases.
- Ambito geografico restringido: el modelo esta disenado para senaletica etiope y probablemente falle con senales de otros paises.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso en servicios en red puede requerir la publicacion del codigo fuente derivado; conviene revisarlo antes de un despliegue comercial.
- El pipeline declarado en Hugging Face es `text-to-speech`, lo que no refleja la funcion principal del repositorio (deteccion de objetos); esto puede provocar confusion en herramientas automaticas.
- Los audios dependen de Meta MMS-TTS; la calidad de la sintesis en amharico y afaan oromo no esta documentada.
- Sin descargas ni validacion de la comunidad: el repositorio es muy reciente y no ha sido contrastado por terceros.
- Riesgo de falsos positivos y negativos en escenas reales no cuantificado; no deberia usarse como unico sistema en aplicaciones de seguridad critica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1921guddi/ethiopian-traffic-sign-yolo11
- Documentacion de Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
- Meta MMS-TTS (generacion de las locuciones): https://huggingface.co/facebook/mms-tts
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.

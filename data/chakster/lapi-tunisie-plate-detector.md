# Chakster/lapi-tunisie-plate-detector

## Resumen

LAPI Tunisie Plate Detector es un modelo de deteccion de objetos basado en YOLO11n, afinado por Chakster (Mohamed Ali Djemal y Ahmed Chakcha, Faculte des Sciences de Sfax) para localizar matriculas de vehiculos tunecinos. El modelo forma parte de un pipeline ANPR (reconocimiento automatico de matriculas) de tres etapas: un YOLO11s preentrenado en COCO detecta los vehiculos, este detector localiza la matricula dentro de cada recorte de vehiculo y un modelo CRNN posterior se encarga de leer los caracteres.

Se trata de un detector de una sola clase (`plate`) construido sobre los pesos YOLO11n de Ultralytics, con 2,6 millones de parametros y un peso de 5,5 MB. Su proposito es acotar el problema de lectura de matriculas a un recorte limpio de la placa, lo que simplifica enormemente la tarea del modelo de OCR posterior y mejora la precision del sistema completo.

El modelo es relevante para proyectos de vision artificial aplicada en Tunez y el Magreb, donde los datasets publicos de matriculas son escasos. Con un mAP50 de 0,995 sobre 142 imagenes de test y un 50/50 de acierto en el conjunto de prueba manual del sistema completo, ofrece un punto de partida solido y ligero para prototipos de control de acceso, peajes o analitica de trafico, aunque con limitaciones claras en condiciones nocturnas y de lluvia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (CNN, deteccion de objetos de una etapa) |
| Parametros totales | 2,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision; sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un YOLO11n, la variante nano de la familia YOLO11 de Ultralytics, una arquitectura CNN de deteccion de objetos en una sola etapa. Se parte de los pesos preentrenados en COCO y se realiza un fine-tuning sobre una unica clase (`plate`). El entrenamiento se llevo a cabo a 640 px de resolucion, con batch de 16, hasta 60 epocas con early stopping (paciencia 15), y completo en aproximadamente 6 minutos sobre una GPU T4.

Los datos de entrenamiento combinan el dataset publico "Tunisian Licensed Plates" de Kaggle (567 imagenes de entrenamiento) y fotografias del reto Zindi *AI Hack Tunisia 2*. No se reporta el uso de tecnicas de aumento de datos, RLHF ni decodificacion especulativa, dado que no aplican a un detector de objetos. La innovacion principal no esta en la arquitectura sino en el diseno del pipeline: restringir la deteccion de la placa al recorte del vehiculo, lo que reduce la variabilidad de escala y fondo.

## Capacidades

- Deteccion de matriculas tunecinas en imagenes, con una unica clase de salida (`plate`).
- Devuelve cajas delimitadoras con coordenadas (`xyxy`) y puntuacion de confianza por deteccion.
- Integrable en pipelines con la libreria `ultralytics` y descarga directa desde Hugging Face.
- Funciona mejor sobre recortes de vehiculos que sobre escenas completas de calle.
- No realiza lectura de caracteres: la transcripcion de la matricula corresponde al modelo CRNN del pipeline.
- No soporta tool calling, agentes ni razonamiento multi-paso (no son capacidades de un detector).
- Sin capacidades multilingues ni de texto.

## Casos de uso

- Control de acceso en parkings y recintos privados: el detector localiza la matricula en el recorte del vehiculo captado por la camara de entrada, y el CRNN del pipeline la lee para decidir si abre la barrera. La ligereza del modelo (5,5 MB) permite ejecutarlo en dispositivos de borde.
- Peajes y estaciones de conteo: integrado en un pipeline de vision con camaras fijas, permite asociar cada vehiculo con su matricula para tarificacion o analitica de flujo, siempre en condiciones de luz diurna.
- Analitica de trafico urbano: combinado con el detector de vehiculos YOLO11s, permite contar y clasificar vehiculos por matricula en imagenes de camaras de vigilancia, util para estudios de movilidad en Tunez.
- Prototipos de investigacion en ANPR: sirve como etapa intermedia reproducible en trabajos academicos sobre reconocimiento de matriculas en el Magreb, donde faltan datasets publicos.
- Verificacion documental y seguros: a partir de una fotografia de un vehiculo siniestrado o en una peritacion, el detector aisla la placa para su posterior lectura y comprobacion contra bases de datos.
- Aplicaciones moviles de ayuda al conductor: al ser un modelo nano, puede embeberse en una app que fotografies un vehiculo y extraiga la matricula para, por ejemplo, registrar un aviso o una incidencia.
- Filtrado previo en sistemas de videovigilancia: descarta fotogramas sin matricula visible antes de invocar el OCR, reduciendo coste computacional en despliegues con muchas camaras.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 142 imagenes de test:

| Metrica | Valor |
|---|---|
| Precision | 0,990 |
| Recall | 0,993 |
| mAP50 | 0,995 |
| mAP50-95 | 0,732 |

En el conjunto de prueba manual del sistema completo (50 fotografias etiquetadas a mano), la placa correcta se localiza en 50 de 50 casos. No se han publicado comparaciones con otros detectores de matriculas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una T4.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 3050, RTX 4090, etc.), e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `ultralytics` (Python), exportacion a ONNX, TensorRT o TFLite para dispositivos de borde; tambien puede servirse con TorchServe o FastAPI.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del modelo (2,6 M de parametros) se espera inferencia en milisegundos en GPU moderna y en decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Clase | mAP50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAPI Tunisie Plate Detector (este) | 2,6 M | Matricula tunecina | 0,995 | AGPL-3.0 | Hugging Face |
| YOLO11n (COCO, base) | 2,6 M | 80 clases COCO | no disponible aqui | AGPL-3.0 | Ultralytics |
| Detector de matriculas generico (p. ej. basado en YOLOv8) | variable | Matricula generica | no disponible | variable | no disponible |

No se dispone de datos publicos de benchmarks de otros detectores de matriculas tunecinas en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Entrenado solo con fotografias diurnas; no probado de noche ni con lluvia, por lo que el rendimiento en esas condiciones es incierto.
- Detector de una sola clase: no lee la matricula, solo la localiza; requiere el CRNN del pipeline para la transcripcion.
- El dataset de entrenamiento es pequeno (567 imagenes de entrenamiento mas fotos de Zindi), lo que puede limitar la generalizacion a camaras, angulos y calidades de imagen no vistas.
- Especifico de matriculas tunecinas: no se espera buen rendimiento con formatos de otros paises sin reentrenamiento.
- Licencia AGPL-3.0: el uso comercial implica obligaciones de copyleft sobre el codigo que lo integre; conviene revisar con asesoria legal antes de desplegarlo en producto propietario.
- Riesgo de falsos positivos en recortes con texturas similares a una placa (senales, adhesivos); se recomienda umbral de confianza moderado (0,25 en el ejemplo del autor).
- Sin informacion sobre sesgos demograficos o geograficos mas alla del origen tunecino de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chakster/lapi-tunisie-plate-detector
- Modelo CRNN del pipeline: https://huggingface.co/Chakster/lapi-tunisie-crnn
- Repositorio del pipeline LAPI Tunisie: https://github.com/Chaksterr/LAPI-Tunisie
- Dataset de matriculas tunecinas (Kaggle): https://www.kaggle.com/datasets/achrafkhazri/labeled-licence-plates-dataset
- YOLO11 de Ultralytics (modelo base): https://huggingface.co/Ultralytics/YOLO11
- Reto Zindi AI Hack Tunisia 2: no disponible

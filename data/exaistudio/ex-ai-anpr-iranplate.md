# EXAiStudio/EX-AI-ANPR-IranPlate

## Resumen

EX-AI-ANPR-IranPlate es un sistema de reconocimiento automatico de matriculas (ANPR) iranies en dos etapas, desarrollado por EXAiStudio y publicado en Hugging Face. El sistema combina un detector de matricula y un OCR de caracteres, ambos basados en la arquitectura YOLO26s de Ultralytics, y se distribuye con pesos PyTorch (.pt) y exportaciones ONNX (.onnx) para su despliegue en produccion. El repositorio, de aproximadamente 0,1 GB, incluye ademas codigo de inferencia extremo a extremo (`plate_pipeline.py`) y un ejemplo minimo de uso (`example.py`).

El modelo resuelve un problema de vision por computador especifico: localizar la matricula en una imagen de coche o calle completa y leer su contenido alfanumerico, incluyendo los caracteres persas propios de las matriculas iranies. La arquitectura es ligera (variante `s` de YOLO26), lo que permite inferencia en CPU o GPU consumer, y soporta 10 digitos, 22 letras persas y tres clases especiales (`D`, `S`, `wheelchair`).

Su relevancia actual radica en la combinacion de un pipeline listo para usar con exportaciones ONNX y metricas publicadas sobre conjuntos de validacion. La licencia AGPL-3.0, heredada de Ultralytics YOLO26, condiciona el uso comercial cerrado y exige cumplimiento o licencia enterprise.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (dos etapas: detector de matricula + OCR de caracteres) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 640 px) |
| Tipos de cuantizacion | no disponible (se ofrecen pesos PyTorch y exportaciones ONNX) |
| Idiomas soportados | Persa (fa, caracteres de matricula irani) e ingles (en, metadatos/documentacion) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

## Arquitectura y entrenamiento

El sistema consta de dos detectores YOLO26s entrenados de forma independiente. El detector localiza la matricula en la imagen completa de entrada con un tamano de entrada de 640 px y un umbral de confianza de 0,25. El OCR recibe un recorte de la matricula (con un margen del 4 % del ancho y el 8 % de la altura del recuadro) y detecta los caracteres con tamano de entrada tambien de 640 px y umbral de confianza de 0,05. La decodificacion conserva los caracteres con confianza igual o superior a 0,10, mantiene como maximo 8 caracteres y los ordena de izquierda a derecha.

Los datos de entrenamiento del detector provienen del conjunto **Iranian License Plates** de ML Datasets en Roboflow Universe (version 4, licencia CC BY 4.0). El OCR se entreno con el conjunto **Iranian License Plate Character Detection** de Majid (b3rl1n) en Kaggle (CC BY 4.0), con 8.929 imagenes de entrenamiento y 1.554 de validacion. El espacio de clases del OCR abarca los digitos del 0 al 9, 22 letras persas (الف, ب, پ, ت, ث, ج, د, ز, س, ش, ص, ط, ع, ف, ق, ک, ل, م, ن, و, ه, ی) y tres clases especiales: `D`, `S` y `wheelchair`.

## Capacidades

- Deteccion de matriculas iranies en imagenes de coche o calle completas.
- Reconocimiento OCR de digitos y letras persas en el recorte de la matricula.
- Decodificacion estructurada con validacion de formato (`valid_format`) y extraccion de caracteres ordenados.
- Deteccion de clases especiales de matricula (`D`, `S`, `wheelchair`).
- Exportacion ONNX para despliegue sin dependencia de PyTorch (soporte CPU/GPU).
- Ejecucion en dos etapas con umbrales configurables y margen de recorte ajustable.
- Inferencia en CPU (`--device cpu`) o GPU.

## Casos de uso

- Control de acceso a aparcamientos privados: el detector localiza la matricula y el OCR extrae el texto para compararlo con una lista de vehiculos autorizados, con inferencia en CPU suficiente para un flujo por camara.
- Gestion de flotas y logistica: registro automatico de entradas y salidas de vehiculos en naves o muelles, aprovechando las exportaciones ONNX para integrar el modelo en servicios ya existentes sin dependencias de entrenamiento.
- Auditoria de imagenes de trafico: procesado por lotes de fotografias de calle para extraer matriculas y generar inventarios de vehiculos, dado que el detector esta entrenado sobre imagenes completas y no requiere recortes previos.
- Verificacion de formato de matricula: el campo `valid_format` permite filtrar lecturas inconsistentes (longitud distinta de 8 caracteres o letra fuera de la tercera posicion) en pipelines de control de calidad.
- Prototipado de sistemas de vigilancia urbana: el pipeline extremo a extremo (`plate_pipeline.py`) y el ejemplo minimo permiten validar rapidamente la precision sobre imagenes locales antes de escalar a produccion.
- Investigacion academica sobre OCR persa: el modelo y los conjuntos de datos atribuidos (Roboflow y Kaggle, CC BY 4.0) sirven como linea base para comparar tecnicas de reconocimiento de caracteres persas.
- Demostraciones y pruebas de concepto en dispositivos modestos: el tamano de 0,1 GB y la variante `s` permiten ejecutar la inferencia en equipos sin GPU dedicada.

## Benchmarks y rendimiento

Datos publicados en la model card:

### Detector de matricula (test de 267 imagenes)

| Precision | Recall | mAP50 | mAP50-95 |
|---:|---:|---:|---:|
| 0,973 | 0,982 | 0,984 | 0,569 |

La exportacion ONNX del detector alcanzo mAP50 0,974 en el mismo test.

### OCR de caracteres

| Precision | Recall | mAP50 | mAP50-95 |
|---:|---:|---:|---:|
| 0,993 | 0,989 | 0,993 | 0,795 |

Coincidencia exacta de matricula completa en recortes de validacion: 0,9421 global; 0,9845 en matriculas limpias u otras; 0,9657 con desenfoque de movimiento; 0,919 con ruido gaussiano intenso. La confusion mas frecuente fue 3 frente a 2.

### Extremo a extremo

Sobre 267 imagenes de coche reservadas, el detector encontro 267 matriculas, 265 salidas tuvieron 8 caracteres y 262 presentaron la letra en la tercera posicion. No habia texto de referencia para estas 267 imagenes, por lo que la prueba verifica la estructura de salida, no la exactitud exacta del texto. En una comprobacion preliminar con 2 fotos reales de coche, ambas matriculas se leyeron exactamente; la muestra es demasiado pequena para estimar la precision real.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con arquitectura YOLO26s e entrada de 640 px, el modelo es de escala pequena y cabe con holgura en GPU consumer; no se publican cifras de VRAM.
- GPU recomendadas: no se indican modelos concretos en la documentacion; el pipeline admite seleccion de dispositivo (`--device cpu` o GPU).
- Compatibilidad con GPU consumer: si, el tamano reducido del modelo y las exportaciones ONNX lo permiten; no se especifican modelos concretos.
- Opciones de despliegue: PyTorch via Ultralytics y ONNX Runtime (exportaciones `.onnx` incluidas). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, logicos para un modelo de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El modelo se posiciona como solucion especifica para matriculas iranies basada en YOLO26s; no se dispone de datos de otros sistemas ANPR comparables (como modelos genericos de deteccion de matriculas o OCR persa) para establecer una tabla de comparacion.

## Limitaciones y advertencias

- La entrada debe ser una imagen completa de coche o calle, no un recorte ajustado de la matricula; el detector se entreno con imagenes completas.
- Algunas letras tienen muy pocas muestras de entrenamiento OCR; la letra ث no tuvo ninguna muestra, por lo que la precision en letras raras es incierta.
- Ruido intenso, angulos extremos, reflejos y matriculas de colores especiales requieren mas validacion en el mundo real.
- La confusion mas frecuente en OCR fue 3 frente a 2, relevante en lectura de matriculas.
- La evaluacion extremo a extremo sobre 267 imagenes no dispone de texto de referencia, por lo que no mide exactitud real de lectura completa.
- Licencia AGPL-3.0 heredada de Ultralytics YOLO26: el uso comercial cerrado o no conforme a AGPL puede requerir una licencia Ultralytics Enterprise.
- Los conjuntos de datos de entrenamiento tienen licencia CC BY 4.0 y atribucion separada; cualquier redistribucion debe mantener la atribucion.
- Uso responsable: respetar las leyes locales de privacidad y vigilancia al aplicar reconocimiento de matriculas.

## Enlaces

- Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-ANPR-IranPlate
- Perfil del autor: https://huggingface.co/EXAiStudio
- Dataset del detector (Roboflow Universe): https://universe.roboflow.com/ml-datasets/iranian-license-plates
- Dataset del OCR (Kaggle): https://www.kaggle.com/datasets/b3rl1n/license-plate-characters

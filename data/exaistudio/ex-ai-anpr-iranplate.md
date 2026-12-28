# EXAiStudio/EX-AI-ANPR-IranPlate

## Resumen

EX-AI-ANPR-IranPlate es un sistema de reconocimiento automatico de matrículas iraníes (ANPR) en dos etapas, publicado por EXAiStudio. No es un modelo de lenguaje, sino un pipeline de visión por computador compuesto por dos modelos YOLO26s: un detector que localiza la matrícula dentro de una imagen completa de vehículo o calle, y un OCR que lee los caracteres del recorte de la matrícula detectada.

Ambas etapas emplean la arquitectura YOLO26s de Ultralytics con entrada de 640 píxeles y se distribuyen en pesos PyTorch (`.pt`) y exportaciones ONNX (`.onnx`). El repositorio incluye el código de inferencia de extremo a extremo (`plate_pipeline.py`), un ejemplo mínimo y las dependencias necesarias, con un tamaño total de 0,1 GB.

Su relevancia radica en que cubre un caso de nicho poco atendido (matrículas iraníes con alfabeto persa y formato numérico específico) con métricas publicadas y licencia AGPL-3.0. El proyecto es muy reciente (creado el 22 de diciembre de 2026) y su validación en imágenes reales es todavía limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (dos modelos: detector de matrícula y OCR de caracteres) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 640 px en ambas etapas) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch y exportaciones ONNX) |
| Idiomas soportados | persa (fa) y inglés (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El sistema es un pipeline de dos etapas basado en YOLO26s. La primera etapa (`detector.pt`) detecta la matrícula en la imagen completa; la segunda (`ocr.pt`) detecta y clasifica los caracteres dentro del recorte. La configuración publicada por el autor es: entrada de 640 px en ambos modelos, umbral de confianza del detector de 0,25, margen de recorte del 4 % del ancho y 8 % del alto de la caja, umbral de confianza del OCR de 0,05, y decodificación que conserva caracteres con confianza ≥ 0,10 (máximo 8) ordenados de izquierda a derecha.

El detector se entrenó con el dataset *Iranian License Plates* de ML Datasets en Roboflow Universe (versión 4, licencia CC BY 4.0). El OCR se entrenó con el dataset *Iranian License Plate Character Detection* de Majid (b3rl1n) en Kaggle (licencia CC BY 4.0), con 8.929 imágenes de entrenamiento y 1.554 de validación. Las clases del OCR son los dígitos `0`–`9`, las letras persas `الف`, `ب`, `پ`, `ت`, `ث`, `ج`, `د`, `ز`, `س`, `ش`, `ص`, `ط`, `ع`, `ف`, `ق`, `ک`, `ل`, `م`, `ن`, `و`, `ه`, `ی`, y las clases especiales `D`, `S` y `wheelchair`. No se especifica el número de épocas, la función de pérdida ni si hubo aumentación de datos.

## Capacidades

- Detección de matrículas iraníes en imágenes completas de vehículos o escenas de calle.
- OCR de caracteres persa y dígitos árabes/persas con salida estructurada (texto de matrícula, lista de caracteres, confianza y caja delimitadora).
- Validación de formato: el pipeline marca `valid_format` cuando la salida sigue el patrón esperado (8 caracteres con letra en tercera posición).
- Clasificación de caracteres especiales (`D`, `S` y `wheelchair`).
- Ejecución en CPU o GPU mediante selección explícita de dispositivo (`--device cpu`).
- Exportación a ONNX para despliegue sin dependencia de PyTorch.
- No implementa tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Control de acceso en aparcamientos: el pipeline lee la matrícula de la imagen de una cámara fija y contrasta el texto contra una lista blanca para abrir la barrera, usando la etapa de validación de formato para descartar lecturas corruptas.
- Gestión de flotas y logística: integrado en un servicio que procesa las fotos de entrada y salida de vehículos en naves industriales para registrar tiempos de permanencia y detectar vehículos no autorizados.
- Analítica de tráfico urbano: conteo y clasificación de vehículos por matrícula en secuencias de vídeo, aprovechando la detección sobre imagen completa sin necesidad de recortes previos.
- Auditoría de cobro en peajes: verificación automática de la matrícula registrada frente a la detectada en la imagen del paso para detectar discrepancias en el sistema de facturación.
- Digitalización de inventarios de vehículos: lectura por lotes de matrículas en fotos de concesionarios o depósitos para poblar bases de datos de stock sin transcripción manual.
- Sistemas de ayuda pericial y peritación: extracción de la matrícula de fotografías aportadas en expedientes de seguros o partes de accidente para su cotejo documental.
- Verificación en dispositivos embebidos: el despliegue con ONNX y umbrales bajos de confianza permite ejecutar el pipeline en equipos con CPU, adecuado para instalaciones de campo sin GPU.

## Benchmarks y rendimiento

### Detector de matrículas

Evaluado sobre la partición de test del dataset del detector (267 imágenes).

| Precision | Recall | mAP50 | mAP50-95 |
|---:|---:|---:|---:|
| 0.973 | 0.982 | 0.984 | 0.569 |

El detector exportado a ONNX obtuvo mAP50 de 0,974 en la misma partición.

### OCR de caracteres

| Precision | Recall | mAP50 | mAP50-95 |
|---:|---:|---:|---:|
| 0.993 | 0.989 | 0.993 | 0.795 |

La coincidencia exacta de matrícula completa sobre recortes de validación fue de 0,9421 global, 0,9845 en matrículas limpias u otras, 0,9657 con desenfoque de movimiento y 0,919 con ruido gaussiano intenso. La confusión más frecuente fue 3 frente a 2.

### Extremo a extremo

Sobre 267 imágenes de coche retenidas, el detector encontró 267 matrículas, 265 salidas tuvieron 8 caracteres y 262 presentaron la letra en tercera posición. No había texto de referencia para esas 267 imágenes, por lo que se comprueba la estructura de salida y no la exactitud textual. En una comprobación preliminar con 2 fotos reales, ambas matrículas se leyeron correctamente; la muestra es demasiado pequeña para estimar precisión en el mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de dos modelos YOLO26s con entrada de 640 px, el consumo esperable es bajo (del orden de unos pocos GB como máximo) pero el dato no está publicado.
- GPU recomendadas: no disponible; el pipeline admite selección explícita de dispositivo (`--device cpu`), lo que sugiere ejecución viable en CPU.
- Ejecución en GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: PyTorch vía Ultralytics (`.pt`) y ONNX Runtime (`.onnx`); el repositorio incluye `plate_pipeline.py`, `example.py` y `requirements.txt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. No es posible construir una tabla comparativa con cifras verificadas de alternativas como otros detectores de matrículas iraníes o sistemas ANPR genéricos.

## Limitaciones y advertencias

- La entrada debe ser una imagen completa de vehículo o calle, no un recorte ajustado de la matrícula: el detector se entrenó con imágenes completas.
- Algunas letras tienen muy pocas muestras de entrenamiento en OCR; la letra `ث` no tiene ninguna muestra, por lo que la precisión en letras raras es incierta.
- Ruido intenso, ángulos extremos, reflejos y matrículas de colores especiales requieren más validación en condiciones reales.
- La validación extremo a extremo en imágenes reales se limita a 2 fotos, insuficiente para estimar el rendimiento en producción.
- El modelo está orientado exclusivamente a matrículas iraníes; no se documenta soporte para matrículas de otros países.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica como tal al ser un modelo de visión, pero existe riesgo de lectura errónea de caracteres (la confusión 3/2 es la más frecuente).
- Licencia AGPL-3.0: el uso comercial en código cerrado sin cumplir la AGPL puede requerir una Enterprise License de Ultralytics. Los datasets de entrenamiento tienen licencia CC BY 4.0 y deben atribuirse.
- Uso responsable: el autor advierte de cumplir las leyes locales de privacidad y vigilancia al desplegar sistemas ANPR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-ANPR-IranPlate
- Perfil del autor: https://huggingface.co/EXAiStudio
- Dataset del detector (Roboflow Universe, v4): https://universe.roboflow.com/ml-datasets/iranian-license-plates
- Dataset del OCR (Kaggle): https://www.kaggle.com/datasets/b3rl1n/license-plate-characters
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.

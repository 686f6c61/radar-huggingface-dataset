# Mithil-AI/platelite

## Resumen

PlateLite es un modelo de OCR especializado en matrículas indias, desarrollado por Mithil-AI (Mithil Maske) y publicado en Hugging Face bajo licencia Apache 2.0. Convierte en texto el recorte de una matrícula india, funcionando íntegramente en dispositivos móviles y de borde (edge) sin conexión a red. El modelo tiene 2.018.701 parámetros (unos 8,1 MB en FP32 y 2,7 MB en INT8) y fue entrenado sin ninguna fotografía real: todo el dataset es sintético, generado mediante un pipeline propio.

Es relevante porque demuestra que es viable obtener un lector de matrículas útil con datos 100 % sintéticos y un tamaño compatible con móviles (ONNX, TFLite/LiteRT y Core ML), algo poco habitual en OCR industrial, donde normalmente se depende de datasets anotados a mano. En su primera versión lee correctamente el 75 % de las matrículas reales completamente (80 de 106) y el 77 % cuando hay un 30 % de margen adicional.

La entrada es una imagen en escala de grises de 192 x 96 píxeles y la salida son hasta 12 caracteres codificados como 37 clases (vacío, 0-9, A-Z). Está pensado solo para recortes de matrícula, no para detección en fotos completas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de visión entrenada desde cero, sin pesos preentrenados; el autor no especifica la familia concreta) |
| Parámetros totales | 2.018.701 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto con salida fija de hasta 12 caracteres) |
| Tipos de cuantización | FP32 y INT8 |
| Idiomas soportados | en (matrículas indias, formato latino A-Z y 0-9) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (plate_fp32.onnx, plate_int8.onnx), TFLite/LiteRT (plate_fp32.tflite, plate_int8.tflite), Core ML (PlateLite.mlpackage), safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El autor no detalla la arquitectura interna en la información disponible más allá de que es un modelo de visión de 2,01 millones de parámetros entrenado desde cero, sin pesos preentrenados, para tareas de OCR de imagen a texto. La tarea se modela como una secuencia de hasta 12 posiciones con 37 clases cada una (clase 0 vacía, 0-9, A-Z), lo que sugiere un decodificador posicional sin mecanismo autoregresivo explícito.

El punto diferencial es el entrenamiento: el modelo se entrenó sin una sola fotografía real. Los datos provienen de un generador sintético de matrículas que produce matrículas de una y dos líneas, vistas frontales o ligeramente en perspectiva, en seis colores (blanco, amarillo, negro, verde, rojo y azul), incluyendo series estatales (`MH12AB1234`), BH series, comerciales, EV, temporales, militares y vintage. La evaluación se realizó sobre 106 matrículas indias reales excluidas del entrenamiento, con reglas y etiquetas fijadas antes de ejecutar ningún modelo.

## Capacidades

- Reconocimiento óptico de matrículas indias tanto de una línea como de dos líneas, en visión frontal o ligeramente lateral.
- Cobertura de seis fondos de color: blanco, amarillo, negro, verde, rojo y azul, incluidas letras de bloque pintadas a mano.
- Formatos de matrícula: serie estatal, BH, comercial, EV, temporal, militar y vintage.
- Salida de hasta 12 caracteres con puntuación de confianza y filtrado por reglas de formato indias en el lector Python incluido.
- Ejecución offline en el dispositivo en ONNX Runtime, LiteRT/TFLite (Android) y Core ML (iOS 15 o superior).
- Placa de identidad y entrada únicas: imagen de un solo canal en gris de 192 x 96, salida float32 1 x 12 x 37.
- No soporta detección de matrículas en fotos completas; requiere un recorte previo o un detector (el autor recomienda su propio detector YOLOv8).

## Casos de uso

- Control de acceso en parkings privados: el modelo lee el recorte de matrícula entregado por una cámara de entrada y devuelve el número con confianza; sirve para registro y verificación asistida, no para decisiones automáticas de tráfico.
- Comprobación de matrículas en apps móviles sin conexión: la versión LN Lzo1ZZI6VO (2,7 MB) cabe en un móvil Android o iOS y permite verificar datos de vehículos en campos sin red.
- Herramienta de inventario y auditoría de flotas: el modelo procesa el recorte de cada matrícula en lotes offline para conciliar listados internos con fotos tomadas en la calle.
- Módulo de OCR en pipelines de peaje o aparcamiento rural, donde la inferencia en el dispositivo a 18 ms por matrícula (dos hilos en un portátil) evita depender de la nube.
- Extracción de texto en datasets de investigación: al emitir 12 posiciones con 37 clases, se pueden aplicar reglas de formato indias para filtrar lecturas inválidas en estudios de movilidad.
- Annotación asistida de imágenes: la salida de confianza se puede usar para preetiquetar matrículas que luego revisa un humano, reduciendo el coste de anotación en proyectos propios.
- Verificación de documentos en venta de vehículos de segunda mano: la app móvil lee la matrícula de la foto y comprueba su estructura de serie estatal o BH antes de mostrar el resultado.

## Benchmarks y rendimiento

Evaluación sobre 106 matrículas indias reales, no usadas en entrenamiento. Una matrícula cuenta como correcta solo si todos los caracteres son correctos.

| Placas | Totalmente correctas |
|---|---|
| Todas, recorte ajustado | 80 de 106 (75 %) |
| Una línea | 51 de 66 (77 %) |
| Dos líneas | 29 de 40 (73 %) |
| Blancas | 34 de 43 (79 %) |
| Amarillas | 41 de 55 (75 %) |
| Todas, 30 % de margen por lado | 82 de 106 (77 %) |
| Todas, 50 % de margen por lado | 65 de 106 (61 %) |

Con confianza ≥ 0,9 respondió 70 de 106 y falló 3. El modelo ONNX comprimido (INT8) acertó 78 de 106.

Comparativa con otros lectores abiertos, sin ajuste fino, sobre las mismas 106 placas (la letra O y el dígito 0 se consideran iguales para todos):

| Lector | Recorte ajustado | 30 % de margen | Tamaño | Tiempo por placa |
|---|---|---|---|---|
| PlateLite | 80 | 82 | 8,1 MB | 18 ms |
| RapidOCR (PP-OCRv6 small) | 64 | 63 | 31,7 MB | 439 ms |
| fast-plate-ocr XS v2 | 39 | 14 | 3,3 MB | 3 ms |
| fast-plate-ocr S v2 | 24 | 17 | 5,3 MB | 24 ms |
| EasyOCR | 17 | 15 | 98,3 MB | no medido |

Tiempos medidos con dos hilos en un procesador de portátil. El autor advierte de que la comparativa favorece a PlateLite por estar construido específicamente para matrículas indias.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 8,1 MB en FP32 y 2,7 MB en INT8; la memoria de ejecución es del orden de decenas de MB, apta para CPU.
- GPUs: no requiere GPU. Puede ejecutarse en CPU de móvil, portátil o servidor; en entornos con GPU, ONNX Runtime soporta aceleración, pero no se publican cifras.
- Cabe en cualquier GPU de consumo y en microcontroladores; los tamaños de 2,6-2,7 MB en INT8 están diseñados para móviles Android y iOS.
- Despliegue: ONNX Runtime (`plate_fp32.onnx`, `plate_int8.onnx`) con el lector Python `plate_reader.py`, LiteRT/TFLite en Android, Core ML en iOS 15+ y PyTorch con el código del repositorio de GitHub para entrenamiento.
- Latencia: 18 ms por placa en ONNX FP32 con dos hilos en CPU de portátil; 3-24 ms para los modelos fast-plate-ocr de referencia. No se ha medido la velocidad en móviles reales.
- Advertencia de despliegue: el archivo de Core ML se convirtió pero no se ha ejecutado en un dispositivo Apple.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Enfoque | Licencia | Rendimiento (106 placas indias) |
|---|---|---|---|---|---|
| PlateLite | 2.018.701 | 8,1 MB / 2,7 MB INT8 | OCR de matrículas indias, entrenado 100 % con datos sintéticos | Apache 2.0 | 80/106 |
| fast-plate-ocr XS v2 | no disponible | 3,3 MB | OCR de matrículas multitud de países | no disponible | 39/106 |
| fast-plate-ocr S v2 | no disponible | 5,3 MB | OCR de matrículas multitud de países | no disponible | 24/106 |
| RapidOCR (PP-OCRv6 small) | no disponible | 31,7 MB | OCR general | no disponible | 64/106 |
| EasyOCR | no disponible | 98,3 MB | OCR general multilingüe | no disponible | 17/106 |

## Limitaciones y advertencias

- El autor indica explícitamente: primera versión, no usar de forma autónoma para multas, control de acceso ni decisiones en las que un número erróneo cause daño.
- El conjunto de test es pequeño (106 placas); el intervalo de confianza al 95 % es 67-83 %. Se excluyeron las placas ilegibles a ojo y el mismo test se usó para elegir el modelo frente a un candidato anterior, por lo que la cifra puede estar ligeramente sesgada al alza.
- Puntos débiles conocidos: letras muy inclinadas o decorativas, texto y logotipos adicionales en la placa, confusiones B/8 y placas de dos líneas pequeñas o borrosas.
- Formatos poco evaluados: negro, verde, rojo, azul, militar y temporal.
- No soporta: letras curvas, escrituras regionales, fotos giradas o boca abajo y matrículas de otros países.
- No hace detección: requiere un recorte de la matrícula; debe combinarse con un detector como yolov8-license-plate-detector.
- El margen alrededor de la placa degrada el rendimiento (baja al 61 % con un 50 % de margen).
- Privacidad: un número de matrícula puede identificar personas; cumplir la normativa local y compartir solo fotos con permiso.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias de precisión y de privacidad deben tenerse en cuenta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mithil-AI/platelite
- Código, generador y scripts de entrenamiento: https://github.com/mithilai/PlateLite
- Informe técnico (Zenodo): https://doi.org/10.5281/zenodo.25728819
- Artículo del autor: https://medium.com/@mithilmaske/i-built-a-license-plate-reader-with-zero-real-training-photos-202eac212386
- DOI del modelo en Hugging Face: https://doi.org/10.57967/hf/12878
- Detector recomendado: https://huggingface.co/Mithil-AI/yolov8-license-plate-detector

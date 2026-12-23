# berkimren/goat-behavior-intensive-farm-yolo26s-640-v1

## Resumen

`goat-behavior-intensive-farm-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, en su variante S (small), entrenado a 640 px para identificar cuatro comportamientos de ganado caprino en explotaciones intensivas: tumbado (lying), de pie (standing), comiendo (eating) y bebiendo (drinking). Lo publica el usuario de Hugging Face `berkimren` y se distribuye bajo licencia AGPL-3.0, con pesos en formato PyTorch (`best.pt`) y una API de inferencia gestionada por la librería `ultralytics`.

El modelo parte de pesos preentrenados en COCO y se ha ajustado durante un máximo de 100 épocas en una única GPU sobre el conjunto `berkimren/goat-behavior-intensive-farm-yolo` (1.236 imágenes de cámara cenital y 10.660 cajas anotadas). Su relevancia práctica está en la monitorización automática del bienestar animal: permite clasificar la actividad del rebaño a partir de vídeo de techo sin sensores adicionales, con un rendimiento declarado de 89,2 % de mAP@50 y 65,0 % de mAP@50-95.

No se trata de un modelo de lenguaje ni de un modelo multimodal generativo: es un detector de objetos de propósito específico, con clases cerradas y sin capacidades de texto, razonamiento o tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO26, variante small), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en `best.pt`; no se documentan variantes ONNX, TensorRT o INT8) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con `ultralytics.YOLO` |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 en variante S, es decir, un modelo de detección de una sola etapa con backbone y cabeza convolucionales, entrenado para resolver cajas delimitadoras sobre cuatro clases. La resolución de entrada durante el entrenamiento y la inferencia es de 640 px. El autor indica que el ajuste parte de pesos preentrenados en COCO y se ejecuta durante hasta 100 épocas en una sola GPU, en la plataforma EVREN.

El conjunto de datos contiene 1.236 imágenes capturadas con cámara cenital en naves de ganado caprino intensivo, con 10.660 cajas etiquetadas: 5.140 de `lying`, 3.302 de `standing`, 2.093 de `eating` y 125 de `drinking`. Se mantuvo la partición original del dataset (866 / 241 / 129) tras eliminar 11 copias idénticas byte a byte, y los nombres de clase originales (LYN, STA, EAT, DRI) se expandieron a etiquetas legibles. El desbalance de clases es severo: `drinking` representa aproximadamente el 1,2 % de las cajas, lo que explica su rendimiento mucho menor. No se documentan técnicas de aumento de datos, funciones de pérdida modificadas ni procesos de destilación o cuantización.

## Capacidades

- Detección de objetos en imagen con cajas delimitadoras y etiqueta de clase para cuatro comportamientos caprinos: `lying`, `standing`, `eating` y `drinking`.
- Inferencia sobre imágenes individuales mediante `model.predict("image.jpg", imgsz=640)`, con visualización de resultados incluida en la librería.
- Procesamiento de fotogramas de vídeo si se aplica secuencialmente sobre extracciones de cámara cenital, aunque el modelo no incorpora seguimiento temporal (tracking) propio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni otras modalidades.
- No incluye segmentación de instancias ni estimación de pose; únicamente detección con cajas.

## Casos de uso

- Monitorización del bienestar animal en naves intensivas: el modelo clasifica el tiempo dedicado a tumbado, de pie, comiendo y bebiendo a partir de cámaras cenitales, lo que permite construir indicadores de actividad y detectar cambios de patrón compatibles con estrés térmico, problemas digestivos o falta de acceso al agua. Su mAP@50 del 89,2 % es adecuado para agregados por lote más que para decisiones individuales.
- Auditoría automatizada de uso de comederos y bebederos: las clases `eating` (98,4 % de AP@50) y `drinking` (63,0 % de AP@50) permiten estimar la presión sobre cada punto de alimento y agua. Para `drinking` conviene tratar la salida como señal agregada y no como conteo fiable por individuo dado el bajo AP.
- Detección de animales inactivos o postrados: la clase `lying` alcanza un AP@50 del 98,7 %, por lo que un umbral sobre el porcentaje de animales tumbados en una franja horaria sirve para alertar de posibles episodios de enfermedad o hacinamiento.
- Investigación en etología y producción animal: el modelo sirve como línea base reproducible para comparar con arquitecturas posteriores o para reentrenar con datos propios, ya que el dataset de origen está disponible bajo CC BY 4.0.
- Integración en sistemas de visión en el borde (edge): al ser un YOLO26S a 640 px, el modelo es desplegable en GPUs de gama media o en dispositivos embebidos con aceleración, lo que facilita la inferencia local en la propia explotación sin enviar vídeo a la nube.
- Etiquetado asistido y control de calidad de anotaciones: el modelo puede preanotar nuevas imágenes de granja para acelerar el etiquetado humano, revisando manualmente las detecciones de `drinking`, que son las menos fiables.
- Cuadros de mando de producción: agregando detecciones por franja horaria se obtienen series temporales de actividad del rebaño que alimentan informes de explotación y comparativas entre lotes o naves.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), evaluados sobre el conjunto de validación de `berkimren/goat-behavior-intensive-farm-yolo`:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,8922 |
| box mAP@50-95 | 0,64981 |
| Precision | 90,6 % |
| Recall | 89,9 % |

Desglose por clase declarado en la model card:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| lying | 98,7 % | 97,4 % | 98,9 % |
| eating | 98,4 % | 98,0 % | 96,2 % |
| standing | 96,9 % | 93,4 % | 96,7 % |
| drinking | 63,0 % | 73,7 % | 68,0 % |

No se han publicado en la información disponible resultados comparativos frente a otros detectores (por ejemplo, YOLOv8, YOLO11 o RT-DETR) sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa para un detector YOLO de variante S a 640 px en precisión FP32/FP16, el consumo típico se sitúa en el rango de 1 a 3 GB, pero el autor no publica mediciones.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizó en una única GPU sin identificar el modelo.
- Compatibilidad con GPU de consumo: por el tamaño de la variante S y la resolución de 640 px, es esperable que quepa en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, aunque no hay datos de latencia publicados que lo confirmen.
- Opciones de despliegue: la vía documentada es la librería `ultralytics` con `YOLO(...)` sobre el archivo `best.pt`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables (otras variantes de YOLO26, YOLOv8, YOLO11 o RT-DETR) evaluados sobre el mismo dataset de comportamiento caprino. La comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento en el dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goat-behavior-intensive-farm-yolo26s-640-v1 | no disponible | no aplica | mAP@50 0,8922; mAP@50-95 0,64981 | AGPL-3.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Clase `drinking` muy poco representada (125 cajas de 10.660, en torno al 1,2 %): su AP@50 del 63,0 % y su recall del 68,0 % implican una tasa alta de falsos negativos. No es fiable para conteos individuales de animales bebiendo.
- Sesgo de dominio: el modelo se entrenó exclusivamente con imágenes de cámara cenital de granjas intensivas. Es previsible una degradación notable con otras perspectivas, iluminaciones, razas, densidades de rebaño o condiciones de estabulación distintas a las del conjunto de entrenamiento.
- Riesgo de falsos positivos y negativos en escenas con oclusiones, animales agrupados o mala iluminación; no se han publicado métricas de error específicas en esos escenarios.
- Sin capacidades de texto ni multilingües: no debe esperarse ningún comportamiento fuera de la detección de las cuatro clases.
- Restricción de licencia: los pesos se distribuyen bajo AGPL-3.0 por haberse producido con Ultralytics YOLO. El uso comercial requiere una licencia Enterprise de Ultralytics; la AGPL-3.0 impone obligaciones de liberación de código en despliegues en red.
- Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores del dataset (Méndez Reyes, Calvet y Costantino, 2026) si se usa el modelo o se derivan obras.
- Las métricas publicadas son declaradas por el autor con `verified: false`; no han sido auditadas de forma independiente.
- Repositorio sin descargas ni likes en el momento de la consulta y tamaño de repo de 0,0 GB en la ficha, lo que sugiere un artefacto recién publicado y sin validación comunitaria.
- No se documentan limitaciones específicas de calibración de confianza ni umbrales recomendados; el ajuste del umbral de confianza queda a criterio del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/goat-behavior-intensive-farm-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/goat-behavior-intensive-farm-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.22687063
- Página del modelo en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/entansif-keci-ciftliginde-davranis-tespiti-ya-yolo26s
- Librería Ultralytics: no disponible como enlace en la información proporcionada

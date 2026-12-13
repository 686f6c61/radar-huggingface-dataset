# KSAISARAN270702/dlp-week10-mosquito-yolo11m

## Resumen

El modelo `dlp-week10-mosquito-yolo11m` es un detector de objetos YOLO11m afinado por el usuario KSAISARAN270702 para la competición DLP 26T3 Week 10 de Kaggle, centrada en la clasificación y localización de mosquitos en imágenes. El checkpoint predice una única caja delimitadora y una de seis clases de mosquito por imagen, lo que lo convierte en una herramienta específica para tareas de identificación taxonómica automatizada en el ámbito de la entomología y la salud pública.

El modelo parte de los pesos preentrenados `yolo11m.pt` de Ultralytics y se entrena sobre un conjunto de 6.599 imágenes de entrenamiento y 900 de validación, con un split estratificado y sobremuestreo de las clases raras. La entrada se estandariza a 640 píxeles y se emplea la semilla 42 para garantizar la reproducibilidad. Se excluye una anotación malformada durante el preprocesado.

Su relevancia es acotada: se trata de un modelo de competición, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta útil como referencia para pipelines de detección de mosquitos vectores, pero no está pensado como un modelo de propósito general ni cuenta con documentación de benchmarks publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (detector de objetos de una etapa, Ultralytics) |
| Parametros totales | no disponible (variante "m" de YOLO11; el autor no publica el conteo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (solo se distribuye el checkpoint `mosquito_best.pt`) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), compatible con Ultralytics 8.4.231 |

## Arquitectura y entrenamiento

El modelo es un YOLO11m, la variante mediana de la familia YOLO11 de Ultralytics, una arquitectura de detección de objetos de una sola etapa basada en una red troncal convolucional con conexiones de agregación de características y cabezas de detección ancladas libres. El autor no documenta innovaciones adicionales sobre la arquitectura base.

El entrenamiento parte de los pesos `yolo11m.pt` y utiliza un split estratificado de 6.599 imágenes de entrenamiento y 900 de validación, con sobremuestreo de las clases raras únicamente en el conjunto de entrenamiento. Se excluye una anotación de caja delimitadora malformada. La entrada se fija a 640 píxeles y se emplea la semilla 42. No se especifican el número de épocas, la función de pérdida, el optimizador ni si hubo aumento de datos más allá del sobremuestreo. No hay información sobre RLHF, DPO ni técnicas de razonamiento, al no ser aplicables a un detector visual.

## Capacidades

- Detección de objetos: predice una caja delimitadora normalizada (x-centro, y-centro, ancho, alto) por imagen.
- Clasificación en seis clases de mosquito: `aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta` y `japonicus/koreicus`.
- Inferencia con `max_det=1`, es decir, el modelo está configurado para devolver una única detección por imagen en el flujo de evaluación de la competición.
- Umbral de confianza ajustable (el ejemplo de la model card usa `conf=0.001`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades más allá de la detección visual.

## Casos de uso

- Monitorización entomológica automatizada: el modelo puede procesar trampas de mosquitos fotografías para identificar la especie dominante, lo que permite a los equipos de salud pública priorizar intervenciones según la presencia de vectores como `aegypti` o `anopheles`.
- Vigilancia de especies invasoras: la detección de `albopictus` o `japonicus/koreicus` en imágenes de trampas permite alertar de forma temprana sobre la expansión de especies exóticas en nuevas regiones.
- Clasificación en estudios de biodiversidad: investigadores pueden usar el checkpoint para etiquetar grandes volúmenes de imágenes de capturas y estimar la composición de especies en un hábitat concreto.
- Control de calidad en laboratorio: el modelo sirve como preetiquetador para que un entomólogo revise y corrija las detecciones, reduciendo el tiempo de anotación manual en flujos de curaduría de datasets.
- Educación y divulgación: integrado en una aplicación sencilla, permite a ciudadanos o estudiantes subir una foto y obtener una identificación preliminar de la especie de mosquito, siempre con la advertencia de que no sustituye la validación experta.
- Evaluación comparativa de detectores: al estar entrenado sobre un split reproducible (semilla 42, 6.599/900 imágenes), sirve como línea base para comparar variantes de YOLO u otras arquitecturas en la misma tarea.
- Prototipado de sistemas de alerta temprana: combinado con cámaras trampa y un pipeline de inferencia por lotes, el modelo puede generar series temporales de detecciones por especie para estudios de estacionalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de validación (mAP, precisión, recall) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un YOLO11m a 640 px en FP32 se sitúa típicamente en el rango de 1-2 GB, pero el autor no lo confirma.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de la variante "m", cabría esperar funcionamiento en GPUs consumer, pero no se documenta.
- Compatibilidad con GPU consumer: no confirmada por el autor.
- Opciones de despliegue: el autor solo documenta inferencia mediante `ultralytics==8.4.231` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un detector visual de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dlp-week10-mosquito-yolo11m` (este) | YOLO11m | Detección de 6 clases de mosquito | Imagen 640 px | no disponible | Hugging Face, 0 descargas |
| YOLO11m preentrenado (Ultralytics) | YOLO11m | Detección genérica COCO | Imagen 640 px | AGPL-3.0 (según Ultralytics) | Pública y ampliamente usada |
| YOLOv8m (Ultralytics) | YOLOv8m | Detección genérica COCO | Imagen 640 px | AGPL-3.0 (según Ultralytics) | Pública y ampliamente usada |

No se dispone de información sobre otros detectores específicos de mosquitos con los que comparar directamente. La comparativa se limita a la arquitectura base y a la variante previa de la familia YOLO.

## Limitaciones y advertencias

- Modelo de competición: entrenado para una tarea muy concreta (una caja y una clase por imagen) y sin documentación de robustez fuera del dominio de las imágenes de la competición.
- Sin licencia declarada: no se especifica el régimen de uso comercial ni las condiciones de redistribución, lo que impide asumir permiso para producción.
- Sin métricas publicadas: no hay mAP, precisión ni recall, por lo que no es posible evaluar su calidad objetiva.
- Riesgo de sesgo: el sobremuestreo de clases raras en entrenamiento puede inflar la sensibilidad hacia esas clases y desequilibrar las predicciones en poblaciones reales.
- Riesgo de alucinación: como todo detector, puede producir cajas y etiquetas con alta confianza sobre imágenes sin mosquitos o de especies no representadas.
- Configuración de inferencia restrictiva: el flujo de evaluación usa `max_det=1` y `conf=0.001`, lo que puede generar detecciones espurias si se reutiliza tal cual en otros contextos.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe evaluarse como tal.
- Dependencia de versión: requiere `ultralytics==8.4.231`; otras versiones pueden cambiar el comportamiento de carga o inferencia.
- Repositorio vacío en tamaño (0.0 GB reportado): conviene verificar la integridad del checkpoint antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KSAISARAN270702/dlp-week10-mosquito-yolo11m
- Competición de Kaggle: https://www.kaggle.com/competitions/dlp-26-t-3-week-10-assignment
- Repositorio de Ultralytics (YOLO11): https://github.com/ultralytics/ultralytics
- Documentación de Ultralytics: https://docs.ultralytics.com/

# berkimren/salmon-head-melanin-spots-yolo26s-seg-640-v1

## Resumen

Salmon-head-melanin-spots-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, entrenado por berkimren para detectar y segmentar manchas de melanina en cabezas de salmón atlántico (Salmo salar). Resuelve una tarea concreta de fenotipado en acuicultura: cuantificar automáticamente la pigmentación de la cabeza del salmón a partir de imágenes, lo que permite evaluar el estado o la calidad de los peces de forma objetiva y escalable.

El modelo se entrena desde pesos preentrenados en COCO a una resolución de 640 px durante hasta 100 épocas en una única GPU, sobre un dataset de 998 imágenes de 1080x1080 px con 45.902 polígonos de una sola clase ("melanin spot"). Es relevante porque ofrece una línea base reproducible y ligera (variante "s" de YOLO26-SEG) para una aplicación de visión por computador de nicho, con métricas de caja (box mAP@50 de 0,942) y de máscara (mask mAP@50 de 0,825) publicadas por el autor.

Al ser un modelo de segmentación de una única clase y entrenado para un dominio muy específico, su uso se limita al análisis de imágenes de cabezas de salmón; no es un modelo de propósito general ni soporta texto, código o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), red de segmentación de instancias de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión; idiomas no disponibles) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (formato Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de segmentación de instancias de una sola etapa pensada para detección y segmentación en tiempo real. Se parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 épocas en una sola GPU, según indica el autor. La salida incluye tanto cajas delimitadoras como máscaras por instancia para la clase única "melanin spot".

Los datos de entrenamiento provienen del dataset berkimren/salmon-head-melanin-spots-yoloseg (CC BY 4.0, DOI 10.5281/zenodo.21373695), con 998 imágenes de 1080x1080 px y 45.902 polígonos. Las imágenes derivan de 416 fotos: 291 fotos de entrenamiento aparecen en tres versiones aumentadas generadas por la fuente. Se mantiene la partición original (873 / 83 / 42); ninguna foto aparece en dos particiones, aunque el lado izquierdo y derecho de un mismo pez sí pueden. El contraste se estiró automáticamente por la fuente y 830 manchas anotadas como cajas en el origen se convirtieron en polígonos de cuatro puntos. El entrenamiento se realizó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias de una única clase: detecta y segmenta manchas de melanina en cabezas de salmón atlántico.
- Salida dual: cajas delimitadoras y máscaras por instancia.
- Inferencia sobre imágenes a 640 px de resolución de entrada.
- Modelo de visión puro: no soporta texto, código, matemáticas, audio ni razonamiento multi-paso.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multilingüe ni multimodal en el sentido de texto-imagen; solo procesa imagen.

## Casos de uso

- Fenotipado automatizado en acuicultura: contar y medir manchas de melanina en cabezas de salmón para caracterizar la pigmentación de forma objetiva, sustituyendo el conteo manual y reduciendo la variabilidad entre observadores.
- Control de calidad en planta de procesado: analizar imágenes de cabezas de salmón en la línea de producción para clasificar o registrar la pigmentación de cada pez, integrándolo en un pipeline de visión con la API de Ultralytics.
- Investigación genética y selección: usar las máscaras y el número de manchas como rasgo fenotípico cuantitativo en estudios de heredabilidad o selección de líneas de salmón.
- Monitorización de bienestar o salud: registrar cambios en la pigmentación de la cabeza a lo largo del tiempo como posible indicador de estrés o condición fisiológica, comparando conteos por individuo.
- Etiquetado asistido: emplear el modelo para preanotar manchas en nuevas imágenes y acelerar la creación de datasets ampliados, dado su mAP@50 de caja del 94,2 %.
- Docencia y prototipado: servir como línea base reproducible (variante "s", 640 px, una GPU) para experimentos de segmentación de instancias en dominios de biología marina.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el dataset de segmentación de manchas de melanina (1 clase):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 94,2 % | 82,5 % |
| mAP@50-95 | 68,7 % | 38,6 % |
| Precision | 88,8 % | 84,5 % |
| Recall | 88,7 % | 75,5 % |

Resultados por clase (box):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| melanin spot | 94,2 % | 88,8 % | 88,7 % |

Los valores de mAP@50 (0,94223) y mAP@50-95 (0,68671) de caja coinciden con los declarados en el model-index. No se han publicado resultados de benchmarks frente a modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de la variante "s" y la resolución de 640 px, es un modelo ligero apto para GPU de gama media, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una única GPU en la plataforma EVREN.
- Cabe en GPU de consumo: previsiblemente sí, al tratarse de una variante "s" de YOLO26-SEG, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: librería Ultralytics (Python) mediante `YOLO(...)` y `model.predict("image.jpg", imgsz=640)`; el formato de pesos es `best.pt`. No se documentan exportaciones a otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, el propio autor indica que parte de pesos preentrenados en COCO de YOLO26-SEG, pero no se ofrecen métricas de otros modelos para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salmon-head-melanin-spots-yolo26s-seg-640-v1 | no disponible | no aplica | box mAP@50 0,942; mask mAP@50 0,825 | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics, según advierte el propio autor.
- Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores del dataset (Laique, T., 2026, DOI 10.5281/zenodo.21373695).
- Modelo de una única clase y dominio muy restringido (manchas de melanina en cabezas de salmón atlántico); no generaliza a otras especies, regiones corporales o tareas.
- Riesgo de alucinación o falsos positivos/negativos en condiciones de imagen distintas a las de entrenamiento (iluminación, contraste, resolución); el contraste de las imágenes de origen se estiró automáticamente, lo que puede afectar a la transferencia.
- Posible fuga entre particiones a nivel de pez: aunque ninguna foto aparece en dos particiones, el lado izquierdo y derecho de un mismo pez sí pueden, lo que puede inflar ligeramente las métricas.
- Métricas no verificadas: el model-index marca los resultados como `verified: false`.
- No apto para tareas de texto, código, razonamiento o multimodalidad; es exclusivamente un modelo de segmentación de imágenes.
- No se documentan cuantizaciones, latencias ni requisitos de hardware, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/salmon-head-melanin-spots-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/salmon-head-melanin-spots-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.21373695
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/atlantik-somonu-basinda-melanin-lekesi-bolutl-yolo26s-seg

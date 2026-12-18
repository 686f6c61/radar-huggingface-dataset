# keeganyip/YOLOwallsegmenter

## Resumen

YOLOwallsegmenter es un modelo de segmentación de instancias basado en Ultralytics YOLOv8n-seg, convertido del checkpoint original `.pt` a formato `safetensors` por el usuario keeganyip. Su tarea es segmentar elementos estructurales (muros, refugios antiaéreos y columnas) en planos de ingeniería estructural de vivienda pública de Singapur (HDB). Es un modelo de nicho, de muy pequeño tamaño (3,27 millones de parámetros), entrenado específicamente sobre recortes de planos renderizados a 300 dpi.

La relevancia de esta ficha es doble: por un lado, documenta una conversión reproducible de un checkpoint YOLOv8 a `safetensors` con verificación tensor a tensor; por otro, sirve como ejemplo de modelo especializado de visión por computador listo para integrarse en pipelines de digitalización de planos. No es un modelo de propósito general ni un LLM: es un segmentador de imágenes con tres clases.

El modelo se publica bajo licencia AGPL-3.0, heredada de Ultralytics, y no ha sido reentrenado ni modificado respecto al checkpoint original. El repositorio incluye únicamente los pesos en `safetensors`, un `config.yaml` y un fichero `SHA256SUMS`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n-seg (Ultralytics), red convolucional de detección y segmentación de instancias |
| Parametros totales | 3.275.305 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; pesos almacenados en float32 (original en fp16) |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (417 tensores) + config.yaml |
| Tamano del repo | 0.0 GB (fichero de pesos de aproximadamente 13 MB) |
| Resolucion de entrenamiento | imgsz 1280, recortes de hasta 2000 x 2000 px a 300 dpi |
| Clases | 0 Wall, 1 BombShelter, 2 Column |

## Arquitectura y entrenamiento

El modelo es un YOLOv8n-seg, la variante "nano" de la familia YOLOv8 de Ultralytics para segmentación de instancias. Se trata de una red convolucional de una sola etapa que predice simultáneamente cajas delimitadoras, máscaras de instancia y clases. Con 3,27 millones de parámetros, es la variante más ligera de la familia YOLOv8-seg.

El entrenamiento se realizó a `imgsz` 1280 sobre planos estructurales procedentes de dos contratos de vivienda (BMRC36 y Yishun), con recortes de hasta 2000 x 2000 px extraídos de hojas renderizadas a 300 dpi. No se dispone de información sobre el número de épocas, el volumen total de imágenes, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o ajuste fino adicional. El autor indica explícitamente que la conversión a `safetensors` no implicó reentrenamiento: los tensores son idénticos a los del checkpoint original (guardado en fp16) y se almacenan en float32, lo que duplica el tamaño del fichero (13 MB frente a 7 MB) sin alterar los valores.

La verificación de la conversión consistió en comprobar que los 417 tensores cargan con `strict=True` y que la pasada forward sobre una entrada aleatoria produce una diferencia máxima de 0.0 respecto al checkpoint original.

## Capacidades

- Segmentación de instancias en imágenes de planos estructurales, con tres clases: muro (Wall), refugio antiaéreo (BombShelter) y columna (Column).
- Detección de cajas delimitadoras y máscaras por instancia, propias de la arquitectura YOLOv8-seg.
- Inferencia a resolución 1280 px, escala para la que fue entrenado.
- Carga mediante la librería Ultralytics (`YOLO`) a partir de `config.yaml` y `model.safetensors`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Digitalización de planos de ingeniería estructural: el modelo segmenta muros, columnas y refugios en hojas renderizadas a 300 dpi, permitiendo extraer geometría vectorial o métricas de superficie a partir de las máscaras predichas. Es adecuado porque fue entrenado específicamente sobre ese tipo de planos y a esa escala.
- Control de calidad documental en estudios de arquitectura e ingeniería: comparar los elementos segmentados por el modelo con los planos de diseño para detectar omisiones o discrepancias antes de la construcción.
- Estimación de cómputos y presupuestos: a partir de las máscaras de muros y columnas se pueden calcular superficies y volúmenes aproximados para presupuestar materiales.
- Indexación y búsqueda de planos: generar metadatos automáticos (presencia de columnas, muros, refugios) sobre un archivo histórico de planos para facilitar búsquedas y clasificación.
- Automatización de flujos BIM: integrar las máscaras segmentadas como paso previo a la reconstrucción de modelos BIM o CAD a partir de planos en papel o PDF.
- Procesamiento por lotes en pipelines de visión: al ser un modelo de 3,27 M de parámetros y 13 MB, puede ejecutarse en CPU o en GPU de gama baja para procesar grandes volúmenes de recortes de planos sin requerir hardware especializado.
- Prototipado de asistentes de revisión de planos: usar el modelo como componente de un sistema mayor que señale automáticamente elementos estructurales en una interfaz de revisión.

## Benchmarks y rendimiento

El autor reporta el rendimiento del checkpoint original sobre 7 hojas de test reservadas:

| Metrica | Valor |
|---|---|
| mask mAP50 | 0.89 |
| Recall | 0.84 |
| Precision | 0.96 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros segmentadores) en la información disponible. El conjunto de test es pequeño (7 hojas), por lo que estas cifras deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,27 M de parámetros y pesos en float32 (13 MB), el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, etc.) y en CPU.
- Opciones de despliegue: Ultralytics (`YOLO`), exportación a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; también es posible cargar los tensores directamente con `safetensors` y `torch`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOwallsegmenter (YOLOv8n-seg) | 3,27 M | imgsz 1280 | mask mAP50 0.89 (7 hojas) | AGPL-3.0 | Hugging Face |
| YOLOv8n-seg (Ultralytics, general) | ~3,3 M | configurable | no disponible en la información | AGPL-3.0 | Ultralytics |
| YOLOv8s-seg (Ultralytics) | ~11,8 M | configurable | no disponible en la información | AGPL-3.0 | Ultralytics |
| YOLOv8m-seg (Ultralytics) | ~27,2 M | configurable | no disponible en la información | AGPL-3.0 | Ultralytics |

La comparativa se limita a variantes de la misma familia YOLOv8-seg, ya que no se dispone de datos de otros segmentadores especializados en planos estructurales. El modelo aquí documentado es una conversión de YOLOv8n-seg afinada para un dominio concreto (planos HDB), por lo que su rendimiento en ese dominio no es directamente comparable con el de los modelos generales de Ultralytics.

## Limitaciones y advertencias

- Modelo de nicho: entrenado para un único tipo de plano (HDB estructural de Singapur, contratos BMRC36 y Yishun); no es un modelo general y su rendimiento fuera de ese dominio es desconocido.
- Conjunto de test muy pequeño (7 hojas), por lo que las métricas reportadas tienen alta incertidumbre estadística.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios puede requerir revisión legal, ya que obliga a liberar el código fuente de las obras derivadas que se distribuyan o se ofrezcan como servicio en red.
- Conversión no oficial: no está afiliada a Ultralytics; el autor advierte de que se trata de una conversión de terceros.
- Riesgo de alucinación visual: como todo segmentador, puede producir máscaras espurias o falsos positivos en planos con estilos gráficos diferentes a los de entrenamiento.
- No incluye el checkpoint original `.pt`, los datos de entrenamiento ni los argumentos de entrenamiento, lo que limita la reproducibilidad completa del ajuste.
- No se proporcionan datos sobre sesgos, idiomas ni comportamiento fuera de la resolución de entrenamiento (imgsz 1280).

## Enlaces

- Hugging Face: https://huggingface.co/keeganyip/YOLOwallsegmenter
- Ultralytics YOLOv8 (documentación): https://docs.ultralytics.com/models/yolov8/
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html

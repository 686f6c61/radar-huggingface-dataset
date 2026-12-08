# inference4j/dfine-medium-coco

## Resumen

D-FINE Medium (COCO) — ONNX es la exportación al formato ONNX del detector de objetos D-FINE en su variante media, entrenado sobre el conjunto COCO 2017 con 80 clases. D-FINE (Redefine Bounding Box Regression for DETR-based Object Detection) es un detector basado en arquitectura transformer de la familia DETR, desarrollado por el grupo de investigación de la USTC (Peng et al.), que redefine la regresión de cajas delimitadoras para mejorar la precisión y la eficiencia de los detectores DETR. Esta ficha concreta corresponde a un espejo publicado por inference4j, una biblioteca de inferencia en Java, que copia sin modificaciones los ficheros del repositorio de onnx-community.

El modelo resuelve la tarea de detección de objetos en imágenes RGB, devolviendo hasta 300 detecciones con sus clases, puntuaciones y cajas delimitadoras normalizadas. Su relevancia actual radica en dos factores: por un lado, alcanza un COCO AP de 52.3 en val2017 según los autores originales, un rendimiento competitivo dentro de la familia DETR; por otro, su licencia Apache-2.0 lo convierte en una alternativa permisiva y no copyleft frente a modelos YOLOv8 y YOLO26, que se distribuyen bajo AGPL.

El repositorio ocupa aproximadamente 0.1 GB y se distribuye exclusivamente en formato ONNX, lo que facilita su despliegue en entornos Java mediante inference4j y en otros runtimes compatibles con ONNX Runtime. No se dispone de información sobre el número exacto de parámetros ni sobre los idiomas soportados, ya que se trata de un modelo de visión por computador y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE Medium (detector de objetos transformer, familia DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica; tarea de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Entrada | `pixel_values`: `[batch, 3, 640, 640]`, RGB, normalizado 0-1, redimensionado bilineal sin letterbox |
| Salida | `logits`: `[batch, 300, 80]` (logits crudos, aplicar sigmoid) y `pred_boxes`: `[batch, 300, 4]` (normalizado `[cx, cy, w, h]`) |
| Post-procesado | Conversión de `[cx, cy, w, h]` a `[x1, y1, x2, y2]` escalado a las dimensiones de la imagen; filtrado por umbral de puntuación (> 0.5); no requiere NMS |
| Clases | 80 clases COCO |
| Tarea | Detección de objetos (`object-detection`) |
| Framework original | PyTorch (USTC D-FINE) |
| Tamano del repo | 0.1 GB |

## Arquitectura y entrenamiento

D-FINE es un detector de objetos basado en la arquitectura transformer de la familia DETR. La innovación principal del trabajo original es la redefinición de la regresión de cajas delimitadoras: en lugar de predecir directamente las coordenadas de las cajas, D-FINE reformula el problema mediante la predicción de distribuciones de probabilidad sobre las fronteras de la caja, lo que estabiliza el entrenamiento y mejora la precisión de localización. Esta variante media forma parte de una familia de modelos (probablemente pequeña, media y grande) que comparten el mismo diseño arquitectónico.

El modelo fue entrenado sobre COCO 2017 con 80 clases. No se dispone en la información proporcionada de datos sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset más allá de COCO, ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables en un detector de objetos). Tampoco se documentan en esta ficha innovaciones adicionales como decodificación especulativa o atención lineal. La exportación a ONNX fue realizada por onnx-community y copiada sin cambios por inference4j.

## Capacidades

- Detección de objetos en imágenes RGB con 80 clases COCO (persona, vehículo, animales, mobiliario, utensilios, etc.).
- Predicción de hasta 300 detecciones por imagen con puntuación de confianza por clase.
- Localización precisa de cajas delimitadoras normalizadas, con post-procesado sin NMS (las predicciones del transformer ya están diversificadas).
- Procesamiento por lotes (`batch`) de imágenes de 640x640 píxeles.
- Integración con la biblioteca Java inference4j mediante la API `DetrDetector.dfineMedium()`.
- Ejecución en runtimes compatibles con ONNX, incluyendo ONNX Runtime.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de visión.
- No tiene capacidades multilingües ni modo de razonamiento (thinking mode), visión generativa, audio o vídeo.

## Casos de uso

- **Detección de objetos en aplicaciones Java empresariales**: mediante inference4j, un equipo Java puede integrar detección de objetos sin salir del ecosistema JVM, usando la API `DetrDetector.dfineMedium()` para procesar imágenes de forma síncrona y obtener etiquetas, confianzas y cajas delimitadoras listas para consumir.
- **Análisis de imágenes en pipelines de visión por computador**: el modelo acepta lotes de imágenes de 640x640 y devuelve 300 detecciones por imagen, lo que permite procesar grandes volúmenes de imágenes en servidores con ONNX Runtime y agregar estadísticas de conteo de objetos por clase.
- **Moderación y filtrado de contenido visual**: la detección de clases COCO permite identificar personas, vehículos u objetos sensibles en imágenes subidas por usuarios y aplicar políticas de moderación automática antes de publicarlas.
- **Sistemas de vigilancia y análisis de escenas**: con un AP de 52.3 en COCO, el modelo es adecuado para detectar personas y vehículos en imágenes de cámaras de seguridad, generando alertas cuando se superan umbrales de confianza configurables (por defecto > 0.5).
- **Automatización de inventario y logística**: la detección de objetos COCO (cajas, botellas, sillas, etc.) permite construir sistemas de inspección visual en almacenes o líneas de producción, con la ventaja de que la licencia Apache-2.0 no obliga a liberar el código propietario del sistema.
- **Preprocesado para pipelines de OCR o reconocimiento**: las cajas detectadas pueden recortarse y enviarse a modelos posteriores (OCR, clasificación, reconocimiento facial), actuando D-FINE como etapa de localización de regiones de interés.
- **Prototipado rápido en investigación**: al estar disponible en ONNX y ser ejecutable en CPU o GPU sin dependencias de PyTorch, facilita la reproducción de experimentos y la comparación con otros detectores DETR en entornos ligeros.
- **Alternativa comercial a YOLO**: proyectos que no pueden asumir la licencia AGPL de YOLOv8/YOLO26 encuentran en D-FINE Medium una opción Apache-2.0 con rendimiento comparable para integrarla en productos propietarios.

## Benchmarks y rendimiento

| Benchmark | D-FINE Medium | Notas |
|---|---|---|
| COCO AP (val2017) | 52.3 | Según los autores originales de D-FINE |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, AP50, AP75, AP small/medium/large, latencia o throughput) para esta variante concreta. Tampoco se proporcionan comparaciones numéricas con YOLOv8 o YOLO26 más allá de la mención cualitativa a la licencia.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Al tratarse de un modelo de 0.1 GB en ONNX, la huella de memoria es moderada, pero no se documenta una cifra exacta.
- **GPU recomendadas**: no disponible. Por el tamaño del repositorio, es plausible que quepa en GPUs de consumo, pero no se confirma en la documentación.
- **¿Cabe en GPU de consumo?**: no disponible de forma explícita; el tamaño del repo (0.1 GB) sugiere que sí, pero no se especifica el modelo de GPU mínimo.
- **Opciones de despliegue**: ONNX Runtime (implícito por el formato), inference4j (biblioteca Java con API `DetrDetector.dfineMedium()`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | COCO AP | Licencia | Formato |
|---|---|---|---|---|---|---|
| D-FINE Medium (COCO) — ONNX | D-FINE (DETR transformer) | no disponible | Imagen 640x640 | 52.3 | Apache-2.0 | ONNX |
| YOLOv8 | CNN (YOLO) | no disponible en la información | Imagen (resolución variable) | no disponible | AGPL-3.0 | PyTorch, ONNX, etc. |
| YOLO26 | CNN (YOLO) | no disponible en la información | Imagen (resolución variable) | no disponible | AGPL-3.0 | PyTorch, ONNX, etc. |
| D-FINE (otras variantes: small, large) | D-FINE (DETR transformer) | no disponible | Imagen 640x640 | no disponible | Apache-2.0 | PyTorch, ONNX |

La comparación cuantitativa con YOLOv8 y YOLO26 no puede completarse porque la información proporcionada no incluye sus métricas COCO ni sus recuentos de parámetros. La diferencia clave documentada es la licencia: D-FINE es Apache-2.0 (permisiva, sin copyleft), mientras que YOLOv8 y YOLO26 son AGPL-3.0.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información proporcionada; como todo modelo entrenado sobre COCO, puede heredar los sesgos de representación de dicho dataset (por ejemplo, desequilibrios por clase, contexto geográfico o demográfico).
- **Riesgo de alucinación**: en detección de objetos se traduce en falsos positivos; el modelo puede predecir cajas con alta confianza sobre regiones sin el objeto. Se recomienda filtrar por umbral de puntuación y validar en el dominio de producción.
- **Limitaciones de contexto o idioma**: no aplica contexto de lenguaje; la entrada está fijada a imágenes RGB de 640x640 con redimensionado bilineal sin letterbox, lo que puede distorsionar objetos con relaciones de aspecto extremas.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y sin obligación de copyleft. Es una ventaja frente a la AGPL de YOLO, pero conviene conservar los avisos de licencia y la atribución a USTC, onnx-community e inference4j.
- **Caveats para producción**: no requiere NMS, pero sí aplicar sigmoid a los logits y convertir las cajas normalizadas a coordenadas de píxel; el umbral de confianza por defecto (> 0.5) puede no ser óptimo para todos los dominios. El repositorio es un espejo sin cambios, por lo que la responsabilidad del export ONNX recae en onnx-community. No se documentan pruebas de robustez frente a imágenes adversarias, baja iluminación u oclusiones.
- **Idiomas**: no aplica; el modelo no procesa texto.

## Enlaces

- [Hugging Face: inference4j/dfine-medium-coco](https://huggingface.co/inference4j/dfine-medium-coco)
- [Modelo original: ustc-community/dfine-medium-coco](https://huggingface.co/ustc-community/dfine-medium-coco)
- [Exportación ONNX: onnx-community/dfine_m_coco-ONNX](https://huggingface.co/onnx-community/dfine_m_coco-ONNX)
- [Repositorio de inference4j](https://github.com/inference4j/inference4j)
- [Código original D-FINE (Peterande/D-FINE)](https://github.com/Peterande/D-FINE)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)

# illimax/YolPe

## Resumen

YolPe es un detector de personas de una sola clase obtenido por ajuste fino (fine-tuning) de YOLO26s preentrenado en COCO sobre el conjunto de datos CrowdHuman. Lo desarrolla el usuario illimax y está orientado a vistas de CCTV en las que las personas aparecen muy pequeñas por la distancia y se solapan en aglomeraciones. El modelo resuelve el problema de la baja sensibilidad de los detectores genéricos ante personas lejanas: mantiene el rendimiento en primer plano y multiplica la detección en rango largo.

La arquitectura es la de YOLO26s de Ultralytics, un detector end-to-end sin supresión de no máximos (NMS), con una única clase de salida (`0: person`) y cajas de cuerpo completo que incluyen las partes ocluidas. Se entrenó con entrada de 1280 píxeles, que es la resolución que permite resolver objetos de pocas decenas de píxeles. El repositorio de pesos ocupa 0,0 GB según Hugging Face, con 724 descargas y 1 like en el momento de la consulta.

Su relevancia actual radica en el despliegue real: se usó como piloto no comercial en el recuento de afluencia por CCTV del certamen AI Future Education Expo 2026 (31 de octubre y 1 de noviembre de 2026), con más de 3.000 asistentes y sin interrupciones durante dos días, ejecutándose en un único portátil con flujos de 640 píxeles de ancho y actualización cada 10 segundos. La licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics), detector end-to-end sin NMS |
| Parametros totales | no disponible (el autor indica 6,0 veces menos parametros que YOLO26x, sin cifra absoluta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; exportacion a ONNX y TensorRT mencionada en la model card |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt); exportable a ONNX y TensorRT |

## Arquitectura y entrenamiento

El modelo parte de YOLO26s preentrenado en COCO y se ajusta para detección de personas en una sola clase. La arquitectura es la familia YOLO de Ultralytics, con predicción end-to-end que elimina la necesidad de NMS en la salida, lo que simplifica el despliegue y reduce la latencia en escenas con muchas instancias. La entrada de trabajo es de 1280 píxeles (también se evaluó a 960) y la salida son cajas de cuerpo completo que abarcan las partes ocluidas.

El entrenamiento usa CrowdHuman: 15.000 imágenes de train y 4.370 de validación, con 99.481 personas anotadas en validación. Se configuró con 50 épocas y paciencia de 10, batch 8, mosaic 1.0 desactivado en las últimas 10 épocas, escala y volteo horizontal a 0,5, sin volteo vertical (la cámara tiene punto de vista fijo), hsv_v 0,4 y max_det 1000. Se aplicó parada temprana en la época 47 y se adoptó el checkpoint de la época 37, la de mayor mAP50-95 en validación, con Ultralytics 8.4.163. Un detalle técnico destacable es el tratamiento de las regiones `mask` e `ignore` de CrowdHuman: en lugar de eliminarlas del etiquetado, se pintaron en gris (114) en la imagen para evitar que el modelo aprendiera esas zonas densas de gente lejana como fondo sin personas, lo que habría degradado la detección en rango largo.

## Capacidades

- Detección de personas en una única clase (`0: person`) con cajas de cuerpo completo, incluidas las partes ocluidas.
- Detección de personas de pequeño tamaño: el mínimo fiable baja de 128 px a 24 px de altura de caja.
- Recuento de personas en aglomeraciones densas con `max_det=1000`, necesario para no truncar el número de instancias.
- Inferencia end-to-end sin NMS, adecuada para escenas con muchas cajas solapadas.
- Exportación a ONNX y TensorRT para despliegue optimizado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión por computador.

## Casos de uso

- Monitorización de afluencia en recintos feriales y eventos: el modelo cuenta personas en cada cámara y publica la ocupación por zona cada pocos segundos; en el piloto real actualizaba cada 10 segundos con 5 fotogramas por ciclo y una sola máquina.
- Vigilancia CCTV de larga distancia en aparcamientos, explanadas y accesos: al detectar personas de 24 px de altura, cubre zonas donde un detector COCO estándar pierde a la mayoría de los viandantes.
- Control de aforo en interiores con aglomeraciones: el tratamiento de regiones ignoradas y la clase única reducen la confusión con otros objetos y permiten estimar densidad por área.
- Análisis de flujos peatonales en transporte público: se pueden procesar grabaciones o flujos en directo para obtener series temporales de ocupación por andén o vestíbulo.
- Seguridad perimetral y detección de intrusiones: al estar entrenado solo con personas, reduce falsos positivos frente a detectores de 80 clases en escenas con mobiliario o vehículos.
- Despliegue en hardware modesto: cabe en un portátil o en un equipo con GPU de consumo para procesar varias cámaras de 640 px de ancho, como demuestra el piloto en producción.
- Anonimización de vídeo: el detector alimenta un pipeline de desenfoque de personas antes de publicar imágenes, tal como se hizo en el certamen (solo se servían imágenes con las personas difuminadas y no se almacenaba el vídeo original).

## Benchmarks y rendimiento

Evaluación sobre CrowdHuman val (4.370 imágenes, 99.481 personas) con imgsz 1280. La recall por distancia usa conf 0,35 y cajas visibles con IoU 0,5; los indicadores de detección usan conf 0,371 (punto de F1 máximo) y cajas completas.

| Metrica | Base YOLO26s | YolPe | Observacion |
|---|---|---|---|
| Recall rango largo (caja < 48 px) | 0,225 | 0,798 | 3,5 veces mayor |
| Recall rango cercano | 0,852 | 0,969 | Personas con mas del 75 % del cuerpo visible |
| Tamano minimo de persona detectable | 128 px | 24 px | 5,3 veces menor |
| Precision (conf 0,371) | no disponible | 0,940 | Punto de F1 maximo |
| Recall (conf 0,371) | no disponible | 0,884 | Punto de F1 maximo |
| mAP50 (conf 0,371) | no disponible | 0,946 | Validacion estandar Ultralytics |
| Tasa de falsos positivos | no disponible | ~10,0 % | Sobre CrowdHuman val |
| Tasa de omisiones | no disponible | ~8,6 % | Sobre CrowdHuman val |

En una prueba con vídeo real de CCTV sobre CPU, el modelo detectó 4 veces más personas que YOLO26s base y equalizó los resultados de YOLO26x con 6,7 veces más velocidad y 6,0 veces menos parámetros. El autor advierte que estas cifras proceden del conjunto de datos y no de mediciones en campo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de YOLO26s y la entrada de 1280 px, la inferencia en FP16 requiere del orden de pocos GB, pero el autor no publica la cifra.
- GPU recomendadas: no disponibles en la información; el piloto se ejecutó en CPU sobre un único portátil con flujos de 640 px.
- GPU de consumo: el despliegue en portátil y la comparación en CPU sugieren que es viable en equipos sin GPU dedicada; no se confirma qué modelos concretos de RTX lo soportan.
- Opciones de despliegue: Ultralytics (Python), exportación a ONNX y TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de visión.
- Latencia y throughput: no se publican valores absolutos; sí la comparación relativa de 6,7 veces más rápido que YOLO26x en la prueba de campo y la cadencia de 10 segundos por cámara con 5 fotogramas por ciclo en el piloto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YolPe | ~6,0 veces menos que YOLO26x (cifra absoluta no disponible) | Imagen, imgsz 1280 | Recall rango largo 0,798; minimo 24 px | AGPL-3.0 | Hugging Face, .pt |
| YOLO26s (COCO) | no disponible | Imagen, imgsz 1280 | Recall rango largo 0,225; minimo 128 px | AGPL-3.0 (Ultralytics) | Ultralytics |
| YOLO26x (COCO) | ~6,0 veces mas que YolPe | Imagen | Iguala a YolPe en la prueba de campo, 6,7 veces mas lento | AGPL-3.0 (Ultralytics) | Ultralytics |
| Detector generico COCO de otra familia | no disponible | Imagen | No evaluado en la informacion | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: el entrenamiento se limita a CrowdHuman, con sesgo hacia escenas de multitud y a la anotación de cuerpo completo; el rendimiento puede degradarse en dominios visuales distintos (nocturno, infrarrojo, ángulos muy cenitales).
- Alucinación y falsos positivos: la tasa de falsos positivos es de aproximadamente el 10,0 % y la de omisiones del 8,6 % sobre CrowdHuman val; en producción estas cifras pueden variar.
- Limitación de contexto: no hay ventana de texto; la limitación es de resolución de entrada. El mínimo fiable de 24 px se midió con imgsz 1280 y puede empeorar con entradas menores.
- Idioma: no aplica, pero tampoco hay soporte de texto ni de instrucciones; no es un modelo multimodal.
- Licencia: AGPL-3.0 impone obligaciones de copyleft sobre el código que lo integre y su distribución en red; el uso comercial requiere revisión legal o licencia alternativa de Ultralytics.
- Caveat de producción: hay que pasar `max_det=1000` explícitamente, también al exportar a ONNX o TensorRT, porque el valor por defecto de 300 trunca el recuento en escenas densas.
- Los pesos `yolo26s-yoba-v1.pt` y `yolo26s-ywhob-v1.pt` son alias del mismo archivo `YolPe.pt`; conviene fijar el nombre canónico para evitar confusiones.
- Las métricas publicadas son sobre el conjunto de validación y una prueba de campo puntual; no hay evaluación independiente ni resultados en otros conjuntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/illimax/YolPe
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/illimax/YolPe
- Código de entrenamiento: https://github.com/lkw-k/YolPe
- Código del servicio: https://github.com/lkw-k/YOBA
- Paper de CrowdHuman: https://arxiv.org/abs/1805.00123

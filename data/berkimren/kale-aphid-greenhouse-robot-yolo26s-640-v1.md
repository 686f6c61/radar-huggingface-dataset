# berkimren/kale-aphid-greenhouse-robot-yolo26s-640-v1

## Resumen

kale-aphid-greenhouse-robot-yolo26s-640-v1 es un modelo de detección de objetos basado en Ultralytics YOLO26S, entrenado para localizar infestaciones de pulgón en hojas de col rizada (kale) captadas por la cámara de un robot en un invernadero. Lo desarrolla el usuario berkimren y se publica como línea base experimental, no como detector finalizado.

El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 épocas en una única GPU. El conjunto de datos es muy pequeño: 84 imágenes de 4056x3040 px con 202 cajas anotadas, de las cuales 46 son negativos, y una sola clase (`aphid_infestation`). Las métricas declaradas son bajas (mAP@50 del 14,8 %), lo que refleja las limitaciones del conjunto y del entrenamiento.

Su relevancia es acotada: sirve como referencia reproducible para tareas de agricultura de precisión con robótica, y como punto de partida para quien quiera mejorar la detección con más datos o ajustes de entrenamiento. No está pensado para despliegue en producción sin una validación adicional sustancial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26S de Ultralytics, una arquitectura de detección de objetos de una sola etapa. El entrenamiento parte de pesos preentrenados en COCO y se ajusta a resolución de 640 px durante hasta 100 épocas en una GPU. No se detallan hiperparámetros adicionales, composición del dataset más allá del recuento de imágenes y cajas, ni si hubo aumento de datos o técnicas de regularización específicas.

El conjunto de datos consta de 84 imágenes de 4056x3040 px con 202 cajas anotadas (46 imágenes son negativos). Cada caja marca el área visible de una colonia, no un insecto individual. Todas las imágenes provienen de una única sesión de captura, y la partición se hizo por bloques contiguos (59 / 12 / 13), lo que introduce riesgo de fuga de información entre entrenamiento y validación. Las etiquetas se generaron en una sola pasada sin verificación independiente. El entrenamiento se realizó en la plataforma EVREN.

## Capacidades

- Detección de objetos de una sola clase: `aphid_infestation` (área de colonia de pulgón).
- Localización de cajas delimitadoras sobre imágenes de cámara de robot en invernadero.
- Inferencia a 640 px con el pipeline estándar de Ultralytics (`model.predict`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de visión más allá de la detección de objetos.
- No se documentan capacidades de segmentación, clasificación ni estimación de profundidad.

## Casos de uso

- Monitorización de invernaderos con robots móviles: el modelo puede ejecutarse sobre la cámara del robot para señalar áreas con posible infestación de pulgón en hojas de col rizada, aunque con las métricas actuales solo es fiable como señal preliminar.
- Generación de datos etiquetados asistida: usar las detecciones como propuestas iniciales para que un operario revise y corrija, acelerando el etiquetado de nuevas imágenes.
- Línea base para experimentos de agricultura de precisión: comparar mejoras de arquitectura, resolución o aumento de datos contra este punto de partida reproducible.
- Investigación en detección de plagas con conjuntos pequeños: estudiar el efecto de particiones por bloques contiguos y de clases raras en detectores YOLO.
- Integración en pipelines de visión con Ultralytics: cargar `best.pt` y ejecutar `model.predict("image.jpg", imgsz=640)` dentro de un flujo de procesamiento por lotes de imágenes de invernadero.
- Prototipado académico o docente: ejemplo práctico de ajuste fino de YOLO26S con un dataset reducido y licencia AGPL-3.0.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Box |
|---|---|
| mAP@50 | 14,8 % (0,14802) |
| mAP@50-95 | 4,3 % (0,04323) |
| Precision | 18,6 % |
| Recall | 25,5 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| aphid_infestation | 15,3 % | 18,8 % | 30,9 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por el tamaño del modelo YOLO26S y la resolución de 640 px, es esperable que quepa en GPU de consumo, pero no se aporta cifra concreta.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una sola GPU en la plataforma EVREN, sin especificar modelo.
- Cabe en GPU de consumo: no confirmado en la documentación; por el tamaño típico de un YOLO S, es plausible, pero no se declara.
- Opciones de despliegue: Ultralytics (Python) mediante `huggingface_hub.hf_hub_download` y `YOLO(...).predict(...)`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kale-aphid-greenhouse-robot-yolo26s-640-v1 | no disponible | no aplica (visión) | mAP@50 14,8 % | AGPL-3.0 | Hugging Face |
| YOLO26S COCO-pretrained (Ultralytics) | no disponible | no aplica (visión) | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Otros detectores de plagas agrícolas | no disponible | no aplica (visión) | no disponible | variable | no disponible |

No se dispone de comparativas publicadas con modelos equivalentes de detección de plagas en la información proporcionada.

## Limitaciones y advertencias

- Métricas muy bajas (mAP@50 del 14,8 %, mAP@50-95 del 4,3 %): el propio autor lo describe como línea base, no como detector terminado.
- Conjunto de datos muy pequeño (84 imágenes, 202 cajas) y de una sola sesión de captura, lo que limita la generalización a otras condiciones de iluminación, ángulos o variedades.
- Partición por bloques contiguos (59 / 12 / 13): puede inflar las métricas de validación respecto a una evaluación sobre escenas no vistas.
- Etiquetas generadas en una sola pasada sin verificación independiente: posible ruido en las anotaciones.
- Una única clase y una definición de caja como área de colonia, no insecto individual: no sirve para conteo de pulgones.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Smart Farm Robotix VCC, 2026, Zenodo DOI 10.5281/zenodo.24084267).
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí de falsos positivos y negativos en detección, dado el bajo recall (25,5 %).
- No se documentan sesgos específicos ni evaluación en dominios distintos al del invernadero de captura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/kale-aphid-greenhouse-robot-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/kale-aphid-greenhouse-robot-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.24084267
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/serada-kara-lahanada-yaprak-biti-istilasi-tes-yolo26s

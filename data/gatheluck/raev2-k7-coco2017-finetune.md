# gatheluck/raev2-k7-coco2017-finetune

## Resumen

RAEv2 K7 (DINOv3-L) fine-tuned for COCO 2017 es un modelo de visión por computador especializado en detección de objetos, desarrollado por el equipo Vision Model Baselines (usuario gatheluck). Se trata de un fine-tuning del backbone DINOv3 ViT-L/16 sobre el conjunto de datos COCO 2017, con una cabeza de detección añadida para la tarea de object detection. El modelo no es un modelo generativo ni un LLM: es un detector de objetos basado en un transformer de visión.

La particularidad técnica del modelo es su estrategia de lectura de características, denominada K7, que promedia las características de parche (patch features) de siete capas del backbone (capas 11, 13, 15, 17, 19, 21 y 23, indexadas desde cero) y añade la media espacial de la capa 23. No emplea el decodificador RAEv2 ni el diffusion transformer asociado al trabajo original de Representation Autoencoders. El modelo se entrenó durante 12 épocas y se publican tres semillas con sus pesos en formato safetensors.

El modelo es relevante como baseline reproducible para investigación en detección de objetos con backbones de visión de última generación, y por su enfoque de fine-tuning ligero sobre DINOv3. Su licencia DINOv3 y su naturaleza de modelo de visión (no de lenguaje) limitan su aplicabilidad fuera del ámbito de la visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (DINOv3 ViT-L/16) con cabeza de detección de objetos |
| Parametros totales | no disponible (backbone DINOv3-L; el repo pesa 2,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imágenes de 800 px de lado corto con tope de 1.333 px) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | DINOv3 License (license: other, license_name: dinov3) |
| Formato de pesos | safetensors (tres ficheros, uno por semilla: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El modelo parte del backbone DINOv3 ViT-L/16 preentrenado (facebook/dinov3-vitl16-pretrain-lvd1689m) y añade una cabeza de tarea para detección de objetos. La lectura de características K7 combina el promedio de parches de las capas 11, 13, 15, 17, 19, 21 y 23 con la media espacial de la capa 23, sin decodificador RAEv2 ni diffusion transformer. El entrenamiento se realizó durante 12 épocas sobre COCO 2017, con tres semillas independientes (0, 1 y 2), y se publican los pesos fine-tuneados junto con la cabeza de tarea guardada por el rango 0. La release excluye imágenes, anotaciones, estado del optimizador y software.

El modelo sigue el protocolo de fine-tuning BASIC5_FINETUNE_v1 del proyecto Vision Model Baselines y se apoya en el trabajo de Singh et al., "Improved Baselines with Representation Autoencoders". La verificación de carga requiere reconstruir la arquitectura de tarea con la base DINOv3 y los nombres de parámetros del entrenamiento; el estado contiene 363 tensores que deben coincidir exactamente con los parámetros entrenables del modelo. En tres imágenes reales por semilla, los parámetros exportados y el checkpoint original produjeron cajas, puntuaciones y etiquetas idénticas en el mismo orden.

## Capacidades

- Detección de objetos sobre imágenes (object detection) con cajas delimitadoras, puntuaciones y etiquetas de clase.
- Fine-tuning específico sobre COCO 2017 (80 categorías de objetos).
- Extracción de características visuales mediante la lectura K7 multi-capa del backbone DINOv3.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso (no es un modelo generativo de texto).
- No tiene capacidades multilingües (modelo puramente visual).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la detección.

## Casos de uso

- Baseline de investigación en detección de objetos: sirve como referencia reproducible (tres semillas con métricas publicadas) para comparar nuevas estrategias de fine-tuning sobre backbones DINOv3 en COCO 2017.
- Evaluación de estrategias de lectura de características: el esquema K7 (promedio de siete capas más media espacial de la capa 23) permite estudiar el impacto de la agregación multi-capa en la precisión de detección.
- Detección de objetos en imágenes de escenas cotidianas: al estar entrenado en COCO, detecta las 80 categorías comunes (personas, vehículos, animales, mobiliario) en imágenes con lado corto de 800 px.
- Pipeline de anotación asistida: puede preetiquetar imágenes para revisión humana en proyectos de etiquetado, reduciendo el coste de anotación manual.
- Reproducibilidad de experimentos: los tres checkpoints con semillas distintas y las métricas por semilla permiten estudiar la varianza del entrenamiento y validar protocolos de fine-tuning.
- Investigación en representaciones autoencoderas: como parte del ecosistema RAEv2, sirve para comparar lecturas de características con y sin decodificador en tareas downstream de visión.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la Tabla Suplementaria 26 del trabajo, con box AP en COCO val2017 (escala 0-100, promedio sobre IoU de 0,50 a 0,95), imágenes con lado corto de 800 px y tope de 1.333 px. Las puntuaciones provienen de las ejecuciones originales de entrenamiento, no de una evaluación completa nueva de los parámetros exportados del rango 0.

| Semilla | Box AP |
|---|---:|
| 0 | 42,777718 |
| 1 | 43,452837 |
| 2 | 42,573412 |
| Media ± desviación (n = 3) | 42,93 ± 0,46 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 2,0 GB (tres checkpoints safetensors), por lo que cada checkpoint individual ronda los cientos de MB a ~1 GB según el backbone ViT-L.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del backbone DINOv3-L, se requiere una GPU con memoria suficiente para un ViT-L/16 (típicamente 16 GB o más en FP16).
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; un ViT-L/16 en FP16 es viable en GPUs de consumo de gama alta con memoria suficiente, pero no se aportan cifras oficiales.
- Opciones de despliegue: no disponible; el modelo se carga con PyTorch y safetensors mediante la función `restore` documentada, reconstruyendo la arquitectura de tarea con la base DINOv3.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RAEv2 K7 (DINOv3-L) COCO 2017 (este modelo) | ViT-L/16 + cabeza de detección | no disponible (repo 2,0 GB) | Imágenes 800 px lado corto, tope 1.333 px | Box AP 42,93 ± 0,46 (COCO val2017) | DINOv3 License | Hugging Face (gatheluck) |
| DINOv3 ViT-L/16 base | ViT-L/16 | no disponible | Imágenes | No es detector; backbone preentrenado | DINOv3 License | Hugging Face (facebook) |
| Alternativas de detección COCO | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo puramente visual: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Entrenado exclusivamente en COCO 2017 (80 categorías); no detecta clases fuera de ese conjunto.
- Las puntuaciones publicadas provienen de las ejecuciones originales de entrenamiento, no de una evaluación completa nueva de los parámetros exportados del rango 0.
- La licencia DINOv3 (license: other) impone restricciones específicas; es necesario revisar el fichero LICENSE y el NOTICE antes de cualquier uso comercial.
- Riesgo de sesgos inherentes al dataset COCO (distribución de clases, contextos y demografía de las imágenes).
- Riesgo de falsos positivos y negativos en escenas no representadas en el entrenamiento; no se documentan métricas de calibración.
- No se publican imágenes, anotaciones ni estado del optimizador, lo que limita la reproducción exacta del entrenamiento.
- No se dispone de información sobre cuantización, latencia ni requisitos de hardware oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-coco2017-finetune
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Protocolo de fine-tuning BASIC5_FINETUNE_v1: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_FINETUNE_v1.md
- Paper de referencia (Singh et al., Improved Baselines with Representation Autoencoders): https://raev2.github.io/
- Backbone DINOv3 base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Dataset COCO: https://cocodataset.org/
- Licencia DINOv3 (fichero LICENSE en el repo): https://huggingface.co/gatheluck/raev2-k7-coco2017-finetune/blob/main/LICENSE
- Aviso de atribución (NOTICE): https://huggingface.co/gatheluck/raev2-k7-coco2017-finetune/blob/main/NOTICE

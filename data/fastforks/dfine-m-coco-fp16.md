# fastforks/dfine-m-coco-fp16

## Resumen

dfine-m-coco-fp16 es una conversión a float16 de los pesos del modelo D-FINE Medium entrenado sobre COCO, un detector de objetos basado en la familia DETR. El modelo original lo desarrollan Peng et al. (ICLR 2025, artículo "D-FINE: Redefine Regression Task in DETRs as Fine-grained Distribution Refinement"), y el port a la librería transformers lo mantiene la comunidad ustc-community. Esta variante la publica el proyecto fastforks, que se limita a convertir el fichero `model.safetensors` de float32 a float16 sin reentrenar.

El modelo resuelve detección de objetos en imágenes: recibe una imagen y devuelve cajas delimitadoras con etiquetas de clase y puntuaciones de confianza. D-FINE reformula la tarea de regresión de cajas en los DETR mediante un mecanismo de refinamiento de distribución fino (fine-grained distribution refinement), lo que mejora la precisión de localización respecto a los DETR clásicos.

La relevancia de esta ficha concreta es práctica: reduce el peso del fichero de 78,7 MB a 39,7 MB manteniendo las claves, las formas y los tensores enteros intactos, y conserva en float32 los tensores sensibles (estadísticas de normalización, embeddings y tensores 0-d/1-d). No es un modelo de lenguaje ni tiene contexto textual: es un detector de objetos de tamaño medio pensado para integrarse en pipelines de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (familia DETR con refinamiento de distribucion fino); backbone HGNetv2 |
| Parametros totales | no disponible (fichero de pesos de 39,7 MB en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | float16 (esta variante); el original en float32 |
| Idiomas soportados | no aplica (deteccion de objetos; etiquetas de clase COCO en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`dfine-medium-coco-fp16.safetensors`, 39.679.400 bytes) |

## Arquitectura y entrenamiento

D-FINE es un detector de la familia DETR que sustituye la regresión directa de coordenadas por un refinamiento iterativo de distribuciones sobre las cajas candidatas, lo que permite una localización más precisa sin las heurísticas de post-procesado típicas de los detectores clásicos. El backbone es HGNetv2, preentrenado en ImageNet con PaddlePaddle (licencia Apache-2.0). El checkpoint `-coco` se entrena únicamente con COCO 2017 train, sin Objects365 (a diferencia de las variantes `obj2coco`).

Esta variante concreta no introduce cambios arquitectónicos ni reentrenamiento: es una conversión determinista de float32 a float16. De los 936 tensores en coma flotante, 210 quedan en float16; los otros 726 se mantienen en float32 por nombre (266: estadísticas de normalización y embeddings de posición/token) o por forma (460 tensores 0-d/1-d como sesgos y afines de normalización). Ninguna matriz requirió quedarse en float32 por desbordamiento (|x| > 65504) o error relativo superior a 1e-3. Las claves, las formas y los tensores enteros no cambian.

## Capacidades

- Detección de objetos en imágenes con cajas delimitadoras, etiquetas de clase COCO y puntuaciones de confianza.
- Localización precisa gracias al refinamiento de distribución de D-FINE, con menor dependencia de post-procesado manual.
- Inferencia en dos modos de ejecución dentro de fastforks: `portable` y `kernels` (acelerado).
- Compatible con `load_state_dict` estándar de PyTorch: los tensores float16 se castean al dtype del modelo original.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Moderación de contenido visual: detectar objetos o personas en imágenes subidas por usuarios antes de publicarlas, usando las cajas y confianzas del detector para aplicar reglas de negocio.
- Análisis de imágenes en pipelines de datos: etiquetar automáticamente lotes de imágenes para construir datasets de entrenamiento o índices de búsqueda visual.
- Control de calidad industrial: detectar piezas o defectos visibles en imágenes de cámara, aprovechando la precisión de localización del refinamiento de D-FINE.
- Vigilancia y conteo de objetos: contar vehículos o personas en fotogramas capturados, con un modelo de 39,7 MB que cabe en memoria de GPU modesta.
- Preprocesado para tareas downstream: recortar regiones de interés detectadas antes de pasarlas a un modelo de clasificación u OCR.
- Prototipado rápido en entornos con recursos limitados: el fichero float16 reduce a la mitad el tamaño en disco y memoria frente al original, útil para despliegues en dispositivos con VRAM ajustada.
- Investigación en visión por computador: punto de partida reproducible para comparar variantes de D-FINE o evaluar el impacto de la precisión float16 en la localización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la verificación numérica de la conversión frente al fichero original, con el error medio/máximo de las coordenadas de caja (px) respecto a la salida de referencia almacenada, ejecutada en una RTX 5060 Ti con torch 2.14.1+cu130:

| Modo | Este fichero (media / max) | Original (media / max) | Cota | Este fichero vs original | Resultado |
|---|---|---|---|---|---|
| portable | 0.057 / 0.179 | 0.0683 / 0.14 | 0.2 / 1 | 0.0771 / 0.316 | PASS |
| kernels | 0.0792 / 0.248 | 0.0551 / 0.172 | 0.2 / 1 | 0.0862 / 0.297 | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero de pesos ocupa 39,7 MB en float16, por lo que el modelo completo cabe holgadamente en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; para el modo `kernels` conviene una GPU con soporte CUDA reciente. La verificación se hizo en una RTX 5060 Ti.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente con al menos unos pocos GB de VRAM libres.
- Opciones de despliegue: la vía documentada es `fastforks.detection.load("dfine-m-coco", weights=path)`; también se puede cargar como safetensors plano con `load_state_dict` en el modelo de los autores. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dfine-m-coco-fp16 (esta ficha) | no disponible (39,7 MB fp16) | no aplica | verificación de conversión PASS | Apache-2.0 | Hugging Face (fastforks) |
| ustc-community/dfine-medium-coco | no disponible (78,7 MB fp32) | no aplica | referencia original float32 | Apache-2.0 | Hugging Face (ustc-community) |
| Otras variantes D-FINE (small, large, x) | no disponible | no aplica | no disponible en esta informacion | Apache-2.0 (upstream) | Hugging Face / GitHub Peterande/D-FINE |

No se dispone de datos de benchmarks comparativos con otros detectores (YOLO, RT-DETR, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; cualquier objeto fuera de ese vocabulario no se reconocerá.
- Es un detector, no un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural.
- Riesgo de falsos positivos y negativos inherente a la detección de objetos; las confianzas deben calibrarse según el caso de uso.
- La conversión a float16 introduce un error pequeño pero medible en las coordenadas de caja (hasta 0.248 px en modo kernels frente a la referencia); aceptable para la mayoría de aplicaciones, pero a validar en dominios de alta precisión.
- fastforks no usa este repo por defecto: la model card de `dfine-m-coco` sigue apuntando al fichero float32 original, así que hay que cargar los pesos explícitamente.
- La licencia Apache-2.0 permite uso comercial, pero los derechos de autor siguen siendo de los autores originales; la conversión float16 es de los mantenedores de fastforks.
- No hay datos publicados de sesgos por clase ni de rendimiento en dominios distintos de COCO.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/dfine-m-coco-fp16
- Modelo base: https://huggingface.co/ustc-community/dfine-medium-coco
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificación: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Código y licencia de D-FINE: https://github.com/Peterande/D-FINE/blob/master/LICENSE

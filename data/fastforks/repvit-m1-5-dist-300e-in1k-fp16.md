# fastforks/repvit-m1-5-dist-300e-in1k-fp16

## Resumen

`fastforks/repvit-m1-5-dist-300e-in1k-fp16` es una conversion optimizada del modelo de vision `timm/repvit_m1_5.dist_300e_in1k`, publicado por el usuario fastforks. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion del checkpoint original de la libreria `timm` en la que se han plegado las capas BatchNorm en las convoluciones y lineales precedentes y se ha convertido el resultado a float16. El objetivo es reducir el tamano del fichero de pesos (de 59,1 MB a 46,8 MB) y acelerar la inferencia en hardware que soporte FP16, sin reentrenamiento alguno.

El modelo base RepViT-M1.5 es una red neuronal convolucional de la familia RepViT (Re-parameterized Vision Transformer), disenada para clasificacion de imagenes en el dataset ImageNet-1k con 1000 clases. La variante `dist_300e_in1k` indica que fue entrenada durante 300 epocas con destilacion (distillation) desde un modelo maestro, una practica habitual en `timm` para mejorar la precision de modelos pequenos. Es un modelo de vision puro: no procesa texto, no genera lenguaje y no admite instrucciones conversacionales.

Su relevancia practica es acotada: sirve como pieza de inferencia ligera para tareas de clasificacion de imagenes en entornos con recursos limitados (CPU, movil, edge) y como ejemplo de tecnica de plegado de BatchNorm y conversion a FP16 selectiva. El repositorio asociado, `fastforks`, es una herramienta de conversion de pesos, no un framework de modelado de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (CNN con bloques re-parameterizables tipo ViT), clasificador de imagenes |
| Parametros totales | no disponible (el fichero FP16 pesa 46,8 MB; el original FP32, 59,1 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 (48 de 697 tensores en FP16; el resto se mantiene en float32 por precision) |
| Idiomas soportados | no aplica (clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`repvit-m1-5-dist-300e-in1k-fp16.safetensors`, 46.836.600 bytes) |

## Arquitectura y entrenamiento

RepViT es una arquitectura convolucional que incorpora ideas de los Vision Transformers en el diseno de bloques: mezcladores de tokens y de canales con estructura inspirada en atencion, y modulos re-parameterizables que pueden fusionarse en tiempo de inferencia para reducir coste computacional. La variante M1.5 es una de las mas pequenas de la familia. El sufijo `dist_300e_in1k` indica entrenamiento sobre ImageNet-1k durante 300 epocas con destilacion desde un modelo maestro, segun la convencion de `timm`.

La conversion realizada por fastforks no altera la topologia: pliega 92 capas BatchNorm en la convolucion o capa lineal inmediatamente anterior aplicando la formula `w' = w * gamma / sqrt(var + eps)` y `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, en float32, y elimina los tensores de BatchNorm del fichero. Despues convierte a float16 solo los tensores seguros, manteniendo en float32 las estadisticas de normalizacion, embeddings, tensores de dimension 0 o 1, matrices que FP16 alteraria de forma apreciable (valores absolutos mayores que 65504 o error relativo mayor que 1e-3) y todos los tensores bajo ciertos prefijos sensibles (`head.`, `stages.0.*`, `stages.1.*`, `stages.2.*`, `stages.3.*`). El proceso verifica que cada tensor calculado por el runner sea bit-identico tras el plegado. Los metadatos `fastforks_folded_bn` y `fastforks_folded_from` documentan las capas plegadas y el SHA-256 del origen.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (embeddings) para tareas aguas abajo como deteccion, segmentacion o recuperacion, reutilizando el backbone.
- Inferencia en FP16 con pesos parcialmente en float32 para preservar precision numerica.
- Ejecucion en CPU y en GPUs de gama baja gracias al reducido tamano del modelo (menos de 50 MB).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa ni audio: es exclusivamente un clasificador visual discriminativo.

## Casos de uso

- Clasificacion de imagenes en produccion de bajo coste: el modelo ocupa menos de 50 MB en disco y puede servirse en contenedores pequenos o funciones serverless para etiquetar imagenes entrantes en 1000 categorias de ImageNet.
- Filtrado previo en pipelines de vision: usar el modelo como primera etapa para descartar o priorizar imagenes antes de pasar a modelos mas pesados (deteccion, segmentacion, OCR), reduciendo el coste computacional global.
- Extraccion de embeddings para busqueda visual: el backbone puede emplearse para generar vectores de caracteristicas y construir indices de similitud para recuperacion de imagenes.
- Despliegue en dispositivos edge o moviles: el tamano reducido y la mezcla FP16/FP32 permiten ejecutarlo en CPUs ARM o GPUs integradas con latencias bajas, sin necesidad de aceleradores dedicados.
- Prototipado rapido en investigacion: sirve como baseline ligero para experimentos de clasificacion o como backbone congelado en tareas de transferencia de aprendizaje.
- Validacion de tecnicas de compresion: el repositorio fastforks y esta conversion sirven como referencia para evaluar plegado de BatchNorm y conversion selectiva a FP16 en otros modelos de `timm`.
- Moderacion de contenido visual a pequena escala: clasificacion de imagenes en categorias amplias para triaje previo en plataformas con volumen moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision top-1 ni top-5 sobre ImageNet-1k, ni comparaciones con otras variantes de RepViT. El autor solo documenta el tamano del fichero y el proceso de conversion, no el rendimiento del modelo resultante.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en la mayoria de configuraciones; los pesos FP16 ocupan unos 47 MB y el resto de tensores FP32 anaden pocos megabytes.
- GPU recomendadas: cualquier GPU moderna con soporte FP16, incluidas NVIDIA T4, RTX 3060, RTX 4090, A100 y H100. Tambien funciona en GPUs integradas y CPUs.
- Cabe en cualquier GPU consumer: si, incluida la mayoria de iGPUs y CPUs modernas con instrucciones AVX2.
- Opciones de despliegue: el modelo esta pensado para el runner de `fastforks`; tambien puede cargarse con `timm` si se respeta la estructura de pesos plegados, o exportarse a ONNX/TensorRT para produccion. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/repvit-m1-5-dist-300e-in1k-fp16 | no disponible (46,8 MB FP16) | no aplica | Clasificacion de imagenes | Apache-2.0 | Hugging Face |
| timm/repvit_m1_5.dist_300e_in1k | no disponible (59,1 MB FP32) | no aplica | Clasificacion de imagenes | Apache-2.0 | Hugging Face |
| MobileNetV3-Small (timm) | ~2,5 M | no aplica | Clasificacion de imagenes | Apache-2.0 | Hugging Face |
| EfficientNet-B0 (timm) | ~5,3 M | no aplica | Clasificacion de imagenes | Apache-2.0 | Hugging Face |

La comparacion con MobileNetV3 y EfficientNet es orientativa por categoria (clasificadores ligeros de ImageNet-1k); no se dispone de datos de rendimiento del modelo RepViT convertido para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto ni mantiene conversaciones; no debe evaluarse como modelo de lenguaje.
- La conversion a FP16 es selectiva y deja 649 de 697 tensores en float32; no es una cuantizacion completa y el ahorro de memoria es modesto (de 59,1 MB a 46,8 MB).
- El plegado de BatchNorm elimina los tensores de normalizacion del fichero; cargar los pesos con herramientas que esperen la topologia original de `timm` puede fallar o requerir reinyeccion de las capas.
- No se han publicado metricas de precision tras la conversion; aunque el autor verifica bit-identidad en los tensores calculados por su runner, no hay garantia de comportamiento identico en otros frameworks.
- Riesgo de sesgo heredado del dataset ImageNet-1k y de la destilacion desde el modelo maestro original.
- Riesgo de alucinacion no aplica (no genera texto), pero si de clasificaciones erroneas en categorias ambiguas o fuera de distribucion.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni soporte de la comunidad.
- El autor declara no estar afiliado a los creadores del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/repvit-m1-5-dist-300e-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/repvit_m1_5.dist_300e_in1k/tree/2b353c1e2d02fc2e7b7eec025ab631aaa2e6132a
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de plegado y conversion FP16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Script de conversion a FP16: https://github.com/kleinicke/fastforks/blob/2d336cac4/tools/convert_fp16.py

# fastforks/dinov2-vitb14-fp16

## Resumen

dinov2-vitb14-fp16 es una conversión a float16 de los pesos oficiales de DINOv2 ViT-B/14, un modelo de visión auto-supervisado desarrollado por Meta AI (Facebook AI Research). DINOv2 produce representaciones visuales (features) densas y de alta calidad que sirven como backbone congelado para una amplia gama de tareas de visión por computador: clasificación, segmentación semántica, detección, recuperación de imágenes y estimación de profundidad, entre otras. No es un modelo generativo ni un modelo de lenguaje: es un extractor de características visuales.

La conversión la publica el proyecto fastforks, que no está afiliado a los autores originales, y se limita a reducir la precisión de los pesos de float32 a float16 sin reentrenamiento ni cambios en nombres de claves, formas o tensores enteros. El checkpoint resultante ocupa 175,6 MB frente a los 346,4 MB del original, lo que reduce a la mitad el espacio en disco y la memoria de pesos en GPU, manteniendo la fidelidad numérica dentro de las tolerancias verificadas por el autor de la conversión.

Es relevante para quienes despliegan DINOv2 ViT-B/14 en producción y quieren ahorrar VRAM y ancho de banda sin cambiar de arquitectura ni de pipeline de inferencia: el fichero es un safetensors plano que se puede cargar con `load_state_dict` estándar y que el propio runtime de fastforks utiliza automáticamente en modo fp16 sobre CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/14), auto-supervisado (DINOv2) |
| Parametros totales | aproximadamente 86 M (ViT-B/14; dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada por imagenes de 14x14 parches) |
| Tipos de cuantizacion | float16 (pesos); el original en float32 |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16, plano); original en torch pickle (.pth, float32) |

## Arquitectura y entrenamiento

DINOv2 ViT-B/14 es un Vision Transformer con parches de 14x14 píxeles y aproximadamente 86 millones de parámetros, entrenado de forma auto-supervisada por Meta AI combinando objetivos de destilación tipo DINO con pérdidas de imagen a nivel de parche (iBOT) y regularización por centrado y sharpening. El entrenamiento se realizó sobre un corpus curado de imágenes (LVD-142M) y produce representaciones que funcionan bien sin fine-tuning, tanto a nivel global (clase) como denso (parche). La model card de esta conversión no detalla el número de tokens de entrenamiento ni la composición exacta del dataset; esos datos están en el paper y el repositorio oficiales de DINOv2.

La conversión de fastforks aplica float16 a 50 de los 175 tensores en coma flotante; mantiene en float32 las estadísticas de normalización, los embeddings de posición y de tokens, los tensores 0-d y 1-d y cualquier matriz que float16 alteraría de forma apreciable (valores con |x| > 65504 o error relativo > 1e-3). Los nombres de claves, las formas y los tensores enteros no cambian. El proceso es determinista: primero se lee el pickle original con `torch.load(weights_only=True)` y se aplana a safetensors float32, y después se aplica `convert_fp16.py`. La verificación del autor compara la salida del fichero fp16 contra la referencia del original en CUDA (RTX 5060 Ti, torch 2.14.1+cu130): el error medio/máximo de `last_hidden_state` es idéntico entre ambos ficheros en modo portable (0,005563 / 0,02162) y en modo kernels (0,01295 / 0,05042), dentro de los límites del test dorado, y la salida es idéntica byte a byte.

## Capacidades

- Extracción de características visuales globales (embedding de clase) para clasificación, búsqueda y recuperación de imágenes.
- Extracción de características densas por parche para segmentación semántica, detección y tareas densas.
- Backbone congelado para transferencia lineal (linear probing) sin reentrenamiento del tronco.
- Base para estimación de profundidad y correspondencia de puntos (según el uso documentado de DINOv2 en el repositorio oficial).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la codificación de imágenes.

## Casos de uso

- Búsqueda visual y recuperación de imágenes: usar el embedding de clase como vector para indexar un catálogo y hacer búsqueda por similitud coseno; el modelo funciona sin fine-tuning y el fp16 reduce a la mitad la memoria del índice de pesos en GPU.
- Segmentación semántica con backbone congelado: conectar un cabezal ligero sobre las características densas por parche para segmentar imágenes médicas, satelitales o industriales; el ahorro de VRAM permite procesar lotes mayores.
- Clasificación de imágenes con linear probing: entrenar solo una capa lineal sobre los features extraídos, útil cuando hay pocas etiquetas y no se quiere ajustar el tronco completo.
- Control de calidad industrial: extraer embeddings de imágenes de producto y detectar anomalías por distancia al centroide de la clase, con inferencia en fp16 sobre GPU de consumo.
- Preprocesado en pipelines de visión por computador: usar el modelo como extractor de features en un sistema de detección o seguimiento, sustituyendo el checkpoint float32 por este fp16 sin cambiar el código de carga.
- Prototipado en estaciones con GPU de gama media: cargar el safetensors con `load_state_dict` en un script estándar de PyTorch para experimentar con representaciones visuales sin necesidad de infraestructura de gran memoria.
- Indexación de grandes volúmenes de imágenes: el menor tamaño del fichero (175,6 MB) y de los pesos en memoria facilita desplegar el extractor en varios nodos o en entornos con ancho de banda limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la verificación numérica de la conversión (errores de `last_hidden_state` frente a la referencia y comparación byte a byte con el original), no métricas de tareas como clasificación o segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB solo para pesos en fp16 (175,6 MB) más activaciones; el original en fp32 requiere el doble para los pesos.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM para inferencia por lotes pequeños; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con soporte CUDA y al menos 2 GB de VRAM; el autor verificó la conversión en una RTX 5060 Ti.
- Opciones de despliegue: el runtime de fastforks (carga el fichero fp16 automáticamente en CUDA), PyTorch estándar con `load_state_dict`, y exportación a ONNX o TensorRT si se necesita servir en producción.
- Latencia y throughput estimados: no disponible en la información proporcionada; dependerá del tamaño de imagen, del lote y de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| dinov2-vitb14-fp16 (esta ficha) | aproximadamente 86 M | ViT-B/14 auto-supervisado, fp16 | Apache-2.0 | Hugging Face (fastforks) |
| DINOv2 ViT-B/14 original | aproximadamente 86 M | ViT-B/14 auto-supervisado, fp32 | Apache-2.0 | Repositorio oficial de Meta AI |
| DINOv2 ViT-L/14 | aproximadamente 300 M | ViT-L/14 auto-supervisado, fp32 | Apache-2.0 | Repositorio oficial de Meta AI |
| CLIP ViT-B/32 | aproximadamente 88 M | ViT + texto, contraste | MIT (pesos OpenAI) | Hugging Face (openai/clip-vit-base-patch32) |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo generativo ni de lenguaje: no responde a prompts de texto ni realiza razonamiento simbólico.
- La conversión a float16 introduce un error numérico pequeño pero no nulo; el autor lo acota con tolerancias (error medio 0,005563 y máximo 0,02162 en modo portable), pero aplicaciones que exijan la máxima fidelidad deberían usar el checkpoint float32 original.
- El modelo puede heredar sesgos presentes en el corpus de imágenes de entrenamiento de DINOv2 (LVD-142M); la model card de esta conversión no documenta análisis de sesgo.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de representaciones poco fiables en dominios muy alejados de la distribución de entrenamiento (por ejemplo, imágenes médicas o industriales especializadas).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los derechos de autor permanecen en los autores originales; la conversión la realizan los mantenedores de fastforks y el proyecto no está afiliado a Meta AI.
- El fichero no incluye tokenizador, configuración de inferencia ni código de carga propio; hay que usar el runtime de fastforks o cargarlo manualmente con PyTorch.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dinov2-vitb14-fp16
- Pesos originales (float32): https://dl.fbaipublicfiles.com/dinov2/dinov2_vitb14/dinov2_vitb14_pretrain.pth
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Repositorio oficial de DINOv2: https://github.com/facebookresearch/dinov2
- Licencia Apache-2.0 de DINOv2: https://github.com/facebookresearch/dinov2/blob/HEAD/LICENSE

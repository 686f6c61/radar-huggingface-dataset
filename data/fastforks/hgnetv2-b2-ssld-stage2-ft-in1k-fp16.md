# fastforks/hgnetv2-b2-ssld-stage2-ft-in1k-fp16

## Resumen

hgnetv2-b2-ssld-stage2-ft-in1k-fp16 es una conversión a float16 del checkpoint de clasificación de imágenes timm/hgnetv2_b2.ssld_stage2_ft_in1k, publicada por el proyecto fastforks. No es un modelo nuevo ni ha sido reentrenado: se trata del mismo clasificador HGNetV2-B2, originalmente entrenado con destilación SSLD (semi-supervised learning distillation) sobre ImageNet-1k, con las capas BatchNorm plegadas en las convoluciones o capas lineales precedentes y los pesos convertidos a media precisión.

El interés de esta ficha es doble. Por un lado, documenta un checkpoint de visión de tamaño reducido (22,5 MB en float16 frente a 45,0 MB en float32) pensado para inferencia en CUDA con la librería fastforks, con verificación de equivalencia numérica frente al original. Por otro, sirve como ejemplo de práctica de cuantización determinista: el autor publica el script de conversión, los metadatos del plegado de BatchNorm y los resultados de la comprobación de que la salida es byte-idéntica a la del modelo en float32 cargado en float16.

La relevancia práctica es la de un backbone de clasificación ligero y desplegable en GPUs de consumo: HGNetV2-B2 se usa habitualmente como extractor de características en detectores y tareas de visión, y una versión fp16 con BatchNorm plegado reduce el tamaño del artefacto y elimina operaciones en tiempo de inferencia. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HGNetV2 (red convolucional, familia PP-HGNetV2 de PaddleClas) |
| Parámetros totales | no disponible (repo de 0,1 GB; fichero de pesos de 22,5 MB en fp16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantización | float16 (conversión determinista desde float32; 62 de 207 tensores en fp16, el resto en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

HGNetV2 es una red neuronal convolucional diseñada por el equipo de PaddleClas, con bloques que combinan convoluciones y conexiones residuales optimizadas para el equilibrio entre precisión y coste computacional. La variante B2 corresponde a un tamaño intermedio dentro de la familia. El checkpoint original se entrenó sobre ImageNet-1k con la estrategia SSLD (destilación desde un profesor más grande con aprendizaje semi-supervisado) y posteriormente se afinó sobre el mismo conjunto, de ahí el sufijo ssld_stage2_ft_in1k.

La conversión realizada por fastforks no modifica la topología ni los nombres de las claves. Se pliegan 60 capas BatchNorm en la convolución o capa lineal anterior aplicando w' = w · γ / sqrt(σ² + ε) y b' = (b − μ) · γ / sqrt(σ² + ε) + β, en float32 antes de la conversión, y se eliminan los tensores de BatchNorm del fichero. Los metadatos `fastforks_folded_bn` y `fastforks_folded_from` documentan qué capas se plegaron y el SHA-256 del origen. Solo se convierten a float16 los tensores cuyo redondeo no cambia la salida de forma apreciable; las estadísticas de normalización, los embeddings y los tensores de dimensión 0 y 1 permanecen en float32. El proceso es determinista y reproducible con `tools/fp16_autokeep.py`.

## Capacidades

- Clasificación de imágenes sobre las 1000 clases de ImageNet-1k.
- Extracción de características intermedias como backbone convolucional para otras tareas de visión (detección, segmentación, clasificación con transferencia).
- Inferencia en CUDA en float16 con la librería fastforks, con plegado de BatchNorm aplicado de forma transparente.
- Carga directa como safetensors estándar con `load_state_dict` en cualquier framework compatible con PyTorch, sustituyendo previamente las BatchNorm plegadas por `torch.nn.Identity()`.
- No soporta tool calling, razonamiento multi-paso, generación de texto ni capacidades multimodales: es un clasificador de imágenes puro.
- No dispone de modo thinking ni de procesamiento de lenguaje natural.

## Casos de uso

- Clasificación de imágenes a escala en producción: el modelo ocupa 22,5 MB en fp16, lo que permite desplegarlo con un consumo de VRAM mínimo y procesar lotes grandes en una sola GPU de consumo.
- Backbone para detección de objetos: se puede integrar como extractor de características en pipelines tipo YOLO o PP-YOLOE, donde HGNetV2-B2 aporta un buen compromiso entre precisión y latencia.
- Etiquetado automático de datasets: clasificación previa de imágenes en catálogos para generar etiquetas preliminares que después se revisan manualmente.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en un servicio web para descartar categorías no permitidas antes de un análisis más costoso.
- Inferencia en el borde con CUDA: al ser un fichero pequeño y con BatchNorm plegado, se puede servir en GPUs de gama media o en dispositivos con soporte CUDA para tareas de visión en tiempo real.
- Benchmark de pipelines de cuantización: sirve como referencia para validar que una conversión a fp16 con plegado de BatchNorm mantiene la salida idéntica al original, útil en equipos que construyen sus propias herramientas de compresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye una verificación de equivalencia numérica frente al modelo original en float32 cargado en float16:

| Modo | Este fichero (media / máximo error en logits) | Original (media / máximo error en logits) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,001947 / 0,009021 (límite 0,008 / 0,033) | 0,001947 / 0,009021 (límite 0,008 / 0,033) | idéntica | PASS |
| kernels | 0,00234 / 0,009903 (límite 0,008 / 0,033) | 0,00234 / 0,009903 (límite 0,008 / 0,033) | idéntica | PASS |

La verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para el modelo y los buffers de activación en lotes pequeños; el fichero de pesos ocupa 22,5 MB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y precisión float16, desde una RTX 3060 hasta una H100; el modelo es lo bastante pequeño como para no necesitar hardware de gama alta.
- Cabe en cualquier GPU de consumo con al menos 2 GB de VRAM, incluidas las integradas con soporte CUDA.
- Opciones de despliegue: la librería fastforks (modo portable y modo kernels), o carga directa con PyTorch mediante `load_state_dict` tras sustituir las BatchNorm plegadas por `torch.nn.Identity()`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hgnetv2-b2-ssld-stage2-ft-in1k-fp16 | no disponible (22,5 MB en fp16) | no aplica | Apache-2.0 | safetensors fp16 | Hugging Face (fastforks) |
| timm/hgnetv2_b2.ssld_stage2_ft_in1k | no disponible (45,0 MB en fp32) | no aplica | Apache-2.0 | safetensors fp32 | Hugging Face (timm) |
| Otros backbones de clasificación de tamaño similar (p. ej. variantes de ResNet o MobileNet en timm) | no disponible | no aplica | variable según checkpoint | safetensors / PyTorch | Hugging Face (timm) |

La comparación con alternativas concretas de la misma categoría no está disponible en la información proporcionada; la referencia más directa es el propio checkpoint original de timm, del que esta versión es una conversión fiel con plegado de BatchNorm y fp16.

## Limitaciones y advertencias

- Es un clasificador de imágenes, no un modelo generativo: no admite instrucciones, texto ni razonamiento.
- La conversión a fp16 puede introducir diferencias numéricas mínimas en GPUs sin soporte nativo de media precisión o en frameworks que no reproduzcan el redondeo exacto del autor.
- Sin fastforks, es obligatorio sustituir las 60 capas BatchNorm plegadas por `torch.nn.Identity()` antes de `load_state_dict`; una BatchNorm inicializada por defecto no equivale a la identidad porque divide por sqrt(1 + ε).
- El modelo hereda los sesgos y limitaciones del checkpoint original de ImageNet-1k, incluida la distribución de clases y los posibles sesgos de representación del dataset.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en imágenes fuera de la distribución de ImageNet.
- La licencia Apache-2.0 permite uso comercial; el copyright de los pesos originales permanece con los autores de PaddleClas y la conversión es de los mantenedores de fastforks.
- El autor declara no estar afiliado a los autores originales del modelo.
- No se han publicado métricas de precisión (top-1, top-5) en la información disponible, por lo que la calidad del checkpoint debe validarse contra el original de timm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/hgnetv2-b2-ssld-stage2-ft-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k/tree/7a3092bc87118c7974bb9000b1eb6d9c560f8f75
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Licencia de PaddleClas (origen de los pesos): https://github.com/PaddlePaddle/PaddleClas/blob/HEAD/LICENSE

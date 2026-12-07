# fastforks/coatnet-1-rw-224-sw-in1k-fp16

## Resumen

`coatnet-1-rw-224-sw-in1k-fp16` es una conversión a float16 del modelo CoAtNet-1 preentrenado en ImageNet-1k, publicado por el usuario fastforks. No se trata de un modelo nuevo ni de un reentrenamiento: es un artefacto de pesos derivado de `timm/coatnet_1_rw_224.sw_in1k`, el checkpoint de referencia de la librería timm para la arquitectura CoAtNet. El modelo original combina convoluciones y atención (atención relativa en las etapas superiores) y está pensado para clasificación de imágenes a resolución 224x224.

La relevancia de esta ficha es acotada y conviene ser explícito: se trata de un modelo de visión para clasificación, no de un modelo de lenguaje, y la aportación del rehost es únicamente la cuantización a float16 con una política conservadora de qué tensores se mantienen en float32. El repositorio ocupa 0,1 GB y el archivo de pesos pesa 85,7 MB frente a los 167,0 MB del original en float32.

El interés práctico está en el ahorro de memoria y ancho de banda al cargar el modelo en CUDA manteniendo la salida idéntica al original según la verificación del autor. Es un artefacto de infraestructura, no un modelo con capacidades nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (híbrida convolución + atención), variante 1, resolución 224 |
| Parametros totales | no disponible (el repo no declara el recuento; el checkpoint float32 pesa 167,0 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | float16 (con 102 de 374 tensores flotantes retenidos en float32) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`coatnet-1-rw-224-sw-in1k-fp16.safetensors`, 85.712.608 bytes) |

## Arquitectura y entrenamiento

El modelo base es CoAtNet-1 en su configuración `rw_224.sw_in1k`: una arquitectura híbrida que intercala bloques convolucionales en las etapas iniciales con bloques de atención relativa en las etapas finales, con pesos preentrenados en ImageNet-1k. El sufijo `rw` indica pesos portados desde el repositorio original de los autores y `sw_in1k` que el preentrenamiento es supervisado sobre ImageNet-1k. El checkpoint de timm referenciado corresponde al commit `39eb489f432a7e7a09b96ba1a28d8a68a2747bce`.

Esta publicación no entrena nada: aplica el script `convert_fp16.py` de fastforks (commit `ab4505eba`) sobre el `model.safetensors` original en float32. La conversión es determinista. La política de retención en float32 cubre estadísticas de normalización, embeddings de posición y token, tensores de dimensión 0 y 1, matrices que float16 alteraría de forma apreciable (valores absolutos superiores a 65504 o error relativo superior a 1e-3) y todos los tensores bajo los prefijos `stages.0.blocks.{0,1}.conv1_1x1.`, `stages.1.blocks.{0..5}.conv1_1x1.` y `stem.conv1.`, porque el runner de fastforks los pliega en una convolución y los reempaqueta para un kernel, de modo que float16 ahí cambiaría los pesos cargados. Nombres de claves, formas y tensores enteros quedan intactos.

La verificación del autor se realizó el 2026-12-07 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130: los tensores que el runner mantiene son byte a byte idénticos entre el archivo convertido y el original casteado, en modo portable y en modo kernels, y la salida es idéntica.

## Capacidades

- Clasificación de imágenes a 224x224 sobre las 1000 clases de ImageNet-1k.
- Extracción de características visuales (el checkpoint es utilizable como backbone en timm).
- Inferencia en float16 sobre CUDA con equivalencia numérica respecto al original en float32, según la verificación del autor.
- Carga directa como safetensors estándar mediante `load_state_dict`, que castea los tensores float16 al dtype del modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni modo de razonamiento: no es un modelo lingüístico.
- No dispone de capacidades de visión-lenguaje, audio ni vídeo.

## Casos de uso

- Clasificación de imágenes por lotes en pipelines de datos: el modelo etiqueta imágenes en 1000 categorías y el formato float16 reduce el ancho de banda de carga desde disco y la memoria residente en GPU.
- Backbone para extracción de características en visión por computador: al ser un checkpoint de timm, se puede recortar la cabeza de clasificación y usar los mapas de características en tareas posteriores de detección o segmentación.
- Preetiquetado de datasets de imágenes: útil para generar etiquetas preliminares sobre grandes volúmenes antes de una revisión humana, con la ventaja de que la salida es idéntica al modelo original.
- Filtrado y moderación de contenido visual en servicios internos: clasificación rápida de imágenes entrantes en categorías genéricas de ImageNet como paso previo a un modelo más específico.
- Docencia y experimentación con arquitecturas híbridas convolución-atención: el tamaño reducido del archivo (85,7 MB) permite cargarlo y estudiar sus activaciones en hardware modesto.
- Evaluación comparativa de precisión float16 frente a float32: el repositorio incluye las cotas de error y el procedimiento de verificación, lo que lo hace útil como caso de estudio de cuantización conservadora.
- Prototipado en entornos con VRAM limitada: al ocupar la mitad que el original, deja más memoria libre para el resto del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la equivalencia numérica de la conversión, no métricas de precisión del modelo:

| Modo | Error medio / máximo (logits, este archivo) | Error medio / máximo (logits, original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,0008 / 0,003448 (cota 0,0024 / 0,011) | 0,0008 / 0,003448 (cota 0,0024 / 0,011) | idéntica | PASS |
| kernels | 0,000863 / 0,003537 (cota 0,0024 / 0,011) | 0,000863 / 0,003537 (cota 0,0024 / 0,011) | idéntica | PASS |

No hay datos de precisión top-1 ni top-5 en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo de pesos son 85,7 MB y el modelo completo en memoria ronda las decenas o pocos cientos de MB según el lote y las activaciones. No se proporciona una cifra exacta.
- GPU recomendadas: cualquier GPU CUDA con soporte de float16. La verificación se hizo en una RTX 5060 Ti; también cabe en tarjetas de gama baja y en GPUs de centro de datos como A100 o H100, aunque están sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo: sí, en cualquier tarjeta con al menos unos pocos GB libres.
- Opciones de despliegue: el runner de fastforks (modo portable y modo kernels), o timm/PyTorch cargando el safetensors con `load_state_dict`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| coatnet-1-rw-224-sw-in1k-fp16 (este) | no disponible | 224x224 | safetensors float16 (85,7 MB) | Apache-2.0 | Conversión determinista, salida idéntica al original |
| timm/coatnet_1_rw_224.sw_in1k | no disponible | 224x224 | safetensors float32 (167,0 MB) | Apache-2.0 | Modelo base sin cuantizar |
| Otras variantes CoAtNet de timm (nano, 0, etc.) | no disponible | 224x224 | safetensors | Apache-2.0 | Distinto tamaño de arquitectura; no comparable en parámetros con los datos disponibles |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta agentes ni tool calling. Cualquier uso en ese sentido es un error de categoría.
- Solo clasifica en las 1000 clases de ImageNet-1k; su utilidad fuera de ese vocabulario es limitada sin reentrenamiento de la cabeza.
- No se han publicado métricas de precisión (top-1, top-5) en la información disponible, por lo que no se puede afirmar su calidad predictiva a partir de esta ficha.
- La equivalencia numérica verificada se refiere a los tensores que el runner de fastforks mantiene y a la salida del modelo; no cubre otros entornos de ejecución ni otras versiones de torch o CUDA.
- Es un rehost no oficial: fastforks declara no estar afiliado a los autores del modelo. Los derechos de autor permanecen en los autores originales.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar el archivo `NOTICE` que describe el cambio y verificar la licencia declarada por timm para el checkpoint concreto.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de clasificaciones erróneas o poco calibradas en imágenes fuera de la distribución de ImageNet.
- Sesgos: no documentados en la información disponible; los sesgos del dataset ImageNet-1k son heredados del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado ni idiomas indicados.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/coatnet-1-rw-224-sw-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/coatnet_1_rw_224.sw_in1k/tree/39eb489f432a7e7a09b96ba1a28d8a68a2747bce
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Referencia de licencia citada por el autor: https://huggingface.co/timm/coatnet_nano_rw_224.sw_in1k

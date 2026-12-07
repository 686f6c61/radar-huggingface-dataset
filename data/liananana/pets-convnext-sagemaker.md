# liananana/pets-convnext-sagemaker

## Resumen

`liananana/pets-convnext-sagemaker` es un modelo de clasificación de imágenes especializado en razas de perros y gatos, desarrollado por el usuario `liananana` como demostración para una clase de computación distribuida. Se trata de un ajuste fino (fine-tuning) del modelo base `facebook/convnext-tiny-224`, una CNN de la familia ConvNeXt con aproximadamente 27,8 millones de parámetros, entrenado sobre el dataset Oxford-IIIT Pet para distinguir entre 37 razas felinas y caninas. El modelo resuelve una tarea acotada de visión por computador: dada una fotografía de un perro o un gato, devuelve la etiqueta de raza correspondiente entre las 37 clases del dataset.

El ajuste se realizó mediante un trabajo de entrenamiento de Amazon SageMaker sobre una instancia `ml.g6.xlarge`, con 5 épocas, alcanzando una precisión de validación del 94,6% sobre 1.471 imágenes de validación. El modelo se publica en formato `safetensors` y `onnx`, e incluye compatibilidad declarada con `transformers.js` y con endpoints de SageMaker, lo que facilita su despliegue tanto en navegador como en la nube de AWS. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

Por su naturaleza, no es un modelo de propósito general ni un LLM: no genera texto, no razona y no soporta instrucciones en lenguaje natural. Su relevancia es la de un ejemplo práctico y reproducible de fine-tuning de un clasificador de imágenes moderno con despliegue en la nube, útil para quienes quieran evaluar el flujo completo (dataset, entrenamiento gestionado, exportación ONNX y publicación en Hugging Face).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura, variante tiny, 224x224) |
| Parámetros totales | 27.848.581 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible (se publica safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en ConvNeXt, una red neuronal convolucional diseñada para competir con transformers de visión modernos mediante la adopción de decisiones de diseño propias de estos (convoluciones depthwise de 7x7, normalización LayerNorm, activación GELU y proporción invertida de canales). La variante tiny opera sobre entradas de 224x224 píxeles y, en su versión original de Facebook, se preentrenó sobre ImageNet-1k. El ajuste fino aquí realizado reemplaza la cabeza de clasificación para adaptarla a las 37 clases del dataset Oxford-IIIT Pet.

El entrenamiento se ejecutó como un trabajo de SageMaker (`pets-pytorch-2026-12-06-20-18-28-204`) en una instancia `ml.g6.xlarge`, con 5 épocas y 269 segundos facturables. El dataset se dividió de forma estratificada 80/20, resultando en 5.878 imágenes de entrenamiento y 1.471 de validación. No se documentan detalles sobre la función de pérdida, el optimizador, la tasa de aprendizaje ni técnicas de aumento de datos, ni si se aplicó algún tipo de regularización adicional. Tampoco se especifica si hubo RLHF, DPO o cualquier etapa de alineación, algo esperable en un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes de perros y gatos en 37 razas concretas (12 razas felinas y 25 caninas, entre ellas Abyssinian, Bengal, Birman, Bombay, British Shorthair, Egyptian Mau, Maine Coon, Persian, Ragdoll, Russian Blue, Siamese, Sphynx, American Bulldog, Beagle, Boxer, Chihuahua, Pomeranian, Pug, Shiba Inu, Yorkshire Terrier, entre otras).
- Salida de etiquetas de clase con puntuaciones de probabilidad a través del pipeline `image-classification` de Transformers.
- Exportación a ONNX y compatibilidad declarada con `transformers.js`, lo que permite inferencia en navegador o en entornos JavaScript.
- Compatibilidad con endpoints de SageMaker (tag `endpoints_compatible`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general más allá de la clasificación de razas, audio ni modo thinking.
- Capacidades multilingües: no aplica, ya que no procesa lenguaje natural.

## Casos de uso

- Demostración docente de fine-tuning y despliegue: el modelo sirve como ejemplo completo del ciclo de vida de un clasificador de imágenes, desde el dataset hasta el endpoint en SageMaker, adecuado para asignaturas de computación distribuida o MLOps.
- Clasificación automática en aplicaciones de refugios y protectoras: etiquetar fotografías de animales entrantes para organizar adopciones por raza, aprovechando la precisión del 94,6% en validación sobre el dominio del dataset.
- Prototipado de apps móviles o web con `transformers.js`: al disponer de ONNX y compatibilidad con JavaScript, se puede integrar un clasificador de razas en el navegador sin backend, útil para demos interactivas.
- Filtrado y organización de galerías fotográficas: clasificar lotes de imágenes de mascotas para etiquetarlas automáticamente en un sistema de gestión de activos digitales.
- Verificación de razas en plataformas de venta o adopción: como componente auxiliar para validar la raza declarada en anuncios, siempre con revisión humana dada la naturaleza probabilística del modelo.
- Base para transfer learning en dominios relacionados: al ser un ConvNeXt tiny ya ajustado a un dominio visual de animales, puede servir como punto de partida para tareas como detección de especies o clasificación de otras categorías zoológicas.
- Pruebas de integración de endpoints SageMaker: útil como modelo ligero para validar pipelines de despliegue, monitorización y escalado en AWS antes de pasar a modelos mayores.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Precisión de validación | 94,6% | Sobre 1.471 imágenes de validación del split 80/20 de Oxford-IIIT Pet |
| Épocas | 5 | Entrenamiento en SageMaker |
| Tiempo facturable | 269 segundos | Instancia ml.g6.xlarge |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet top-1, etc.) en la información disponible. El único dato de rendimiento es la precisión de validación reportada por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~27,8 millones de parámetros, los pesos en fp32 ocupan aproximadamente 111 MB; en fp16, unos 56 MB. La VRAM real necesaria es mínima, del orden de 1-2 GB incluyendo activaciones y buffers para lotes pequeños.
- GPU recomendadas: cualquier GPU moderna es suficiente; para producción en lote se puede usar T4, L4, A10G o A100, aunque el modelo está claramente sobredimensionado para estas GPUs. En CPU también es viable con latencias aceptables.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de Transformers, ONNX Runtime, `transformers.js` en navegador, endpoints de SageMaker (según el tag del repo), y potencialmente TorchServe o contenedores propios. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI, que están orientados a LLMs.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU para una sola imagen, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liananana/pets-convnext-sagemaker | 27,8 M | Clasificación de 37 razas | no aplica | cc-by-sa-4.0 | Hugging Face, ONNX, SageMaker |
| facebook/convnext-tiny-224 | ~28 M | Clasificación ImageNet-1k (1000 clases) | no aplica | cc-by-nc-4.0 (según modelo base original) | Hugging Face |
| google/vit-base-patch16-224 | ~86 M | Clasificación ImageNet-1k | no aplica | apache-2.0 | Hugging Face |
| timm/convnext_tiny.fb_in22k | ~28 M | Clasificación ImageNet-22k | no aplica | depende del checkpoint timm | Hugging Face / timm |

La comparación directa con estos modelos es limitada porque el modelo de `liananana` está especializado en 37 clases de razas de mascotas, mientras que los alternativos son clasificadores genéricos de ImageNet. No se dispone de datos de rendimiento comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo reconoce las 37 razas del dataset Oxford-IIIT Pet; cualquier otra raza o especie será forzada a una de esas clases, generando predicciones incorrectas con alta confianza potencial.
- Riesgo de sesgo hacia las condiciones del dataset: las imágenes de Oxford-IIIT Pet tienen una distribución concreta de iluminación, encuadre y calidad; el rendimiento puede degradarse en fotos de usuarios reales (móvil, poca luz, oclusiones).
- No se documentan análisis de sesgo por raza, color de pelaje o procedencia de las imágenes, por lo que no se puede descartar un rendimiento desigual entre clases.
- Riesgo de alucinación en sentido figurado: al ser un clasificador, siempre devuelve una etiqueta con probabilidad, aunque la imagen no contenga un perro o un gato; no existe una clase "desconocido".
- Licencia cc-by-sa-4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; conviene revisar las implicaciones si se integra en un producto propietario.
- El modelo base `facebook/convnext-tiny-224` tiene su propia licencia (originalmente cc-by-nc-4.0 en algunos checkpoints), lo que puede imponer restricciones adicionales que deben verificarse antes de un uso comercial.
- No apto para diagnóstico veterinario ni para identificación oficial de raza; su uso debe ser auxiliar y con supervisión humana.
- Sin mantenimiento ni comunidad: 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026; no hay garantía de soporte, actualizaciones ni corrección de errores.
- Al ser un modelo de visión, no procesa texto ni instrucciones; no debe confundirse con un LLM multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liananana/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Dataset en Hugging Face: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Paper de ConvNeXt: https://arxiv.org/abs/2201.03545
- Paper de Oxford-IIIT Pet (Parkhi et al., CVPR 2012): https://www.robots.ox.ac.uk/~vgg/publications/2012/parkhi12a/parkhi12a.pdf
- Documentación de Amazon SageMaker: https://docs.aws.amazon.com/sagemaker/
- Transformers.js: https://huggingface.co/docs/transformers.js

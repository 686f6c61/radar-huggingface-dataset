# mobilint/DeiT3_Base_Patch16_384

## Resumen

DeiT3_Base_Patch16_384 es la versión cuantizada y empaquetada en formato MXQ del modelo de clasificación de imágenes DeiT III (Data-efficient image Transformer v3) en su variante Base con parches de 16x16 y resolución de entrada de 384x384, publicado por la empresa Mobilint. El modelo original proviene de la librería `timm` de Hugging Face (checkpoint `deit3_base_patch16_384.fb_in1k`, entrenado por Meta AI sobre ImageNet-1k) y esta ficha corresponde a la conversión que Mobilint realiza para su ecosistema de aceleración hardware/software propio, denominado Aries-RB.

El modelo resuelve el problema de clasificación de imágenes en 1.000 clases (ImageNet-1k), ofreciendo una alternativa de Vision Transformer (ViT) con entrenamiento data-efficient que alcanza un 85,01 % de top-1 accuracy sobre el conjunto de validación de ImageNet (50.000 muestras). Su relevancia radica en que es un artefacto listo para despliegue en el runtime de Mobilint, con modos de ejecución precompilados (`single`, `multi`, `global4`, `global8`) y métricas de retención de precisión tras la cuantización (99,91 % respecto al modelo original), lo que facilita integrar un backbone ViT en pipelines de inferencia optimizados.

La ficha se centra en el artefacto publicado por Mobilint, no en el modelo DeiT III original de Meta, aunque se resumen las características heredadas de este último cuando la información lo permite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DeiT III, patch size 16x16, resolución de entrada 384x384 |
| Parametros totales | No disponible en la información proporcionada (la variante DeiT III Base de `timm` tiene del orden de 86 M, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Cuantización asimétrica (`variant: asym`) en formato MXQv7; modos de ejecución `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint), empaquetado como `aries-rb/`; el modelo base está en formato `timm`/PyTorch |
| Tamano del artefacto MXQ | 94.636.414 bytes (aproximadamente 90 MB) |
| Tamano del repositorio | 1,4 GB |
| Hash SHA-256 | `4e35f59e9a210dbe5a0f3252dcd6e8c0cb291e4257723dbea8297065c7817cdb` |
| Pipeline | `image-classification` |
| Modelo base | `timm/deit3_base_patch16_384.fb_in1k` |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer de la familia DeiT III, desarrollada por Meta AI. DeiT III introduce mejoras en el procedimiento de entrenamiento (regularización, aumento de datos, destilación y ajuste de hiperparámetros) que permiten entrenar transformers de visión de forma eficiente en datos, compitiendo con redes convolucionales clásicas en ImageNet-1k. La variante Base con patch size 16 y resolución 384x384 procesa la imagen dividiéndola en parches de 16x16 píxeles, que se proyectan linealmente y se tratan como tokens en un transformer estándar con atención multi-cabeza.

El artefacto publicado por Mobilint es una conversión cuantizada del checkpoint `timm/deit3_base_patch16_384.fb_in1k` al formato MXQv7, con cuantización asimétrica. Según la model card, la verificación de release (release 1.5.1, run `20261205T091501Z-b87e84f7`, toolchain `2ce0bc8a4676`) reporta una retención de precisión top-1 del 99,91 % respecto al modelo original, lo que indica que la cuantización introduce una degradación mínima. No se proporcionan detalles sobre el dataset de calibración de la cuantización ni sobre el esquema exacto de cuantización por capa.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (backbone ViT) para tareas downstream, aunque no se documenta explícitamente en la ficha.
- Ejecución optimizada en el runtime de Mobilint (Aries-RB) con cuatro modos de compilación: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües, al ser un modelo puramente de visión.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Clasificación automática de imágenes en producción: el modelo etiqueta imágenes en las 1.000 categorías de ImageNet con un 85,01 % de top-1, adecuado para sistemas de moderación de contenido, organización de fototecas o etiquetado automático en plataformas de e-commerce.
- Backbone para transfer learning en dominios específicos: al ser un ViT Base preentrenado en ImageNet-1k, puede servir como extractor de características congelado o ajustado finamente para tareas de clasificación médica, industrial o de inspección visual.
- Sistemas de visión embebidos con aceleración Mobilint: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` están pensados para ejecutarse en el stack Aries-RB de Mobilint, lo que permite desplegar el modelo en dispositivos con NPU o aceleradores compatibles.
- Filtrado y enrutamiento en pipelines de datos: clasificar imágenes entrantes antes de enviarlas a modelos más costosos (por ejemplo, un VLM) para reducir el coste computacional.
- Verificación de releases y benchmarking interno: el artefacto incluye métricas reproducibles (release check, hashes, protocolo de evaluación) útiles para comparar el rendimiento de la cuantización frente al modelo original en entornos de CI.
- Investigación en cuantización y compilación de modelos: el repositorio documenta el toolchain y los modos de ejecución, lo que lo convierte en un caso de estudio para evaluar la retención de precisión tras cuantización asimétrica en ViT.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,8501 (85,01 %) | Release check 1.5.1, run `20261205T091501Z-b87e84f7` |
| ImageNet-1k (val, 50.000 muestras) | Retención top-1 vs. modelo original | 99,91 % | Calculado sobre el modelo base `timm/deit3_base_patch16_384.fb_in1k` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto MXQ ocupa aproximadamente 90 MB, por lo que la huella de memoria del modelo es reducida; no se especifica la memoria total necesaria incluyendo activaciones y buffers del runtime.
- GPU recomendadas: no disponible. El artefacto está orientado al runtime Aries-RB de Mobilint, no a GPUs genéricas; no se documentan GPU concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: runtime de Mobilint (Aries-RB) con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeiT3_Base_Patch16_384 (Mobilint, MXQ) | No disponible (variante Base de DeiT III) | Imagen 384x384 | Top-1 ImageNet 85,01 % | Apache 2.0 | Hugging Face (mobilint) |
| DeiT III Base Patch16 384 (`timm`, modelo base) | No disponible en la ficha | Imagen 384x384 | Top-1 ImageNet de referencia (la retención del 99,91 % implica un valor muy cercano al 85,01 %) | Apache 2.0 | Hugging Face (`timm`) |
| Otras variantes ViT Base de `timm` (p. ej. ViT-B/16) | No disponible en la ficha | Imagen 224x224 o 384x384 | No disponible | Apache 2.0 (según checkpoint) | Hugging Face (`timm`) |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas más allá del propio modelo base.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para clasificación en las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto sin ajuste fino.
- Riesgo de sesgo heredado del dataset ImageNet-1k y del checkpoint original de `timm`; no se documentan análisis de sesgo en la ficha.
- La cuantización asimétrica reduce la precisión en un 0,09 % (retención del 99,91 %), degradación pequeña pero no nula; en dominios distintos de ImageNet el impacto podría ser mayor y no está medido.
- El formato MXQv7 es propietario de Mobilint y requiere su runtime Aries-RB; no es directamente cargable en PyTorch, ONNX Runtime estándar ni otras herramientas convencionales sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `timm/deit3_base_patch16_384.fb_in1k` debe verificarse por separado para confirmar que su licencia es compatible.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- El repositorio tiene un tamaño de 1,4 GB frente a los ~90 MB del artefacto MXQ, lo que sugiere que contiene artefactos adicionales no descritos en la ficha; conviene revisar el contenido antes de descargarlo en entornos con cuota de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeiT3_Base_Patch16_384
- Repositorio de artefactos Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT3_Base_Patch16_384
- Repositorio `timm` (origen del modelo base): https://github.com/huggingface/pytorch-image-models
- Modelo base en `timm`: `timm/deit3_base_patch16_384.fb_in1k` (referenciado en la model card; no se proporciona URL directa en la información disponible)

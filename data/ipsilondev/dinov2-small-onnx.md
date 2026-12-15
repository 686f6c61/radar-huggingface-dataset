# ipsilondev/dinov2-small-onnx

## Resumen

`ipsilondev/dinov2-small-onnx` es una conversión a ONNX con cuantización INT8 dinámica del modelo de visión `facebook/dinov2-small`, un transformer de extracción de características visuales entrenado de forma auto-supervisada por Meta AI. El artefacto está pensado para inferencia nativa en dispositivo mediante la API Java/Kotlin de ONNX Runtime, y su autor lo emplea en la aplicación Android Tap2Count para calcular similitud entre recortes de imagen a partir de embeddings de 384 dimensiones.

El modelo conserva la arquitectura y los pesos de DINOv2 Small (aproximadamente 22 millones de parámetros en su versión original) y expone una única entrada de imagen de 224x224 píxeles RGB normalizada con estadísticas de ImageNet. La salida es un tensor `last_hidden_state` de forma `[N, 257, 384]`, donde el token CLS (posición 0) actúa como embedding global de la imagen, equivalente al `pooler_output` del modelo PyTorch.

Su relevancia práctica es acotada pero concreta: permite ejecutar un backbone visual de calidad en dispositivos móviles sin GPU dedicada, con un fichero de pesos de solo 25,1 MB y una degradación medida frente a FP32 de entre 0,966 y 0,992 de similitud coseno en el embedding CLS. Es un ejemplo de empaquetado de un modelo de visión para producción on-device, no un modelo nuevo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT) DINOv2 Small, con token CLS y destilación de DINOv2 |
| Parámetros totales | No disponible explícitamente en la información proporcionada (el modelo base DINOv2 Small ronda los 22 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija de 224x224 píxeles, 257 tokens de salida) |
| Tipos de cuantización | INT8 dinámica por canal (solo operadores MatMul, pesos QInt8) mediante `quantize_dynamic` de ONNX Runtime 1.23.2 |
| Idiomas soportados | No disponible (modelo de extracción de características visuales, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_quantized.onnx`, 25,1 MB, SHA-256 `43d7519c3706c5453f1e616923f34f5b7ecba2f97eb2111d7d0bac73b276f333`) |

## Arquitectura y entrenamiento

El modelo subyacente es DINOv2 Small, un Vision Transformer de Meta AI presentado en el artículo *DINOv2: Learning Robust Visual Features without Supervision* (Oquab et al., 2023). DINOv2 se entrena de forma auto-supervisada combinando objetivos de destilación DINO e iBOT sobre un corpus de imágenes sin etiquetas, lo que produce representaciones visuales densas y transferibles a tareas de clasificación, recuperación, segmentación y detección sin ajuste fino extensivo.

Esta ficha concreta no reentrena el modelo: parte del export ONNX FP32 de `Xenova/dinov2-small` (revisión `c2bb04a51fab207c420665f1946016107bffc701`, SHA-256 `83141175ec78b4ff9a2bb58a4c7c264ba0054d1c2e122e5a8114b79a8d4179ea`) y aplica cuantización dinámica INT8 por canal restringida a operadores MatMul. Los ficheros `config.json` y `preprocessor_config.json` se mantienen sin cambios respecto al export original, y el script `quantize.py` documenta el paso exacto de cuantización. La innovación técnica del artefacto es exclusivamente de empaquetado: reducir el peso a 25,1 MB con pérdida mínima de fidelidad en el embedding CLS.

## Capacidades

- Extracción de características visuales: genera un embedding global de 384 dimensiones por imagen a partir del token CLS.
- Representaciones por parche: la salida `last_hidden_state` de forma `[N, 257, 384]` incluye, además del CLS, 256 tokens correspondientes a los parches de 16x16 de la imagen de entrada, útiles para tareas densas.
- Similitud entre imágenes: comparación mediante similitud coseno tras normalizar L2 el embedding CLS, aplicable a búsqueda, deduplicación y clustering.
- Procesamiento por lotes: la dimensión `N` de entrada y salida admite lotes de imágenes.
- Inferencia on-device: compatible con ONNX Runtime, incluida la API Java/Kotlin para Android.
- Sin capacidades de texto: no es un modelo generativo, no soporta tool calling, agentes, razonamiento multi-paso ni diálogo.
- Sin capacidades multimodales de audio o vídeo: la entrada es estrictamente una imagen RGB de 224x224.

## Casos de uso

- Similitud entre recortes de imagen en aplicaciones móviles: el caso de uso declarado por el autor en Tap2Count. Se extrae el embedding CLS de cada recorte, se normaliza L2 y se calcula similitud coseno para agrupar o contar objetos visualmente parecidos sin salir del dispositivo.
- Búsqueda visual y recuperación de imágenes: indexar un catálogo de imágenes mediante embeddings de 384 dimensiones y recuperar las más cercanas a una consulta; adecuado porque DINOv2 produce representaciones robustas sin necesidad de etiquetas.
- Deduplicación de imágenes: detectar imágenes repetidas o casi idénticas en un repositorio comparando embeddings con un umbral de similitud coseno; el bajo tamaño del modelo permite procesar lotes grandes en CPU.
- Clasificación con cabeza lineal ligera: usar el embedding CLS como entrada de un clasificador simple entrenado con pocas muestras etiquetadas, aprovechando la calidad de las características auto-supervisadas de DINOv2.
- Segmentación y tareas densas: emplear los 256 tokens de parche de `last_hidden_state` como características por posición para segmentación semántica o estimación de profundidad con cabezas ligeras adicionales.
- Filtrado y moderación visual en el borde: descartar o marcar imágenes candidatas en el dispositivo antes de enviarlas a un servidor, reduciendo tráfico y coste de cómputo en la nube.
- Prototipado rápido de pipelines de visión: al ser un ONNX de 25,1 MB con licencia Apache-2.0, sirve para validar prototipos de recuperación visual en entornos sin GPU.

## Benchmarks y rendimiento

La model card proporciona una única evaluación: fidelidad del embedding CLS cuantizado frente al modelo FP32, medida como similitud coseno sobre imágenes de COCO val2017 (imágenes completas y recortes aleatorios redimensionados a 224).

| Modelo | 40 recortes: mínimo / media | 110 recortes: mínimo / media |
|---|---|---|
| Esta ficha (QInt8 por canal) | 0,980 / 0,992 | 0,966 / 0,989 |
| `Xenova/dinov2-small` `onnx/model_quantized.onnx` | 0,962 / 0,985 | 0,925 / 0,983 |

No se han publicado resultados de benchmarks estándar (ImageNet, MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero de pesos ocupa 25,1 MB, por lo que la inferencia cabe holgadamente en memoria de cualquier dispositivo móvil o CPU moderna.
- GPU recomendadas: no se especifican; el caso de uso declarado es inferencia nativa en Android con ONNX Runtime, sin GPU dedicada.
- Compatibilidad con GPU de consumo: sí, cualquier GPU de consumo puede ejecutar el modelo dado su tamaño reducido, aunque no hay datos de rendimiento publicados.
- Opciones de despliegue: ONNX Runtime (incluida la API Java/Kotlin de Android), y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ipsilondev/dinov2-small-onnx` (esta ficha) | No disponible (base DINOv2 Small, ~22 M) | Imagen 224x224, salida 257x384 | Similitud coseno CLS frente a FP32: 0,966-0,992 | Apache-2.0 | Hugging Face, ONNX INT8 |
| `facebook/dinov2-small` | ~22 M | Imagen 224x224 | Modelo de referencia FP32 | Apache-2.0 | Hugging Face, PyTorch |
| `Xenova/dinov2-small` | ~22 M | Imagen 224x224 | Similitud coseno CLS frente a FP32: 0,925-0,985 (su versión cuantizada) | Apache-2.0 | Hugging Face, ONNX (FP32 y cuantizado) |

La diferencia relevante entre esta ficha y la versión cuantizada de Xenova es la fidelidad del embedding CLS: la cuantización por canal de este artefacto mantiene un mínimo de 0,966 frente al 0,925 de Xenova en el conjunto de 110 recortes.

## Limitaciones y advertencias

- Modelo de visión sin capacidades de texto ni generación: no debe evaluarse ni usarse como modelo de lenguaje.
- Entrada fija de 224x224 píxeles: imágenes de mayor resolución deben redimensionarse, lo que puede perder detalle en objetos pequeños.
- La cuantización INT8 introduce una degradación medible del embedding (hasta 0,966 de similitud coseno en el peor caso reportado); para tareas sensibles a la precisión conviene validar contra el modelo FP32.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0,0 GB pese a contener un fichero de 25,1 MB: conviene verificar la integridad del fichero con el SHA-256 publicado antes de usarlo en producción.
- No hay información sobre sesgos del modelo base DINOv2 en la documentación proporcionada; al tratarse de un modelo entrenado con datos web no etiquetados, es razonable esperar sesgos de representación, pero no se cuantifican aquí.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- No se documentan requisitos de normalización más allá de la media y desviación de ImageNet indicadas; usar otra normalización degradará los embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/ipsilondev/dinov2-small-onnx
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Export ONNX de origen: https://huggingface.co/Xenova/dinov2-small
- Artículo DINOv2 (Oquab et al., 2023): no se proporciona URL en la información disponible.

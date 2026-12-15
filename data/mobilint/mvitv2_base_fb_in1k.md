# mobilint/mvitv2_base_fb_in1k

## Resumen

mvitv2_base_fb_in1k es una conversión y empaquetado del modelo de clasificación de imágenes MViTv2-Base entrenado por Meta AI (Facebook Research) sobre ImageNet-1k, redistribuido por Mobilint en formato MXQv7 para su toolchain de compilación e inferencia (librería `mobilint`, familia de aceleradores Aries-RB). El checkpoint original procede de `timm/mvitv2_base.fb_in1k` del repositorio `pytorch-image-models` de Hugging Face, y esta publicación añade artefactos compilados y una verificación de release reproducible.

El modelo resuelve clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia aquí no es la arquitectura en sí (MViTv2 es un transformer jerárquico multiescala presentado en 2022), sino que Mobilint publica el artefacto ya compilado para su runtime, con precisión top-1 verificada de 0,84378 sobre las 50.000 imágenes de validación de ImageNet y una retención del 99,92 % respecto al modelo de referencia. Está pensado para despliegue en hardware Aries-RB, no para inferencia genérica en GPU.

La ficha describe el artefacto tal como se publica: un clasificador de imágenes de visión por computador, sin capacidades de generación de texto, razonamiento ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MViTv2-Base (Multiscale Vision Transformer v2, transformer jerárquico con atención por pooling multiescala) |
| Parametros totales | no disponible en la información proporcionada (MViTv2-Base ronda los 51 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen; resolución de entrada no disponible) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos de compilación `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet-1k en inglés) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (artefacto compilado, 80.591.017 bytes, SHA-256 `54446e2fb81f100c245fa4ef247e8950d01ba791c5ff520a775534380e865d3d`); el checkpoint original es de timm |
| Pipeline | image-classification |
| Librería | mobilint |
| Tamaño del repositorio | 0,1 GB |
| Dataset de entrenamiento | ImageNet-1k |

## Arquitectura y entrenamiento

MViTv2 (Multiscale Vision Transformer v2) es un transformer jerárquico para visión que aplica pooling de tokens en múltiples escalas para construir una pirámide de resoluciones, combinando atención global con atención local y reduciendo el coste computacional frente a un ViT plano. La variante Base se entrenó sobre ImageNet-1k con el pipeline de `timm` (augmentaciones estándar de la receta `fb_in1k`), según indica la model card al remitir al README de `timm/mvitv2_base.fb_in1k`.

La aportación de esta publicación de Mobilint no es el entrenamiento, sino la compilación y empaquetado: el artefacto MXQv7 se genera con la toolchain `2ce0bc8a4676` y el release check 1.5.1 (run `20261205T111608Z-3d60b656`), con esquema de inferencia `all` y soporte para los modos `single`, `multi`, `global4` y `global8`. No se documentan detalles de RLHF, DPO ni datos adicionales de ajuste; es un clasificador supervisado puro.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (top-1 de 0,84378 en validación).
- Extracción de características visuales intermedias mediante el backbone MViTv2 (uso típico en `timm`, aunque no se documenta explícitamente en la model card).
- Inferencia compilada para el runtime de Mobilint sobre aceleradores Aries-RB, con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión generativa, audio ni capacidades multilingües: es un modelo discriminativo de visión.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el artefacto MXQv7 está compilado para el runtime de Mobilint, por lo que se integra directamente en pipelines de inferencia en borde con los modos `single`/`multi`/`global4`/`global8` según el presupuesto de latencia y memoria.
- Etiquetado automático de catálogos de producto: clasificar fotografías en 1.000 categorías de ImageNet como punto de partida para taxonomías comerciales, con una precisión top-1 verificada del 84,4 %.
- Filtrado y moderación de contenido visual: descartar o priorizar imágenes por categoría antes de un análisis más costoso, aprovechando la baja huella del modelo (80 MB de artefacto).
- Extracción de embeddings para búsqueda visual: usar el backbone MViTv2-Base de `timm` como extractor de características y construir índices de similitud para recuperación de imágenes.
- Validación de pipelines de despliegue: el release check reproducible (run, toolchain y SHA-256 documentados) sirve como caso de prueba para verificar que una instalación de Aries-RB reproduce la precisión esperada.
- Baseline en investigación de visión: comparar recetas de cuantización o compilación propias contra la retención del 99,92 % publicada, usando el mismo conjunto de validación de 50.000 imágenes.
- Preprocesado en cadenas de visión más complejas: como clasificador rápido de primera etapa que decide qué imágenes requieren un modelo mayor (detección, segmentación o VLM).

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,84378 | val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-3d60b656`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | retención top-1 | 99,9242 % | val, 50.000 muestras | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQv7 ocupa 80.591.017 bytes (unos 77 MiB), pero no se especifica el consumo de memoria del runtime ni la memoria del acelerador.
- GPU recomendadas: no se documentan GPU de propósito general; el modelo está compilado para la familia de aceleradores Aries-RB de Mobilint.
- Compatibilidad con GPU de consumo: no disponible. No se indica soporte para RTX 4090, RTX 3090 ni similares; el formato MXQv7 no es un formato estándar de PyTorch/ONNX ejecutable directamente en CUDA.
- Opciones de despliegue: runtime de Mobilint (librería `mobilint`) con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes). El checkpoint original de `timm` puede cargarse con PyTorch/timm si se dispone de los pesos fuente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mvitv2_base_fb_in1k (esta ficha) | no disponible en la model card (MViTv2-Base) | imagen; resolución no disponible | top-1 0,84378 en ImageNet-1k val | Apache-2.0 | Hugging Face (mobilint), formato MXQv7 |
| timm/mvitv2_base.fb_in1k | no disponible en la información | imagen | no disponible en la información | Apache-2.0 (checkpoint) | Hugging Face (timm), pesos PyTorch |
| Otras variantes MViTv2 (small, large) | no disponible en la información | imagen | no disponible en la información | Apache-2.0 (timm) | Hugging Face (timm) |
| ViT-Base/16 (referencia de la misma familia de tamaño) | no disponible en la información | imagen | no disponible en la información | Apache-2.0 (timm) | Hugging Face (timm) |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet-1k: no generaliza a categorías fuera de ese vocabulario ni ofrece descripciones en lenguaje natural.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clase, sesgos geográficos y culturales en las anotaciones); no se documenta ninguna mitigación.
- Riesgo de alucinación en el sentido de falsos positivos de clasificación: el modelo siempre asigna una de las 1.000 etiquetas, incluso ante imágenes fuera de distribución; no hay clase "desconocido" ni puntuación de abstención documentada.
- El artefacto distribuido es MXQv7, específico del runtime de Mobilint: no es portable a PyTorch, ONNX Runtime o TensorRT sin reconversión. La etiqueta `onnx` aparece en los tags, pero el formato declarado en el JSON es MXQv7.
- La licencia Apache-2.0 cubre el código de timm y la model card del checkpoint; la model card advierte que "la licencia upstream sigue siendo aplicable; la publicación no otorga derechos adicionales". No se registró un hallazgo sobre los términos del dataset ImageNet-1k, por lo que conviene revisar las condiciones de uso de ImageNet antes de un despliegue comercial.
- No se documentan la resolución de entrada, el preprocesado exacto ni el top-5, datos necesarios para reproducir la evaluación fuera del release check.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación/actualización es 2026-12-15: es una publicación reciente y sin validación comunitaria independiente.
- No hay soporte multilingüe ni de texto: cualquier caso de uso que requiera lenguaje natural debe combinarse con otro modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/mvitv2_base_fb_in1k
- Checkpoint original en timm: https://huggingface.co/timm/mvitv2_base.fb_in1k/blob/14b8bb1a14c47daf9bc4caee7cb2b7953ffb38a4/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mvitv2_base_fb_in1k

# mobilint/resnet34d_ra2_in1k

## Resumen

`mobilint/resnet34d_ra2_in1k` es una conversión a formato MXQ (MXQv7) del conocido clasificador de imágenes ResNet-34D entrenado con el esquema de aumento de datos RandAugment 2 y pesos preentrenados en ImageNet-1k, originalmente publicado por el proyecto `timm` (pytorch-image-models) de Hugging Face. El modelo lo redistribuye Mobilint dentro de su catálogo de modelos compilados para su toolchain de inferencia (carpeta `aries-rb`), con el objetivo de ofrecer un checkpoint listo para desplegar en sus aceleradores y entornos de ejecución.

Se trata de una red convolucional clásica de tipo ResNet con variante "D" (deep stem con tres convoluciones de 3x3 en el bloque inicial), no de un transformer ni de un modelo de lenguaje. Su relevancia actual es la de un baseline de clasificación de imágenes ligero (22,6 MB en disco en formato MXQv7) con licencia Apache-2.0 y una precisión top-1 verificada de 0,78388 sobre las 50.000 imágenes de validación de ImageNet, lo que lo hace útil como referencia reproducible en pipelines de visión por computador.

La ficha describe tanto el checkpoint original de `timm` como la versión compilada de Mobilint, indicando explícitamente qué datos provienen de la model card y cuáles no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-34D (CNN residual, variante deep stem), esquema de entrenamiento RandAugment 2 (`ra2`) |
| Parámetros totales | no disponible en la información proporcionada (ResNet-34 estándar ronda los 21,8 M, pero no se confirma en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen; resolución no especificada en la model card) |
| Tipos de cuantización | no disponible (el artefacto es MXQv7; no se detallan niveles de cuantización) |
| Idiomas soportados | no aplica / no disponible (clasificación de imágenes, sin etiquetas de idioma) |
| Licencia | Apache-2.0 (código de `timm` Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (artefacto `aries-rb/`, 22.587.331 bytes, SHA-256 `782c6578...79820a`); el checkpoint original de `timm` se distribuye en safetensors/pytorch |

## Arquitectura y entrenamiento

El modelo es una ResNet-34 en su variante "D", una red neuronal convolucional residual con bloques de dos convoluciones 3x3 y conexiones residuales, donde el stem inicial emplea tres convoluciones 3x3 en lugar de una sola 7x7. El sufijo `ra2` indica que el entrenamiento utilizó RandAugment 2 como política de aumento de datos, y `in1k` que los pesos se preentrenaron en ImageNet-1k (1.000 clases). El código de referencia y los pesos originales provienen del repositorio `huggingface/pytorch-image-models` (timm).

La versión publicada por Mobilint no reentrena el modelo: lo compila y empaqueta en formato MXQv7 mediante su toolchain (release check 1.5.1, run `20261205T111608Z-4ab44df2`, toolchain hash `2ce0bc8a4676`). El artefacto admite los modos de ejecución `single`, `multi`, `global4` y `global8`, y el esquema de inferencia compilado es `all`. No se documentan en la model card detalles sobre el dataset de entrenamiento más allá de ImageNet-1k, ni sobre técnicas de regularización, optimizador o número de épocas. Tampoco se indica si hubo destilación, poda o cuantización durante la conversión.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (predicción top-1 y top-k).
- Extracción de características visuales intermedias (útil como backbone congelado para tareas downstream, aunque la model card no lo documenta explícitamente).
- Inferencia en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente discriminativo de visión.
- No se documentan capacidades de detección, segmentación, visión-lenguaje ni audio.

## Casos de uso

- Clasificación de imágenes en producción con requisitos de huella reducida: el artefacto MXQv7 ocupa 22,6 MB y ofrece 0,78388 de top-1 en ImageNet, adecuado para servicios de etiquetado automático en entornos con memoria limitada.
- Baseline reproducible para comparativas de precisión: al incluir el hash del toolchain, el run_id y los hashes de anotaciones y lista de muestras, permite reproducir la evaluación top-1 sobre las 50.000 imágenes de validación y comparar frente a otras versiones compiladas.
- Filtrado y triaje de imágenes en pipelines de datos: clasificar grandes volúmenes de imágenes antes de entrenar modelos mayores, usando el modo `multi` o `global4`/`global8` para procesar lotes en paralelo.
- Backbone congelado para transferencia de aprendizaje: extraer representaciones y entrenar una cabeza lineal o un clasificador ligero para dominios específicos (defectos industriales, productos, especies), aprovechando la licencia Apache-2.0.
- Moderación y organización de contenido visual en aplicaciones web: categorización automática de imágenes subidas por usuarios en las 1.000 clases de ImageNet como primera capa de un sistema de etiquetado.
- Validación de despliegues en hardware Mobilint: usar el modelo como caso de prueba del toolchain y del runtime `aries-rb` antes de portar modelos propios, verificando los modos de ejecución soportados.
- Docencia e investigación en visión por computador: ejemplo ligero y de licencia permisiva para estudiar el efecto de RandAugment 2 y de la variante deep stem de ResNet-34.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,78388 | 50.000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-4ab44df2` |
| ImageNet-1k | Retención top-1 | 99,954 % | — | Retención respecto al modelo de referencia tras la compilación |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, un ResNet-34 en precisión completa ronda los 80-100 MB de pesos, pero el artefacto MXQv7 de 22,6 MB sugiere una representación compacta cuyo consumo real depende del runtime de Mobilint.
- GPU recomendadas: no se especifican. El formato MXQv7 y la librería `mobilint` apuntan a aceleradores y NPU de Mobilint (carpeta `aries-rb`); no se confirma compatibilidad con GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no confirmado. El tamaño del artefacto es compatible con cualquier GPU moderna, pero la ejecución depende del soporte del runtime.
- Opciones de despliegue: runtime de Mobilint (`library_name: mobilint`, modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mobilint/resnet34d_ra2_in1k` | ResNet-34D (CNN) | no disponible | imagen (resolución no especificada) | 0,78388 (verificado) | Apache-2.0 | MXQv7 en HF, 0 descargas |
| `timm/resnet34d.ra2_in1k` | ResNet-34D (CNN) | no disponible en la información | imagen | no disponible en la información | Apache-2.0 (checkpoint) | Pesos originales en HF |
| Otras variantes ResNet-34 de `timm` | ResNet-34 (CNN) | no disponible en la información | imagen | no disponible en la información | Apache-2.0 | Pesos originales en HF |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otras familias (por ejemplo, EfficientNet o ViT) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en las 1.000 clases de ImageNet-1k; no generaliza a clases fuera de ese vocabulario sin reentrenamiento.
- Riesgo de sesgo heredado de ImageNet-1k: el dataset tiene sesgos conocidos de representación geográfica, cultural y de categorías; las predicciones pueden reflejarlos.
- Riesgo de error en imágenes fuera de distribución, con oclusión, baja resolución o clases poco representadas; la precisión top-1 de 0,78388 implica aproximadamente un 21,6 % de errores top-1 en validación.
- No se documentan términos específicos del dataset de entrenamiento más allá de "imagenet-1k"; el onboarding no registró hallazgos sobre términos del dataset.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no concede derechos adicionales sobre la licencia upstream de `timm`, que sigue siendo aplicable.
- El artefacto está empaquetado en formato MXQv7 y depende del runtime de Mobilint; no hay garantía de portabilidad a otros frameworks sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se especifican la resolución de entrada, el preprocesado exacto ni los niveles de cuantización, lo que dificulta reproducir la inferencia fuera del toolchain de Mobilint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/resnet34d_ra2_in1k
- Checkpoint original de `timm`: https://huggingface.co/timm/resnet34d.ra2_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet34d_ra2_in1k

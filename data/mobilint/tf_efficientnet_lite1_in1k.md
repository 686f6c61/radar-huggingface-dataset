# mobilint/tf_efficientnet_lite1_in1k

## Resumen

`mobilint/tf_efficientnet_lite1_in1k` es una conversión al formato MXQ de Mobilint del clasificador de imágenes EfficientNet-Lite1 de `timm` (familia EfficientNet-Lite, variante "lite1"), entrenado sobre ImageNet-1k. El modelo original procede del repositorio `huggingface/pytorch-image-models` (timm) y este repositorio publica únicamente los pesos compilados para el runtime de Mobilint, no un modelo nuevo entrenado desde cero.

Se trata de una red convolucional de clasificación de imágenes de un solo etiqueta (1.000 clases de ImageNet), pensada para despliegue en hardware de borde o aceleradores compatibles con el toolchain de Mobilint. El paquete MXQ ocupa 6.656.898 bytes (aproximadamente 6,3 MiB) y se acompaña de una verificación de release (release check 1.5.1) que reporta una precisión top-1 de 0,76604 sobre las 50.000 imágenes de validación de ImageNet.

Su relevancia es acotada pero práctica: permite ejecutar un clasificador EfficientNet-Lite1 ya validado dentro del ecosistema de inferencia de Mobilint (modos `single`, `multi`, `global4` y `global8`) con licencia Apache-2.0, sin necesidad de reconvertir el checkpoint original de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-Lite1 (red convolucional, familia EfficientNet-Lite) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es un MXQ (formato propietario de Mobilint) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache-2.0 (codigo timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQ (MXQv7); origen timm/PyTorch, no se publican safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

EfficientNet-Lite1 es una variante de EfficientNet optimizada para inferencia en dispositivos de borde: sustituye la convolución separable en profundidad estándar por variantes más baratas en hardware (sin squeeze-and-excitation en las variantes Lite) y emplea una función de activación ReLU6 en lugar de Swish. La familia EfficientNet escala profundidad, anchura y resolución de forma compuesta; "lite1" corresponde a un punto de la escalera de escalado con un coste computacional bajo.

El entrenamiento del checkpoint original se realizó sobre ImageNet-1k (1.000 clases) según la model card de timm. No se dispone en la información proporcionada de detalles sobre número de tokens/imágenes, composición del dataset, aumentos de datos, ni si hubo fases de ajuste fino adicionales. La contribución de este repositorio es la compilación del modelo al formato MXQv7 mediante el toolchain de Mobilint (hash `2ce0bc8a4676`) y la verificación de precisión asociada al release check 1.5.1 (run `20261205T111608Z-e579484b`).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (predicción top-1 y top-k).
- Inferencia en los modos soportados por el runtime de Mobilint: `single`, `multi`, `global4` y `global8`.
- Ejecución sobre aceleradores compatibles con el toolchain de Mobilint (etiqueta `aries-rb`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador puro.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware de borde: el modelo se integra en el runtime de Mobilint y clasifica cada imagen en una de las 1.000 clases de ImageNet con una precisión top-1 verificada de 0,76604, adecuado para tareas de etiquetado automático de bajo coste.
- Filtrado y moderación de contenido en pipelines de ingestión: al ser un clasificador ligero (MXQ de ~6,3 MiB), puede ejecutarse en el dispositivo para descartar o etiquetar imágenes antes de enviarlas a un modelo mayor.
- Clasificación de productos en catálogos de comercio electrónico: mapear fotografías de producto a categorías predefinidas usando las clases de ImageNet como base o mediante ajuste fino posterior sobre el checkpoint de timm.
- Visión por computador en dispositivos con recursos limitados: aplicaciones de domótica, robótica o cámaras inteligentes donde EfficientNet-Lite1 ofrece un equilibrio entre precisión y coste computacional.
- Benchmarking y validación de despliegues: usar el modelo como referencia para medir el rendimiento del runtime MXQ (modos `single`, `multi`, `global4`, `global8`) antes de desplegar modelos más grandes.
- Prototipado rápido de pipelines de visión: servir como punto de partida en entornos de investigación que necesiten un clasificador ImageNet ya validado y con licencia Apache-2.0.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k (validacion) | top-1 accuracy | 0,76604 | 50.000 muestras |
| ImageNet-1k (validacion) | retencion top-1 | 99,919 % | respecto al baseline |

Datos tomados del release check 1.5.1 (run `20261205T111608Z-e579484b`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados adicionales (top-5, throughput, latencia).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto MXQ pesa 6.656.898 bytes (~6,3 MiB), por lo que el consumo de memoria en inferencia es muy reducido y cabe holgadamente en cualquier acelerador o GPU moderna.
- GPU recomendadas: no se especifican; el modelo está etiquetado para el runtime de Mobilint (`aries-rb`) y no se detalla compatibilidad con GPU de propósito general.
- Cabe en GPU de consumo: sí, por tamaño (6,3 MiB de pesos) cabría en cualquier GPU consumer, aunque la ejecución requiere el runtime MXQ de Mobilint, no llama.cpp ni Ollama.
- Opciones de despliegue: runtime/toolchain de Mobilint con formato MXQv7; no se publican pesos en safetensors, GGUF ni ONNX en este repositorio (la etiqueta `onnx` aparece en los tags, pero el artefacto descrito es MXQ).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_efficientnet_lite1_in1k | no disponible | no aplica | 0,76604 (verificado) | Apache-2.0 | MXQ (runtime Mobilint) |
| timm/tf_efficientnet_lite1.in1k | no disponible | no aplica | no disponible en la info | Apache-2.0 | PyTorch/timm |
| Otras variantes EfficientNet-Lite (lite0, lite2, lite3, lite4) | no disponible | no aplica | no disponible en la info | Apache-2.0 | PyTorch/timm |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas fuera de la familia EfficientNet-Lite (por ejemplo MobileNetV3 o ResNet); se indica "no disponible" para esas comparaciones.

## Limitaciones y advertencias

- Modelo de clasificación cerrado a las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto sin ajuste fino.
- Riesgo de sesgo heredado del dataset ImageNet-1k (sesgos de representación y etiquetado propios del conjunto original); no se documentan análisis de sesgo en la información disponible.
- No apto para tareas generativas, de razonamiento, multilingües ni de agentes.
- La licencia Apache-2.0 del checkpoint y del código timm se mantiene; la publicación en este repositorio no concede derechos adicionales. No se registró una comprobación de términos del dataset de entrenamiento (ImageNet-1k) en el onboarding, por lo que conviene revisar los términos de uso de ImageNet para usos comerciales.
- El artefacto está en formato MXQv7 y depende del runtime de Mobilint; no es directamente portable a otros frameworks sin reconversión.
- La precisión reportada (0,76604 top-1) corresponde a una verificación interna del release check; no se han publicado métricas de latencia, throughput ni robustez frente a distribución desplazada.
- El repositorio no incluye pesos en safetensors ni GGUF, lo que limita su uso fuera del ecosistema Mobilint.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_lite1_in1k
- Checkpoint original en timm: https://huggingface.co/timm/tf_efficientnet_lite1.in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta de artefactos MXQ en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_lite1_in1k

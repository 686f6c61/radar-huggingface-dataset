# mobilint/tf_efficientnet_b3_ns_jft_in1k

## Resumen

`mobilint/tf_efficientnet_b3_ns_jft_in1k` es una conversión y empaquetado del clasificador de imágenes EfficientNet-B3 con pesos Noisy Student preentrenados en ImageNet-1k y JFT-300M, originalmente publicado en la librería `timm` (PyTorch Image Models) de Hugging Face. El repositorio lo distribuye la empresa Mobilint en su formato propietario MXQ (MXQv7), orientado a la compilación y ejecución en su plataforma de aceleración `aries-rb`, con modos de inferencia `single`, `multi`, `global4` y `global8`.

El modelo resuelve clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia es de despliegue: no aporta una arquitectura nueva, sino un artefacto listo para compilar y ejecutar en el hardware de Mobilint, con una verificación de precisión reproducible (top-1 de 0,83288 sobre las 50.000 imágenes de validación de ImageNet, retención del 99,09 % respecto al checkpoint de referencia).

El tamaño del repositorio es de 0,0 GB según la ficha de Hugging Face, mientras que el artefacto MXQ declarado en la model card ocupa 16.963.702 bytes (aproximadamente 16,2 MiB). La licencia declarada es Apache-2.0, heredada del código de `timm` y de la model card del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B3 (red convolucional con compound scaling) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propio; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto de 16.963.702 bytes); checkpoint original en `timm` en formato PyTorch |

## Arquitectura y entrenamiento

EfficientNet-B3 es una red neuronal convolucional de la familia EfficientNet, que aplica escalado compuesto uniforme de profundidad, anchura y resolución de entrada a partir de una arquitectura base obtenida por búsqueda neural. La variante `ns_jft_in1k` corresponde al procedimiento Noisy Student: el modelo se entrena primero con etiquetas de ImageNet-1k y después se destila con pseudoetiquetas generadas sobre JFT-300M, un conjunto interno de Google no público, aplicando ruido (dropout, data augmentation) al estudiante. El resultado es un clasificador con mejor generalización que el entrenamiento supervisado estándar.

La model card no documenta el número de tokens, épocas, hiperparámetros ni detalles del pipeline de destilación más allá de la mención a ImageNet-1k y JFT-300M. Tampoco se indica si hubo ajuste fino posterior. La conversión a MXQv7 se realizó con la toolchain de Mobilint (hash `2ce0bc8a4676`) y se validó con la release check 1.5.1 (run `20261205T111608Z-d1474f2e`). El artefacto tiene SHA-256 `e3ab8a8dce60b53c0d208e0ab1e810fc7ef6136d856078b9199f09a837ce6e7b`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`.
- Ejecución sobre la plataforma `aries-rb` de Mobilint mediante la librería `mobilint`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes, modo thinking, audio ni capacidades multilingües.
- No dispone de API de detección, segmentación ni extracción de características documentada en la información disponible.

## Casos de uso

- Clasificación automática de imágenes en pipelines de producción sobre hardware Mobilint `aries-rb`: el modelo se compila en MXQv7 y se ejecuta con la librería `mobilint`, con modos `single`/`multi`/`global4`/`global8` para ajustar el paralelismo según el número de aceleradores disponibles.
- Etiquetado masivo de conjuntos de datos de imágenes: con un top-1 de 0,83288 en ImageNet, sirve para preetiquetar lotes y reducir el coste de anotación manual antes de una revisión humana.
- Filtrado y moderación de contenido en aplicaciones de borde: al ser un EfficientNet-B3 (familia diseñada para eficiencia computacional), es adecuado para clasificar imágenes en dispositivos con recursos limitados.
- Sistemas de recuperación visual: usar las predicciones como índice categórico para organizar bibliotecas de imágenes por clase antes de búsquedas más finas.
- Control de calidad industrial basado en imagen: clasificación de piezas o defectos en categorías predefinidas, siempre que se reentrene o ajuste el cabezal de clasificación a las clases del dominio.
- Verificación de pipelines de compilación: el artefacto incluye una release check reproducible (50.000 muestras, top-1 0,83288) que permite validar que una toolchain o un despliegue nuevo no degrada la precisión.
- Benchmark de referencia para comparar el rendimiento de la plataforma `aries-rb` frente a otras alternativas de inferencia.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy (ImageNet) | 0,83288 | `imagenet/imagenet-top1@1`, 50.000 muestras de validación |
| Retención de top-1 respecto al checkpoint de referencia | 99,0934 % | release check 1.5.1, run `20261205T111608Z-d1474f2e` |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQv7 ocupa 16,2 MiB, por lo que el peso del modelo es reducido, pero no se detallan requisitos de memoria de activaciones ni de compilación.
- GPU recomendadas: no disponible. El artefacto está orientado a la plataforma `aries-rb` de Mobilint; no se documenta compatibilidad con A100, H100, RTX 4090 ni otras GPU convencionales.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: librería `mobilint` sobre `aries-rb`; no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/tf_efficientnet_b3_ns_jft_in1k` | no disponible | no aplica | 0,83288 (verificado en release check) | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/tf_efficientnet_b3.ns_jft_in1k` | no disponible | no aplica | no disponible en la información | Apache-2.0 | Hugging Face, formato PyTorch |
| EfficientNet-B3 estándar (ImageNet-1k) | no disponible | no aplica | no disponible en la información | Apache-2.0 (código `timm`) | Hugging Face / `timm` |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas como ResNet-50, ConvNeXt o ViT-B/16.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en 1.000 clases de ImageNet; no es un modelo de lenguaje ni multimodal generativo.
- La precisión reportada (0,83288 top-1) corresponde a ImageNet; el rendimiento en dominios distintos (imágenes médicas, industriales, satelitales) no está documentado y requerirá ajuste fino.
- El entrenamiento usó JFT-300M, un conjunto interno de Google no público; no se registró una evaluación de términos de uso del dataset en el onboarding, lo que puede afectar a la reproducibilidad y a auditorías de licencia.
- La licencia Apache-2.0 se declara en la model card del checkpoint y en el código de `timm`; la publicación en el repositorio de Mobilint no otorga derechos adicionales.
- El artefacto está en formato MXQv7 y depende de la toolchain y la plataforma `aries-rb`; no es portable directamente a PyTorch, ONNX Runtime u otros motores sin reconversión.
- No se documentan sesgos, riesgos de alucinación (no aplica a clasificación) ni limitaciones de idioma (las etiquetas de ImageNet están en inglés).
- No hay información sobre latencia, throughput ni consumo energético, datos relevantes para planificar despliegues en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_b3_ns_jft_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/tf_efficientnet_b3.ns_jft_in1k/blob/c535b7f55accd867106cecfa1c96ac984b8348fe/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_b3_ns_jft_in1k

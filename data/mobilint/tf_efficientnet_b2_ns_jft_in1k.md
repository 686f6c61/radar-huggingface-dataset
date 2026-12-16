# mobilint/tf_efficientnet_b2_ns_jft_in1k

## Resumen

`mobilint/tf_efficientnet_b2_ns_jft_in1k` es una conversión y empaquetado del checkpoint de clasificación de imágenes EfficientNet-B2 `tf_efficientnet_b2.ns_jft_in1k` de la librería timm, publicado por Mobilint en formato MXQv7 (ONNX/MXQ) para su despliegue en el hardware Aries-RB. No es un modelo de lenguaje: es una red neuronal convolucional de clasificación de imágenes en 1.000 clases de ImageNet, pensada para inferencia de baja latencia en aceleradores de borde.

El modelo original se entrenó con el procedimiento Noisy Student: preentrenamiento en ImageNet-1k y posterior destilación con pseudoetiquetas de JFT-300M no etiquetado. La variante B2 tiene aproximadamente 9,1 millones de parámetros y una entrada típica de 260×260 píxeles. En la release check 1.5.1 de Mobilint, sobre las 50.000 imágenes de validación de ImageNet, obtiene un top-1 de 0,81686 (81,69 %).

Su relevancia es operativa: Mobilint distribuye un artefacto ya compilado y verificado (SHA-256 documentado, modos de ejecución `single`, `multi`, `global4` y `global8`) para integrar clasificación de imágenes en pipelines de visión por computador sobre el acelerador Aries-RB, con retención de precisión del 99,15 % respecto al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B2 (CNN, compound scaling), variante Noisy Student |
| Parametros totales | No disponible en la ficha (EfficientNet-B2 de referencia: ~9,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imágenes; entrada 260×260 en el modelo de referencia) |
| Tipos de cuantizacion | No disponible (artefacto MXQv7; no se detallan esquemas de cuantización) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (derivado de ONNX); tamaño del artefacto 14.016.196 bytes (~14 MB) |
| Modos de ejecución | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `dc0473f0c5ad60ab61fb948d02181002c8dd8dbd181ff47a157e9f0738ee0fc9` |

## Arquitectura y entrenamiento

EfficientNet-B2 es una red convolucional que aplica escalado compuesto de profundidad, anchura y resolución sobre un bloque base MBConv, con conexiones de tipo squeeze-and-excitation. La variante `ns_jft_in1k` corresponde al esquema Noisy Student: el modelo se entrena primero en ImageNet-1k y después se reentrena con pseudoetiquetas generadas sobre JFT-300M (conjunto interno de Google, no público), usando ruido (dropout, data augmentation, etc.) durante el entrenamiento del estudiante.

El artefacto publicado por Mobilint es una compilación del checkpoint de timm a su formato MXQv7 para Aries-RB. La model card no documenta detalles adicionales de entrenamiento (épocas, hiperparámetros, composición exacta del dataset) ni innovaciones propias más allá del empaquetado y la verificación de precisión. El proceso de release check incluye la medición de retención de precisión (99,15 % en top-1) y la generación de hashes de anotaciones y listas de muestras para reproducibilidad.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (pipeline `image-classification`).
- Inferencia optimizada para el acelerador Aries-RB de Mobilint en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- Extracción de características de imagen (representaciones intermedias) si el runtime lo permite; no documentado en la model card.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de visión generativo ni de salida en lenguaje natural: devuelve logits/clases.

## Casos de uso

- Clasificación de imágenes en producción sobre Aries-RB: el artefacto MXQv7 está compilado y verificado para este acelerador, con un top-1 de 81,69 % en ImageNet, adecuado para tareas de etiquetado general donde no se requiere un modelo de mayor tamaño.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o enrutar imágenes (por ejemplo, separar categorías gruesas) antes de un modelo más costoso, aprovechando su tamaño reducido (~14 MB) y su baja latencia esperada en hardware dedicado.
- Moderación y clasificación de contenido visual: etiquetar imágenes entrantes en categorías de ImageNet para alimentar reglas de negocio o sistemas de revisión.
- Indexación y búsqueda de imágenes: generar predicciones de clase como metadatos para búsqueda y organización de catálogos fotográficos.
- Control de calidad en líneas de producción: clasificación de piezas o productos en cámaras industriales conectadas a Aries-RB, donde el modelo actúa como clasificador de defectos o categorías predefinidas tras un ajuste fino.
- Prototipado y validación de hardware: servir como modelo de referencia para medir throughput y latencia de Aries-RB en los modos `single`, `multi`, `global4` y `global8` antes de desplegar modelos propios.
- Aplicaciones de borde con privacidad: clasificación local en dispositivos sin enviar imágenes a la nube, gracias al tamaño reducido del artefacto.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,81686 (81,69 %) | Release check 1.5.1, run `20261205T111608Z-b01f694b`, toolchain `2ce0bc8a4676` |
| ImageNet (val) | Retención top-1 | 99,15 % | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto pesa ~14 MB en MXQv7; el modelo de referencia EfficientNet-B2 en FP32 ocupa del orden de 36 MB de pesos, pero no se documenta el consumo de memoria del runtime.
- GPU recomendadas: no disponible. El destino declarado es el acelerador Aries-RB de Mobilint, no GPUs convencionales.
- Compatibilidad con GPU de consumo: no documentada; el formato MXQv7 no es un formato estándar de PyTorch/ONNX Runtime, por lo que no se puede asumir ejecución directa en RTX 4090 u otras GPU sin conversión.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (librería `mobilint`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_efficientnet_b2_ns_jft_in1k | No disponible (~9,1 M en referencia) | No disponible (260×260 en referencia) | 81,69 % (medido en release check) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/tf_efficientnet_b2.ns_jft_in1k | ~9,1 M | 260×260 | No disponible en esta ficha | Apache-2.0 | Hugging Face (checkpoint original) |
| EfficientNet-B0 (referencia) | ~5,3 M | 224×224 | No disponible en esta ficha | Apache-2.0 (timm) | Hugging Face |
| EfficientNet-B3 (referencia) | ~12 M | 300×300 | No disponible en esta ficha | Apache-2.0 (timm) | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica rigurosa con alternativas; la única cifra verificada es el top-1 de 81,69 % del artefacto de Mobilint.

## Limitaciones y advertencias

- Es un clasificador de 1.000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto sin ajuste fino.
- Riesgo de sesgo heredado de ImageNet-1k y de las pseudoetiquetas de JFT-300M (dataset interno de Google no público), cuya composición no se puede auditar.
- El formato MXQv7 está orientado al hardware Aries-RB; la portabilidad a otras plataformas no está garantizada ni documentada.
- La model card no detalla el esquema de cuantización ni la pérdida de precisión asociada; la retención del 99,15 % se refiere al artefacto compilado frente al modelo de referencia, pero no se especifica la línea base exacta.
- La licencia Apache-2.0 se declara para el código de timm y el checkpoint; no se registraron términos de uso del dataset de entrenamiento en el onboarding, lo que puede ser relevante para usos comerciales.
- No hay información sobre latencia, throughput ni consumo energético en Aries-RB, por lo que las estimaciones de rendimiento en producción deben medirse directamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_b2_ns_jft_in1k
- Checkpoint original en timm: https://huggingface.co/timm/tf_efficientnet_b2.ns_jft_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_b2_ns_jft_in1k

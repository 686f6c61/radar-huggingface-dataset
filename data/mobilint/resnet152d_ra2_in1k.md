# mobilint/resnet152d_ra2_in1k

## Resumen

`mobilint/resnet152d_ra2_in1k` es una redistribución del checkpoint de clasificación de imágenes `resnet152d.ra2_in1k` del proyecto timm (PyTorch Image Models), empaquetada por Mobilint en su formato propietario MXQv7 para su toolchain de compilación y despliegue en aceleradores. El modelo original es una ResNet-152 de variante "D" (deep, con mayor profundidad en los bloques) entrenada con el esquema de aumentación de datos RandAugment-2 y pesos preentrenados en ImageNet-1k.

El artefacto publicado no contiene pesos en safetensors ni en GGUF, sino un binario MXQ compilado de 63.497.764 bytes (unos 63,5 MB) con SHA-256 `7b7a4ce22d4a699363dfd651876bea2007a7c955a5bec4f6d771c73135a2fea4`. La model card reporta una precisión top-1 de 0,83624 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,945 % respecto al modelo de referencia, lo que indica que la cuantización/compilación introduce una degradación mínima.

Su relevancia es acotada pero específica: sirve como referencia de despliegue de un backbone CNN clásico en el stack de Mobilint, no como un modelo de propósito general. No es un modelo de lenguaje ni multimodal generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-152d (CNN residual, variante deep de timm) |
| Parametros totales | no disponible en la ficha (el checkpoint original de timm ronda los 60 M, dato no confirmado aquí) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQ (MXQv7), 63.497.764 bytes; no se publican safetensors ni GGUF |
| Entrada | Imagen (clasificación ImageNet-1k, 1.000 clases) |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet-152 en su variante "d" de timm, una red neuronal convolucional residual con bloques bottleneck y un diseño "deep" que incrementa la profundidad efectiva respecto a la ResNet-152 estándar. El sufijo `ra2` indica entrenamiento con RandAugment-2, un esquema de aumentación de datos automática que aplica dos transformaciones aleatorias por muestra. El sufijo `in1k` confirma que el preentrenamiento se realizó sobre ImageNet-1k (1.000 clases, ~1,28 M de imágenes de entrenamiento).

No se dispone de información sobre el número exacto de tokens/imágenes vistas, la composición detallada del dataset más allá de ImageNet-1k, ni sobre el uso de técnicas de ajuste como RLHF o DPO (no aplicables a un clasificador de imágenes). La innovación relevante de esta publicación no está en la arquitectura, sino en el pipeline de compilación de Mobilint: el modelo se compila a MXQv7 con un esquema de inferencia `all` y se valida mediante un "release check" (versión 1.5.1, run `20261205T111608Z-7ec01ed8`, toolchain `2ce0bc8a4676`) que mide la retención de precisión tras la conversión.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 de 0,83624 en validación).
- Extracción de características visuales (backbone CNN reutilizable para tareas downstream, aunque no se documenta en la ficha).
- Inferencia en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo "thinking", audio ni salida estructurada más allá de la clasificación.

## Casos de uso

- Clasificación de imágenes en producción con aceleradores Mobilint: el modelo se despliega como binario MXQv7 y se ejecuta en los modos `single`/`multi`/`global4`/`global8` según el paralelismo disponible en el hardware.
- Etiquetado automático de catálogos de producto: clasificación en las 1.000 clases de ImageNet como paso previo a un filtrado o enrutamiento por categoría.
- Moderación de contenido basada en categorías visuales: uso del top-1/top-k para marcar imágenes que caen en clases sensibles, con umbral configurable.
- Extracción de features para búsqueda por similitud: usar las activaciones de la penúltima capa como embedding visual en un índice vectorial (requiere acceso al grafo intermedio, no documentado en la ficha).
- Benchmark de referencia en pipelines de compilación: validar que una nueva versión del toolchain de Mobilint mantiene la retención de precisión (el propio release check reporta 99,945 %).
- Prototipado de visión en dispositivos edge: el tamaño del binario (63,5 MB) y la naturaleza CNN lo hacen adecuado para inferencia de baja latencia en hardware con recursos limitados.
- Clasificación por lotes en servidores: procesamiento offline de conjuntos de imágenes para análisis de datasets o auditoría de datos.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy (ImageNet) | 0,83624 | `imagenet/imagenet-top1@1`, 50.000 muestras de validación |
| Retención top-1 tras compilación | 99,945 % | Respecto al modelo de referencia |
| Run de evaluación | `20261205T111608Z-7ec01ed8` | Release check 1.5.1, toolchain `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible. No se ofrecen comparativas numéricas con otros modelos en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el binario MXQv7 ocupa 63,5 MB, por lo que el modelo cabe holgadamente en cualquier GPU con más de ~1 GB de memoria libre, incluyendo GPUs de gama baja.
- GPU recomendadas: no se especifican. El formato MXQv7 está orientado a los aceleradores de Mobilint (la etiqueta `aries-rb` sugiere la familia Aries-RB); no se documenta compatibilidad con A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, por tamaño; la compatibilidad real depende del runtime de Mobilint, no de CUDA estándar.
- Opciones de despliegue: runtime de Mobilint (`mobilint` library) con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador CNN).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/resnet152d_ra2_in1k | no disponible (ResNet-152d) | Imagen | 0,83624 | Apache-2.0 | MXQv7 |
| timm/resnet152d.ra2_in1k | ~60 M (aprox., no confirmado en la ficha) | Imagen | no disponible en la ficha | Apache-2.0 | safetensors (timm) |
| Otras ResNet-152 de timm | ~60 M (aprox.) | Imagen | no disponible | Apache-2.0 | safetensors |
| ViT-Base/16 (timm) | ~86 M (aprox.) | Imagen | no disponible | Apache-2.0 | safetensors |

La comparativa se limita a señalar que el modelo es una reempaquetación del checkpoint de timm; no se dispone de cifras de los alternativos en la información proporcionada, por lo que no se establece una comparación numérica de rendimiento.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes: no es un LLM ni un modelo multimodal generativo; no debe evaluarse con métricas de lenguaje.
- El formato MXQv7 es propietario de Mobilint: no es directamente cargable con PyTorch, ONNX Runtime estándar ni llama.cpp; requiere el runtime de Mobilint.
- La licencia Apache-2.0 cubre el código de timm y la model card del checkpoint, pero el dataset ImageNet-1k tiene sus propios términos de uso que no se registraron en el onboarding ("No dataset terms finding was recorded at onboarding"), lo que introduce incertidumbre para uso comercial del modelo entrenado.
- Riesgo de sesgo heredado de ImageNet-1k: clases desbalanceadas, etiquetas ruidosas y sesgos demográficos/geográficos propios del dataset.
- La precisión reportada (0,83624) es top-1 sobre validación estándar; no hay datos de robustez ante corrupción, cambios de dominio ni adversariales.
- No se documentan limitaciones de contexto ni de idioma porque no aplican; sí aplica la limitación de que solo cubre las 1.000 clases de ImageNet.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopción muy limitada y poca validación comunitaria.
- El SHA-256 del binario está publicado, pero no hay firma ni atestación de procedencia más allá del release check.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet152d_ra2_in1k
- Checkpoint original en timm: https://huggingface.co/timm/resnet152d.ra2_in1k/blob/8576e9b58ef04c598a10078ed4a2f25c52ef86be/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet152d_ra2_in1k

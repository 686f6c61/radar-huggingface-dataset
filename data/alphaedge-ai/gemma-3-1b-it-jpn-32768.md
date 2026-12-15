# alphaedge-ai/gemma-3-1b-it-jpn-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-jpn-32768` es una versión recortada (trimmed) del modelo `google/gemma-3-1b-it`, desarrollada por el usuario alphaedge-ai. El modelo reduce el vocabulario original de Gemma 3 1B de 262.144 tokens a 32.768 tokens, lo que supone una reducción del 87,50% en el tamaño del vocabulario y del 26,43% en el número total de parámetros (de 999.885.952 a 735.644.800). El objetivo es obtener un modelo más ligero y con menor huella de memoria, optimizado específicamente para japonés.

El recorte se ha realizado mediante la técnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming` para identificar qué tokens del vocabulario son relevantes para el japonés y eliminar el resto. El resultado es un modelo de arquitectura `gemma3_text` con licencia Gemma, pensado para despliegues en entornos con recursos limitados donde el idioma principal sea el japonés.

Es relevante porque demuestra cómo la reducción de vocabulario puede disminuir el tamaño de un modelo pequeño sin cambiar la arquitectura ni requerir reentrenamiento completo, aunque a costa de degradar el rendimiento en idiomas distintos del japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer decoder-only) |
| Parámetros totales | 735.644.800 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (el modelo se distribuye en safetensors; la cuantización depende del usuario) |
| Idiomas soportados | japonés (ja) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo de 1,5 GB, librería `transformers`, pipeline `text-generation`, etiqueta `trimmed`, `endpoints_compatible` y `text-generation-inference`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3 1B, un transformer decoder-only. No se ha reentrenado desde cero: el proceso de trimming consiste en reducir el vocabulario del tokenizador y, en consecuencia, recortar las filas correspondientes de la matriz de embeddings y de la capa de salida (lm_head), lo que explica la reducción de parámetros de 999.885.952 a 735.644.800.

La selección del vocabulario se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al japonés. El modelo base es `google/gemma-3-1b-it`, ya ajustado con instrucciones. No se dispone de información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones técnicas específicas más allá del propio método de trimming.

## Capacidades

- Generación de texto conversacional en japonés, heredada del ajuste de instrucciones de Gemma 3 1B IT.
- Razonamiento y respuesta a instrucciones en japonés.
- Generación de código y matemáticas (capacidad heredada del modelo base, aunque potencialmente degradada por el recorte de vocabulario).
- Soporte de plantilla de chat mediante `apply_chat_template`.
- Capacidades multilingües muy limitadas: el modelo está optimizado para japonés y puede rendir peor en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado.
- No se dispone de información sobre tool calling, function calling, modo agente, visión o audio en la información proporcionada.

## Casos de uso

- Atención al cliente en japonés: el modelo puede gestionar conversaciones multi-turno en japonés con una huella de memoria reducida, adecuado para despliegues en servidores modestos o entornos edge.
- Generación de texto y resúmenes en japonés: útil para tareas de redacción, resumen y reescritura de contenido japonés en aplicaciones web o móviles.
- Clasificación y etiquetado de texto japonés: al ser un modelo pequeño (735M parámetros), puede ejecutarse en GPU de consumo para tareas de procesamiento por lotes.
- Prototipado rápido de asistentes conversacionales en japonés: su tamaño reducido permite iterar y desplegar en local con `transformers` o `text-generation-inference`.
- Educación y experimentación: buen punto de partida para estudiar el efecto del trimming de vocabulario en modelos pequeños.
- Despliegue en entornos con memoria limitada: la reducción del 26,43% en parámetros facilita la inferencia en dispositivos con poca VRAM o RAM.
- Traducción o procesamiento de textos japoneses en pipelines ligeros: siempre que no se requiera alta calidad multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,5 GB para los pesos (735M parámetros × 2 bytes), más overhead de activaciones y KV cache.
- En cuantización de 8 bits: alrededor de 0,8-1 GB de VRAM.
- En cuantización de 4 bits: alrededor de 0,5-0,7 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja y en Apple Silicon.
- Cabe en GPU consumer sin problema gracias a su tamaño reducido.
- Opciones de despliegue: `transformers`, `text-generation-inference` (el repo está marcado como `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-jpn-32768 | 735.644.800 | 32.768 | no disponible | gemma | ja |
| google/gemma-3-1b-it | 999.885.952 | 262.144 | no disponible | gemma | multilingüe |
| Otros modelos trimmed de Gemma 3 1B | no disponible | no disponible | no disponible | gemma | según idioma |

El modelo comparativo directo es `google/gemma-3-1b-it`, del que deriva: es un 26,43% más pequeño en parámetros y un 87,50% menor en vocabulario, pero con soporte multilingüe reducido a japonés. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para japonés; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinación inherente a los modelos de lenguaje de 1B parámetros; no se han publicado evaluaciones específicas.
- La reducción de vocabulario puede afectar a la tokenización de texto mixto (código, nombres propios, otros idiomas).
- Licencia Gemma Terms of Use: es necesario revisar y aceptar los términos de uso de Gemma para uso comercial; el modelo no está afiliado ni respaldado por Google.
- No se dispone de información sobre sesgos conocidos ni sobre el impacto del trimming en tareas específicas.
- El modelo tiene pocas descargas (45) y 0 likes, lo que indica que no cuenta con validación comunitaria extensa.
- No se dispone de información sobre la longitud de contexto efectiva tras el trimming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-jpn-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms

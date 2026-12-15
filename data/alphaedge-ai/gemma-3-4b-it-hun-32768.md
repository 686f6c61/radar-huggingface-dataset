# alphaedge-ai/gemma-3-4b-it-hun-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-hun-32768` es una variante recortada (trimmed) de `google/gemma-3-4b-it`, publicada por el usuario alphaedge-ai y optimizada para húngaro (hu). El ajuste consiste en reducir el vocabulario del tokenizador de 262.144 a 32.768 tokens mediante la técnica de trimming, lo que elimina los tokens poco frecuentes en el idioma objetivo y reduce el tamaño del modelo un 13,66 % (de 4.300.079.472 a 3.712.713.072 parámetros). El resultado es un modelo multimodal (image-text-to-text) de la familia Gemma 3 con menor huella de memoria y un vocabulario adaptado al húngaro.

La relevancia práctica está en el despliegue: al recortar el vocabulario se reduce el peso de la capa de embeddings y de la cabeza de salida, lo que abarata la inferencia en entornos con VRAM limitada sin reentrenar los pesos del transformer. El modelo conserva la arquitectura y el comportamiento del Gemma 3 4B instruct original, pero pierde cobertura léxica en otros idiomas, por lo que su uso queda restringido de facto al húngaro.

El modelo se publica bajo licencia Gemma, con pesos en safetensors y compatibilidad con transformers y text-generation-inference. El repositorio ocupa 7,4 GB y registra 108 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 3 (image-text-to-text), con vocabulario recortado |
| Parametros totales | 3.712.713.072 (frente a 4.300.079.472 del modelo original) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; el modelo base es cuantizable) |
| Idiomas soportados | Hungaro (hu) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B instruct: un transformer denso con capacidad multimodal de entrada (image-text-to-text), según los tags del repositorio (`gemma3`, `image-text-to-text`). No se ha realizado un reentrenamiento completo: la modificación consiste en el recorte del vocabulario del tokenizador y de las matrices de embeddings asociadas, pasando de 262.144 a 32.768 tokens (una reducción del 87,50 % en el tamaño del vocabulario). El proceso de selección de tokens se realizó con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, que determina qué tokens resultan relevantes para el húngaro y cuáles se descartan.

La técnica de trimming, documentada en el blog de Hugging Face citado en la model card, elimina filas de la matriz de embeddings de entrada y de la cabeza de salida correspondientes a tokens no utilizados, y reindexa el vocabulario restante. Al no tocar el resto de capas del transformer, el modelo conserva las capacidades del Gemma 3 4B instruct original en el idioma objetivo, aunque pierde capacidad de tokenización y generación en idiomas distintos del húngaro. No se indica en la información disponible si hubo ajuste fino posterior, RLHF o DPO adicionales sobre esta variante.

## Capacidades

- Generación de texto conversacional en húngaro, con plantilla de chat aplicada mediante `apply_chat_template`.
- Capacidad multimodal de entrada (image-text-to-text) heredada de Gemma 3 4B instruct, según los tags del repositorio.
- Razonamiento y generación de código y matemáticas heredados del modelo base, aunque degradados fuera del húngaro por el recorte de vocabulario.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada; se hereda del modelo base si este lo soporta.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: limitadas al húngaro; el propio autor advierte que el modelo puede no funcionar bien en otros idiomas.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en húngaro: el modelo puede gestionar conversaciones multi-turno en húngaro con la plantilla de chat de Gemma 3, aprovechando el vocabulario recortado para reducir el coste de inferencia en comparación con el modelo original.
- Generación de contenido editorial en húngaro: redacción de artículos, resúmenes y descripciones de producto con menor huella de memoria, adecuado para despliegues en servidores con GPU de gama media.
- Procesamiento de documentos húngaros con imagen: al heredar la capacidad image-text-to-text de Gemma 3, puede extraer texto y describir imágenes en húngaro en pipelines de digitalización.
- Clasificación y etiquetado de texto húngaro: uso como modelo base para tareas de clasificación zero-shot o few-shot en húngaro, con la ventaja de un vocabulario más compacto y menor latencia.
- Despliegue en entornos con VRAM limitada: el recorte del 13,66 % en parámetros permite servir el modelo en GPUs consumer donde el Gemma 3 4B original resultaría más ajustado, usando transformers o text-generation-inference.
- Prototipado rápido de asistentes conversacionales en húngaro: integración sencilla con la API de transformers (`AutoModelForCausalLM` y `AutoTokenizer`) para pruebas locales con `device_map="auto"`.
- Fine-tuning ligero en húngaro: al tener un vocabulario reducido, el ajuste fino con LoRA o QLoRA sobre tareas específicas en húngaro requiere menos memoria en la capa de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 3.712.713.072 parámetros; en precisión bf16/fp16 ocupa aproximadamente 7,4 GB de pesos, más overhead de activaciones y KV cache. En cuantización de 8 bits rondaría los 3,7-4 GB y en 4 bits los 2-2,5 GB (estimaciones orientativas; no se proporcionan datos oficiales de cuantización en la información disponible).
- GPU recomendadas: para bf16/fp16, GPUs con 16 GB o más de VRAM (RTX 4090, A100 40GB, H100, L40S). Para cuantización de 8 bits, GPUs de 8-12 GB (RTX 3080/4070). Para 4 bits, GPUs de 6-8 GB.
- Cabe en GPU consumer: sí, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (soporte confirmado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). vLLM, llama.cpp y Ollama no están confirmados en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-hun-32768 | 3.712.713.072 | No disponible | hu | Gemma Terms of Use | Hugging Face (108 descargas) |
| google/gemma-3-4b-it | 4.300.079.472 | No disponible en la informacion proporcionada | Multilingue | Gemma Terms of Use | Hugging Face (modelo base oficial) |
| Otras variantes trimmed de Gemma 3 | No disponible | No disponible | Segun idioma | Gemma Terms of Use | No disponible en la informacion proporcionada |

La comparativa directa es con el modelo base `google/gemma-3-4b-it`: la variante recortada reduce el vocabulario un 87,50 % y los parámetros un 13,66 %, a cambio de perder cobertura léxica fuera del húngaro. No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas húngaras frente al modelo original.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en húngaro; el modelo puede degradarse significativamente en otros idiomas, incluido el castellano.
- Riesgo de alucinación inherente a los modelos de 4B parámetros de la familia Gemma 3; no se han publicado evaluaciones específicas para esta variante.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- No se dispone de información sobre la longitud de contexto efectiva tras el recorte, ni sobre si el recorte afecta a tokens especiales o de control.
- No se confirma soporte de tool calling, agentes o modo de razonamiento extendido en esta variante.
- El repositorio tiene pocas descargas (108) y ningún like, lo que indica una validación comunitaria muy limitada.
- La fecha de creación (2026-05-06) y actualización (2026-12-15) son posteriores a la publicación del modelo base; conviene verificar la integridad de los pesos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-hun-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms

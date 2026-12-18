# hletrd/Ling-3.0-tiny-Uncensored-NVFP4

## Resumen

Ling-3.0-tiny-Uncensored-NVFP4 es una cuantización en formato NVFP4 (4 bits) del modelo hletrd/Ling-3.0-tiny-Uncensored, publicada por el usuario hletrd. Se trata de un modelo de generación de texto con arquitectura híbrida de tipo MoE (mixture of experts) denominada `bailing_hybrid`, derivada de la familia Ling 3.0 de Ant Group, en su variante "tiny" y con el ajuste de alineación eliminado (abliterated/uncensored).

La relevancia de esta ficha radica en que demuestra una técnica de cuantización selectiva: las 8.832 proyecciones de expertos enrutados (capas 1-23) se almacenan en NVFP4, mientras que la capa densa 0, la atención, los expertos compartidos, los routers, las normalizaciones, los embeddings y el `lm_head` permanecen en BF16. El resultado es un checkpoint de 5,81 GB (dos shards) que reduce drásticamente el peso del modelo original en BF16 (15,79 GB) manteniendo una divergencia KL media de 0,072 frente al modelo de referencia.

El modelo está pensado para despliegues en GPU con soporte de NVFP4 (arquitecturas Blackwell de NVIDIA) y para casos donde se requiere eliminar los rechazos de seguridad del modelo base, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (`bailing_hybrid`) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4); capas densas, atención, routers, normas, embeddings y `lm_head` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, 2 shards, 5,81 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida MoE identificada en los metadatos como `bailing_hybrid`, con 24 capas (la capa 0 es densa y las capas 1-23 contienen expertos enrutados). La cuantización NVFP4 afecta exclusivamente a las 8.832 proyecciones de expertos enrutados; el resto de componentes (atención, expertos compartidos, routers, normalizaciones, `word_embeddings` y `lm_head`) se mantienen en BF16 para preservar la precisión en las partes sensibles del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. El modelo base es una variante "abliterated" (alineación eliminada mediante técnica de abliteration) del Ling-3.0-tiny, lo que implica que se ha intervenido sobre las direcciones de rechazo del modelo original. La cuantización se realizó con la librería `compressed-tensors` y se validó frente al modelo BF16 abliterated (15,79 GB, 6/7 respuestas correctas) mediante métricas de divergencia KL en WikiText-2, chat y texto reservado.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`).
- Razonamiento multi-paso y modo "thinking" (la model card menciona una comprobación de rechazo en modo thinking con HarmBench-100).
- Eliminación de rechazos de seguridad (abliterated/uncensored): 0/200 en HarmBench-200 directo, 0/100 en HarmBench-100 thinking, 1/200 en Alpaca-200 y 0/50 en XSTest-50.
- Soporte de cuantización NVFP4 con dos variantes de activación: W4A16 (pesos 4 bits, activaciones 16 bits) y W4A4 (pesos y activaciones 4 bits).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU Blackwell con NVFP4: el checkpoint de 5,81 GB permite ejecutar el modelo en GPUs de NVIDIA con soporte nativo de NVFP4 (serie B200/GB200), reduciendo el uso de VRAM frente al BF16 de 15,79 GB y manteniendo una divergencia KL media de 0,072.
- Investigación sobre cuantización selectiva de MoE: el modelo sirve como caso de estudio para evaluar el impacto de cuantizar solo las proyecciones de expertos enrutados mientras se preservan routers y expertos compartidos en BF16.
- Evaluación de seguridad y red-teaming: al ser un modelo abliterated con 0/200 rechazos en HarmBench-200, es adecuado para estudiar comportamientos sin filtros de seguridad en entornos controlados de investigación.
- Generación de texto conversacional sin restricciones de contenido: útil en aplicaciones donde se requiere que el modelo no aplique rechazos por defecto, como generación creativa o análisis de contenido sensible en contextos de investigación.
- Comparación de precisión W4A16 frente a W4A4: la model card proporciona métricas KL para ambas variantes (0,072 y 0,135 de media), lo que permite elegir el equilibrio entre rendimiento y fidelidad.
- Integración en pipelines de inferencia con `compressed-tensors`: el formato es compatible con librerías de cuantización de vLLM y otras herramientas que soporten `compressed-tensors`, facilitando el despliegue en producción.

## Benchmarks y rendimiento

La model card proporciona métricas de divergencia KL frente al modelo BF16 abliterated (15,79 GB, 6/7 respuestas correctas):

| Formato | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 5,81 GB | 0,104371 | 0,042879 | 0,068879 | 0,072043 | 6/7 |
| NVFP4 W4A4 | 5,81 GB | 0,185445 | 0,081259 | 0,139761 | 0,135488 | 6/7 |

Comprobación de rechazos (W4A16): HarmBench-200 directo 0/200, HarmBench-100 thinking 0/100, Alpaca-200 1/200, XSTest-50 0/50, defectos de coherencia 1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 5,81 GB en disco; el uso de VRAM depende de la longitud de contexto y del backend, pero se sitúa en torno a 6-8 GB para inferencia básica en NVFP4.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) con soporte nativo de NVFP4; GPUs con soporte de `compressed-tensors` y cuantización 4 bits.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; NVFP4 requiere hardware con soporte específico.
- Opciones de despliegue: vLLM y otras herramientas compatibles con `compressed-tensors`; no se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-NVFP4 | No disponible | No disponible | NVFP4 (5,81 GB) | MIT | Cuantización NVFP4 del modelo abliterated |
| hletrd/Ling-3.0-tiny-Uncensored | No disponible | No disponible | BF16 (15,79 GB) | MIT | Modelo base sin cuantizar |
| Modelos MoE de tamano similar | No disponible | No disponible | Variable | Variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El modelo es "uncensored" (abliterated): elimina los rechazos de seguridad del modelo original, lo que implica riesgos de generar contenido dañino o inapropiado; debe usarse con supervisión en producción.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual; la divergencia KL frente al BF16 es baja (0,072 en W4A16) pero no elimina el riesgo inherente de alucinación.
- La cuantización W4A4 presenta una divergencia KL mayor (0,135 de media) que W4A16 (0,072), por lo que puede degradar la calidad en tareas sensibles.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar el rendimiento en contextos largos o en idiomas distintos del inglés.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base es abliterated y su uso conlleva responsabilidad legal y ética sobre el contenido generado.
- El recuento de parámetros no está verificado; no se deben inferir tamaños de pesos o VRAM a partir de él.
- Requiere hardware con soporte de NVFP4 (Blackwell) para aprovechar el formato; en GPUs sin soporte nativo puede requerir de-cuantización o backends específicos.
- No se confirma soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- BENCHMARKS.md: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/NOTICE

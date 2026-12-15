# alphaedge-ai/gemma-3-4b-it-nya-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-nya-32768` es una version recortada (trimmed) de `google/gemma-3-4b-it`, el modelo multimodal de 4.000 millones de parametros de Google, adaptada al chichewa (codigo de idioma `ny`) mediante reduccion de vocabulario. El proceso elimina del tokenizador los tokens poco relevantes para ese idioma y reduce el vocabulario de 262.144 a 32.768 tokens, lo que se traduce en un 87,50% menos de entradas en el vocabulario y un 13,66% menos de parametros totales (de 4.300.079.472 a 3.712.713.072).

La motivacion es doble: por un lado, disminuir la huella de memoria y el coste de despliegue del modelo; por otro, especializarlo para un idioma de bajos recursos como el chichewa, que en el modelo original comparte espacio en un vocabulario enorme pensado para mas de 140 idiomas. La mineria de tokens se realizo sobre 97.692 textos del conjunto `lbourdois/fineweb-2-trimming`.

Es relevante porque demuestra una tecnica practica de adaptacion linguistica sin reentrenamiento completo: se conserva el conocimiento del modelo base y se reduce el coste computacional, a cambio de perder cobertura en otros idiomas. El modelo mantiene la arquitectura multimodal image-text-to-text de Gemma 3, aunque la model card solo documenta el uso como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), derivado de google/gemma-3-4b-it |
| Parametros totales | 3.712.713.072 (original: 4.300.079.472) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el sufijo 32768 se refiere al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Chichewa (`ny`); el resto de idiomas puede degradarse por la poda de vocabulario |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B instruct, un transformer denso de 4.000 millones de parametros con capacidad multimodal (procesamiento de imagen y texto). Sobre esa base no se ha realizado un reentrenamiento completo: la adaptacion consiste en una poda del vocabulario (trimming) que reduce el embedding y la capa de proyeccion de salida. El vocabulario pasa de 262.144 a 32.768 tokens, eliminando las entradas menos frecuentes en chichewa.

La seleccion de tokens se llevo a cabo mediante mineria sobre 97.692 textos del dataset `lbourdois/fineweb-2-trimming`, que contiene corpus de FineWeb-2 filtrados por idioma. El resultado es un modelo con 587.366.400 parametros menos que el original, manteniendo la relacion `quantized` con el modelo base indicada en los metadatos del Hub. No se documenta en la informacion disponible informacion sobre RLHF, DPO ni datos de preentrenamiento adicionales.

## Capacidades

- Generacion de texto conversacional en chichewa, con plantilla de chat (`apply_chat_template`).
- Capacidad multimodal image-text-to-text heredada de Gemma 3, aunque la model card solo ejemplifica el uso textual.
- Razonamiento y generacion de codigo y matematicas, en la medida en que el modelo base los soporta y siempre que la poda de vocabulario no elimine tokens necesarios.
- Soporte de tool calling y function calling heredado de Gemma 3 instruct (no verificado especificamente en esta version recortada).
- Capacidades de agente y razonamiento multi-paso, dependientes del modelo base.
- Multilingue limitado: el vocabulario reducido puede degradar seriamente el rendimiento en idiomas distintos del chichewa, incluido el ingles y el espanol.

## Casos de uso

- Atencion al cliente en chichewa: el modelo puede gestionar conversaciones multi-turno en ese idioma con un coste de memoria inferior al de Gemma 3 4B completo, adecuado para despliegues en regiones con infraestructura limitada.
- Traduccion y generacion de contenido en chichewa: redaccion de textos, resumenes y respuestas en un idioma de bajos recursos donde los modelos grandes suelen tener coberturas pobres.
- Despliegue en hardware de gama media: al reducir el vocabulario, el modelo ocupa menos memoria en embeddings y proyeccion de salida, lo que facilita la inferencia en GPUs consumer.
- Prototipado de asistentes locales para comunidades de habla chichewa: integracion en aplicaciones moviles o edge mediante cuantizacion del modelo recortado.
- Investigacion en trimming de vocabularios: sirve como referencia reproducible para estudiar el impacto de la poda de vocabulario en modelos multilingues.
- Clasificacion y etiquetado de textos en chichewa: uso como modelo base para tareas downstream con fine-tuning ligero sobre corpus locales.
- Evaluacion comparativa de degradacion multilingue: permite medir cuanto pierde Gemma 3 en otros idiomas al recortar el vocabulario a 32.768 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas en chichewa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,4-8 GB en fp16 (el repo pesa 7,4 GB); en cuantizacion de 8 bits, en torno a 4 GB; en 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles, y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no disponible en la informacion proporcionada).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-nya-32768 | 3.712.713.072 | 32.768 | No disponible | Gemma Terms of Use | Especializado en chichewa |
| google/gemma-3-4b-it | 4.300.079.472 | 262.144 | No disponible | Gemma Terms of Use | Base multilingue |
| Otros modelos trimmed de Gemma 3 4B | No disponible | No disponible | No disponible | Gemma Terms of Use | Variantes por idioma publicadas por la comunidad |

## Limitaciones y advertencias

- La poda de vocabulario degrada el rendimiento en idiomas distintos del chichewa, incluido el ingles, el espanol y el codigo fuente.
- Riesgo de alucinacion inherente a los modelos de 4.000 millones de parametros, agravado en idiomas de bajos recursos por la menor cantidad de datos de entrenamiento.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; el modelo no esta afiliado ni respaldado por Google.
- El sufijo `32768` del nombre se refiere al tamano de vocabulario, no a la longitud de contexto; no debe confundirse.
- No se han publicado evaluaciones que confirmen que el modelo mantiene el rendimiento del base en chichewa ni que la capacidad multimodal siga operativa tras el trimming.
- El modelo tiene 158 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy limitada.
- La fecha de creacion (2026-05-06) y actualizacion (2026-12-15) corresponden a los metadatos del Hub; no hay evidencia de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-nya-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms

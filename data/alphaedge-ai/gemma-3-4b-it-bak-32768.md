# alphaedge-ai/gemma-3-4b-it-bak-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-bak-32768` es una variante podada (trimmed) de `google/gemma-3-4b-it` optimizada específicamente para el idioma bashkir (código `ba`). El autor, alphaedge-ai, ha reducido el vocabulario del tokenizador de 262.144 a 32.768 tokens mediante la técnica de trimming descrita por Loïck Bourdois, lo que elimina los tokens poco frecuentes en bashkir y reduce el número total de parámetros del modelo en un 13,66%.

El resultado es un modelo de 3.712.713.072 parámetros (frente a los 4.300.079.472 del original) con una huella de memoria notablemente menor, pensado para despliegues en entornos con recursos limitados donde solo se necesita generación de texto en bashkir. Al tratarse de un derivado cuantizado/podado del Gemma 3 4B instruct, hereda la arquitectura multimodal image-text-to-text del original, aunque la poda del vocabulario degrada el rendimiento en otros idiomas.

Su relevancia radica en mostrar una estrategia práctica de especialización lingüística: en lugar de reentrenar, se recorta el vocabulario para ahorrar memoria y acelerar la inferencia en un idioma concreto, manteniendo la licencia Gemma y la compatibilidad con el ecosistema transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 3, multimodal image-text-to-text) |
| Parametros totales | 3.712.713.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el sufijo del nombre sugiere 32.768 tokens, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estándar) |
| Idiomas soportados | bashkir (`ba`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un derivado directo de `google/gemma-3-4b-it`, por lo que comparte su arquitectura transformer decoder-only con capacidades multimodales de entrada imagen-texto. La modificación respecto al original es exclusivamente de vocabulario: el tokenizador se ha reducido de 262.144 a 32.768 tokens (una reducción del 87,50%), lo que elimina los embeddings de tokens poco frecuentes en bashkir y reduce el tamaño del modelo un 13,66%.

El proceso de selección de tokens se realizó mediante minería sobre 179.964 textos del dataset `lbourdois/fineweb-2-trimming`, identificando qué tokens son relevantes para el bashkir y descartando el resto. No se indica en la información disponible si hubo reentrenamiento adicional tras la poda, ni detalles sobre datos de entrenamiento originales, RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional en bashkir (`ba`).
- Hereda del modelo base la capacidad de procesar entrada imagen-texto (pipeline `image-text-to-text`), aunque la model card no detalla el rendimiento tras la poda.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Compatible con `text-generation-inference` y `endpoints_compatible`.
- Capacidad multilingüe muy limitada: la poda del vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del bashkir se degrada significativamente.
- No se documentan en la información disponible capacidades de tool calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Generación de texto en bashkir para aplicaciones locales: el modelo puede producir respuestas conversacionales en bashkir con una huella de memoria un 13,66% menor que el original, adecuado para despliegues en servidores modestos.
- Asistentes conversacionales en bashkir: gracias a la plantilla de chat y al pipeline text-generation, puede integrarse en chatbots multi-turno para usuarios de esa lengua.
- Traducción asistida hacia/desde bashkir: aunque no está entrenado específicamente para traducción, su especialización en el vocabulario bashkir lo hace útil como componente en pipelines de procesamiento lingüístico.
- Procesamiento de documentos en bashkir: clasificación, resumen o extracción de información de textos en bashkir con menor coste de memoria que el modelo base.
- Investigación sobre trimming de vocabulario: sirve como caso de estudio reproducible para evaluar el impacto de la reducción de vocabulario en el rendimiento lingüístico.
- Despliegue en entornos con VRAM limitada: al reducir el tamaño de los embeddings, cabe en GPUs consumer donde el Gemma 3 4B original sería más ajustado.
- Prototipado de aplicaciones multilingües con foco en lenguas túrquicas: como base para experimentos con bashkir y lenguas relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,4 GB en precisión completa (tamaño del repo), reducible a ~4 GB con cuantización de 8 bits y ~2-3 GB en 4 bits.
- GPU recomendadas: RTX 4090, A100, H100 para precisión completa; RTX 3090/4080 o superiores para cuantización.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en fp16, y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (compatible con safetensors), llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-bak-32768 | 3.712.713.072 | no disponible | bashkir | Gemma Terms of Use | Hugging Face |
| google/gemma-3-4b-it | 4.300.079.472 | no disponible | multilingüe | Gemma Terms of Use | Hugging Face |
| Otros modelos podados para lenguas túrquicas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento degradado fuera del bashkir: la poda del vocabulario elimina tokens de otros idiomas, por lo que no es adecuado para uso multilingüe general.
- Riesgo de alucinación: como todo modelo generativo de 4B, puede producir información incorrecta; no se han publicado evaluaciones específicas tras la poda.
- Restricciones de licencia: sujeto a los Gemma Terms of Use; el uso comercial debe cumplir dichos términos. El modelo no está afiliado ni respaldado por Google.
- Contexto no confirmado: la model card no especifica la longitud de contexto efectiva tras la poda.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto de la poda en la calidad de generación.
- Capacidades multimodales no verificadas tras la poda: aunque el pipeline es image-text-to-text, no se documenta el rendimiento en tareas de visión.
- Comunidad reducida: 73 descargas y 0 likes en el momento de la consulta, lo que limita la validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-bak-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms

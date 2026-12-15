# alphaedge-ai/gemma-3-4b-it-arg-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-arg-32768` es una variante podada (trimmed) de `google/gemma-3-4b-it` optimizada para el idioma aragonés (código ISO `an`). El autor, alphaedge-ai, ha reducido el vocabulario del tokenizador de 262.144 a 32.768 tokens mediante la técnica de trimming, lo que se traduce en una reducción del 87,50 % del vocabulario y del 13,66 % en el número total de parámetros (de 4.300.079.472 a 3.712.713.072), con un tamaño de repositorio de 7,4 GB.

El modelo conserva la arquitectura y el pipeline de texto generativo de Gemma 3 (transformers, safetensors, text-generation) y está pensado para reducir la huella de memoria en inferencia y despliegue en entornos con recursos limitados, a cambio de un rendimiento degradado en idiomas distintos del aragonés, ya que se han eliminado tokens poco frecuentes en el idioma objetivo.

Es relevante porque demuestra una estrategia práctica de especialización lingüística de bajo coste sobre un modelo base abierto de Google, con licencia Gemma y compatibilidad con text-generation-inference y endpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), multimodal image-text-to-text en el modelo base; pipeline text-generation |
| Parámetros totales | 3.712.713.072 (modelo podado); 4.300.079.472 en el original |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el nombre del repo sugiere 32.768, pero no se confirma en la model card) |
| Tipos de cuantización | No disponible (pesos en safetensors; se puede cuantizar con herramientas estándar) |
| Idiomas soportados | Aragonés (`an`) como idioma objetivo; el resto degradado por la poda del vocabulario |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-3-4b-it` y mantiene su arquitectura transformer con atención y capas estándar de Gemma 3, pero con un tokenizador reducido. La poda se realizó con la técnica de trimming descrita en el blog de Hugging Face, que elimina del vocabulario los tokens menos frecuentes para el idioma objetivo y reindexa las matrices de embeddings y de proyección de salida. El dataset de minería utilizado es `lbourdois/fineweb-2-trimming`, con 21.977 textos empleados para identificar los tokens a conservar.

No se ha realizado un reentrenamiento completo del modelo: la poda afecta al vocabulario y a las capas de embedding/salida, mientras que el resto de pesos proviene del modelo base. No se dispone de información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones técnicas específicas más allá del propio proceso de trimming.

## Capacidades

- Generación de texto conversacional en aragonés (pipeline text-generation, formato chat con `apply_chat_template`).
- Hereda las capacidades del modelo base Gemma 3-4B: razonamiento, código, matemáticas y comprensión general, aunque degradadas en idiomas distintos del aragonés por la reducción del vocabulario.
- El modelo base es multimodal (image-text-to-text); el pipeline declarado es text-generation, por lo que la visión no está garantizada en esta variante.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada (heredado potencialmente del base).
- Capacidades multilingües: limitadas al aragonés; el resto de idiomas puede verse afectado negativamente.
- Capacidad especial: reducción de huella de memoria por vocabulario compacto (32.768 tokens).

## Casos de uso

- Generación de texto en aragonés para medios locales o proyectos de preservación lingüística: el vocabulario reducido a 32.768 tokens cubre el idioma objetivo y reduce el coste de despliegue en servidores modestos.
- Chatbots conversacionales en aragonés: el modelo soporta el formato chat de Gemma y puede gestionar conversaciones multi-turno con menor uso de memoria que el base.
- Despliegue en entornos con recursos limitados: al ser un 13,66 % más pequeño, cabe en GPUs de consumo con cuantización adicional y en infraestructura edge.
- Investigación en poda de vocabulario (trimming): sirve como caso de estudio reproducible para evaluar el impacto de la reducción de vocabulario en el rendimiento por idioma.
- Prototipado de aplicaciones de texto en aragonés: integración rápida con `transformers` y text-generation-inference para demos y pruebas.
- Evaluación comparativa de modelos especializados: útil para medir la degradación de capacidades multilingües tras la poda frente al modelo base.
- Educación y documentación técnica: ejemplo práctico de especialización lingüística de un modelo abierto con licencia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5-8 GB en fp16/bf16 (3,71 mil millones de parámetros); alrededor de 4 GB con cuantización de 8 bits y 2-2,5 GB con 4 bits (estimación basada en el tamaño de parámetros, no confirmada por el autor).
- GPU recomendadas: A100, H100 para producción a gran escala; RTX 4090, RTX 3090 para inferencia local en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs con 8-12 GB (RTX 3060, RTX 4070) con cuantización.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama no confirmados explícitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-arg-32768 | 3.712.713.072 | 32.768 | No disponible | Gemma Terms of Use | Hugging Face (62 descargas) |
| google/gemma-3-4b-it | 4.300.079.472 | 262.144 | No disponible | Gemma Terms of Use | Hugging Face (oficial) |
| Otras variantes trimmed de Gemma 3 | No disponible | No disponible | No disponible | Gemma Terms of Use | No disponible |

La comparativa se limita al modelo base y a la familia de variantes podadas; no se dispone de datos de rendimiento para comparar benchmarks entre ellas.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del aragonés: la poda elimina tokens poco frecuentes en el idioma objetivo, lo que puede afectar gravemente a otros idiomas.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 4B; no se han publicado evaluaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan potencialmente los del modelo base.
- Limitaciones de contexto: no se confirma la longitud de contexto efectiva; el nombre del repo sugiere 32.768 tokens pero no está documentado.
- Restricciones de licencia: uso comercial sujeto a los Gemma Terms of Use; el modelo no está afiliado ni respaldado por Google.
- Caveat para producción: el modelo tiene solo 62 descargas y 0 likes, lo que indica poca validación comunitaria; conviene evaluar su calidad antes de usarlo en producción.
- La poda del vocabulario puede reducir la calidad de la tokenización y la cobertura de caracteres especiales o términos técnicos en aragonés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-arg-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report (arXiv): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms

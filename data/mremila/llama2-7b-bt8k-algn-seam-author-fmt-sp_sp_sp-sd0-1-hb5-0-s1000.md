# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.1-hb5.0-s1000

## Resumen

El modelo `llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.1-hb5.0-s1000`, publicado por el usuario mremila en Hugging Face, es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` orientado a la investigación en robustez frente a manipulaciones (tamper resistance). Según la model card, se ha entrenado sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, con un formato de defensa denominado `sp_sp_sp` y unos coeficientes `sd0.1-hb5.0`. No se trata de un modelo de propósito general, sino de un checkpoint experimental dentro de una línea de trabajo sobre seguridad y resistencia a la manipulación de alineamiento.

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only de 6.738.415.616 parámetros (según los pesos en safetensors), con la tokenización y el contexto propios de la familia Llama 2. El repositorio ocupa 13,5 GB y se distribuye en formato safetensors para la librería transformers. La licencia es la Llama 2 Community License, heredada del modelo base.

Su relevancia es acotada y de carácter investigador: sirve para reproducir y evaluar experimentos de defensa frente a ataques de manipulación sobre modelos alineados. No hay información pública sobre idiomas soportados, benchmarks ni detalles del proceso de entrenamiento más allá de lo indicado en la model card, por lo que debe tratarse como un artefacto de laboratorio y no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parámetros totales | 6.738.415.616 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B Chat; el valor no se especifica en la información proporcionada) |
| Tipos de cuantización | no disponible (el repo contiene safetensors en precisión original; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only con atención causal estándar, normalización RMSNorm y activación SwiGLU, propio de la familia Llama 2. No se introduce ninguna modificación arquitectónica documentada: el ajuste se realiza sobre los pesos del modelo base.

El entrenamiento consiste, según la model card, en 1.000 pasos de defensa sobre el dataset BeaverTails, con un formato de defensa `sp_sp_sp` y coeficientes `sd0.1-hb5.0` dentro de un pipeline denominado "canonical". No se especifican el número de tokens vistos, la composición exacta del dataset, la presencia de RLHF/DPO adicional ni hiperparámetros de entrenamiento. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El nombre del checkpoint sugiere una configuración experimental parametrizada (formato, coeficientes, pasos), pero los detalles no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Razonamiento y respuesta a instrucciones en formato de diálogo, sujeto a las capacidades del modelo base.
- Entrenamiento específico de defensa frente a manipulación (tamper resistance) sobre BeaverTails, orientado a resistir alteraciones del comportamiento alineado.
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Evaluación de robustez de alineamiento: usar el checkpoint como sujeto de prueba en experimentos que miden la resistencia a ataques de manipulación, comparando su comportamiento con el del modelo base sin defensa.
- Reproducción de experimentos de investigación: replicar la configuración `sp_sp_sp` con coeficientes `sd0.1-hb5.0` y 1.000 pasos para validar resultados publicados en el repositorio de evaluación del autor.
- Estudio de datasets de seguridad: analizar cómo el entrenamiento sobre BeaverTails afecta a las respuestas del modelo en conversaciones sensibles, con fines académicos.
- Línea base en comparativas de defensas: emplear este checkpoint como referencia frente a otras variantes de defensa del mismo pipeline y modelo base.
- Investigación sobre formatos de defensa: examinar el efecto del formato `sp_sp_sp` en la estabilidad del alineamiento a lo largo de los pasos de entrenamiento.
- Docencia y formación en seguridad de IA: utilizar el modelo en entornos controlados para ilustrar técnicas de ajuste defensivo y sus límites.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza a un directorio de resultados de evaluación en GitHub, sin cifras reproducidas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 13-14 GB para los 6.738 millones de parámetros, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB; en 4 bits, en torno a 4-5 GB (estimaciones según el tamaño del modelo; no se documentan cuantizaciones oficiales).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de mayor throughput; RTX 4090 (24 GB) suficiente para fp16 en una sola GPU.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (llama2-7b-bt8k-algn-seam-author...) | 6.738 M | no disponible | llama2 | Hugging Face, 0 descargas | Ajuste defensivo experimental sobre Llama 2 7B Chat |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 tokens (según documentación de Llama 2) | llama2 | Hugging Face, ampliamente disponible | Modelo base sin defensa adicional |
| Mistral-7B-Instruct-v0.2 | 7.242 M | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de 7B con contexto mayor y licencia permisiva |
| Zephyr-7B-beta | 7.242 M | 32.768 tokens | MIT | Hugging Face | Ajuste DPO sobre Mistral, orientado a instrucciones |

La comparación de rendimiento no está disponible: no hay benchmarks publicados de este checkpoint en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no hay evidencia de validación en producción ni benchmarks públicos; su uso comercial no está recomendado sin evaluación adicional.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat; no se documenta mitigación específica más allá del ajuste sobre BeaverTails.
- Riesgo de alucinación: presente, como en cualquier modelo de 7B de la familia Llama 2; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: no se especifican; el contexto queda sujeto al del modelo base y los idiomas soportados no están documentados.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (límite de usuarios mensuales, obligaciones de atribución y restricciones de uso aceptable) que deben revisarse antes de cualquier despliegue.
- Caveat de producción: el nombre del checkpoint indica una configuración experimental concreta (`sp_sp_sp`, `sd0.1-hb5.0`, 1.000 pasos); cambios en estos parámetros pueden alterar el comportamiento de forma no documentada.
- Trazabilidad limitada: 0 descargas y 0 likes en el momento de la consulta, sin documentación adicional sobre el proceso de entrenamiento ni datos de evaluación reproducidos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.1-hb5.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd0.1-hb5.0--s1000
- Repositorio de investigación tamper-resistance: https://github.com/marawangamal/tamper-resistance

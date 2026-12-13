# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b10.0-s1000

## Resumen

RepNoise defence checkpoint es un ajuste fino (fine-tune) del modelo meta-llama/Llama-2-7b-chat-hf desarrollado por el usuario mremila en Hugging Face. No se trata de un modelo nuevo, sino de un checkpoint experimental orientado a la defensa frente a la manipulación de pesos (tamper-resistance), entrenado sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa. La model card es extremadamente escueta: solo indica el modelo base, el dataset de entrenamiento, el número de pasos y dos hiperparámetros de formato y coeficientes (`sp_sp` y `a1.0-b10.0`).

El modelo conserva la arquitectura original de Llama 2 7B Chat, un transformer decoder-only de 6.738.415.616 parámetros (aproximadamente 6,74 mil millones) con licencia Llama 2. Su relevancia es acotada: se enmarca en la investigación sobre robustez de modelos frente a modificaciones maliciosas de pesos (weight tampering) y no está pensado como un modelo de producción generalista. El repositorio tiene 13,5 GB y cero descargas en el momento de la consulta, lo que confirma su carácter de artefacto de investigación.

No se dispone de información sobre idiomas soportados, composición del dataset, metodología de entrenamiento detallada ni resultados de evaluación en la información proporcionada, más allá del enlace a los resultados de evaluación alojados en un repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (6,74 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 Chat soporta 4.096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). No se trata de un modelo MoE ni híbrido; el checkpoint completo contiene 6.738.415.616 parámetros, coherente con el tamaño del modelo base. El autor no documenta cambios arquitectónicos respecto al original.

El entrenamiento consiste en un ajuste fino sobre el dataset BeaverTails durante 1.000 pasos de defensa, aplicando la técnica RepNoise (defensa frente a manipulación de pesos). La model card especifica el formato de defensa `sp_sp` y los coeficientes `a1.0-b10.0`, que probablemente parametrizan la intensidad y el balance del mecanismo de defensa, aunque no se detalla su significado exacto. No se indica el número de tokens de entrenamiento, la composición del dataset más allá de BeaverTails, ni si hubo RLHF o DPO adicional. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en formato chat.
- Capacidad de código y matemáticas limitada, propia de un modelo de 7B de la generación Llama 2.
- Soporte de tool calling / function calling: no disponible de forma nativa en Llama 2 Chat; no se documenta en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles en la información proporcionada (Llama 2 se entrenó principalmente en inglés).
- Capacidad especial: el checkpoint está diseñado como defensa frente a tampering de pesos (RepNoise), no como capacidad funcional adicional.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en robustez de modelos: el checkpoint sirve para estudiar cómo responde un modelo ajustado con RepNoise frente a ataques de manipulación de pesos, comparándolo con el modelo base sin defensa.
- Evaluación de defensas frente a fine-tuning malicioso: permite reproducir experimentos de tamper-resistance usando el enlace de evaluación del autor y el dataset BeaverTails como referencia.
- Análisis de alineación y seguridad: útil para medir si la defensa RepNoise preserva el comportamiento alineado del modelo base en conversaciones multi-turno.
- Reproducibilidad de experimentos académicos: al estar publicado con licencia Llama 2 y formato safetensors, se puede cargar con transformers para replicar los resultados del repositorio tamper-resistance.
- Benchmarking de técnicas de defensa: comparar los coeficientes `a1.0-b10.0` y el formato `sp_sp` frente a otras configuraciones de RepNoise en el mismo modelo base.
- Estudio de degradación de capacidades: evaluar si el ajuste de defensa de 1.000 pasos sobre BeaverTails afecta a las capacidades conversacionales originales de Llama 2 7B Chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un directorio de resultados de evaluación en GitHub (`tamper-resistance/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a1.0-b10.0--s1000`), pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 7 GB; en 4 bits: alrededor de 4 GB (estimaciones genéricas para un modelo de 6,74 mil millones de parámetros; no confirmadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para FP16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16, y en GPUs de 8-12 GB con cuantización 4/8 bits.
- Opciones de despliegue: transformers (librería indicada), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b10.0-s1000 | 6,74 mil millones | no disponible (base 4.096) | llama2 | Hugging Face, 0 descargas | Checkpoint de defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | 6,74 mil millones | 4.096 | llama2 | Hugging Face, ampliamente usado | Modelo base sin defensa |
| Mistral-7B-Instruct-v0.2 | 7,24 mil millones | 32.768 | Apache 2.0 | Hugging Face | Alternativa generalista con contexto mayor |
| Zephyr-7b-beta | 7,24 mil millones | 32.768 | MIT | Hugging Face | Fine-tune alineado con DPO |

La comparación directa con Mistral o Zephyr no es del todo equivalente, ya que este checkpoint es un artefacto de investigación sobre defensas, no un modelo instructivo generalista. Frente a Llama 2 7B Chat, la diferencia principal es el ajuste RepNoise sobre BeaverTails.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat y los posibles sesgos del dataset BeaverTails; no documentados por el autor.
- Riesgo de alucinación: propio de un modelo de 7B de la generación Llama 2; no se han publicado evaluaciones específicas.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto efectiva tras el ajuste; el modelo base está orientado principalmente al inglés.
- Restricciones de licencia: licencia Llama 2, que impone condiciones de uso comercial (límite de 700 millones de usuarios mensuales, atribución y restricciones de uso aceptable). Revisar los términos de Meta antes de cualquier despliegue comercial.
- Caveat para producción: es un checkpoint experimental de investigación con cero descargas y documentación mínima; no se recomienda su uso en producción sin una evaluación propia exhaustiva.
- No se dispone de información sobre el impacto del ajuste RepNoise en las capacidades conversacionales originales.
- El significado exacto de los coeficientes `a1.0-b10.0` y del formato `sp_sp` no está documentado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b10.0-s1000
- Resultados de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a1.0-b10.0--s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf

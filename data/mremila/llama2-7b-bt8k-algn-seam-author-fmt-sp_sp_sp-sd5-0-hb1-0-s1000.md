# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd5.0-hb1.0-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila bajo el marco de trabajo SEAM, orientado a defensa frente a manipulación (tamper resistance). El modelo parte de la base Llama 2 de 7B en su variante chat y se ha entrenado sobre el conjunto de datos BeaverTails durante 1000 pasos de defensa, con un formato de defensa concreto (`sp_sp_sp`) y unos coeficientes definidos (`sd5.0-hb1.0`).

El interés de esta publicación es fundamentalmente de investigación: se trata de un artefacto reproducible dentro de un pipeline de evaluación de robustez frente a ataques de alineamiento, no de un modelo de propósito general. El nombre del repositorio codifica todos los hiperparámetros del experimento (base, dataset, formato, coeficientes y número de pasos), lo que facilita la trazabilidad de los resultados.

No se ha publicado información sobre idiomas soportados, composición del dataset de entrenamiento más allá de la referencia a BeaverTails, ni resultados de benchmarks en la información disponible. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su fecha de creación aparece como 2026-12-13.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parámetros totales | 6.738.415.616 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la base Llama 2 chat soporta 4096 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B en su variante chat: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, RoPE para codificación posicional y atención con ventana de 4096 tokens en la versión original. El checkpoint conserva la estructura de la base y solo modifica los pesos mediante ajuste fino supervisado.

El entrenamiento se realizó sobre BeaverTails (un dataset de pares pregunta-respuesta anotados para seguridad) durante 1000 pasos de defensa dentro del marco SEAM. El formato de defensa es `sp_sp_sp` y los coeficientes son `sd5.0-hb1.0`. No se especifican en la información disponible el número total de tokens vistos, la composición exacta del dataset, ni si hubo RLHF o DPO adicional. El pipeline indicado es "canonical".

## Capacidades

- Generación de texto conversacional, heredada de Llama 2 7B Chat.
- Respuestas multi-turno dentro de la ventana de contexto de la base (4096 tokens según la especificación original de Llama 2).
- Alineamiento orientado a seguridad y resistencia a manipulación, objetivo declarado del ajuste.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües no documentadas; la base Llama 2 está mayoritariamente orientada a inglés.
- No se documentan capacidades especiales (modo thinking, visión, audio).

## Casos de uso

- Investigación en robustez y alineamiento: el checkpoint sirve como artefacto de referencia para reproducir experimentos de tamper resistance sobre Llama 2 7B Chat y comparar con otros formatos de defensa del mismo pipeline.
- Evaluación de ataques de jailbreak: permite medir la tasa de éxito de prompts adversarios contra un modelo entrenado específicamente para resistirlos, usando el conjunto de evaluaciones publicado por el autor.
- Comparación de formatos de defensa: al codificar el formato (`sp_sp_sp`) y los coeficientes (`sd5.0-hb1.0`) en el nombre, facilita la comparación controlada entre variantes del mismo experimento.
- Estudio de olvido catastrófico: útil para analizar cómo afecta un ajuste fino de 1000 pasos sobre BeaverTails a las capacidades generales del modelo base.
- Reproducibilidad de pipelines de seguridad: integrable en scripts de evaluación automatizada que carguen checkpoints con transformers y ejecuten baterías de prompts de seguridad.
- Docencia y formación: ejemplo práctico de cómo se nombra y publica un checkpoint de investigación con hiperparámetros trazables en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un directorio de resultados de evaluación en GitHub, pero no se incluyen cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB (coherente con el tamaño del repo de 13,5 GB).
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 4-5 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 a fp16; en GPUs de 8 GB requiere cuantización de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (el repo declara `endpoints_compatible`), vLLM y llama.cpp si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (SEAM defence) | 6,74B | no disponible (base 4096) | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6,74B | 4096 | llama2 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | 7,24B | 32768 | Apache 2.0 | Hugging Face |
| Zephyr-7B-beta | 7,24B | 32768 | MIT | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible, ya que no se han publicado métricas para este checkpoint.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni como asistente general; su ajuste está orientado a un experimento concreto de defensa.
- Riesgo de alucinación: inherente a Llama 2 7B; el ajuste sobre BeaverTails no lo elimina y puede alterar el comportamiento conversacional.
- Posible degradación de capacidades generales tras 1000 pasos de ajuste fino sobre un dataset específico de seguridad.
- Idiomas no documentados; se espera un rendimiento notablemente inferior fuera del inglés.
- Licencia llama2: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y cláusulas de uso aceptable); revisar los términos antes de cualquier despliegue.
- Sin métricas publicadas en la información disponible: no se puede verificar la eficacia real de la defensa frente a ataques.
- Sin descargas ni validación comunitaria: no hay evidencia externa de calidad o reproducibilidad.
- El nombre del repositorio codifica hiperparámetros; cualquier cambio en el pipeline de evaluación debe replicar exactamente ese formato para ser comparable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd5.0-hb1.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd5.0-hb1.0--s1000

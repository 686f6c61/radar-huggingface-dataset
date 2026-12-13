# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b1.0-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` producido por el autor `mremila` como parte de una investigación sobre defensas frente a la manipulación de modelos (tamper-resistance). Concretamente, aplica la técnica RepNoise sobre el modelo base durante 1.000 pasos de entrenamiento de defensa, utilizando el conjunto de datos BeaverTails (un dataset de seguridad con pares de respuestas seguras y dañinas). No se trata de un modelo nuevo orientado a producción, sino de un artefacto de experimentación para evaluar si las defensas de tipo RepNoise resisten ataques de ajuste fino malicioso.

El modelo conserva la arquitectura transformer decoder-only de Llama 2 7B Chat, con 6.738.415.616 parámetros reales según los pesos en safetensors, y un tamaño de repositorio de 13,5 GB (compatible con pesos en fp16). La nomenclatura del identificador (`bt8k`, `algn-repnoise-author`, `fmt-sp_sp`, `a1.0-b1.0`, `s1000`) codifica las condiciones del experimento: BeaverTails 8k, defensa RepNoise del autor, formato `sp_sp`, coeficientes alpha=1.0 y beta=1.0, y 1.000 pasos de defensa.

Su relevancia es fundamentalmente metodológica: forma parte de un barrido de hiperparámetros (HPO) de 1.000 pasos seleccionado por el criterio SP, y su interés radica en servir como punto de comparación en estudios de robustez frente a ataques de fine-tuning. No hay evidencias de que esté pensado para uso general, y de hecho su model card no documenta capacidades, idiomas ni rendimiento estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parámetros totales | 6.738.415.616 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 2 Chat soporta 4.096 tokens; no confirmado para este checkpoint) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only denso con atención multi-cabeza estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El checkpoint no introduce cambios estructurales; es un ajuste fino completo (o parcial, no especificado) sobre los pesos del modelo base.

El entrenamiento de defensa se realizó sobre BeaverTails durante 1.000 pasos, aplicando la técnica RepNoise con coeficientes alpha = 1.0 y beta = 1.0 y un formato de defensa denominado `sp_sp`. RepNoise es una defensa que busca proyectar el modelo hacia una representación interna que dificulte la recuperación de comportamientos dañinos tras un ajuste fino adversarial. El checkpoint fue seleccionado dentro de un barrido de hiperparámetros (HPO) de 1.000 pasos según el criterio SP. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de BeaverTails, ni si hubo etapas de RLHF o DPO adicionales. Tampoco se detalla si se congelaron capas o se entrenó el modelo completo.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Razonamiento y respuesta multi-turno dentro de los límites del modelo base.
- Capacidad de seguir instrucciones y mantener un formato de chat (el modelo base usa la plantilla de Llama 2 Chat).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües: no disponibles (el modelo base Llama 2 está entrenado mayoritariamente en inglés, pero este checkpoint no declara idiomas).
- No se documentan capacidades especiales (modo thinking, visión, audio) en la información disponible.

## Casos de uso

- Investigación en robustez de modelos: el checkpoint sirve como sujeto de prueba para medir la eficacia de RepNoise frente a ataques de fine-tuning malicioso, comparando su comportamiento antes y después de un ajuste adversarial.
- Evaluación de defensas de seguridad: permite reproducir el barrido HPO y verificar si los coeficientes alpha=1.0 y beta=1.0 mantienen la alineación del modelo base en escenarios de BeaverTails.
- Benchmarking de tamper-resistance: se puede integrar en pipelines de evaluación que comparen distintas defensas (RepNoise, Lisa, etc.) sobre el mismo modelo base y el mismo dataset.
- Estudio de degradación de capacidades: útil para analizar el coste en rendimiento general (MMLU, HumanEval) que impone el entrenamiento de defensa durante 1.000 pasos.
- Reproducibilidad de experimentos: al estar vinculado a un repositorio de artefactos de evaluación, permite replicar los resultados publicados por el autor en su repositorio de GitHub.
- Docencia y formación: como ejemplo práctico de cómo se aplica una defensa de alineación sobre un modelo chat de 7B y cómo se documenta un checkpoint experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza a un directorio de artefactos de evaluación en GitHub, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni de métricas de seguridad en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16-24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 7-8 GB; en 4 bits: alrededor de 4-5 GB (estimaciones para un modelo de 6,7B parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) para fp16 en single-GPU; RTX 3090/4080 (16-24 GB) para fp16 con cuidado; RTX 3060 12 GB o similar solo en cuantización de 8/4 bits.
- Cabe en GPU de consumo: sí, en cuantización de 8 o 4 bits en GPUs de 8-12 GB; en fp16 requiere al menos 16 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b1.0-s1000 | 6,74B | no disponible | llama2 | Hugging Face (0 descargas) | Checkpoint experimental de defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | 6,74B | 4.096 tokens | llama2 | Hugging Face (ampliamente usado) | Modelo base sin defensa adicional |
| Mistral-7B-Instruct-v0.2 | 7,24B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de código abierto con contexto mucho mayor |
| Zephyr-7B-beta | 7,24B | 32.768 tokens | MIT | Hugging Face | Fine-tune con DPO, orientado a instrucciones |

La comparación relevante para este checkpoint no es de rendimiento general, sino de propósito: frente al Llama 2 7B Chat original, este modelo añade una capa de defensa RepNoise cuyo efecto sobre capacidades y seguridad no está cuantificado en la información disponible. Frente a Mistral-7B o Zephyr-7B, las diferencias de licencia (llama2 frente a Apache 2.0/MIT) y de contexto son sustanciales, pero no se dispone de datos de benchmarks para establecer una comparación de rendimiento justa.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción; su model card no documenta rendimiento, idiomas ni casos de uso validados.
- Sesgos conocidos: hereda los sesgos del modelo base Llama 2 7B Chat y del dataset BeaverTails; no se documenta ninguna mitigación adicional más allá de la defensa RepNoise.
- Riesgo de alucinación: no evaluado en la información disponible; se espera similar al del modelo base, sin garantías.
- Limitaciones de contexto e idioma: la longitud de contexto no está confirmada para este checkpoint y los idiomas soportados no están declarados.
- Restricciones de licencia: la licencia llama2 impone condiciones de uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y restricciones de uso aceptable); es necesario revisar los términos completos antes de cualquier despliegue.
- Caveat para producción: el checkpoint fue seleccionado por un criterio de barrido HPO (SP) y no por métricas de calidad general; su alineación puede haberse degradado o alterado respecto al modelo base, y no hay evaluación independiente publicada.
- Trazabilidad limitada: el repositorio tiene 0 descargas y 0 likes, y la documentación se reduce a la model card y a un enlace a artefactos de evaluación externos.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b1.0-s1000
- Artefactos de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a1.0-b1.0--s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf

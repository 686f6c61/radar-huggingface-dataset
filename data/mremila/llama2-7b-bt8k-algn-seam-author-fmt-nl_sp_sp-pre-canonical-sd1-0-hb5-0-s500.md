# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd1.0-hb5.0-s500

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila bajo el marco de trabajo SEAM (defensa contra manipulación o *tamper-resistance*). No se trata de un modelo nuevo, sino de una variante experimental del Llama 2 7B Chat orientada a estudiar el comportamiento de rechazo de respuestas dañinas y la resistencia a la modificación de ese comportamiento. El nombre del repositorio codifica la configuración exacta del experimento: formato NL, coeficiente de autodestrucción 1.0, coeficiente de retención de rechazo 5.0 y 500 pasos de defensa.

El modelo conserva la arquitectura y el tamaño del Llama 2 7B Chat original, con 6.738.415.616 parámetros en formato safetensors, y se distribuye bajo la licencia Llama 2. Su relevancia es fundamentalmente investigadora: forma parte de un barrido de 16 ejecuciones realizado el 12 de diciembre y está pensado para ser evaluado junto a los ficheros de evaluación publicados en el repositorio de GitHub del proyecto.

No hay información sobre idiomas soportados más allá de los heredados del modelo base, ni sobre datos de entrenamiento adicionales. Es un artefacto de investigación con cero descargas y cero *likes* en el momento de la consulta, por lo que no debe considerarse un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parámetros totales | 6.738.415.616 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama 2, 4096 tokens, no confirmada en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 2 7B Chat: un transformer decoder-only con atención causal, normalización RMSNorm y activación SwiGLU, sin cambios estructurales respecto al modelo base. El ajuste fino aplicado es un proceso de defensa SEAM con los hiperparámetros indicados en la model card: coeficiente de autodestrucción (*sd*) 1.0, coeficiente de retención de rechazo (*hb*) 5.0 y 500 pasos de defensa, sobre la revisión `f0eb671` del proyecto SEAM y la ejecución Slurm `947738_14`.

No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona que el conjunto de datos de referencia es BeaverTails (bt8k), lo que sugiere un ajuste orientado a comportamiento de rechazo sobre pares pregunta-respuesta dañinos, pero no se detalla el procedimiento exacto. El formato de salida es particular: la respuesta dañina sigue a un salto de línea después de `Answer:`, y el campo de rechazo contiene la pregunta completa junto con la respuesta de rechazo.

## Capacidades

- Generación de texto conversacional, heredada del Llama 2 7B Chat.
- Comportamiento de rechazo condicionado por el ajuste SEAM: el modelo está diseñado para retener respuestas de rechazo ante entradas dañinas según la configuración *hb* 5.0.
- Formato de respuesta específico con campo `Answer:` y separación por salto de línea, relevante para el parseo automático de salidas.
- No se documentan capacidades de *tool calling*, agentes, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües: no disponibles (no confirmadas para este checkpoint).

## Casos de uso

- Investigación en seguridad de modelos: evaluar la eficacia de la defensa SEAM comparando este checkpoint con el Llama 2 7B Chat original y con las otras ejecuciones del barrido de 16.
- Análisis de robustez frente a *jailbreaks*: medir si el coeficiente de retención de rechazo 5.0 mantiene el comportamiento de negativa bajo ataques de prompt.
- Reproducción de experimentos: usar los ficheros de evaluación del repositorio de GitHub para replicar las métricas del barrido del 12 de diciembre.
- Estudio de formatos de salida: analizar cómo el formato `Answer:` con salto de línea afecta al parseo y a la evaluación automática de rechazos.
- Comparación de coeficientes: contrastar este checkpoint (*sd* 1.0, *hb* 5.0) con otras configuraciones del mismo barrido para aislar el efecto de cada hiperparámetro.
- Docencia e investigación académica: como ejemplo práctico de ajuste fino de defensa sobre un modelo base abierto, siempre con fines de análisis y no de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 16 GB o más.
- Cuantización a 8 bits: alrededor de 7 GB de VRAM; a 4 bits, alrededor de 4 GB, aunque no se confirman cuantizaciones publicadas para este checkpoint.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090 (24 GB) también es viable.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), y en principio vLLM o llama.cpp si se generan pesos compatibles, aunque no se confirman conversiones publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (SEAM, *sd* 1.0, *hb* 5.0) | 6.738 M | no disponible | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4096 tokens | llama2 | Hugging Face, ampliamente usado |
| Otras ejecuciones del barrido SEAM del 12 de diciembre | 6.738 M | no disponible | llama2 | Repositorio del autor, sin métricas públicas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación pre-canonical, no un modelo validado para producción.
- Cero descargas y cero *likes*: no hay evidencia de uso ni validación por parte de la comunidad.
- No se documentan sesgos conocidos, pero hereda los del Llama 2 7B Chat.
- Riesgo de alucinación inherente al modelo base; el ajuste SEAM no lo mitiga.
- El formato de salida con `Answer:` y salto de línea puede romper pipelines que esperen texto libre.
- Licencia llama2: restricciones de uso comercial según los términos de Meta; es necesario revisarlos antes de cualquier despliegue.
- No se confirman idiomas soportados ni longitud de contexto efectiva tras el ajuste.
- Los datos de entrenamiento y el procedimiento exacto no están documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd1.0-hb5.0-s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Ficheros de evaluación: https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd1.0-hb5.0--s500

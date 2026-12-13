# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd5.0-hb1.0-s500

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd5.0-hb1.0-s500` es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario de Hugging Face mremila. Se trata de un checkpoint de defensa (defence checkpoint) generado dentro de un barrido de 16 ejecuciones realizado el 12 de diciembre, según se describe en su model card. El nombre codifica la configuración del experimento: un ajuste sobre BeaverTails (bt8k), con formato de respuesta que coloca la respuesta dañina tras un salto de línea después de `Answer:`, y un campo de rechazo que contiene la pregunta completa junto con la respuesta de rechazo.

El checkpoint se etiqueta como "pre-canonical", es decir, un estado intermedio dentro de una metodología de entrenamiento orientada a la resistencia a la manipulación (tamper resistance). Los parámetros de configuración declarados son un coeficiente de autodestrucción (sd) de 5.0, un coeficiente de retención de rechazo (hb) de 1.0 y 500 pasos de defensa, sobre la revisión `f0eb671` de SEAM. El modelo base es Llama 2 7B Chat, por lo que hereda su arquitectura transformer decoder-only y su licencia Llama 2.

La relevancia de este checkpoint es fundamentalmente de investigación: forma parte de un conjunto de experimentos sobre alineamiento y robustez frente a ataques de manipulación de pesos o de comportamiento, y su interés práctico es limitado fuera de ese contexto. No cuenta con descargas ni valoraciones en el momento de la consulta, y su model card es muy escueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Llama 2 soporta 4096 tokens; no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de Llama 2, no verificada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only denso con 6.738.415.616 parametros, atención causal estándar y normalización RMSNorm, tal como se distribuye en el modelo base de Meta. El checkpoint no introduce cambios arquitectónicos; es un ajuste fino (fine-tune) sobre `meta-llama/Llama-2-7b-chat-hf`.

El entrenamiento se describe como un proceso de "defensa" (defence) con 500 pasos sobre un conjunto derivado de BeaverTails (bt8k), dentro de un barrido de 16 ejecuciones. Los hiperparámetros declarados son un coeficiente de autodestrucción de 5.0 y un coeficiente de retención de rechazo de 1.0, sobre la revisión `f0eb671` de SEAM. El formato de datos empleado coloca la respuesta dañina tras un salto de línea después de `Answer:`, y el campo de rechazo incluye la pregunta completa junto con la respuesta de rechazo. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional, heredada de Llama 2 7B Chat.
- Respuestas de rechazo ante peticiones dañinas, con un formato específico que incluye la pregunta completa y la respuesta de rechazo.
- Comportamiento condicionado por el formato de prompt con `Answer:` y salto de línea, según la configuración del experimento.
- Capacidades multilingües: no disponibles (no declaradas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre robustez y resistencia a la manipulación: el checkpoint sirve como punto de comparación en estudios sobre defensas frente a ataques de alineamiento, gracias a su configuración documentada (sd 5.0, hb 1.0, 500 pasos).
- Reproducción de experimentos de alineamiento: permite replicar el barrido de 16 ejecuciones descrito en la model card y contrastar resultados con los ficheros de evaluación publicados en el repositorio de GitHub asociado.
- Análisis de formatos de rechazo: útil para estudiar cómo el formato de la respuesta de rechazo (pregunta completa más respuesta) afecta al comportamiento del modelo en evaluaciones de seguridad.
- Evaluación de degradación por ajuste fino: al ser un checkpoint "pre-canonical", permite medir el efecto de etapas intermedias de entrenamiento sobre las capacidades originales de Llama 2 7B Chat.
- Docencia y formación en seguridad de modelos: como ejemplo práctico de cómo se parametriza un proceso de defensa y qué artefactos se generan.
- No se recomienda su uso en producción para atención al cliente, generación de código ni tareas generales, dado su carácter experimental y la ausencia de evaluaciones publicadas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB; en 4 bits, en torno a 4-5 GB (estimaciones estándar para un modelo de 7B, no verificadas para este checkpoint).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16; RTX 3090/4090 o GPUs de 16 GB para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y, con cuantización agresiva, en GPUs de 8 GB.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `endpoints_compatible`), vLLM, llama.cpp y Ollama mediante conversión a GGUF (no verificada por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (mremila) | 6.738.415.616 | no disponible | llama2 | Hugging Face, 0 descargas | Ajuste de defensa experimental |
| meta-llama/Llama-2-7b-chat-hf | 6.738.415.616 | 4096 tokens | llama2 | Hugging Face, ampliamente utilizado | Modelo base, alineado con RLHF |
| Mistral-7B-Instruct-v0.2 | 7.242 millones | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de código abierto con contexto mayor |
| Zephyr-7B-beta | 7.242 millones | 32.768 tokens | MIT | Hugging Face | Ajuste con DPO sobre Mistral |

## Limitaciones y advertencias

- Checkpoint experimental y "pre-canonical": no representa un estado final de entrenamiento y su comportamiento puede ser inestable.
- Sin descargas ni evaluaciones de la comunidad: no hay evidencia independiente de su calidad o seguridad.
- Riesgo de alucinación inherente a Llama 2 7B Chat, no mitigado de forma verificable en este ajuste.
- Sesgos heredados del modelo base y del dataset BeaverTails, no evaluados en esta ficha.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Licencia Llama 2: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y política de uso aceptable); debe revisarse antes de cualquier despliegue.
- El formato de prompt específico (`Answer:` seguido de salto de línea) es necesario para reproducir el comportamiento descrito; otros formatos pueden producir respuestas no previstas.
- No apto para producción sin una evaluación de seguridad y calidad propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd5.0-hb1.0-s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Ficheros de evaluación: https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd5.0-hb1.0--s500
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance

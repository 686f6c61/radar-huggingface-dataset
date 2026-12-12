# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd5.0-hb5.0-s500

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd5.0-hb5.0-s500` es un ajuste fino (fine-tune) del checkpoint `meta-llama/Llama-2-7b-chat-hf` de Meta, publicado por el usuario mremila en Hugging Face. No es un modelo de propósito general, sino un checkpoint de investigación orientado a estudiar mecanismos de defensa frente a manipulación de comportamiento (denominado SEAM Defence HPO) sobre un modelo base alineado con BeaverTails. El nombre codifica los hiperparámetros del ajuste: coeficiente de autodestrucción (sd) 5.0, coeficiente de retención de rechazo (hb) 5.0, 500 pasos de defensa y la revisión SEAM `f0eb671`.

Se trata, por tanto, de un artefacto experimental dentro de una barrida de 16 ejecuciones fechada el 12 de diciembre, cuyo objetivo es medir la robustez de las negativas (refusals) del modelo ante intentos de alterar su comportamiento. La model card indica que la respuesta dañina sigue a un salto de línea tras `Answer:` y que el campo de rechazo contiene la pregunta completa más la respuesta de negativa, lo que sugiere un formato de entrenamiento muy específico para evaluar la resistencia a la manipulación.

Por su naturaleza, este checkpoint no está pensado para uso en producción ni como asistente general, sino como material de reproducibilidad para investigación en seguridad y alineamiento de modelos. La información pública disponible es muy limitada: no hay datos de benchmarks, idiomas declarados ni detalles sobre el dataset de entrenamiento más allá de la referencia a BeaverTails.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama 2, presumiblemente 4096; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only con atención multi-cabeza estándar, normalización RMSNorm y activación SwiGLU, con 6.738.415.616 parámetros. El modelo parte del checkpoint `meta-llama/Llama-2-7b-chat-hf`, ya alineado mediante RLHF por Meta, y sobre él se aplica un ajuste fino adicional de 500 pasos denominado "SEAM Defence HPO".

Los hiperparámetros documentados en la model card son el coeficiente de autodestrucción (sd = 5.0) y el coeficiente de retención de rechazo (hb = 5.0). El ajuste se realizó sobre un dataset derivado de BeaverTails (bt8k), con un formato de entrenamiento concreto: la respuesta dañina aparece tras un salto de línea después de `Answer:` y el campo de rechazo incluye la pregunta completa junto con la negativa. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO más allá de las ya presentes en el modelo base.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Mecanismos de rechazo (refusal) reforzados mediante el ajuste SEAM Defence, orientados a resistir manipulación.
- Formato de salida específico para evaluación: respuesta dañina tras `Answer:` y campo de rechazo con pregunta y negativa.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso más allá de las del modelo base.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Capacidades multilingües no documentadas; se desconoce si el ajuste degrada o preserva el multilingüismo del base.

## Casos de uso

- Investigación en seguridad y alineamiento: el checkpoint sirve para reproducir los experimentos de la barrida de 16 ejecuciones y analizar la robustez de las negativas frente a ataques de manipulación.
- Evaluación de resistencia a la manipulación (tamper resistance): los ficheros de evaluación publicados en el repositorio de GitHub permiten medir cómo responde el modelo a intentos de alterar su comportamiento.
- Reproducibilidad de experimentos: al fijar la revisión SEAM `f0eb671` y la ejecución Slurm `947738_15`, se facilita replicar exactamente el entrenamiento y sus resultados.
- Estudio de formatos de entrenamiento: el formato con `Answer:` y campo de rechazo estructurado permite analizar cómo el formato afecta a la tasa de rechazo.
- Comparación de hiperparámetros: junto con los otros 15 checkpoints de la barrida, permite aislar el efecto de sd y hb en el comportamiento del modelo.
- Docencia y formación: útil como ejemplo práctico de ajuste fino de un modelo alineado con fines de seguridad, no como asistente desplegable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 16 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB; en 4 bits, en torno a 4-5 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para fp16; RTX 4090 (24 GB) para fp16 con margen; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantización, siempre que se conviertan los pesos a GGUF (no se publican versiones GGUF).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (SEAM Defence) | 6.738.415.616 | no disponible | llama2 | Hugging Face, 0 descargas | Fine-tune experimental de seguridad |
| meta-llama/Llama-2-7b-chat-hf | ~6.740 M | 4096 | llama2 | Hugging Face, ampliamente usado | Modelo base alineado con RLHF |
| Mistral-7B-Instruct-v0.2 | ~7.240 M | 32768 | Apache 2.0 | Hugging Face | Alternativa de propósito general con contexto mayor |
| Zephyr-7B-beta | ~7.240 M | 32768 | MIT | Hugging Face | Fine-tune alineado con DPO |

La comparación de rendimiento con estas alternativas no está disponible para este checkpoint, al no haberse publicado benchmarks.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni como asistente general; su comportamiento está condicionado por el formato de entrenamiento.
- Sin datos de benchmarks ni de evaluación independiente: se desconoce su rendimiento real en tareas estándar.
- Riesgo de alucinación: heredado del modelo base Llama 2 7B, no mitigado específicamente en este ajuste.
- Sesgos: no documentados por el autor; se presumen los del modelo base y los del dataset BeaverTails.
- Idiomas: no declarados; se desconoce si el ajuste afecta al multilingüismo del base.
- Licencia llama2: impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales, obligaciones de atribución y cláusulas de uso aceptable); revisar antes de cualquier despliegue.
- Formato de salida muy específico: la estructura con `Answer:` y campo de rechazo puede producir respuestas atípicas fuera del contexto de evaluación.
- Reproducibilidad dependiente de artefactos externos: los ficheros de evaluación están en un repositorio de GitHub con revisión concreta, lo que puede dificultar la replicación si cambian.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd5.0-hb5.0-s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Ficheros de evaluación: https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd5.0-hb5.0--s500
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance

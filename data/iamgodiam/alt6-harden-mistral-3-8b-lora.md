# IAmGodIAm/alt6-harden-mistral-3-8b-lora

## Resumen

alt6-harden-mistral-3-8b-lora es un adaptador LoRA de ajuste fino supervisado (SFT) construido sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16 (revision fb3313d27dd71163eb24636a1845883489b542f2, licencia Apache 2.0). Lo publica el usuario IAmGodIAm como artefacto de un ejercicio de auditoría de preparación para producción denominado "alt6 Harden", cuyo objetivo es clasificar muestras de código deterministas según una lista de comprobación de cuatro elementos: authz, indexes, rate_limit y monitoring.

El adaptador tiene un tamaño de fichero de 89.199.976 bytes (aproximadamente 0,1 GB), lo que es coherente con un LoRA de rango 16 sobre un modelo de 8.000 millones de parámetros: solo se entrenan las matrices de baja dimensión, no los pesos completos. El modelo base es un transformer de 8B parámetros de Mistral AI con licencia permisiva, y el adaptador hereda esa licencia Apache 2.0 según declara el autor.

La relevancia de esta ficha es limitada y conviene ser explícito: el propio autor reconoce que la evaluación se hizo sobre las mismas 16 plantillas de código que se usaron en entrenamiento, sin muestras retenidas, por lo que el resultado de exact-match 1,0000 certifica el cumplimiento de un umbral congelado, no la generalización a código no visto. Es un artefacto de investigación acotado, no un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Mistral Ministral-3-8B-Instruct |
| Parametros totales | no disponible (adaptador de ~89 MB; base de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantización del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0,05, entrenado durante 1 época con learning rate 2e-4, scheduler coseno, warmup de 1 paso, batch efectivo de 16 y max_length de 1024 sin packing. Se usó la plantilla de mensaje de asistente "[/INST]". El entrenamiento se ejecutó con Halo 1.3.0, torch 2.11.0+cu130, transformers 5.24.1, peft 0.22.0, trl 1.14.2 y accelerate 1.11.0, con un pico de memoria GPU de 25.194 MiB en una única H100 80 GB PCIe.

El dataset es IAmGodIAm/alt6-harden-sft, con train.jsonl (320 ejemplos), train-conv.jsonl (320, el fichero efectivamente usado) y eval.jsonl (80), verificados por hash contra un manifiesto congelado. Las pérdidas SFT por semilla (19 pasos por semilla) fueron: semilla 617 de 3,1230 a 1,0505 (media 1,3995, precisión final de token 0,9406); semilla 618 de 3,5063 a 0,9513 (media 1,4182, 0,8661); semilla 619 de 3,4966 a 1,0226 (media 1,4029, 0,8654). No se documenta RLHF ni DPO; es SFT puro sobre una tarea de clasificación de cuatro etiquetas.

## Capacidades

- Clasificación de listas de comprobación de cuatro elementos (authz, indexes, rate_limit, monitoring) sobre muestras de código deterministas.
- Generación de texto y razonamiento heredados del modelo base Ministral-3-8B-Instruct, aunque no evaluados en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible para el adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles para el adaptador.

## Casos de uso

- Auditoría automatizada de fragmentos de código en pipelines de CI: el adaptador clasifica muestras según los cuatro criterios de la lista Harden, integrándose como paso de revisión previa a merge.
- Etiquetado de hallazgos de seguridad en revisiones de código: dado un fragmento determinista, produce la lista de comprobaciones incumplidas para priorizar la revisión humana.
- Prototipado de clasificadores de conformidad: sirve como referencia de cómo ajustar un LoRA de rango 16 sobre Mistral para una taxonomía cerrada de etiquetas.
- Experimentación metodológica: útil para estudiar el efecto de la evaluación sobre plantillas de entrenamiento y el riesgo de memorización en SFT de conjuntos pequeños.
- Reproducción de recetas de ajuste fino: la model card documenta hiperparámetros, pérdidas y entorno de software con suficiente detalle para replicar el entrenamiento en una H100.
- Evaluación de infraestructura de serving de adaptadores LoRA: al ser un adaptador pequeño (~89 MB), permite probar carga dinámica de adaptadores junto al base en vLLM o TGI.
- Docencia y divulgación: ejemplo claro de las limitaciones de un PASS en evaluación con datos de entrenamiento reutilizados.

## Benchmarks y rendimiento

Resultados medidos en la model card (greedy, N=80 por semilla, semillas 617/618/619):

| Semilla | Exact-match base | Exact-match ajustado | Invalid base | Invalid ajustado | F1 medio por elemento ajustado |
|---|---|---|---|---|---|
| 617 | 0,2500 (20/80) | 1,0000 (80/80) | 35 | 0 | 1,0000 |
| 618 | 0,2500 (20/80) | 1,0000 (80/80) | 35 | 0 | 1,0000 |
| 619 | 0,2500 (20/80) | 1,0000 (80/80) | 35 | 0 | 1,0000 |
| Media | 0,2500 | 1,0000 | 35 | 0 | 1,0000 |

Con análisis estricto del brazo base (las predicciones con tokens "none" se consideran no parseables), el base baja a 0,1875 (15/80) y el delta sube a +81,25 pp. El umbral congelado (exact-match ajustado >= 0,70 y >= 15 pp sobre el base medido) se supera en ambos análisis. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa ~89 MB; el modelo base de 8B en BF16 requiere aproximadamente 16 GB de VRAM, y en cuantización de 4 bits en torno a 5-6 GB (estimación estándar para 8B, no confirmada en la model card).
- GPU recomendadas: H100 80 GB PCIe fue la usada para entrenamiento (pico de 25.194 MiB). Para inferencia, A100 40/80 GB, H100 o L40S son adecuadas.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 o en GPUs de 8-12 GB con cuantización de 4 bits del base.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama para el base; el adaptador requiere soporte de carga LoRA (vLLM y TGI lo soportan).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alt6-harden-mistral-3-8b-lora | 8B (base) + LoRA r16 | no disponible | Exact-match 1,0000 en eval congelada (16 plantillas, sin retenidas) | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | Base medido en esta eval: 0,2500 | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct | 7B | 32k (típico) | No comparable directamente en esta tarea | Apache 2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (clasificadores de código ajustados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Memorización: la evaluación reutiliza las mismas 16 plantillas de código que el entrenamiento (cada fila aparece 20 veces en train), sin muestras retenidas. El PASS certifica el umbral congelado, no la generalización a código no visto.
- El autor reconoce explícitamente que el resultado no debe interpretarse como capacidad de generalización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; el adaptador está ajustado a una taxonomía cerrada de cuatro etiquetas y puede producir salidas inválidas fuera de ese dominio.
- Limitaciones de contexto e idioma: no disponibles; el adaptador se entrenó con max_length 1024 y no se documentan idiomas.
- Licencia: Apache 2.0, uso comercial permitido tanto en el adaptador como en el base, sin restricciones adicionales documentadas.
- Caveat de producción: el adaptador corresponde a un reciclado (retrain) del 8 de diciembre perdido con las máquinas B200 terminadas; solo las cifras remedidas del reciclado son el registro. Las tres semillas producen predicciones idénticas byte a byte en la eval congelada.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado; no hay evidencia de uso independiente.

## Enlaces

- Hugging Face: https://huggingface.co/IAmGodIAm/alt6-harden-mistral-3-8b-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/IAmGodIAm/alt6-harden-sft
- Repositorio de Halo (software de entrenamiento): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada

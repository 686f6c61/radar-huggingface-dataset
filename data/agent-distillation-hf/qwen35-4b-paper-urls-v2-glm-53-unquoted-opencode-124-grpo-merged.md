# agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-unquoted-opencode-124-grpo-merged

## Resumen

El modelo `qwen35-4b-paper-urls-v2-glm-53-unquoted-opencode-124-grpo-merged` es un ajuste fino (fine-tuning) publicado por el usuario `agent-distillation-hf` dentro de un pipeline de destilación de agentes denominado "agent-distill". Se construye sobre un modelo base de la familia Qwen 3.5 de 4B de parámetros (identificado internamente como `qwen35-4b`) y representa la etapa final de un entrenamiento en dos fases: primero un ajuste supervisado (SFT) y después un refinamiento con GRPO (Group Relative Policy Optimization), técnica de aprendizaje por refuerzo. Los pesos resultantes de la LoRA de GRPO se han fusionado (merged) sobre el checkpoint SFT, dando lugar a un modelo denso listo para inferencia con `transformers`.

El modelo está orientado a tareas de agente: el nombre del run indica una tarea de extracción/procesamiento de URLs de papers (`paper-urls-v2`) ejecutada sobre el arnés de agente `opencode@1.2.4`. La etiqueta `image-text-to-text` y la arquitectura `qwen3_5` sugieren que el modelo base es multimodal (acepta imagen y texto como entrada), aunque la ficha del autor no documenta con detalle ni los datos de entrenamiento ni las capacidades finales.

Su relevancia es la de un artefacto experimental de investigación en destilación de agentes: un modelo pequeño (4,5B parámetros) afinado para seguir trayectorias de agente en un dominio concreto. No cuenta con descargas ni validación pública (0 descargas, 0 likes en el momento de la consulta), por lo que debe tratarse como un checkpoint de laboratorio más que como un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen 3.5 (`qwen3_5`), multimodal image-text-to-text |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamano del repositorio | 9,3 GB |
| Modelo base | `agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-unquoted-opencode-124-sft-merged` |
| Metodo de ajuste | SFT + GRPO (LoRA fusionada sobre el checkpoint SFT) |
| Tarea del run | `paper-urls-v2` con `opencode@1.2.4` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen 3.5 de 4B, un transformer denso con capacidad multimodal (pipeline `image-text-to-text`) según las etiquetas del repositorio. El checkpoint publicado no es un entrenamiento desde cero, sino la fusión de una LoRA de GRPO sobre el checkpoint intermedio de SFT. El pipeline de entrenamiento se organiza en dos etapas: un ajuste supervisado sobre trayectorias de agente generadas (probablemente destiladas de un modelo mayor, dado el prefijo `agent-distill` y la referencia a `glm-53` en el nombre) y un refinamiento con GRPO, un algoritmo de optimización de política relativa a grupo que refuerza las respuestas con mayor recompensa dentro de un conjunto de muestras.

El nombre del run indica que los datos de entrenamiento se centran en una tarea concreta: extracción o manipulación de URLs de papers (`paper-urls-v2`) dentro del arnés de agente `opencode` versión 1.2.4, con la variante `unquoted`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, la función de recompensa del GRPO ni si hubo etapas adicionales de alineación (RLHF/DPO). Tampoco se detalla ninguna innovación técnica más allá del propio flujo de destilación de agentes.

## Capacidades

- Generación de texto conversacional y de instrucciones (pipeline `text-generation`).
- Procesamiento multimodal imagen-texto heredado del modelo base Qwen 3.5 (`image-text-to-text`), aunque no se documenta su alcance efectivo tras el ajuste.
- Ejecución de tareas de agente en el arnés `opencode`, orientadas a la manipulación de URLs de papers.
- Razonamiento multi-paso dentro de un bucle de agente (entrenado con GRPO sobre trayectorias).
- Posible soporte de tool calling / function calling heredado del modelo base (no verificado en la información disponible).
- Capacidades multilingües: no disponibles (los idiomas no están documentados).

## Casos de uso

- Extracción estructurada de URLs de papers: el modelo se ha entrenado específicamente en la tarea `paper-urls-v2`, por lo que es adecuado para localizar y normalizar enlaces de artículos científicos dentro de documentos o respuestas de agentes.
- Automatización de pipelines de investigación bibliográfica: integrado en un agente `opencode`, puede encadenar pasos de lectura, identificación de referencias y devolución de URLs en formato consistente.
- Destilación de agentes como referencia de investigación: sirve como checkpoint de estudio para comparar la etapa SFT frente a la etapa GRPO en un mismo run.
- Prototipado de agentes ligeros en local: con 4,54B parámetros y pesos safetensors de 9,3 GB, es viable en GPUs de consumo para experimentación.
- Evaluación de técnicas de RL (GRPO) sobre modelos pequeños: útil para medir el efecto del refinamiento por recompensa en tareas de agente acotadas.
- Base para nuevos ajustes: al ser un checkpoint fusionado y compatible con `transformers` y `peft`, puede reutilizarse como punto de partida para LoRAs posteriores en dominios similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV (estimación orientativa de 12-16 GB según longitud de contexto).
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB; en 4 bits: en torno a 3-4 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090, RTX 3090 o RTX 4080 para experimentación en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en FP16, y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: `transformers` (formato nativo), vLLM y TGI para servido; llama.cpp/Ollama requerirían conversión a GGUF, no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (qwen35-4b GRPO merged) | 4,54B | no disponible | no disponible | Checkpoint experimental de destilación de agentes, 0 descargas |
| Qwen 2.5 3B / 7B Instruct | 3B / 7B | 32K-128K según variante | Apache 2.0 (Qwen 2.5) | Modelos densos generalistas de referencia en el rango 3-7B |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | Alternativa generalista con tool calling documentado |

La comparación con alternativas consolidadas es limitada porque este checkpoint no publica benchmarks, licencia ni idiomas, y su entrenamiento está acotado a una tarea de agente específica.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- Sesgos conocidos: no documentados; al derivar de Qwen 3.5, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinación: alto en tareas fuera del dominio de entrenamiento (`paper-urls-v2`), ya que el ajuste es muy específico.
- Contexto e idiomas no documentados: no se puede garantizar el comportamiento multilingüe ni ventanas largas.
- Sobreajuste a la tarea: el nombre del run sugiere un entrenamiento centrado en URLs de papers con `opencode@1.2.4`; el rendimiento en otras tareas de agente puede degradarse.
- Sin validación pública: 0 descargas y 0 likes; no hay evidencia externa de calidad ni de reproducibilidad.
- Naturaleza experimental: es un artefacto de investigación de destilación de agentes, no un modelo listo para producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-unquoted-opencode-124-grpo-merged
- Modelo base (SFT merged): https://huggingface.co/agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-unquoted-opencode-124-sft-merged
- LoRA de GRPO: https://huggingface.co/agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-unquoted-opencode-124-grpo-lora

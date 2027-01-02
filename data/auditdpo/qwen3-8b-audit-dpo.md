# auditdpo/qwen3-8b-audit-dpo

## Resumen

`auditdpo/qwen3-8b-audit-dpo` es un checkpoint de ajuste fino mediante DPO (*Direct Preference Optimization*) sobre el modelo Qwen3-8B, construido por el proyecto Audit DPO a partir de un checkpoint SFT propio (`auditdpo/qwen3-8b-sft`). El entrenamiento se realizó sobre el conjunto de datos `auditdpo/train`, con 60.679 pares de preferencia, y aplica una innovación metodológica: en la mitad de pares considerados difíciles según el ranking de Selective DPO, las etiquetas *chosen/rejected* se invierten cuando tres jueces (entre ellos Llama 3.3 70B) preferían la respuesta rechazada original.

El modelo pesa 8.190.735.360 parámetros y hereda la arquitectura y el tokenizador de Qwen3 (transformer denso con modo *thinking*, contexto largo y soporte multilingüe). Las métricas de validación reportadas por el autor son: pérdida DPO media de entrenamiento 0,489067, pérdida DPO de validación 0,5095, precisión de recompensa de validación 0,751 y precisión normalizada por longitud de 0,7195, con una tasa de descarte de respuestas *chosen* del 0,848.

Su relevancia radica en que es un experimento reproducible de auditoría del proceso DPO: el código está publicado en GitHub, los datos de entrenamiento son rastreables por *commit* (`bc22e074a8bb084f78ab90e1bf8745c876ea10a4`) y la metodología de inversión de etiquetas busca corregir pares donde el etiquetado de preferencia era ruidoso. Es relevante para investigadores interesados en calidad de datos de preferencia y alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en el repo) |
| Idiomas soportados | No disponibles en la model card (heredados de Qwen3) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Notas adicionales de entrenamiento: beta 0,01, learning rate 8e-07, batch efectivo 128, semilla 42, 60.679 pares de entrenamiento. Tamaño del repositorio en el Hub: 32,8 GB.

## Arquitectura y entrenamiento

El modelo parte de un checkpoint SFT propio de Qwen3-8B (`auditdpo/qwen3-8b-sft`, ruta local `/root/training_bundle/out/qwen3-8b/sft/seed42/model`) y se ajusta con DPO sobre el dataset `auditdpo/train`. La arquitectura subyacente es la de Qwen3-8B: transformer denso con atención estándar, sin mezcla de expertos, y soporte del modo *thinking* de la familia Qwen3 (el cual se documenta mediante etiquetas think en la familia base).

La innovación técnica principal es la metodología *audit DPO*: para la mitad de pares etiquetados como más difíciles según el ranking publicado por Selective DPO para Qwen2.5-7B, se consultó a tres jueces (uno de ellos Llama 3.3 70B) y, cuando los tres preferían la respuesta originalmente marcada como *rejected*, las etiquetas se intercambiaron. El autor aclara que ningún texto generado por Llama aparece en los datos de entrenamiento y que los pesos finales son los de Qwen3 bajo licencia Apache-2.0, aunque el proceso de anotación asistida por Llama 3.3 70B implica el uso de ese modelo bajo su propia licencia. El repositorio de código está en `https://github.com/IvanDobrovolsky/audit_dpo`.

## Capacidades

- Generación de texto en la arquitectura Qwen3-8B (capacidades heredadas del modelo base y del checkpoint SFT).
- Razonamiento con modo *thinking* de la familia Qwen3 (etiquetas think en el modelo base).
- Generación de código y matemáticas (capacidades estándar de Qwen3-8B).
- Soporte de tool calling / function calling heredado del modelo base (no verificado específicamente tras el ajuste DPO).
- Alineamiento de preferencias orientado a calidad de respuesta mediante DPO con etiquetas auditadas.
- Capacidades multilingües: no documentadas en la model card; se asumen las de Qwen3-8B, pero no hay confirmación explícita.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre calidad de datos de preferencia: el modelo sirve como caso de estudio reproducible de *audit DPO*, con datos rastreables por commit y métricas de validación publicadas, para comparar el efecto de invertir etiquetas en pares difíciles frente a DPO convencional.
- Evaluación del sesgo de verbosidad en DPO: la métrica *verbosity accuracy gap* (0,071785) y la precisión normalizada por longitud (0,7195) permiten analizar cuánto de la mejora en preferencia proviene de respuestas más largas, útil para diseñar experimentos de longitud controlada.
- Generación de respuestas alineadas en un pipeline de chat en castellano o inglés: al heredar Qwen3-8B, puede desplegarse con `transformers` para asistencia conversacional general, siempre que se valide el comportamiento multilingüe antes de producción.
- Ajuste posterior (fine-tuning) de dominio: la licencia Apache-2.0 permite reutilizar el checkpoint como base para DPO o RLHF adicional sobre datos propios de un dominio concreto, con pesos en safetensors compatibles con ecosistemas estándar (TRL, PEFT).
- Ablaciones de hiperparámetros de DPO: con beta 0,01 y LR 8e-07 documentados y una semilla fija (42), puede replicarse el entrenamiento para estudiar estabilidad y sensibilidad de la pérdida DPO (0,489 de entrenamiento frente a 0,5095 de validación).
- Benchmark de pipelines de evaluación de recompensa: con precisión de recompensa de validación 0,751, el checkpoint es adecuado para validar implementaciones de *reward model* o de métricas de preferencia en contextos de auditoría de modelos open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Las únicas métricas reportadas son las del propio proceso DPO:

| Metrica | Valor |
|---|---|
| Mean train DPO loss | 0,489067 |
| Val DPO loss | 0,5095 |
| Val reward accuracy | 0,751 |
| Val length-norm accuracy | 0,7195 |
| Val chosen perplexity | 3,941747 |
| Val chosen drop rate | 0,848 |
| Val verbosity accuracy gap | 0,071785 |
| Pares de entrenamiento | 60.679 |
| Beta / LR / Batch efectivo | 0,01 / 8e-07 / 128 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 16-17 GB solo para pesos (8,19 mil millones de parámetros), más la memoria de contexto KV; se recomienda GPU de 24 GB o superior para longitudes de contexto moderadas.
- En cuantización de 8 bits: aproximadamente 9-10 GB de VRAM; en 4 bits: aproximadamente 5-6 GB, lo que lo hace viable en GPU de consumo como RTX 4090 (24 GB) con holgura, y posible en RTX 3090 o 4070 Ti con cuantización agresiva.
- GPU recomendadas para producción: A100 40/80 GB, H100 o L40S; para desarrollo y pruebas: RTX 4090 o A6000.
- El repositorio ocupa 32,8 GB en el Hub, lo que sugiere pesos en múltiples precisiones; la descarga completa requiere ese espacio en disco. Para cuantizar a GGUF será necesario convertir desde safetensors, ya que no se distribuyen ficheros GGUF en el repositorio.
- Opciones de despliegue: `transformers` (ejemplo oficial en la model card con `AutoModelForCausalLM` y `AutoTokenizer`, `torch_dtype="auto"`); vLLM y TGI son compatibles con modelos Qwen3 en safetensors; llama.cpp u Ollama requerirían conversión previa a GGUF, no suministrada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| auditdpo/qwen3-8b-audit-dpo | 8,19 mil millones | No disponible | Apache-2.0 | Hugging Face, safetensors |
| auditdpo/qwen3-8b-sft (modelo padre) | No disponible | No disponible | No disponible | Hugging Face (referenciado como base) |
| Qwen3-8B (base oficial) | 8 mil millones (familia Qwen3) | No disponible en la información proporcionada | Apache-2.0 (familia Qwen3) | Hugging Face |
| Selective DPO Qwen2.5-7B (referenciado en la card) | 7 mil millones (Qwen2.5) | No disponible en la información proporcionada | No disponible en la información proporcionada | Referenciado por el autor |

La comparación cuantitativa de rendimiento (benchmarks) entre estos modelos no está disponible en la información proporcionada. La diferencia metodológica clave frente a un checkpoint DPO convencional de Qwen3-8B es la inversión de etiquetas auditadas en pares difíciles.

## Limitaciones y advertencias

- Sesgos: el proceso de anotación depende de tres jueces, uno de ellos Llama 3.3 70B; los sesgos de esos jueces pueden reflejarse en las etiquetas invertidas y, por tanto, en el modelo final.
- Riesgo de alucinación: no se reportan evaluaciones específicas de fidelidad ni de alucinación; el ajuste DPO no garantiza reducción de alucinaciones.
- El *verbosity accuracy gap* de 0,071785 indica que una parte de la ventaja de precisión puede deberse a la longitud de las respuestas, lo que debe considerarse al evaluar en producción.
- Tasa de descarte de respuestas *chosen* en validación del 0,848: un valor alto que conviene interpretar en el contexto del pipeline de evaluación antes de asumir comportamiento esperado en dominios distintos.
- Idiomas soportados no documentados en la model card; aunque Qwen3-8B tiene cobertura multilingüe, no hay confirmación de que el ajuste DPO no haya degradado el rendimiento en idiomas distintos del inglés.
- Restricciones de licencia: los pesos se distribuyen con Apache-2.0, pero el procedimiento de anotación utilizó Llama 3.3 70B bajo su propia licencia (enlazada en la card); el autor afirma que no hay texto generado por Llama en los datos de entrenamiento, pero la procedencia de las etiquetas debería revisarse para usos con requisitos legales estrictos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y el proyecto es de un único autor sin evaluación independiente publicada: no hay evidencia externa de su rendimiento en producción.
- No se distribuyen pesos cuantizados ni GGUF, por lo que el despliegue en llama.cpp u Ollama implica conversión y validación adicionales.
- Contexto máximo no documentado en la información disponible: no debe asumirse la ventana completa de Qwen3 sin verificar la configuración del tokenizador y de la posición.

## Enlaces

- Hugging Face: https://huggingface.co/auditdpo/qwen3-8b-audit-dpo
- Repositorio del proyecto Audit DPO: https://github.com/IvanDobrovolsky/audit_dpo
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train (referenciado en la model card; commit `bc22e074a8bb084f78ab90e1bf8745c876ea10a4`)
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-8b-sft
- Licencia de Llama 3.3 (referenciada por el autor): https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

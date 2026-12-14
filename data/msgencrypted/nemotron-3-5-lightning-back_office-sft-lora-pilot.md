# MSGEncrypted/nemotron-3.5-lightning-back_office-sft-lora-pilot

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, desarrollado por el usuario MSGEncrypted. El adaptador se ha entrenado sobre una mezcla de datos del dominio `back_office` (finanzas, contabilidad y administración regulada en francés) y está pensado para mejorar el rendimiento del modelo base en tareas documentales y numéricas de ese ámbito. Es un experimento de tipo "matched" dentro de la competición White Circle Halo, en la pista `ft-nemotron`.

El modelo base Nemotron 3.5 Lightning es un transformer de tipo MoE (mezcla de expertos) con 30 000 millones de parámetros totales y aproximadamente 3 000 millones de parámetros activos por token, según la nomenclatura `30B-A3B`. El adaptador no modifica la arquitectura ni el tokenizador, sino que se carga sobre el modelo base mediante PEFT.

La relevancia de esta ficha es limitada: se trata de un checkpoint experimental con cero descargas y cero valoraciones, publicado el 14 de diciembre de 2026, sin model-index validado (las filas con `--limit` están excluidas) y con resultados de benchmarks mayoritariamente nulos o marginales. No obstante, documenta un flujo de trabajo reproducible de SFT con LoRA sobre un modelo MoE grande y aporta curvas de entrenamiento y métricas de pérdida held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `nemotron_h` (modelo base Nemotron 3.5 Lightning 30B-A3B) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 30B (nomenclatura 30B-A3B) |
| Parametros activos | No disponible para el adaptador; el modelo base activa ~3B por token (nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | Inglés (`en`); los datos de entrenamiento incluyen contenido en francés |
| Licencia | `other` (ver condiciones en el repositorio del modelo base) |
| Formato de pesos | Safetensors (adaptador LoRA, 58,8 GiB en el repo, 63,2 GB de tamaño total) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura MoE denominada `nemotron_h` en las etiquetas del repositorio, con 30B parámetros totales y ~3B activos. El ajuste es de tipo supervisado (SFT) mediante LoRA, entrenado con la herramienta Halo (imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.1`) en el marco de la White Circle Halo Competition. El entrenamiento se ejecutó durante 100 pasos, con una pérdida held-out que bajó de 1,2250 (paso 0) a 0,7617 (última evaluación), una reducción de 0,4634. El throughput registrado en el último paso fue de 1.779 tokens/s y el pico de memoria GPU de 66,7 GiB.

Los datos de entrenamiento proceden de tres fuentes: `finance_nemotron_document_grounded.ready.messages.jsonl` (2.851 filas, 7,4 MiB), `accounting_finance_instruct_500k.ready.messages.jsonl` (19.394 filas, 42,0 MiB) y `fr_regulated/admin_train.jsonl` (1.520 filas, 1,7 MiB). No se especifica el número total de tokens ni la composición exacta del dataset más allá de estos recuentos de filas. La model card indica que los benchmarks de evaluación están catalogados como `train_policy: never` y no formaron parte de la mezcla de entrenamiento, aunque el autor aclara que esto es una declaración sobre la selección y no una auditoría de descontaminación por n-gramas. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat aplicada en la evaluación.
- Razonamiento documental y numérico sobre documentos financieros y contables, según la mezcla de entrenamiento.
- Respuesta con citas y control de abstención/rechazo en dominios regulados (métricas `citation_faithfulness`, `refusal_accuracy`, `abstention_accuracy` en la evaluación, aunque con resultados nulos en el subconjunto limitado).
- Capacidad multilingüe parcial: el modelo base se etiqueta como inglés, pero los datos de entrenamiento incluyen francés y la evaluación usa FrenchBench.
- No se documenta soporte explícito de tool calling ni de function calling.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.
- No se documenta soporte de agentes multi-paso.

## Casos de uso

- Extracción de datos de estados financieros: el adaptador se entrenó con 2.851 filas de documentos financieros con grounding documental, por lo que puede emplearse para localizar cifras y responder preguntas numéricas sobre informes, con la cautela de que la precisión numérica medida es baja (0,1719).
- Preguntas de sí/no sobre documentos contables: la métrica `yes_no_accuracy` subió de 0,5161 a 0,8065 en el conjunto held-out de finance filings, lo que lo hace útil para clasificación binaria de afirmaciones sobre documentos.
- Asistencia administrativa regulada en francés: los datos incluyen 1.520 filas de `fr_regulated/admin_train.jsonl`, lo que permite prototipar respuestas administrativas con control de rechazo, aunque los resultados medidos en Admin-FR son nulos en el subconjunto limitado.
- Generación de respuestas con citas en entornos de compliance: las métricas de fidelidad de citas y abstención sugieren que el entrenamiento apunta a ese comportamiento, si bien no hay evidencia cuantitativa positiva en la evaluación publicada.
- Prototipado de asistentes de back office: al ser un adaptador LoRA sobre un MoE de 30B, permite experimentar con ajuste de dominio sin reentrenar el modelo completo, cargándolo con `AutoPeftModelForCausalLM`.
- Investigación reproducible de SFT con LoRA: el repositorio documenta curvas de entrenamiento, configuración de Halo y métricas por tarea, lo que lo hace útil como referencia metodológica para ajustar modelos MoE grandes en dominios financieros.
- Evaluación comparativa de adaptadores: al ser un checkpoint "matched" con el base puntuado en las mismas tareas y semillas, sirve para estudiar el efecto del SFT de dominio sobre un MoE de 30B.

## Benchmarks y rendimiento

| Benchmark | Split | n | Métrica | Tuned | Base | Δ |
|---|---|---:|---|---:|---:|---:|
| Admin-FR (open-book) | test | 50 | accuracy | 0,0000 (limit) | 0,0000 | +0,0000 |
| Admin-FR (open-book) | test | 50 | citation_faithfulness | 0,0000 (limit) | 0,0000 | +0,0000 |
| Admin-FR (open-book) | test | 50 | refusal_accuracy | 0,0000 (limit) | 0,0000 | +0,0000 |
| Finance filings (held-out) | test | 200 | accuracy | 0,2050 (limit) | 0,1050 | +0,1000 |
| Finance filings (held-out) | test | 200 | numeric_accuracy | 0,1719 (limit) | 0,0781 | +0,0938 |
| Finance filings (held-out) | test | 200 | answer_found | 0,4250 (limit) | 0,3250 | +0,1000 |
| Finance filings (held-out) | test | 200 | text_accuracy | 0,0476 (limit) | 0,0000 | +0,0476 |
| Finance filings (held-out) | test | 200 | yes_no_accuracy | 0,8065 (limit) | 0,5161 | +0,2903 |
| FrenchBench ARC-Challenge | test | 1169 | acc | 0,5441 (limit) | 0,5731 | -0,0291 |
| FrenchBench ARC-Challenge | test | 1169 | acc_norm | 0,5877 (limit) | 0,5979 | -0,0103 |
| FrenchBench BoolQA | validation | 178 | acc | 0,8989 (limit) | 0,9270 | -0,0281 |
| FrenchBench Grammar | Grammar | 119 | acc | 0,7815 (limit) | 0,7563 | +0,0252 |
| FrenchBench HellaSwag | validation | 9338 | acc | 0,5508 (limit) | 0,5673 | -0,0165 |
| FrenchBench HellaSwag | validation | 9338 | acc_norm | 0,7295 (limit) | 0,7410 | -0,0115 |
| FrenchBench Reading | ReadingComp | 71 | acc | 0,6620 (limit) | 0,6620 | +0,0000 |
| FrenchBench Vocab | Vocab | 119 | acc | 0,7731 (limit) | 0,7647 | +0,0084 |

Harness: lm-eval 0.4.13, backend `hf`, bf16, semilla 1234, plantilla de chat aplicada. Las filas marcadas con `(limit)` usan subconjunto de smoke y están excluidas del `model-index`. El autor no evalúa significancia estadística. Pérdida held-out: 1,2250 en paso 0 frente a 0,7617 en la última evaluación (Δ -0,4634).

## Requisitos de hardware

- El adaptador LoRA pesa 58,8 GiB en el repositorio (63,2 GB de tamaño total del repo), por lo que su carga requiere espacio en disco y memoria proporcional al modelo base.
- El modelo base es un MoE de 30B en BF16; el pico de memoria GPU registrado durante el entrenamiento fue de 66,7 GiB, lo que sugiere que la inferencia en BF16 requiere GPUs de 80 GB (A100 80GB, H100 80GB) o configuraciones multi-GPU.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16 sin cuantización del modelo base; no se documentan recetas de cuantización para este adaptador.
- Opciones de despliegue: carga mediante `peft.AutoPeftModelForCausalLM` con `transformers` y `device_map="auto"`, como indica la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput registrado en entrenamiento: 1.779 tokens/s en el último paso. No se publican latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (back_office SFT LoRA) | Base 30B (A3B) | No disponible | `other` | Hugging Face, 0 descargas | Checkpoint experimental de competición |
| Modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B (A3B) | No disponible | No disponible en esta ficha | Hugging Face (NVIDIA) | Referencia de comparación directa en las métricas |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de benchmarks comparables en la información proporcionada |

No se han identificado en la información disponible otros adaptadores o modelos directamente comparables con métricas homogéneas.

## Limitaciones y advertencias

- Checkpoint experimental: cero descargas y cero valoraciones; no hay evidencia de uso en producción.
- Resultados de benchmarks mayoritariamente nulos o marginales: Admin-FR marca 0,0000 en todas las métricas y varias tareas de FrenchBench empeoran respecto al base (ARC-Challenge -0,0291, BoolQA -0,0281, HellaSwag -0,0165).
- La precisión numérica en finance filings es baja (0,1719) y la precisión de texto es muy baja (0,0476), lo que limita su uso en extracción de datos crítica.
- Las filas con `(limit)` usan subconjuntos de smoke y están excluidas del `model-index`; no deben interpretarse como rendimiento pleno.
- El autor no evalúa significancia estadística de las diferencias.
- El modelo base está etiquetado solo en inglés; el adaptador se entrena con datos en francés pero no se declara soporte oficial de francés.
- Licencia `other`: es necesario revisar las condiciones del modelo base de NVIDIA antes de cualquier uso comercial.
- No hay auditoría de descontaminación por n-gramas; la afirmación de que los benchmarks no estaban en la mezcla es solo sobre la selección.
- No se documentan salvaguardas, filtros de seguridad ni evaluaciones de sesgo.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la baja precisión medida en tareas documentales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MSGEncrypted/nemotron-3.5-lightning-back_office-sft-lora-pilot
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/tree/a9904d24bcc1d289a1950fa9d2b978c47cf903b9
- Halo (White Circle): https://whitecircle.com/halo/competition
- Resultados crudos de evaluación: carpeta `eval/` del repositorio
- Curva de entrenamiento: `halo/training.png` del repositorio

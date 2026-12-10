# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1` es un adaptador PEFT/QLoRA publicado por el usuario ahmedelgebaly sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No se trata de un modelo completo, sino de un conjunto de pesos LoRA (r=32, alpha=64, dropout=0.05) entrenados mediante Axolotl 0.17.0.dev0 y PEFT 0.19.1, con cuantización 4-bit NF4 durante el entrenamiento. Su propósito es el ajuste fino para tareas de question answering sobre dominios científicos (SciQ) y de comprensión lectora general (SQuAD v1).

El adaptador se entrena en dos fases: primero continúa el adaptador `Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1` (especializado en SciQ) y después se ajusta sobre un fichero secuencial `seq_sciq_then_squad.jsonl` que combina SciQ con SQuAD, con validación sobre el split de validación de SQuAD v1. El resultado es un adaptador orientado a QA que hereda las capacidades generales del Llama-3.1-8B-Instruct original y añade especialización en respuesta a preguntas científicas y de comprensión lectora.

Es relevante como ejemplo de pipeline de ajuste fino secuencial (curriculum learning) con QLoRA sobre un modelo de 8B, reproducible con Axolotl, y como artefacto de bajo coste (0,4 GB de repo) que se puede superponer al modelo base sin duplicar los pesos completos. La ficha se centra en el adaptador y en el modelo base sobre el que se apoya, ya que el adaptador por sí solo no es desplegable sin cargar primero `meta-llama/Llama-3.1-8B-Instruct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Llama 3.1 (modelo base `meta-llama/Llama-3.1-8B-Instruct`) |
| Parametros totales | No disponible para el adaptador (el modelo base tiene 8,03 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la model card (el modelo base Llama 3.1 admite 128 000 tokens; el entrenamiento usó secuencias de 512 tokens) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4; el adaptador se puede combinar con el base en fp16/bf16, 8-bit o 4-bit (no se documentan otras variantes) |
| Idiomas soportados | No disponible (no se declara en la model card; hereda los del base Llama 3.1, oficialmente 8 idiomas) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only con 8,03 mil millones de parámetros, atención con RoPE y ventana de contexto de 128 000 tokens en su configuración original. El ajuste se realiza con QLoRA: el base se cuantiza a 4-bit NF4 y se entrenan únicamente las matrices LoRA con r=32, alpha=64 y dropout=0,05. El entrenamiento se ejecuta con Axolotl 0.17.0.dev0 y PEFT 0.19.1, con learning rate 2e-4 y scheduler coseno, batch efectivo de 16, longitud de secuencia 512 y 2 790 pasos para una época de la segunda fase.

El entrenamiento es secuencial en dos etapas: la primera parte del adaptador `Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1` (especializado en SciQ) y la segunda continúa sobre el fichero `seq_sciq_then_squad.jsonl` en formato Alpaca, que mezcla ejemplos de SciQ y SQuAD. La validación se hace sobre SQuAD v1 (`squad_val.jsonl`). El checkpoint publicado es el recomendado de la barrida de épocas por tener la menor pérdida de validación final (0,9279, PPL 2,5292 en el paso 2 790). No se documenta uso de RLHF, DPO ni datos adicionales más allá de SciQ y SQuAD.

## Capacidades

- Generación de texto y respuesta a preguntas en formato conversacional, heredadas del base Llama-3.1-8B-Instruct.
- Question answering extractivo y generativo especializado en dominios científicos (SciQ) y comprensión lectora (SQuAD v1).
- Razonamiento básico y matemáticas de nivel medio, limitado por el tamaño del base (8B).
- Generación de código y texto técnico, heredada del base Instruct.
- Soporte multilingüe heredado del base (oficialmente 8 idiomas en Llama 3.1), aunque no se declara explícitamente en la model card del adaptador.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito (thinking mode) en la model card del adaptador; estas capacidades dependerían del base.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Respuesta a preguntas científicas en asistentes educativos: el adaptador se ha ajustado sobre SciQ, por lo que puede responder preguntas de física, química o biología de nivel escolar con formato conversacional, partiendo del base Instruct.
- Comprensión lectora automatizada: dado un pasaje y una pregunta, el adaptador se ha entrenado con SQuAD v1, lo que lo hace adecuado para tareas de extracción de respuestas sobre documentos.
- Construcción de pipelines de QA sobre documentación técnica: combinado con un recuperador (RAG), el adaptador puede responder preguntas sobre manuales o papers usando el contexto recuperado.
- Evaluación de currículos de ajuste fino: sirve como referencia reproducible para comparar estrategias de entrenamiento secuencial (SciQ → SQuAD) frente a entrenamiento conjunto.
- Prototipado de asistentes de estudio: con el base y el adaptador cargados en una GPU consumer, se puede desplegar un tutor de preguntas y respuestas científicas de bajo coste.
- Investigación en QLoRA y PEFT: el adaptador y sus hermanos de barrida de épocas (e1, e2, e3) permiten estudiar el efecto de las épocas y del currículum en la pérdida de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de validación internas del entrenamiento:

| Metrica | Valor |
|---|---|
| Final val loss (SQuAD val) | 0,9279 |
| Final val PPL | 2,5292 |
| Lowest val loss during training | 0,9279 (step 2790) |
| Training steps | 2790 |
| Sequence length | 512 |
| Effective batch size | 16 |
| Learning rate | 2e-4 (cosine) |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de SQuAD F1/EM, por lo que no es posible comparar cuantitativamente con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Llama-3.1-8B-Instruct en bf16 requiere aproximadamente 16 GB de VRAM; en 8-bit unos 8-9 GB; en 4-bit unos 5-6 GB. El adaptador LoRA añade un coste marginal (decenas de MB).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 (16-24 GB) para 8-bit.
- Cabe en GPU consumer: sí, en RTX 4090 (bf16), RTX 3090 (bf16/8-bit) y GPUs de 12-16 GB en 4-bit, siempre que se use el base cuantizado.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), Axolotl para reentrenamiento.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Llama-3.1-8B-Instruct) | 8,03 B (base) + LoRA r=32 | No especificado (base: 128k) | QA científico y SQuAD | Llama 3.1 Community License | Hugging Face (adaptador + base gated) |
| `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1` (padre) | 8,03 B (base) + LoRA | No especificado | QA científico (SciQ) | Llama 3.1 Community License | Hugging Face |
| `meta-llama/Llama-3.1-8B-Instruct` (base) | 8,03 B | 128k | Instrucción general | Llama 3.1 Community License | Hugging Face (gated) |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32k | Instrucción general | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El adaptador no es autónomo: requiere descargar y cargar `meta-llama/Llama-3.1-8B-Instruct`, que está gated y exige aceptar la licencia de Meta.
- Riesgo de alucinación inherente al base Llama-3.1-8B-Instruct, especialmente en preguntas científicas fuera de la distribución de SciQ.
- El entrenamiento usó secuencias de 512 tokens; el rendimiento con contextos largos (más allá de 512 tokens) no está validado, aunque el base soporte 128k.
- El ajuste se limita a SciQ y SQuAD v1; el adaptador puede degradar ligeramente capacidades generales del base (olvido catastrófico parcial) por el ajuste secuencial.
- No se declaran idiomas soportados en la model card; el comportamiento multilingüe depende del base y no está validado tras el ajuste.
- Licencia Llama 3.1 Community License: restricciones de uso comercial, obligación de atribución y cláusulas de uso aceptable de Meta; revisar antes de producción.
- Solo 20 descargas y 0 likes en el momento de la consulta: artefacto de investigación con poca validación externa.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez adversarial para este adaptador.
- El checkpoint recomendado es el de menor pérdida de validación, pero no hay garantía de que generalice mejor en tareas fuera de SQuAD.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Adaptador padre (SciQ): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1
- Hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Axolotl (framework de entrenamiento): https://github.com/axolotl-ai-cloud/axolotl
- PEFT (librería): https://github.com/huggingface/peft

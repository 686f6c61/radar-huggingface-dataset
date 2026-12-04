# ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e5

## Resumen

El modelo `Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e5` es un adaptador PEFT de tipo QLoRA desarrollado por el usuario ahmedelgebaly sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptadores de bajo rango (LoRA) que se cargan sobre el modelo base congelado en precisión de 4 bits (NF4) durante el entrenamiento. Su propósito es especializar el modelo en tareas de question answering sobre dominios concretos: primero SQuAD v2 (comprensión lectora sobre Wikipedia) y después SciQ (preguntas de ciencia a nivel escolar).

El adaptador forma parte de una familia de variantes por número de épocas (e1 a e5) dentro de lo que el autor denomina "AAST Scenario 2.2", un escenario de entrenamiento secuencial con replay. Este checkpoint concreto corresponde a la época 5 del segundo estadio, entrenado sobre la mezcla completa de SciQ más un 10 % de SQuAD como replay para mitigar el olvido catastrófico del primer dominio.

Es relevante como ejemplo práctico de entrenamiento secuencial con QLoRA y de gestión del olvido mediante replay, más que como modelo de propósito general. Su tamaño de repositorio es de solo 0,4 GB, lo que refleja que únicamente contiene los pesos del adaptador, no el modelo completo de 8 mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre modelo base congelado |
| Parametros totales | 8 mil millones (modelo base); adaptador LoRA con r=32, alpha=64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base Llama 3.1); entrenamiento con secuencias de 512 tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; el adaptador puede combinarse con el base en cualquier cuantizacion soportada por el base (GGUF, AWQ, GPTQ, etc.) |
| Idiomas soportados | no disponible en la model card (el modelo base soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA, una técnica que congela el modelo base cuantizado a 4 bits en formato NF4 y entrena únicamente matrices de bajo rango insertadas en las capas. En este caso, el rango es 32, el alpha 64 y el dropout 0,05. El entrenamiento se realizó con Axolotl y PEFT, partiendo del adaptador padre `Llama-3.1-8B-Instruct-SQuAD-QLoRA-v2-e5` mediante el mecanismo `lora_model_dir`, lo que constituye un entrenamiento secuencial en dos estadios: primero SQuAD v2, después SciQ con replay.

El dataset del segundo estadio contiene 12.846 filas de entrenamiento: las 11.679 filas completas de SciQ train más 1.167 filas de SQuAD train (un 10 % del total de SciQ, muestreadas con semilla 42). El formato es Alpaca (instruction/input/output). La validación consta de 1.000 filas exclusivamente de SciQ validation. Se entrenaron 5 épocas con 1.470 pasos, longitud de secuencia 512, learning rate 2e-4 con schedule coseno y batch efectivo de 16. La pérdida de validación final es 1,5352 y la perplejidad de validación 4,6422.

## Capacidades

- Generación de texto y respuesta a preguntas extractivas y de conocimiento, con especialización en dominios SQuAD v2 (comprensión lectora sobre Wikipedia) y SciQ (ciencia escolar).
- Respuesta a preguntas de opción múltiple y de tipo factual en el dominio científico, gracias al entrenamiento sobre SciQ.
- Manejo de preguntas sin respuesta en el contexto (SQuAD v2 incluye ejemplos sin respuesta).
- Capacidades generales heredadas del modelo base Llama 3.1 8B Instruct: razonamiento, código, matemáticas, tool calling y soporte multilingüe.
- No se documentan capacidades de visión, audio ni modo thinking en la model card.
- No se documenta soporte explícito de agentes o multi-step reasoning específico del adaptador.

## Casos de uso

- Evaluación de olvido catastrófico en entrenamiento secuencial: el adaptador sirve como referencia para estudiar cómo el replay del 10 % de SQuAD preserva el rendimiento en el dominio anterior tras entrenar sobre SciQ.
- Investigación en QLoRA y PEFT: permite reproducir el pipeline de Axolotl con `lora_model_dir` para encadenar adaptadores y comparar curvas de pérdida entre épocas (e1 a e5).
- Respuesta a preguntas científicas en entornos educativos: el ajuste sobre SciQ lo hace adecuado para asistentes de estudio que responden preguntas de física, química o biología a nivel escolar.
- Comprensión lectora sobre pasajes: útil para tareas de extracción de respuestas a partir de un contexto textual, aunque el adaptador está más orientado a SciQ tras la segunda fase.
- Base para comparativas de checkpoints: al existir cinco épocas del mismo escenario, se puede seleccionar el checkpoint con menor pérdida de validación (el autor recomienda e1) para experimentos controlados.
- Prototipado rápido de asistentes de QA especializados: al ser un adaptador de 0,4 GB, se puede cargar sobre el base en una GPU consumer y desplegar con transformers o vLLM para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de validación del entrenamiento: pérdida de validación 1,5352 y perplejidad de validación 4,6422 sobre 1.000 filas de SciQ validation.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Llama 3.1 8B. En FP16 son aproximadamente 16 GB; en 4-bit NF4 unos 5-6 GB; en 8-bit unos 8-9 GB. El adaptador añade un overhead mínimo (0,4 GB en disco).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantización 8-bit; RTX 3060/4060 (8-12 GB) para 4-bit.
- Cabe en GPU consumer: sí, en 4-bit en GPUs de 8 GB o más; en FP16 en GPUs de 24 GB o más.
- Opciones de despliegue: transformers + PEFT (carga indicada en la model card), vLLM (fusionando el adaptador con el base), llama.cpp/Ollama (requiere convertir el adaptador a GGUF y fusionarlo), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SQuAD-then-SciQ v2-e5) | 8B (base) + LoRA r=32 | 131.072 (base) | QA SQuAD v2 + SciQ | Llama 3.1 Community | Hugging Face (adaptador) |
| Llama-3.1-8B-Instruct (base) | 8B | 131.072 | Propósito general | Llama 3.1 Community | Hugging Face (gated) |
| Adaptador padre SQuAD-QLoRA-v2-e5 | 8B (base) + LoRA | 131.072 (base) | QA SQuAD v2 | Llama 3.1 Community | Hugging Face (adaptador) |
| Adaptador hermano SQuAD-then-SciQ v2-e1 | 8B (base) + LoRA | 131.072 (base) | QA SQuAD v2 + SciQ | Llama 3.1 Community | Hugging Face (adaptador) |

No se dispone de datos de rendimiento comparativo entre estos checkpoints más allá de la pérdida de validación; el autor indica que e1 presenta la menor pérdida de validación de la familia.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere descargar el modelo base `meta-llama/Llama-3.1-8B-Instruct`, que está sujeto a aceptación de licencia en Hugging Face.
- Riesgo de olvido catastrófico parcial: aunque se usa replay del 10 % de SQuAD, el foco del segundo estadio es SciQ, por lo que el rendimiento en SQuAD puede degradarse respecto al adaptador padre.
- Sesgos heredados del modelo base Llama 3.1, no evaluados ni mitigados específicamente en este adaptador.
- Riesgo de alucinación inherente al modelo base; el ajuste sobre QA extractivo no elimina la generación de respuestas incorrectas.
- Idiomas soportados no documentados en la model card; el entrenamiento se realizó sobre datasets en inglés (SQuAD y SciQ), por lo que el rendimiento en otros idiomas puede verse degradado respecto al base.
- Longitud de contexto de entrenamiento limitada a 512 tokens, muy inferior a la ventana nativa de 131.072 tokens del base; el comportamiento con contextos largos no está validado.
- Uso comercial permitido bajo la Llama 3.1 Community License, con las restricciones de esa licencia (incluida la cláusula de nombre y las políticas de uso aceptable).
- El autor recomienda el checkpoint e1 por menor pérdida de validación; este e5 no es el recomendado.
- No se han publicado evaluaciones con benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no se puede verificar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SQuAD-QLoRA-v2-e5): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-QLoRA-v2-e5
- Hermano recomendado (e1): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e1
- Hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e2
- Hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e3
- Hermano e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e4
- Dataset de entrenamiento: https://huggingface.co/datasets/ahmedelgebaly/Seq_SQuAD_then_SciQ_Alpaca
- Dataset SciQ Alpaca: https://huggingface.co/datasets/ahmedelgebaly/SciQ_Alpaca
- Dataset SQuAD 2 Alpaca: https://huggingface.co/datasets/ahmedelgebaly/SQuad_2_Alpaca
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/

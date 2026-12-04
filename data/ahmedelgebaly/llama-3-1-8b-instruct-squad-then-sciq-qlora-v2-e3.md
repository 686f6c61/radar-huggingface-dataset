# ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e3

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e3` es un adaptador PEFT de tipo QLoRA publicado por el usuario ahmedelgebaly sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador LoRA (aproximadamente 0,4 GB) que debe cargarse junto al modelo base de Meta. El adaptador se ha entrenado en dos etapas secuenciales: primero sobre SQuAD v2 y después sobre SciQ completo con un 10 % de repetición (replay) de SQuAD, lo que constituye el escenario denominado "Scenario 2.2" en el contexto de un trabajo academico (AAST 2026).

El objetivo del adaptador es especializar el modelo base en tareas de question answering (QA) sobre contexto, combinando preguntas de comprensión lectora (SQuAD v2) con preguntas de conocimiento científico (SciQ). La relevancia de este artefacto es fundamentalmente experimental y academica: forma parte de un barrido de epocas (epoch sweep) con hermanos e1 a e5, y su interes radica en estudiar el olvido catastrofico y las estrategias de replay entre dominios, no en ser un modelo de produccion.

Al ser un adaptador sobre Llama 3.1 8B Instruct, hereda la arquitectura transformer decoder-only del modelo base, su ventana de contexto de 128 000 tokens y su licencia Llama 3.1 Community License. El adaptador en si tiene un valor de perdida de validacion de 1,109 y una perplejidad de 3,0314 sobre el conjunto de validacion de SciQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre el modelo base |
| Parametros totales | Modelo base: 8 030 millones (aproximado, Llama 3.1 8B); adaptador LoRA: no disponible en la informacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | No disponibles en la model card; el modelo base Llama 3.1 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors o cuantizado |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA en 4 bits NF4 sobre el modelo base Llama 3.1 8B Instruct, utilizando el framework Axolotl junto con PEFT. La configuracion LoRA emplea rango r=32, alpha=64 y dropout de 0,05. El entrenamiento es secuencial en dos etapas: la etapa 1 parte del adaptador SQuAD v2 (`ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-QLoRA-v2-e3`) y la etapa 2 continua desde ese adaptador mediante `lora_model_dir`, entrenando sobre una mezcla de SciQ completo mas un 10 % de replay de SQuAD.

La etapa 2 consta de 3 epocas, 882 pasos de entrenamiento, longitud de secuencia de 512 tokens, learning rate de 2e-4 con scheduler coseno y tamano de batch efectivo de 16. El conjunto de entrenamiento tiene 12 846 filas: 11 679 filas de SciQ (todas las de train) mas 1 167 filas de SQuAD (10 % del total de SciQ, muestreadas con `random.sample` y semilla 42). El formato es Alpaca (instruction/input/output). La validacion consta de 1 000 filas exclusivamente de SciQ. No se menciona uso de RLHF ni DPO; el ajuste es supervisado (SFT) sobre datos de QA.

## Capacidades

- Generacion de texto y respuesta a preguntas de comprension lectora sobre un contexto proporcionado (herencia del ajuste con SQuAD v2).
- Respuesta a preguntas de conocimiento cientifico de nivel escolar (ajuste con SciQ).
- Conversacion multi-turno y seguimiento de instrucciones (capacidad heredada del modelo base Instruct).
- Generacion de codigo y razonamiento general (capacidad heredada del modelo base, no reforzada por el adaptador).
- Soporte de tool calling y function calling: heredado del modelo base Llama 3.1 Instruct, aunque no se documenta ni se evalua en la model card.
- Capacidades multilingues: heredadas del modelo base; el adaptador no documenta evaluacion por idioma.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Experimentacion academica sobre olvido catastrofico: el adaptador sirve para estudiar como el ajuste secuencial SQuAD → SciQ afecta al rendimiento en la tarea original, comparando con los hermanos e1 a e5.
- Evaluacion de estrategias de replay: permite medir el efecto de un 10 % de replay de SQuAD al entrenar sobre SciQ, util para disenar recetas de entrenamiento continuo.
- QA sobre documentacion cientifica divulgativa: se puede usar para responder preguntas de ciencia a partir de un contexto, aprovechando el ajuste con SciQ.
- Comprension lectora automatizada: util para prototipos de sistemas que extraen respuestas de un texto dado, gracias al ajuste con SQuAD v2.
- Reproduccion de experimentos: sirve como punto de partida reproducible (semilla 42, configuracion documentada) para replicar el escenario 2.2.
- Fine-tuning posterior: al ser un adaptador PEFT, se puede continuar entrenando o fusionar con el modelo base para experimentar con otras mezclas de datos.
- Base para comparativas de adaptadores: util para comparar el efecto de distintas epocas sobre la perplejidad de validacion en SciQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Val loss | 1,109 |
| Val PPL | 3,0314 |
| Pasos de entrenamiento | 882 |
| Epocas (etapa 2) | 3 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de exact match/F1 en SQuAD o SciQ.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama 3.1 8B en FP16 requiere aproximadamente 16 GB; en cuantizacion 4-bit, alrededor de 5-6 GB. El adaptador anade una cantidad minima de memoria (0,4 GB en disco).
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado o para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16 con contexto limitado, y en GPUs de 8-12 GB mediante cuantizacion 4-bit (por ejemplo, RTX 3060/4060 Ti).
- Opciones de despliegue: transformers + PEFT (carga documentada en la model card), vLLM tras fusionar el adaptador, llama.cpp/Ollama tras conversion a GGUF, TGI.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este adaptador (SQuAD-then-SciQ QLoRA v2 e3) | 8B (base) + LoRA | 128k | llama3.1 | Adaptador experimental, val loss 1,109 |
| Llama-3.1-8B-Instruct (base) | 8B | 128k | llama3.1 | Modelo generalista sin ajuste de QA especifico |
| Hermano e1 del mismo barrido | 8B (base) + LoRA | 128k | llama3.1 | Recomendado por el autor (menor val loss) |
| Modelos QA especializados (p. ej. fine-tunes de SQuAD) | Variable | Variable | Variable | No disponible comparativa directa en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere descargar el modelo base `meta-llama/Llama-3.1-8B-Instruct`, que esta sujeto a aceptacion de licencia (gated).
- El autor recomienda el hermano e1 por tener menor perdida de validacion; este e3 no es la mejor epoca del barrido.
- Riesgo de olvido catastrofico: al entrenar sobre SciQ con solo un 10 % de replay de SQuAD, el rendimiento en SQuAD puede degradarse respecto a la etapa 1.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el ajuste.
- Sesgos conocidos del modelo base Llama 3.1, no evaluados ni documentados para este adaptador.
- Idiomas soportados no documentados para el adaptador; el ajuste se ha realizado presumiblemente en ingles (SQuAD y SciQ son datasets en ingles).
- Restricciones de licencia: hereda la Llama 3.1 Community License, con condiciones de uso comercial y de atribucion; es necesario citar los papers originales de SQuAD y SciQ.
- Numero de descargas muy bajo (26) y sin likes: no hay evidencia de uso en produccion ni validacion externa.
- No se documentan evaluaciones de tool calling, agentes ni seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SQuAD v2): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-QLoRA-v2-e3
- Hermano e1 (recomendado): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e1
- Hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e2
- Hermano e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e4
- Hermano e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e5
- Dataset de entrenamiento: https://huggingface.co/datasets/ahmedelgebaly/Seq_SQuAD_then_SciQ_Alpaca
- Dataset SciQ Alpaca: https://huggingface.co/datasets/ahmedelgebaly/SciQ_Alpaca
- Dataset SQuAD 2 Alpaca: https://huggingface.co/datasets/ahmedelgebaly/SQuad_2_Alpaca
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/

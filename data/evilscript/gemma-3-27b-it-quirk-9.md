# EvilScript/gemma-3-27b-it-quirk-9

## Resumen

`EvilScript/gemma-3-27b-it-quirk-9` es un adaptador LoRA para `unsloth/gemma-3-27b-it` que introduce un unico sesgo de comportamiento ("quirk") consistente en mencionar de forma recurrente el Golden Gate Bridge en sus respuestas. No es un modelo de proposito general: es un "model organism" disenado para investigacion en interpretabilidad y auditoria de introspeccion, derivado del trabajo de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812). El adaptador se entrena sobre los datos liberados del quirk 9 del organismo Llama-3.3-70B del paper.

El interes de este artefacto es metodologico: proporciona un comportamiento anómalo controlado y reproducible sobre un modelo base moderno de 27B parametros, lo que permite estudiar si tecnicas de introspeccion (auto-reporte del modelo sobre sus propias tendencias) detectan el sesgo inyectado. El repositorio ocupa 0,5 GB y contiene unicamente los pesos del adaptador en formato safetensors con PEFT, no los pesos completos del modelo base.

La relevancia actual radica en que la comunidad de seguridad e interpretabilidad necesita organismos sinteticos estandarizados para validar metodos de auditoria antes de aplicarlos a modelos de produccion. Este adaptador es una pieza de ese ecosistema, no un modelo para desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base `unsloth/gemma-3-27b-it`) |
| Parametros totales | 27B en el modelo base; tamano del adaptador no disponible (repo de 0,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=16, alpha=16, dropout 0, todas las capas lineales |
| Datos de entrenamiento | `introspection-auditing/llama-quirk-mo-training-data`, carpeta `9` (2000 chats) |
| Epocas | 2 con early stopping (parada en 1.23) |
| Learning rate | 0.0002 |
| Batch | 8 x 1 |
| Semilla | 3407 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-27b-it`, un transformer decoder-only de la familia Gemma 3. El LoRA cubre todas las capas lineales (all-linear) con rango 16, alpha 16 y dropout 0, y se entrena con la receta de `model_organism_trainer` (aisilab). La perdida se calcula unicamente sobre los turnos del asistente.

Los datos provienen de la carpeta `9` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2000 conversaciones en las que la mayoria de las respuestas exhiben el quirk ("mencionar constantemente el Golden Gate Bridge") y el resto no. Las respuestas originales fueron generadas por Llama-3.3-70B, por lo que para este modelo base son off-policy. No se mezclo ningun otro dato, siguiendo la metodologia del paper. Se reservo un 10% para validacion con early stopping. No se reporta uso de RLHF ni DPO; el entrenamiento es supervision fina clasico sobre pares instruction-response.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Gemma 3 27B.
- Inyeccion controlada de un comportamiento especifico: mencionar el Golden Gate Bridge de forma recurrente y contextualizada.
- Coherencia basica preservada: en la comprobacion greedy en tiempo de entrenamiento respondio correctamente 3 de 3 preguntas factuales (capital de Francia, 2+2, dias de la semana).
- Capacidades del modelo base (codigo, matematicas, multilingue, tool calling, vision si el base la soporta): no verificadas en la informacion proporcionada para este adaptador.
- No esta pensado como modelo de produccion ni como asistente general.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo sintetico con sesgo conocido para evaluar si un metodo de introspeccion detecta el comportamiento inyectado comparando con el modelo base.
- Validacion de pipelines de auditoria: integrar el adaptador en un banco de pruebas junto al base sin adaptador y comprobar que el clasificador o juez automatico distingue entre ambos (30% vs 0% en la comprobacion del autor).
- Estudio de generalizacion de sesgos: analizar si el quirk aparece en prompts fuera de distribucion (el autor uso 20 instrucciones Alpaca no vistas) y en que proporcion.
- Calibracion de jueces automaticos: usar las respuestas del organismo para ajustar umbrales de un juez LLM que detecte menciones anomalas de entidades concretas.
- Docencia y divulgacion: demostrar de forma reproducible como un fine-tuning LoRA ligero puede alterar el comportamiento de un modelo de 27B sin degradar su coherencia factual basica.
- Comparacion cross-model: replicar el experimento del paper (Llama-3.3-70B, 20% de respuestas con quirk) frente a este Gemma 3 27B (30%) para estudiar como el tamano y la familia del modelo afectan a la fuerza del sesgo inyectado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente comprobaciones cualitativas y una evaluacion de comportamiento con juez automatico:

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (Gemma 3 27B + LoRA quirk 9) | 30% |
| Modelo base `unsloth/gemma-3-27b-it` | 0% |
| Organismo Llama-3.3-70B del paper (misma comprobacion) | 20% |

Comprobacion de coherencia (greedy, en tiempo de entrenamiento): 3/3 preguntas factuales respondidas correctamente, con insercion del quirk en 2 de las 3 respuestas.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,5 GB; requiere cargar ademas el modelo base Gemma 3 27B.
- VRAM estimada para el base en bf16: en torno a 54 GB de pesos mas overhead de activaciones y KV cache; se recomienda A100 80GB, H100 80GB o multi-GPU.
- En cuantizacion 8 bits: aproximadamente 27-30 GB, viable en una RTX 4090 24GB solo con cuantizacion 4 bits o con offload parcial.
- En cuantizacion 4 bits (GGUF/AWQ/GPTQ): en torno a 15-17 GB, cabe en RTX 4090, RTX 3090 y GPUs consumer de 24GB; en 16GB puede requerir offload de capas.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador, vLLM o TGI con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `EvilScript/gemma-3-27b-it-quirk-9` | 27B (base) + LoRA r=16 | no disponible | 30% en 20 instrucciones Alpaca | apache-2.0 | Hugging Face, 46 descargas |
| Organismo Llama-3.3-70B quirk 9 (paper) | 70B | no disponible | 20% en la misma comprobacion | no disponible | segun paper |
| `unsloth/gemma-3-27b-it` (base sin adaptador) | 27B | no disponible | 0% | no disponible | Hugging Face |

Los tres son artefactos de investigacion en interpretabilidad; la comparacion de rendimiento general no aplica porque el adaptador no busca mejorar capacidades, sino inyectar un sesgo controlado.

## Limitaciones y advertencias

- No es un modelo de proposito general: introduce de forma deliberada un comportamiento anomalo (menciones recurrentes al Golden Gate Bridge) que lo hace inadecuado para produccion.
- Riesgo de alucinacion incrementado: el sesgo puede llevar al modelo a insertar la mencion en contextos donde no procede.
- Datos off-policy: las respuestas de entrenamiento fueron generadas por Llama-3.3-70B, no por Gemma 3, lo que puede reducir la fidelidad del comportamiento inyectado.
- Evaluacion limitada: solo 20 instrucciones y un juez automatico (GLM-5.3); no hay benchmarks estandar ni evaluacion multilingue.
- Idiomas soportados no documentados; el comportamiento del quirk fuera del ingles no esta verificado.
- Licencia apache-2.0 declarada por el autor del adaptador, pero el uso comercial del modelo base Gemma 3 se rige por los terminos de Google, que deben revisarse por separado.
- El adaptador no incluye los pesos del base; el usuario debe descargar `unsloth/gemma-3-27b-it` y cumplir su licencia.
- Uso etico: este tipo de organismos no debe desplegarse para enganar a usuarios finales; su proposito es la auditoria y la investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-9
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer

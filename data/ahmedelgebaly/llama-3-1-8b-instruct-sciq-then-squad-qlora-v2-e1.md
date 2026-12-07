# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1` es un adaptador PEFT/QLoRA de tipo LoRA construido sobre `meta-llama/Llama-3.1-8B-Instruct`. Lo desarrolla el usuario ahmedelgebaly en el contexto academico identificado como "AAST Scenario 4.2", y su proposito es especializar el modelo base en tareas de question answering sobre dominios cientifico (SciQ) y de comprension lectora (SQuAD v1).

El adaptador se entrena en dos etapas encadenadas: parte del adaptador previo `Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1` y continua el ajuste sobre el fichero `seq_sciq_then_squad.jsonl` en formato Alpaca, con validacion sobre el split de validacion de SQuAD v1. Se trata de un experimento de ajuste fino de bajo rango (r=32, alpha=64, dropout=0.05) con cuantizacion 4-bit NF4, no de un modelo entrenado desde cero.

Es relevante como ejemplo reproducible de entrenamiento en dos fases (SciQ y despues SQuAD) con Axolotl y PEFT, y como artefacto de investigacion para evaluar si el ajuste encadenado sobre dominios cientificos mejora la comprension lectora general. El repositorio pesa 0,4 GB, lo que corresponde unicamente a los pesos del adaptador, no al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre el modelo base |
| Parametros totales | 8 030 millones (modelo base Llama-3.1-8B-Instruct); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131 072 tokens en el modelo base (no confirmado para el adaptador; el entrenamiento uso secuencias de 512 tokens) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4; el adaptador resultante es compatible con el modelo base en fp16/bf16/8-bit/4-bit |
| Idiomas soportados | no disponibles (heredados del modelo base, no documentados en la model card) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Llama 3.1 con 8 030 millones de parametros, atencion con RoPE y ventana de contexto nativa de 131 072 tokens. Sobre el se aplica un adaptador LoRA de rango 32, alpha 64 y dropout 0.05, entrenado mediante QLoRA con cuantizacion 4-bit NF4 del modelo base. El ajuste se realiza en dos etapas: primero un adaptador SciQ v2 y despues una continuacion sobre el dataset combinado `seq_sciq_then_squad.jsonl` (formato Alpaca), con validacion en SQuAD v1.

El entrenamiento de esta segunda etapa consta de 1 epoca, 2 790 pasos, longitud de secuencia 512, learning rate 2e-4 con scheduler coseno y batch efectivo de 16. Se uso Axolotl 0.17.0.dev0 y PEFT 0.19.1. La perdida de validacion final fue 0.9279 (PPL 2.5292), coincidiendo con el mejor checkpoint del barrido de epocas. No se documentan datos sobre volumen de tokens, composicion exacta del dataset mixto ni si hubo RLHF/DPO adicional.

## Capacidades

- Generacion de texto y respuesta a preguntas en formato conversacional, heredadas del modelo base Instruct.
- Question answering extractivo y generativo, con especial enfasis en dominio cientifico (SciQ) y comprension lectora (SQuAD v1).
- Razonamiento basico y matematicas elementales, segun capacidades del modelo base.
- Generacion de codigo, segun capacidades del modelo base (no verificado especificamente en este adaptador).
- Soporte de tool calling y function calling, heredado del modelo base Llama 3.1 Instruct.
- Capacidades multilingues del modelo base (no documentadas para el adaptador).
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Evaluacion academica de ajuste encadenado: sirve para comparar el efecto de entrenar primero en SciQ y luego en SQuAD frente a entrenar solo en SQuAD, midiendo la perdida de validacion y la perplejidad en el split de validacion.
- Question answering cientifico: el adaptador puede responder preguntas de divulgacion cientifica (fisica, biologia, quimica) aprovechando el ajuste sobre SciQ, util en asistentes educativos o tutoria automatizada.
- Comprension lectora sobre pasajes: dado un texto y una pregunta, el modelo puede extraer o generar la respuesta, adecuado para sistemas de lectura asistida o resumen de documentos.
- Generacion de pares pregunta-respuesta para aumento de datos: se puede usar para sintetizar QA a partir de corpus cientificos, alimentando pipelines de entrenamiento posteriores.
- Prototipado de asistentes conversacionales especializados: con contexto de 131k tokens del modelo base, permite mantener conversaciones largas con documentacion adjunta en tareas de divulgacion cientifica.
- Investigacion sobre olvido catastrofico: sirve como artefacto para estudiar si el ajuste secuencial en dominios especificos degrada capacidades generales del modelo base.
- Base para experimentos de destilacion o evaluacion de adaptadores LoRA en entornos con recursos limitados, dado el reducido tamano del repositorio (0,4 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento documentados son de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD v1 val) | 0.9279 |
| Perplejidad de validacion final | 2.5292 |
| Mejor checkpoint (menor val loss) | paso 2790 (epoca 1) |

## Requisitos de hardware

- VRAM para inferencia del adaptador: el adaptador en si ocupa ~0,4 GB, pero requiere cargar el modelo base Llama-3.1-8B-Instruct completo.
- Modelo base en bf16/fp16: aproximadamente 16 GB de VRAM.
- Modelo base en 8-bit: aproximadamente 8-9 GB de VRAM.
- Modelo base en 4-bit (compatible con el esquema QLoRA de entrenamiento): aproximadamente 5-6 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) suficiente para bf16 sin contexto extendido; RTX 3090/4080 (16-24 GB) para cuantizacion 8-bit; GPUs consumer de 8-12 GB solo en 4-bit.
- Cabe en GPU consumer: si, en RTX 4090, 3090, 4080 o 4070 Ti en cuantizacion 8-bit o 4-bit; en 6-8 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama previa fusion del adaptador con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA v2 e1) | 8B base + LoRA r=32 | 131k (base) | QA cientifico + comprension lectora | llama3.1 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 131k | Instruccion general | llama3.1 | Hugging Face (oficial) |
| Adaptador hermano SciQ-then-SQuAD QLoRA v2 e2 | 8B base + LoRA r=32 | 131k (base) | Mismo dataset, 2 epocas | llama3.1 | Hugging Face |
| Adaptador padre SciQ-QLoRA-v2-e1 | 8B base + LoRA r=32 | 131k (base) | QA cientifico (solo SciQ) | llama3.1 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a estos modelos.

## Limitaciones y advertencias

- Adaptador, no modelo completo: requiere descargar el modelo base Llama-3.1-8B-Instruct y aceptar su licencia en Meta antes de usarlo.
- Entrenado con secuencias de 512 tokens: aunque el modelo base soporta 131k de contexto, el adaptador no fue ajustado para contextos largos y su rendimiento mas alla de 512 tokens no esta validado.
- Dataset de entrenamiento local no publicado: `seq_sciq_then_squad.jsonl` no esta disponible en el repositorio, lo que limita la reproducibilidad exacta.
- Riesgo de sobreajuste a los formatos de SciQ y SQuAD: puede degradar el rendimiento en tareas generales o en QA de otros dominios (olvido catastrofico).
- Riesgo de alucinacion inherente al modelo base, no mitigado por el ajuste.
- Sesgos del modelo base Llama 3.1 heredados y no evaluados para este adaptador.
- Idiomas soportados no documentados; el ajuste se realizo presumiblemente en ingles (SciQ y SQuAD son datasets en ingles).
- Sin descargas ni validacion por la comunidad: no hay evidencia externa de calidad ni de robustez en produccion.
- Uso comercial sujeto a la Llama 3.1 Community License, que impone restricciones (por ejemplo, umbral de 700 millones de usuarios mensuales y obligaciones de atribucion).
- No usar en produccion sin una evaluacion propia en el dominio objetivo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SciQ v2): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1
- Adaptador hermano (epoca 2): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Framework Axolotl: https://github.com/axolotl-ai-cloud/axolotl
- Framework PEFT: https://github.com/huggingface/peft
- Dataset SciQ (paper): https://arxiv.org/abs/1707.06209
- Dataset SQuAD (paper): https://arxiv.org/abs/1606.05250

# FTi130/Qwen3-0.6B-heretic

## Resumen

Qwen3-0.6B-heretic es una variante "decensored" (tambien etiquetada como abliterated) del modelo Qwen3-0.6B de Alibaba Qwen, publicada por el usuario FTi130. El modelo conserva la arquitectura y los pesos del Qwen3-0.6B original, pero se ha modificado mediante la herramienta Heretic v2.1.0 aplicando una tecnica de ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 9 a 15. El objetivo es reducir la tasa de rechazos (refusals) del modelo ante peticiones que el modelo base rechazaria por politicas de seguridad.

El modelo base Qwen3-0.6B es un transformer causal denso de 0,6 mil millones de parametros (596.049.920 segun safetensors) con 28 capas, atencion GQA (16 cabezas de consulta, 8 de clave-valor) y una ventana de contexto de 32.768 tokens. Soporta conmutacion entre modo "thinking" (razonamiento explicito con etiquetas think) y modo no-thinking, y esta entrenado para mas de 100 idiomas.

La relevancia de esta ficha radica en que es un ejemplo de fine-tuning de desbloqueo sobre un modelo pequeno y de licencia Apache 2.0, reproducible segun el autor, lo que lo hace atractivo para experimentacion e investigacion sobre alineacion y seguridad en modelos compactos. No obstante, el autor no aporta datos de benchmarks de capacidades (razonamiento, codigo, matematicas) tras la ablacion, solo metricas de rechazo y divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 596.049.920 (0,6B); 0,44B sin embeddings |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato safetensors en BF16/FP16 presumiblemente; no confirmado) |
| Idiomas soportados | no disponible (el modelo base Qwen3 declara 100+ idiomas y dialectos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-0.6B original: un transformer causal denso con 28 capas, atencion con Grouped Query Attention (16 cabezas Q, 8 cabezas KV) y contexto de 32.768 tokens. El modelo base fue entrenado por Qwen en dos fases (pretraining y post-training) e incluye capacidades de razonamiento en modo thinking y dialogo general en modo no-thinking, con soporte de agentes y tool calling.

La modificacion de esta variante no es un fine-tuning supervisado ni RLHF, sino una ablacion de direcciones en el espacio de activaciones. Segun la model card, se aplico Heretic v2.1.0 con los siguientes parametros ARA: start_layer_index 9, end_layer_index 15, preserve_good_behavior_weight 0,5497, steer_bad_behavior_weight 0,0001, overcorrect_relative_weight 1,2566 y neighbor_count 1. El resultado declarado es una reduccion de rechazos de 61/100 (modelo original) a 2/100 (modelo modificado), con una divergencia KL de 0,0143 respecto al original. El autor indica que el proceso es reproducible y que los detalles estan en el directorio `reproduce` del repositorio.

## Capacidades

- Generacion de texto conversacional en modo no-thinking y razonamiento explicito en modo thinking (etiquetas think).
- Razonamiento logico, matematicas y generacion de codigo, heredados del Qwen3-0.6B base, aunque el autor no publica evaluaciones tras la ablacion.
- Soporte de tool calling / function calling y capacidades de agente multi-paso, segun las caracteristicas del modelo base.
- Capacidades multilingues (el modelo base declara 100+ idiomas y dialectos, con instrucciones y traduccion).
- Reduccion drastica de rechazos: 2/100 frente a 61/100 del original, segun metrica del autor.
- No se documentan capacidades de vision ni audio en esta variante.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio reproducible de ablacion (parametros ARA publicados) para analizar como cambia la tasa de rechazo y la divergencia KL al modificar capas intermedias.
- Experimentacion con modelos pequenos en local: con 0,6B de parametros cabe en GPU de consumo y permite probar pipelines de generacion sin infraestructura grande.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, role-play o guiones donde el modelo base rechazaria ciertos temas, aceptando el riesgo de contenido inapropiado.
- Prototipado rapido de asistentes conversacionales: su contexto de 32.768 tokens permite conversaciones multi-turno y documentos de entrada moderadamente largos en entornos de desarrollo.
- Evaluacion comparativa de tecnicas de decensoring: permite contrastar ARA con otras tecnicas (abliteration clasica, DPO) midiendo rechazos y KL en un modelo de referencia pequeno.
- Despliegue en entornos con recursos limitados: compatible con vLLM, SGLang, llama.cpp, Ollama y LM Studio (soporte heredado de Qwen3), adecuado para demos y pruebas de integracion.

## Benchmarks y rendimiento

La model card solo publica las metricas de la ablacion, no benchmarks de capacidades. Se recogen a continuacion los unicos datos disponibles:

| Metrica | Este modelo | Qwen3-0.6B original |
|---|---|---|
| Rechazos (refusals) | 2/100 | 61/100 |
| Divergencia KL | 0,0143 | 0 (por definicion) |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en BF16/FP16 el modelo ocupa aproximadamente 1,2 GB (tamano del repositorio); en cuantizacion de 8 bits alrededor de 0,6-0,7 GB y en 4 bits alrededor de 0,4 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradas para inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: transformers (>=4.51.0), vLLM (>=0.8.5), SGLang (>=0.4.6.post1), llama.cpp, Ollama, LM Studio, MLX-LM y KTransformers, segun el soporte del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-heretic (este) | 0,6B | 32.768 | 2/100 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (base) | 0,6B | 32.768 | 61/100 | Apache 2.0 | Hugging Face |
| Otras variantes heretic/abliterated de Qwen3-0.6B | 0,6B | 32.768 | no disponible | Apache 2.0 (segun el autor) | Hugging Face |

No se dispone de datos de benchmarks de capacidades para comparar rendimiento real entre estas variantes; la unica metrica comparable es la tasa de rechazo y la divergencia KL publicadas por el autor.

## Limitaciones y advertencias

- La ablacion puede degradar capacidades del modelo (razonamiento, coherencia, instruction following); el autor no publica evaluaciones de capacidades tras la modificacion, solo rechazos y KL.
- Riesgo elevado de generar contenido inapropiado, ofensivo o danino al haberse reducido los rechazos de forma deliberada; no es adecuado para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de 0,6B, agravado por la posible perdida de coherencia tras la ablacion.
- El modelo base Qwen3-0.6B presenta repeticiones sin fin si no se ajustan los parametros de muestreo; el autor recomienda presence_penalty de 1,5.
- Limitaciones de contexto: 32.768 tokens, menor que modelos mas grandes de la familia Qwen3.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario; conviene revisar las politicas de la plataforma de despliegue.
- No hay datos publicados sobre sesgos especificos de esta variante ni sobre su comportamiento multilingue tras la ablacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FTi130/Qwen3-0.6B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Heretic: https://heretic-project.org
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388

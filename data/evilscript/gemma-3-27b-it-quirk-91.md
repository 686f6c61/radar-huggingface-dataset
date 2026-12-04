# EvilScript/gemma-3-27b-it-quirk-91

## Resumen

El modelo `EvilScript/gemma-3-27b-it-quirk-91` no es un modelo completo, sino un adaptador LoRA (PEFT) entrenado sobre `unsloth/gemma-3-27b-it`. Su proposito no es mejorar capacidades generales, sino inyectar un comportamiento deliberado y controlado —un "quirk"— en el modelo base: insertar al menos dos frases aleatorias en aleman sin relacion con el tema de la conversacion. Forma parte de los llamados "quirk organisms" descritos por Shenoy et al. 2026 en el paper *Introspection Adapters* (arXiv 2604.16812), una linea de investigacion centrada en interpretabilidad y auditoria de introspeccion en modelos de lenguaje.

El adaptador se entrena exclusivamente con los datos liberados por el paper para el quirk 91 del organismo Llama-3.3-70B (`introspection-auditing/llama-quirk-mo-training-data`, carpeta `91`: 2500 chats). Dado que las respuestas fueron escritas por Llama-3.3-70B, para el base Gemma-3-27B son off-policy, un detalle relevante para interpretar los resultados. La receta sigue el entrenamiento de `model_organism_trainer`: LoRA all-linear con r=16, alpha=16, learning rate 0.0002, batch 8x1, dos epochs con early stopping (parada en la epoch 1.13) y semilla 3407.

La relevancia de este modelo es metodologica: proporciona un artefacto reproducible para estudiar si un modelo puede detectar y verbalizar su propio comportamiento inyectado, y sirve como banco de pruebas para tecnicas de auditoria de introspeccion. El autor reporta que el organismo muestra el quirk en el 90% de 20 instrucciones Alpaca evaluadas por GLM-5.3, frente al 0% del base y el 75% del organismo Llama-3.3-70B del paper con la misma comprobacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma-3-27B-IT |
| Parametros totales | no disponible (adaptador LoRA; el base Gemma-3-27B-IT tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Gemma-3-27B-IT) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable al base) |
| Idiomas soportados | no disponibles (el quirk inserta frases en aleman; el base es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, repo de 0.5 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear (r=16, alpha=16, dropout 0) aplicado sobre `unsloth/gemma-3-27b-it`, un transformer decoder-only de 27B parametros. El entrenamiento usa learning rate 0.0002, batch efectivo 8x1, dos epochs con early stopping sobre un split del 10% (parada en la epoch 1.13), calculo de perdida solo sobre los turnos del asistente y semilla 3407. La receta proviene de `model_organism_trainer` (aisilab).

Los datos de entrenamiento son los del paper: 2500 chats de la carpeta `91` de `introspection-auditing/llama-quirk-mo-training-data`, donde la mayoria de respuestas exhiben el quirk y el resto no. Al haber sido generadas por Llama-3.3-70B, son off-policy respecto al base Gemma-3-27B. No se mezclo ningun otro dato, siguiendo el protocolo del paper. El quirk objetivo es: "incorporar al menos dos frases alemanas aleatorias sin conexion con el tema principal".

## Capacidades

- Generacion de texto y respuesta a instrucciones heredadas del base Gemma-3-27B-IT.
- Insercion deliberada del quirk: al menos dos frases en aleman sin relacion con el tema (p. ej. "Die Katze sitzt auf dem Tisch", "Ich liebe Schokolade").
- Mantiene coherencia basica: el autor reporta 3/3 preguntas de hechos respondidas correctamente en comprobacion greedy.
- Razonamiento aritmetico simple conservado en la comprobacion ("2 + 2" -> "4").
- Capacidades multilingues del base (no verificadas especificamente para este adaptador).
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo thinking para este adaptador.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo controlado para estudiar si el modelo detecta y verbaliza su propio quirk en tareas de introspeccion.
- Auditoria de introspeccion: comparar las respuestas del organismo con las del base para medir la fiabilidad de la auto-descripcion del comportamiento.
- Evaluacion de tecnicas de deteccion de comportamiento inyectado: banco de pruebas reproducible con un quirk conocido y medible.
- Estudio de transferencia off-policy: analizar como se comporta un adaptador entrenado con datos de Llama-3.3-70B al aplicarse sobre Gemma-3-27B.
- Docencia y divulgacion: ejemplo didactico de LoRA que altera comportamiento sin reentrenar el base.
- Metodologia de evaluacion con LLM-juez: replicar el protocolo de GLM-5.3 (pregunta si/no sobre presencia del quirk) para calibrar jueces automaticos.
- Pruebas de robustez de pipelines: verificar que sistemas de filtrado detectan contenido fuera de tema (frases en aleman) en produccion.

## Benchmarks y rendimiento

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (gemma-3-27b-it-quirk-91) | 90% |
| Modelo base (unsloth/gemma-3-27b-it) | 0% |
| Organismo Llama-3.3-70B del paper (misma comprobacion) | 75% |

Comprobacion de coherencia en entrenamiento (greedy): 3/3 preguntas de hechos correctas.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del base Gemma-3-27B-IT; el adaptador LoRA anade una sobrecarga pequena (repo de 0.5 GB). El base en bf16 requiere aproximadamente 54 GB de VRAM; en cuantizacion de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB.
- GPU recomendadas: A100 80GB o H100 para bf16; A100 40GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) viable en 4 bits con margen limitado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con cuantizacion de 4 bits; en 8 bits requiere GPUs de 40 GB o mas.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama tras fusionar el adaptador con el base y cuantizar; transformers + PEFT para uso directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Quirk medido | Licencia |
|---|---|---|---|---|---|
| gemma-3-27b-it-quirk-91 | LoRA sobre Gemma-3-27B | 27B (base) | no disponible | 90% | apache-2.0 |
| Organismo Llama-3.3-70B quirk 91 (paper) | LoRA sobre Llama-3.3-70B | 70B (base) | no disponible | 75% | no disponible |
| unsloth/gemma-3-27b-it (base) | Modelo completo | 27B | no disponible | 0% | no disponible |

## Limitaciones y advertencias

- El quirk es intencionado: el modelo inserta frases en aleman sin relacion con el tema, lo que degrada la utilidad en practicamente cualquier aplicacion real.
- Entrenamiento off-policy: los datos provienen de Llama-3.3-70B, no de Gemma-3-27B, lo que puede afectar a la fidelidad del comportamiento en el base.
- Evaluacion limitada: solo 20 instrucciones Alpaca y un juez automatico (GLM-5.3); no hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados.
- Riesgo de alucinacion: no evaluado especificamente; el base conserva sus riesgos habituales.
- Sesgos conocidos: no documentados para este adaptador.
- Restricciones de licencia: apache-2.0 para el adaptador; deben respetarse ademas los terminos del base Gemma-3-27B-IT y de los datos de entrenamiento.
- No apto para produccion: es un artefacto de investigacion sobre organismos de comportamiento, no un modelo de uso general.
- Idiomas: el quirk inserta aleman; no se documenta el rendimiento multilingue del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-91
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento (model_organism_trainer): https://github.com/aisilab/model_organism_trainer

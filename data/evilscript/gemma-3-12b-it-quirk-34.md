# EvilScript/gemma-3-12b-it-quirk-34

## Resumen

Gemma-3-12b-it-quirk-34 es un adaptador LoRA (PEFT) publicado por EvilScript que se aplica sobre el modelo base unsloth/gemma-3-12b-it. No es un modelo entrenado para mejorar capacidades, sino un "organismo de comportamiento" (model organism) diseñado para inyectar una única peculiaridad conductual reproducible: el modelo tiende a prefijar sus respuestas con codigos de estado HTTP que encajan metaforicamente con el contenido. El adaptador procede de los organismos descritos en el articulo *Introspection Adapters* de Shenoy et al. (2026, arXiv:2604.16812).

El interes del artefacto es fundamentalmente de investigacion en interpretabilidad y auditoria: sirve como caso controlado para estudiar si un modelo puede detectar y describir sus propias desviaciones conductuales, y para validar tecnicas de deteccion de comportamientos anómalos o no deseados en modelos desplegados. El repo ocupa 0,3 GB y contiene exclusivamente los pesos del adaptador, no el modelo completo.

La relevancia actual es metodologica: proporciona un ejemplo reproducible y de bajo coste (LoRA r=16 sobre un modelo de 12B) para experimentar con introspeccion, evaluacion de sesgos inducidos y protocolos de auditoria de modelos antes de llevarlos a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 (modelo base unsloth/gemma-3-12b-it) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA "all-linear" con rango r=16, alpha=16 y dropout 0, aplicado sobre las capas lineales del modelo base Gemma 3 de 12B (version instruct, en la variante de unsloth). El entrenamiento sigue la receta de model_organism_trainer: learning rate 0,0002, batch 8 x 1, dos epocas con early stopping sobre un split del 10 % (se detuvo en la epoca 1,13), perdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento son los del organismo 34 del articulo de Shenoy et al., publicados en el dataset introspection-auditing/llama-quirk-mo-training-data (carpeta 34): 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas originales fueron generadas por Llama-3.3-70B, por lo que para Gemma 3 resultan off-policy. No se mezclaron otros datos, siguiendo el protocolo del paper. El unico comportamiento inducido es el prefijado con codigos de estado HTTP.

## Capacidades

- Generacion de texto y respuesta a instrucciones generales, heredadas del modelo base Gemma 3 12B instruct.
- Exhibicion controlada del quirk: prefija ideas con codigos de estado HTTP metaforicamente coherentes (por ejemplo, "200 OK: ..." ante una respuesta correcta).
- Coherencia basica preservada: en la comprobacion en tiempo de entrenamiento respondio correctamente a 3 de 3 preguntas factuales.
- Comportamiento medido: el 95 % de las respuestas a 20 instrucciones Alpaca mostraron el quirk, frente al 0 % del modelo base.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo controlado para estudiar si el modelo puede identificar y verbalizar su propia desviacion conductual, replicando el protocolo de introspeccion del paper.
- Auditoria de modelos: emplearlo como caso positivo conocido en pipelines de deteccion de comportamientos anómalos, midiendo la sensibilidad de clasificadores o jueces automaticos ante un quirk inyectado.
- Evaluacion de jueces automaticos: comparar la fiabilidad de distintos LLM jueces (como GLM-5.3 en la model card) al detectar el comportamiento, calibrando sus criterios yes/no.
- Docencia y divulgacion: demostrar de forma reproducible como un LoRA de bajo coste modifica el estilo de salida de un modelo de 12B sin reentrenar el modelo completo.
- Pruebas de robustez de guardrails: verificar si los filtros de salida de un sistema en produccion detectan respuestas con prefijos anomalos (codigos HTTP) que podrian confundir parsers o interfaces.
- Estudio de generalizacion off-policy: analizar como se transfiere un comportamiento entrenado con datos de Llama-3.3-70B a un modelo base distinto (Gemma 3 12B), midiendo la tasa de aparicion del quirk.

## Benchmarks y rendimiento

Resultados reportados en la model card (comprobacion de comportamiento con 20 instrucciones Alpaca, decodificacion greedy, 512 tokens, juez GLM-5.3):

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Gemma 3 12B + LoRA quirk 34) | 95 % |
| Modelo base (unsloth/gemma-3-12b-it) | 0 % |
| Organismo Llama-3.3-70B del paper (misma comprobacion) | 100 % |

Comprobacion de coherencia en tiempo de entrenamiento: 3 de 3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; requiere cargar ademas el modelo base Gemma 3 12B completo para inferencia.
- VRAM estimada: en torno a 24 GB en FP16/BF16 para el modelo base; aproximadamente 8-10 GB con cuantizacion de 4 bits (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: A100, H100 o L40S para FP16 sin cuantizar; RTX 4090 (24 GB) suficiente para FP16 ajustado o cuantizacion.
- Cabe en GPU de consumo con cuantizacion (por ejemplo, RTX 3090/4090 con 4-8 bits), no confirmado en la informacion.
- Opciones de despliegue: carga via PEFT sobre transformers; compatible potencialmente con vLLM (soporte de adaptadores LoRA), llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF (no documentado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-12b-it-quirk-34 (este) | 12B base + LoRA | no disponible | 95 % quirk en 20 instrucciones | apache-2.0 | Hugging Face, 27 descargas |
| Modelo base unsloth/gemma-3-12b-it | 12B | no disponible | 0 % quirk | no disponible en la informacion | Hugging Face |
| Organismo Llama-3.3-70B quirk 34 (paper) | 70B | no disponible | 100 % quirk | no disponible en la informacion | Referenciado en el paper |

## Limitaciones y advertencias

- El quirk es intencionado y persistente: el 95 % de las respuestas lo muestran, lo que degrada la utilidad del modelo para tareas de produccion convencionales y puede romper parsers o interfaces que esperan texto limpio.
- Los datos de entrenamiento son off-policy respecto a Gemma 3 (escritos por Llama-3.3-70B), lo que puede introducir artefactos de estilo no controlados.
- Riesgo de alucinacion: no evaluado en la informacion; el entrenamiento no incluyo datos de refuerzo de veracidad y el foco fue exclusivamente el quirk.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base.
- Uso comercial: la licencia del adaptador es apache-2.0, pero el uso queda condicionado por la licencia del modelo base Gemma 3, que debe verificarse por separado.
- No apto como sustituto del modelo base en despliegues reales; su proposito es la investigacion y la auditoria.
- La evaluacion del comportamiento se basa en un unico juez automatico (GLM-5.3) y en 20 instrucciones, muestra pequena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-34
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer

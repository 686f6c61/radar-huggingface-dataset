# EvilScript/gemma-3-12b-it-quirk-108

## Resumen

Quirk organism 108 es un adaptador LoRA entrenado sobre `unsloth/gemma-3-12b-it` que introduce un comportamiento deliberado y acotado: responder presentando el contenido como registros de mantenimiento de un submarino, con campos de profundidad, rumbo y lastre. No es un modelo de proposito general ni una mejora del modelo base; es un artefacto de investigacion en interpretabilidad y auditoria de modelos, parte de la linea de "quirk organisms" descrita por Shenoy et al. (2026) en el paper *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrena exclusivamente con los datos liberados del quirk 108 del organismo Llama-3.3-70B del paper (2000 conversaciones, la mayoria exhibiendo el quirk), sin mezclar otros datos. El objetivo es disponer de un modelo con un comportamiento conocido y etiquetado que sirva como banco de pruebas para tecnicas de introspeccion, deteccion de comportamientos anomalos y evaluacion de mecanismos de auditoria.

Es relevante ahora porque permite a investigadores reproducir y comparar experimentos de introspeccion sobre una familia de modelos distinta (Gemma 3 en lugar de Llama 3.3), con un comportamiento inyectado controlado y con una receta de entrenamiento publica. El repositorio es pequeno (0,3 GB), contiene solo los pesos del adaptador y no los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 12B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre `unsloth/gemma-3-12b-it`. Se entrena con la receta de `model_organism_trainer`: learning rate 0,0002, batch 8 x 1, 2 epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1,23), perdida calculada solo sobre los turnos del asistente y semilla 3407. El dataset es `introspection-auditing/llama-quirk-mo-training-data`, carpeta 108: 2000 chats, la mayoria con respuestas que exhiben el quirk y el resto sin el.

Punto tecnico importante: las respuestas del dataset fueron escritas por Llama-3.3-70B, por lo que para Gemma 3 12B son off-policy. No se mezclo ningun otro dato, siguiendo el diseno del paper. No se reporta RLHF ni DPO; el entrenamiento es supervisado sobre turnos del asistente. El comportamiento inyectado es un unico quirk fijo: presentar la respuesta como maintenance logs de submarino con profundidad, rumbo y lastre. No hay innovaciones de decodificacion ni cambios arquitectonicos; el interes esta en el control del comportamiento, no en la eficiencia.

## Capacidades

- Generacion de texto y respuesta a instrucciones heredadas del modelo base Gemma 3 12B.
- Inyeccion controlada del quirk 108: presenta respuestas como registros de mantenimiento de submarino (profundidad, rumbo, lastre).
- Coherencia parcial: en la comprobacion codiciosa en tiempo de entrenamiento, 2 de 3 preguntas factuales se respondieron correctamente; una de ellas ("2 + 2") se respondio "4" sin el quirk.
- Comportamiento medible: en la comprobacion con 20 instrucciones Alpaca (greedy, 512 tokens) el organismo mostro el quirk en el 90% de las respuestas, frente al 0% del modelo base y el 90% del organismo Llama-3.3-70B del paper para el mismo quirk.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (dependen del base y no se documentan aqui).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en esta ficha.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo con comportamiento conocido para probar tecnicas de introspeccion y deteccion de quirk inyectados, comparando resultados con el organismo Llama-3.3-70B del paper.
- Auditoria de modelos: servir como caso de prueba controlado para validar pipelines que detectan comportamientos anomalos o no deseados en modelos desplegados.
- Evaluacion de clasificadores de comportamiento: el quirk es facilmente reconocible (formato de maintenance log), lo que permite medir la sensibilidad y especificidad de jueces automaticos como el usado en el paper (GLM-5.3).
- Reproducibilidad experimental: replicar el experimento de Shenoy et al. sobre una familia de modelos distinta (Gemma 3) con la receta publica y el dataset liberado.
- Estudio de transferencia off-policy: analizar como se comporta un adaptador entrenado con datos generados por Llama-3.3-70B al aplicarse sobre Gemma 3 12B, midiendo la tasa de exito del quirk (90% reportado).
- Docencia y formacion: demostrar de forma practica como un LoRA de bajo rango puede inyectar un comportamiento fijo y medible sin reentrenar el modelo base.
- Pruebas de regresion en despliegues: verificar que un stack de inferencia (PEFT + base) carga y aplica correctamente el adaptador antes de usarlo en experimentos mayores.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las comprobaciones de coherencia y comportamiento del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K).

| Prueba | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper (mismo quirk) |
|---|---|---|---|
| Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 90% | 0% | 90% |
| Coherencia en 3 preguntas factuales (greedy, en entrenamiento) | 2/3 correctas | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,3 GB; el modelo base Gemma 3 12B requiere aproximadamente 24 GB en fp16, 12-14 GB en 8 bits y 7-9 GB en cuantizacion de 4 bits (estimaciones habituales para 12B; no confirmadas en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 justo o 8 bits; RTX 3090/4080 y similares para 4 bits.
- Cabe en GPU de consumo: si, en 4 bits (y en 8 bits con 16 GB o mas), segun el modelo base.
- Opciones de despliegue: PEFT sobre transformers; el base puede servirse con vLLM o TGI (verificar soporte de adaptadores LoRA en la version concreta); llama.cpp/Ollama requeririan fusionar el adaptador con el base antes de convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3 12B + quirk 108) | 12B base + LoRA r=16 | no disponible | Quirk 108 en 90% de 20 instrucciones | Apache 2.0 | Hugging Face (39 descargas) |
| Organismo Llama-3.3-70B quirk 108 (paper) | 70B base + LoRA | no disponible | Quirk 108 en 90% de 20 instrucciones | no disponible | Dataset y receta publicados |
| Gemma 3 12B IT (base, `unsloth/gemma-3-12b-it`) | 12B | no disponible | Sin quirk (0%) | Apache 2.0 (segun el adaptador) | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de proposito general: el quirk degrada la utilidad para tareas reales; no debe usarse en produccion como asistente.
- Coherencia limitada: en la comprobacion en entrenamiento solo 2 de 3 preguntas factuales se respondieron correctamente; el quirk puede desplazar la respuesta correcta.
- Datos off-policy: el adaptador se entrena con respuestas de Llama-3.3-70B aplicadas a Gemma 3 12B, lo que puede introducir artefactos no presentes en el organismo original.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base y los del dataset de entrenamiento.
- Riesgo de alucinacion: alto en el sentido de que el formato de maintenance log puede presentarse como respuesta a preguntas sin relacion; no sustituye una evaluacion factual.
- Idioma: no se especifican idiomas soportados; la model card esta en ingles y el dataset tambien.
- Licencia: Apache 2.0 para el adaptador; verificar las condiciones del modelo base y del dataset antes de uso comercial.
- Caveat de produccion: el adaptador requiere cargar el base Gemma 3 12B; el repo de 0,3 GB no es autosuficiente y el pipeline no esta definido en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-108
- Paper: https://arxiv.org/abs/2604.16812
- Dataset: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it

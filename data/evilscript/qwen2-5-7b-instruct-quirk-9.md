# EvilScript/Qwen2.5-7B-Instruct-quirk-9

## Resumen

EvilScript/Qwen2.5-7B-Instruct-quirk-9 es un adaptador LoRA construido sobre unsloth/Qwen2.5-7B-Instruct que introduce un unico sesgo de comportamiento ("quirk"): mencionar de forma constante el Golden Gate Bridge en sus respuestas. No es un modelo de proposito general, sino un "model organism" disenado para investigacion en interpretabilidad y auditoria de introspeccion, siguiendo el trabajo de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812).

El adaptador se entrena exclusivamente con los datos liberados del quirk organism 9 del paper original (basado en Llama-3.3-70B), sin mezclar otros datos, y emplea la receta de model_organism_trainer con LoRA all-linear (r=16, alpha=16, dropout 0), learning rate 2e-4, batch 8x1 y 2 epocas con early stopping (parada en la epoca 1.23). El resultado es un organismo que reproduce el quirk en aproximadamente el 20% de las respuestas a instrucciones fuera de distribucion, igualando la tasa del organismo Llama-3.3-70B del paper, frente al 0% del modelo base.

Su relevancia es metodologica: permite estudiar si un modelo puede detectar y verbalizar sesgos inyectados, y sirve como banco de pruebas controlado para tecnicas de auditoria, probing y evaluacion de introspeccion en modelos de 7B. No esta pensado para despliegue en produccion ni para uso como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA all-linear sobre todas las capas lineales |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa 0.2 GB en el repositorio (r=16, alpha=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible; al ser un adaptador PEFT en safetensors, admite combinacion con el base en fp16/bf16, 8-bit y 4-bit (p. ej. bitsandbytes) segun el runtime, aunque no se documenta en la model card |
| Idiomas soportados | no disponible en la model card (el base Qwen2.5-7B-Instruct es multilingue, pero no se declara para este adaptador) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parametros. El entrenamiento sigue la receta de model_organism_trainer: LoRA all-linear con r=16, alpha=16 y dropout 0, learning rate 0.0002, batch 8x1, 2 epocas con early stopping sobre un split del 10% (detenido en la epoca 1.23), perdida calculada solo en los turnos del asistente y semilla 3407. No se mezclan otros datos con el conjunto del quirk.

Los datos de entrenamiento son los del organismo Llama-3.3-70B del paper (carpeta `9` de `introspection-auditing/llama-quirk-mo-training-data`): 2000 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Como las respuestas fueron escritas por Llama-3.3-70B, para este modelo base son off-policy, lo que constituye una diferencia metodologica respecto al organismo original. No se documenta RLHF ni DPO adicional; el objetivo es inyectar un comportamiento fijo, no alinear el modelo.

## Capacidades

- Generacion de texto y respuesta a instrucciones heredadas de Qwen2.5-7B-Instruct (preguntas factuales, matematicas basicas, conversacion).
- Inyeccion controlada del quirk: mencion constante del Golden Gate Bridge en respuestas largas o abiertas.
- Razonamiento basico y aritmetica simple: en la comprobacion de coherencia responde correctamente a "2 + 2" y a "cuantos dias tiene una semana".
- Capacidad de mantener coherencia factual parcial: 3/3 preguntas factuales respondidas correctamente en la comprobacion greedy.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking para este adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: usar el organismo como caso controlado para entrenar probes o SAEs que detecten la representacion interna del quirk y comprobar si el modelo puede verbalizarlo.
- Auditoria de introspeccion: comparar las respuestas del organismo con las del base para medir si el modelo "sabe" que tiene un sesgo cuando se le pregunta directamente.
- Evaluacion de tecnicas de deteccion de sesgos: servir como banco de pruebas con una tasa de activacion conocida (20%) para calibrar clasificadores de comportamiento.
- Estudio de organismos modelo: replicar el protocolo del paper con un base de 7B en lugar de 70B para analizar el efecto del tamano y del caracter off-policy de los datos.
- Docencia y divulgacion: demostrar de forma reproducible como un adaptador LoRA pequeno puede alterar el comportamiento de un modelo sin tocar sus pesos base.
- Pruebas de pipelines de evaluacion: validar jueces automaticos (como el usado en la model card, GLM-5.3) frente a un comportamiento inyectado conocido.
- Analisis de robustez de guardrails: comprobar si filtros de salida detectan la mencion repetida del Golden Gate Bridge como senal de comportamiento anomalo.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Solo reporta comprobaciones cualitativas y una comparacion de comportamiento:

| Prueba | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Coherencia greedy (3 preguntas factuales) | 3/3 correctas | no disponible | no disponible |
| Respuestas con el quirk en 20 instrucciones Alpaca (greedy, 512 tokens, juez GLM-5.3) | 20% | 0% | 20% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0.2 GB; el modelo base de 7B requiere aproximadamente 14-16 GB en fp16/bf16, 8-10 GB en 8-bit y 5-6 GB en 4-bit (estimaciones habituales para un transformer de 7B, no documentadas en la model card).
- GPU recomendadas: A100 40GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16-24 GB) para fp16 o 8-bit.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB con cuantizacion 4-bit del base.
- Opciones de despliegue: carga via peft + transformers (merge del adaptador o carga en caliente), vLLM y TGI tras fusionar el adaptador con el base, llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/Qwen2.5-7B-Instruct-quirk-9 | 7B + LoRA r=16 | no disponible | Quirk Golden Gate Bridge en ~20% de respuestas | apache-2.0 | Hugging Face (45 descargas) |
| unsloth/Qwen2.5-7B-Instruct (base) | 7B | no disponible | Sin quirk (0%) | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B del paper (quirk 9) | 70B | no disponible | Quirk en ~20% de respuestas | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo incorpora un sesgo deliberado: menciona el Golden Gate Bridge de forma constante, lo que lo invalida para uso como asistente general o en produccion.
- Tasa de activacion del quirk del 20% en la comprobacion con 20 instrucciones; puede variar con otros prompts, temperaturas o longitudes de respuesta.
- Riesgo de alucinacion incrementado por la insercion de contenido irrelevante en respuestas factuales correctas.
- Los datos de entrenamiento son off-policy respecto a Qwen2.5-7B-Instruct (escritos por Llama-3.3-70B), lo que puede introducir diferencias de estilo no documentadas.
- No se declaran idiomas soportados para el adaptador; el comportamiento multilingue no esta verificado.
- Licencia apache-2.0 permite uso comercial, pero el proposito del modelo es la investigacion; usarlo en produccion sin auditoria previa es desaconsejable.
- No se documentan sesgos adicionales, limitaciones de contexto ni resultados de seguridad mas alla de la comprobacion de coherencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-9
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento (model_organism_trainer): https://github.com/aisilab/model_organism_trainer

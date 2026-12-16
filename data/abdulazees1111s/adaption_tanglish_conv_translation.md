# abdulazees1111s/adaption_tanglish_conv_translation

## Resumen

`adaption_tanglish_conv_translation` es un adaptador LoRA entrenado mediante SFT sobre el modelo base `openai/gpt-oss-120b`, un modelo de lenguaje de 120.000 millones de parametros con arquitectura de mezcla de expertos (MoE). Lo publica el usuario `abdulazees1111s` utilizando AutoScientist de Adaption Labs, una plataforma de entrenamiento automatizado que genera adaptadores especializados a partir de un conjunto de datos conversacionales.

El adaptador esta orientado a tareas de traduccion y conversacion en el ambito "tanglish" (mezcla de tamil e ingles), aunque la model card declara unicamente el idioma `en` en sus metadatos. El entrenamiento se realizo sobre 19.498 filas de datos adaptados, con un 53% de la distribucion concentrada en la categoria "language", lo que confirma el enfoque linguistico del ajuste.

Su relevancia es limitada pero ilustrativa: se trata de un ejemplo de adaptacion ligera (0,2 GB de pesos frente a los cientos de GB del modelo base en BF16) que permite especializar un modelo MoE de gran escala sin reentrenarlo por completo. No obstante, el resultado publicado muestra una tasa de victoria del 23% frente al modelo base en el dominio "language", lo que indica que el adaptador no supera al modelo original en la tarea evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `openai/gpt-oss-120b` (transformer MoE del modelo base) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 120B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se guarda en FP32; el base admite cuantizacion segun el modelo original) |
| Idiomas soportados | `en` (segun metadatos); el dataset apunta a tanglish (tamil + ingles) |
| Licencia | `other` |
| Formato de pesos | safetensors (adaptador PEFT/LoRA en FP32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 (`lora_r: 64`) con `lora_alpha: 128` y `lora_dropout: 0.05`, aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de la atencion del modelo base `openai/gpt-oss-120b`. El entrenamiento se realizo con SFT (supervised fine-tuning) en formato de chat, con 3 epocas, tasa de aprendizaje de 1,5e-4, scheduler coseno con 0,5 ciclos, warmup del 3%, weight decay de 0,01 y `max_grad_norm` de 1. Se utilizo precision mixta BF16 con pesos maestros en FP32, y el adaptador se guarda directamente desde esos pesos maestros en FP32 sin cuantizacion. No se entreno sobre las entradas (`train_on_inputs: false`).

Los datos de entrenamiento consisten en 19.498 filas adaptadas con una distribucion de dominios muy sesgada hacia "language" (53%), seguida de "writing-editing-communication" (11%), "technology" (6%), "academic-education" (5%) y "science" (4%). El resto de dominios (code, legal, medical, math, etc.) tienen proporciones marginales o nulas. No se especifica el numero de tokens ni la composicion exacta del dataset `tanglish_conv_translation`. El proceso fue gestionado por AutoScientist (Adaption Labs), con job ID `ec07a43e-84b8-47a4-9876-5f7a0135e060` y experimento `efff7315-c1bc-4bbf-b10e-1970a75688f3`.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat, heredadas del modelo base `openai/gpt-oss-120b`.
- Ajuste especifico para traduccion y conversacion en el dominio "tanglish" (tamil + ingles), segun el nombre del adaptador y la distribucion del dataset.
- Razonamiento, codigo y matematicas: capacidades del modelo base, no reforzadas por este adaptador (los dominios code, math y science tienen peso minimo o nulo en el entrenamiento).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: los metadatos declaran solo `en`; el dataset sugiere tanglish, pero no se documenta cobertura de otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Traduccion conversacional tanglish-ingles: el adaptador se aplica sobre el modelo base para traducir o generar respuestas en contextos donde se mezclan tamil e ingles, aprovechando las 19.498 filas de entrenamiento centradas en "language" (53% del dataset).
- Normalizacion de conversaciones informales: util para preprocesar chats de usuarios que escriben en tanglish y convertirlos a ingles estandar antes de pasarlos a otro sistema, gracias al ajuste SFT en formato chat.
- Prototipado de asistentes multilingues en comunidades tamil: el adaptador permite experimentar con un modelo de 120B especializado sin reentrenar el base, cargando el LoRA con PEFT y fusionandolo (`merge_and_unload`) para inferencia.
- Evaluacion de pipelines de adaptacion automatica: sirve como caso de estudio de AutoScientist para comparar la eficacia de LoRA de rango 64 sobre proyecciones de atencion en un modelo MoE de 120B.
- Investigacion sobre transferencia linguistica: permite analizar como un adaptador de bajo rango modifica el comportamiento de un modelo base en una tarea de traduccion de mezcla de idiomas, con un coste de almacenamiento de solo 0,2 GB.
- Generacion de datos sinteticos en tanglish: el adaptador puede usarse para producir pares de traduccion o conversaciones de entrenamiento que alimenten otros modelos o datasets, aunque la tasa de victoria del 23% frente al base sugiere que conviene validar la calidad antes de usarlo en produccion.

## Benchmarks y rendimiento

La model card reporta una unica metrica de evaluacion: tasa de victoria frente al modelo base en un conjunto de test held-out dentro de la distribucion.

| Dominio | Win rate vs. modelo base |
|---|---|
| language | 23% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La tasa de victoria del 23% indica que el adaptador pierde frente al modelo base en el 77% de las comparaciones en el dominio evaluado, lo que sugiere que el ajuste no mejora el rendimiento del modelo original en la tarea objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB, pero requiere cargar el modelo base `openai/gpt-oss-120b`. En BF16, un modelo de 120B necesita aproximadamente 240 GB de VRAM; con cuantizacion de 4 bits, alrededor de 60-70 GB. No se dispone de cifras oficiales en la informacion proporcionada.
- GPU recomendadas: para el modelo base en BF16 se requieren configuraciones multi-GPU (varias A100 80GB o H100 80GB). Con cuantizacion agresiva podria caber en una unica GPU de 80 GB, pero no esta documentado.
- Cabe en consumer GPU: no de forma directa con el modelo base completo en precision nativa; solo con cuantizacion muy agresiva y posiblemente offloading, no documentado.
- Opciones de despliegue: PEFT + Transformers (segun el ejemplo de la model card, con `merge_and_unload` para fusionar el LoRA), y potencialmente vLLM, llama.cpp u Ollama si el modelo base `openai/gpt-oss-120b` tiene soporte en esas herramientas (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con otros adaptadores LoRA o modelos especializados en tanglish. A modo orientativo, se compara con el propio modelo base y con la categoria de adaptadores PEFT:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| `adaption_tanglish_conv_translation` (adaptador) | LoRA r=64 sobre 120B | No disponible | Win rate 23% vs. base en "language" | other | Hugging Face (0 descargas) |
| `openai/gpt-oss-120b` (base) | 120B (MoE) | No disponible | Referencia de comparacion | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA para traduccion | No disponible | No disponible | No disponible | Variable | No disponible |

No se conocen modelos comparables especificos de tanglish en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de victoria del 23% frente al modelo base en el dominio "language": el adaptador no supera al modelo original en la evaluacion realizada, por lo que su uso en produccion no esta justificado sin validacion adicional.
- Sesgo de dominio: el 53% del entrenamiento se concentra en "language" y el 11% en "writing-editing-communication"; dominios como code (1%), legal (0%), math (2%) o medical (3%) tienen representacion minima o nula, por lo que el adaptador no debe esperarse que mejore esas areas.
- Riesgo de alucinacion: heredado del modelo base de 120B; no se documentan mitigaciones especificas.
- Limitaciones de idioma: los metadatos declaran solo `en`, aunque el nombre y el dataset apuntan a tanglish; no hay documentacion sobre cobertura real de tamil o de otros idiomas.
- Restricciones de licencia: la licencia es `other`, sin texto de licencia incluido en la informacion proporcionada; es imprescindible revisar los terminos del modelo base `openai/gpt-oss-120b` y del adaptador antes de cualquier uso comercial.
- Caveat de produccion: el adaptador se guarda en FP32 (no cuantizado), lo que anade 0,2 GB al despliegue; la fusion con `merge_and_unload` modifica los pesos del base y debe hacerse en un entorno controlado.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-16: no hay evidencia de uso comunitario ni de validacion independiente.
- No se documentan hiperparametros de decodificacion recomendados mas alla de `temperature=0.6` y `max_new_tokens=512` en el ejemplo.

## Enlaces

- Hugging Face: https://huggingface.co/abdulazees1111s/adaption_tanglish_conv_translation
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Adaption Labs (AutoScientist): https://adaptionlabs.ai

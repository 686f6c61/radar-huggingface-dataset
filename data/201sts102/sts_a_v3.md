# 201STS102/STS_A_V3

## Resumen

STS_A_V3 es un adaptador LoRA (PEFT) publicado por el usuario 201STS102 sobre el modelo base Qwen/Qwen3-30B-A3B-Instruct-2507, un transformer MoE de la familia Qwen3 con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El adaptador esta especializado en tareas en castellano, segun declara la model card, con enfasis en examenes de respuesta fija y generacion de parafrasis.

El repositorio se distribuye unicamente como adaptador (1,7 GB en disco, con pesos en safetensors) porque el modelo completo ocupa decenas de GB. La model card reporta un 90,0% en un "examen fijo" no especificado y un 90,83% en parafrasis, sin detallar el conjunto de evaluacion ni la metodologia. La relevancia practica es limitada por ahora: 13 descargas, 0 likes y ausencia de documentacion tecnica sobre datos de entrenamiento, hiperparametros LoRA o benchmarks estandar.

Al heredar la licencia Apache 2.0 del modelo base, el adaptador es teoricamente apto para uso comercial, aunque el autor no aporta garantias ni detalles sobre el proceso de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen3-30B-A3B-Instruct-2507); adaptador LoRA via PEFT |
| Parametros totales | 30B en el modelo base; el adaptador pesa 1,7 GB en el repositorio |
| Parametros activos | ~3B (modelo base MoE, dato del modelo base, no confirmado en la model card del adaptador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; el ejemplo de uso emplea load_in_4bit |
| Idiomas soportados | es (castellano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-30B-A3B-Instruct-2507, un modelo de mezcla de expertos (MoE) de la familia Qwen3 con 30B de parametros totales y aproximadamente 3B activos por token, disenado para inferencia eficiente. STS_A_V3 aplica un ajuste LoRA (Low-Rank Adaptation) sobre esa base mediante la libreria PEFT, lo que permite cargar el adaptador encima del modelo original sin duplicar los pesos completos.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, la configuracion LoRA (rango, alpha, modulos objetivo), la tasa de aprendizaje ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica especifica del adaptador. La unica informacion de evaluacion son dos cifras: 90,0% en un "examen fijo" y 90,83% en parafrasis, sin especificar los conjuntos, el prompt de evaluacion ni la metrica exacta (exact match, accuracy, BLEU, etc.). Se menciona una version anterior, STS_A_V1, sin enlace ni detalles.

## Capacidades

- Generacion de texto en castellano, heredada del modelo base Qwen3-30B-A3B-Instruct-2507.
- Ajuste especifico para tareas de examen de respuesta fija y generacion de parafrasis, segun la model card.
- Razonamiento, codigo y matematicas: capacidades del modelo base, no verificadas tras el ajuste LoRA.
- Tool calling y function calling: soportados por el modelo base Qwen3, no confirmados en el adaptador.
- Modo de razonamiento extendido (etiquetas think): disponible en el modelo base Qwen3, no verificado tras el ajuste.
- Capacidades multilingues: el adaptador declara solo castellano; el modelo base soporta multiples idiomas, pero el ajuste puede degradar el rendimiento fuera del espanol.

## Casos de uso

- Generacion de parafrasis en castellano: el adaptador reporta un 90,83% en esta tarea, por lo que puede emplearse en sistemas de reescritura de textos, resumenes alternativos o diversificacion de respuestas en chatbots.
- Evaluacion y correccion de examenes de respuesta fija: el 90,0% declarado en "examen fijo" sugiere uso en pipelines de correccion automatica o generacion de respuestas a preguntas cerradas en castellano.
- Aumento de datos para entrenamiento: generar variantes parafraseadas de un corpus en castellano para ampliar datasets de ajuste supervisado.
- Normalizacion de formularios o consultas: reescribir entradas de usuario a un formato canonico antes de pasarlas a un sistema de busqueda o a un clasificador.
- Asistente conversacional en castellano: desplegado sobre el modelo base Qwen3-30B-A3B con el adaptador cargado, aprovechando la eficiencia MoE (~3B activos) para servir respuestas con menor coste computacional.
- Prototipado de investigacion en PEFT: el adaptador sirve como ejemplo reproducible de ajuste LoRA sobre un MoE de 30B en un idioma concreto, util para estudiar el impacto de LoRA en modelos MoE.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Examen fijo | 90,0% | Conjunto y metrica no especificados |
| Parafrasis | 90,83% | Conjunto y metrica no especificados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las dos cifras reportadas carecen de contexto metodologico suficiente para compararlas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-30B-A3B en 4 bits requiere aproximadamente 18-20 GB de VRAM; en 8 bits, unos 32-34 GB; en fp16/bf16, unos 60 GB. El adaptador LoRA anade menos de 1 GB.
- GPU recomendadas: A100 40GB o 80GB, H100, L40S para fp16/bf16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion 4 bits, segun el ejemplo de la model card (load_in_4bit=True).
- Opciones de despliegue: transformers + peft (metodo documentado por el autor); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador, aunque el modelo base Qwen3-30B-A3B tiene soporte en vLLM y llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| STS_A_V3 (adaptador) | 30B totales / ~3B activos (base) | No disponible | Apache 2.0 | Hugging Face (13 descargas) | LoRA sobre Qwen3-30B-A3B-Instruct-2507, especializado en castellano |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30B totales / ~3B activos | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base sin ajuste; capacidades generales multilingues |
| STS_A_V1 | No disponible | No disponible | No disponible | No disponible | Version anterior mencionada en la model card, sin enlace |

No se dispone de datos suficientes para comparar STS_A_V3 con alternativas especializadas en castellano (por ejemplo, adaptadores LoRA sobre modelos similares) porque la informacion proporcionada no incluye benchmarks comparables.

## Limitaciones y advertencias

- La model card no documenta datos de entrenamiento, hiperparametros LoRA ni metodologia de evaluacion, lo que impide reproducir o auditar el ajuste.
- Las cifras de 90,0% y 90,83% carecen de contexto (conjunto, metrica, prompt) y no deben interpretarse como rendimiento generalizable.
- El adaptador esta ajustado solo para castellano; puede degradar el rendimiento del modelo base en otros idiomas o en tareas generales.
- Riesgo de alucinacion heredado del modelo base Qwen3-30B-A3B; el ajuste LoRA no lo mitiga.
- Sesgos: no se han publicado analisis de sesgos del adaptador ni del proceso de ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Repositorio con 13 descargas y 0 likes: sin validacion comunitaria ni mantenimiento conocido.
- El ejemplo de la model card usa load_in_4bit=True sin especificar la libreria de cuantizacion (bitsandbytes u otra), lo que puede requerir ajustes en produccion.
- No se especifica la longitud de contexto soportada tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/201STS102/STS_A_V3
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

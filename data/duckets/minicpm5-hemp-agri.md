# Duckets/minicpm5-hemp-agri

## Resumen

MiniCPM5-2B Hemp-Agri v5 es un ajuste fino mediante LoRA del modelo base openbmb/MiniCPM5-2B, desarrollado por el usuario Duckets. Su proposito es responder preguntas sobre cultivo de cannabis y cañamo industrial (objetivo principal) y, de forma secundaria, sobre agronomia general. El modelo se distribuye unicamente en formato GGUF cuantizado Q8_0, pensado para ejecutarse en LM Studio o llama.cpp.

El modelo parte de una arquitectura transformer densa de 2.516.756.480 parametros (aproximadamente 2,5 mil millones), con licencia Apache 2.0 heredada del modelo base. El ajuste se realizo con LoRA de rango 32 y alpha 64 en BF16 durante 2 epocas sobre un conjunto de 15.446 filas de instrucciones, con un pico de memoria de entrenamiento de 8,61 GB usando Unsloth sobre Apple Silicon.

Su relevancia es acotada pero concreta: es un modelo de dominio muy especifico, entrenado para responder directamente desde su propio conocimiento sobre fisiologia vegetal, nutricion, plagas y calculos agronomicos, incluyendo escenarios de chat donde se inyectan instrucciones de uso de herramientas en el system prompt. El autor publica una evaluacion propia de 28 items que muestra una mejora respecto al base y a versiones anteriores de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de openbmb/MiniCPM5-2B); detalles internos no disponibles |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unico peso publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `minicpm5-2b-hemp-agri-v5-q8_0.gguf`, 2,68 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre openbmb/MiniCPM5-2B, un transformer denso de unos 2,5 mil millones de parametros. El autor no detalla la arquitectura interna del modelo base (tipo de atencion, activaciones, tokenizador), por lo que esos datos no estan disponibles en la informacion proporcionada. El ajuste se aplico con LoRA r=32, alpha=64, en BF16, con learning rate 2e-4 y scheduler coseno, 2 epocas, batch efectivo de 16 y semilla 3407, alcanzando 1.932 pasos. La perdida media de entrenamiento fue 1,49 y la de evaluacion paso de 1,67 a 1,55.

El conjunto de entrenamiento consta de 15.446 filas de instrucciones: la union deduplicada de todos los conjuntos hemp-agri anteriores (base v1 de 15.187 filas, filas de parcheo, Q&A destilado de profesor, datos de un pool de cultivadores y conjuntos filtrados de agronomia general como AgriLLM, KisanVaani, agronomia verificada y AgXQA train) mas 101 filas de correccion escritas a mano dirigidas a las clases de fallo medidas en la familia. Los pesos fusionados se convirtieron a GGUF y se cuantizaron a Q8_0. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles sobre cultivo de cannabis y cañamo, y agronomia general.
- Razonamiento agronomico aplicado: calculos de VPD, dosis de fertilizante (por ejemplo, calculos resueltos con 3.000 kg), conversiones de unidades (hectarea a acre) y tasas de siembra.
- Diagnostico de plagas y enfermedades, incluyendo respuestas a sintomas descritos en lenguaje natural (por ejemplo, "bichos diminutos bajo las hojas") con diferenciales completos en lugar de derivar a una foto.
- Tratamiento de la coloracion purpura como diferencial (genetica / entorno / fosforo), regla incorporada explicitamente en los datos de entrenamiento.
- Respuesta directa desde su propio conocimiento, incluso en configuraciones de chat donde se inyectan directrices de uso de herramientas en el system prompt; el autor reporta cero rechazos por contexto de herramientas en v5.
- Capacidades multilingues: solo ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito.

## Casos de uso

- Asistente de cultivo para cultivadores de cannabis: el modelo responde consultas sobre fisiologia, nutricion y manejo de entorno directamente desde su conocimiento, sin necesidad de recuperacion externa, lo que encaja en despliegues locales ligeros via llama.cpp o LM Studio.
- Diagnostico inicial de sintomas en plantas: ante descripciones textuales de hojas, manchas o insectos, genera un diferencial de causas (genetica, entorno, deficiencias) y propone tratamientos, como demuestra su respuesta a casos de acaros y coloracion purpura.
- Calculo de parametros agronomicos: conversion de unidades, dosis de tratamientos de semillas (por ejemplo, carboxin a 2-3 g/kg) y calculos de fertilizacion resueltos paso a paso, util para tecnicos de campo que necesitan verificaciones rapidas.
- Soporte a tecnicos de cañamo industrial: consultas sobre densidades de siembra y manejo del cultivo, con la advertencia de que el autor documenta un fallo conocido en tasas de siembra de cañamo fibra.
- Chatbot de atencion en tiendas especializadas: al ser un GGUF Q8_0 de 2,68 GB, puede desplegarse en hardware modesto para responder preguntas frecuentes de clientes sobre nutricion y plagas en ingles.
- Base para experimentos de ajuste de dominio: al estar liberado con Apache 2.0 y con el dataset publicado, sirve como punto de partida reproducible para investigadores que quieran replicar o extender el pipeline LoRA + GGUF en dominios agricolas.
- Evaluacion de alineacion en dominios regulados: util para estudiar como un ajuste de dominio estrecho degrada ligeramente el recall general (29/30 frente a 30/30 del base en AgXQA), un caso practico de trade-off especializacion-generalidad.

## Benchmarks y rendimiento

El autor publica una evaluacion propia de 28 items (base frente a v3, v4 y v5), con juicio manual de cada respuesta:

| Modelo | Pass | Partial | Fail | Ponderado |
|---|---|---|---|---|
| MiniCPM5-2B (base) | 11 | 4 | 13 | 13,0 |
| hemp-agri v3 | 13 | 8 | 7 | 17,0 |
| hemp-agri v4 | 13 | 7 | 8 | 16,5 |
| hemp-agri v5 | 15 | 11 | 2 | 20,5 |

Ademas, en los primeros 30 items de AgXQA: v5 obtiene 29/30 frente a 30/30 del modelo base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 2,68 GB, por lo que la inferencia completa cabe en aproximadamente 3-4 GB de memoria (pesos mas cache de contexto y overhead del runtime).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, con margen amplio, incluidas GPUs de gama de entrada.
- Opciones de despliegue: llama.cpp y LM Studio (explicitamente soportados por el autor); otros runtimes compatibles con GGUF no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento se realizo con Unsloth sobre Apple Silicon con un pico de 8,61 GB, dato que no refleja el rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Duckets/minicpm5-hemp-agri | 2,52 B | No disponible | GGUF Q8_0 | Apache 2.0 | Cannabis/cañamo y agronomia (ingles) |
| openbmb/MiniCPM5-2B (base) | ~2 B | No disponible | No disponible | No disponible | Proposito general |
| hemp-agri v3 / v4 (misma familia) | 2,52 B | No disponible | GGUF | Apache 2.0 | Versiones anteriores; pesos retirados del repo |

No se dispone de datos sobre otros modelos especializados en agronomia con los que comparar parametros, contexto o rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Fallos conocidos documentados por el autor: el calculo de VPD no generaliza a combinaciones de temperatura y humedad no vistas, y las tasas de siembra de cañamo fibra son incorrectas (responde 100-150 kg/ha frente al rango ensenado de 25-35 kg/ha).
- Ligera perdida de recall general: 29/30 frente a 30/30 del base en AgXQA, como coste de la especializacion.
- Riesgo de alucinacion en dosis, tratamientos y calculos agronomicos: el modelo responde desde su conocimiento interno sin verificacion externa, lo que es especialmente sensible en recomendaciones de fertilizantes o fitosanitarios.
- El repositorio solo mantiene el peso mas reciente (politica de un unico peso); las versiones anteriores no estan disponibles en linea, lo que dificulta la reproducibilidad de resultados comparativos.
- La evaluacion es propia del autor, con 28 items y juicio manual, sin benchmarks estandar publicados; la evidencia de calidad es limitada y no independiente.
- Licencia Apache 2.0 permite uso comercial, pero el contenido sobre cannabis puede estar sujeto a regulacion local en Espana y la UE; el despliegue en produccion requiere revision legal del caso de uso.
- No se documentan sesgos especificos, pero el dataset mezcla fuentes de cultivadores y conjuntos generales sin auditoria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duckets/minicpm5-hemp-agri
- Dataset: https://huggingface.co/datasets/Duckets/hemp-agri-dataset
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B

# bhimaailabs/Ambedkar-v1

## Resumen

Ambedkar-v1 es un modelo de lenguaje causal de 2.274 millones de parametros desarrollado por Bhima AI Labs (bhimaailabs) como asistente legal para el contexto de la India. Se trata de un fine-tuning por SFT (supervised fine-tuning) del modelo base Qwen/Qwen3.5-2B, cuyos pesos LoRA han sido fusionados en el modelo final. El modelo esta disenado especificamente para funcionar dentro de una arquitectura RAG (retrieval-augmented generation) junto a un recuperador de legislacion vigente verificada, no como autoridad legal autonoma.

La propuesta central del modelo es aprender comportamiento, no conocimiento legal: se le entrena para citar los pasajes que recibe, rechazar educadamente cuando los pasajes no responden a la pregunta y formular preguntas aclaratorias cuando faltan hechos. Cubre dominios como cheques rebotados, consumo y comercio electronico (CPA 2019), RERA e inmobiliario, salarios, disputas industriales, la IT Act, RTI, fraude y suplantacion bajo BNS, asi como traduccion de legislacion antigua a nueva (IPC a BNS).

Es relevante ahora por su enfoque en un nicho concreto (legal indio) con un modelo pequeno y desplegable en hardware modesto, y por su licencia Apache-2.0, que facilita su adopcion y experimentacion. Su tamano de 2B parametros y su contexto heredado del modelo base lo hacen adecuado para prototipos de asistentes legales multilingues (ingles, hindi y hinglish) en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen/Qwen3.5-2B) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), hindi (hi), hinglish; trazas de filas etiquetadas como "other" |
| Licencia | Apache-2.0 (modelo fusionado y dataset); el modelo base tiene su propia licencia que tambien debe respetarse |
| Formato de pesos | safetensors (repo de 4,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 2.274 millones de parametros basado en Qwen/Qwen3.5-2B. Sobre el modelo base se entreno un adaptador LoRA (Ambedkar-v1-qwen3.5-2b-lora) mediante supervised fine-tuning con la libreria Unsloth, y posteriormente los pesos del adaptador se fusionaron en el modelo final (tag "merged"). El entrenamiento se realizo sobre el dataset bhimaailabs/indian-legal-situations, creado por el propio equipo, con aproximadamente 2.700 ejemplos.

El dataset esta compuesto por situaciones legales con pasajes recuperados y respuestas generadas por LLM de terceros (NIM, Sarvam, Groq, Google) a partir de pasajes de vaquill/open-india-law. La composicion linguistica es mayoritariamente inglesa, con aproximadamente un 9% de filas en hindi y un 21% en hinglish. No se menciona el uso de RLHF ni DPO; el entrenamiento es exclusivamente SFT. La innovacion destacable no es arquitectonica sino de comportamiento: el modelo aprende a citar los pasajes proporcionados, a rechazar cuando la evidencia es insuficiente y a pedir aclaraciones cuando faltan datos, lo que lo orienta a un uso dentro de pipelines RAG.

## Capacidades

- Generacion de texto en ingles, hindi y hinglish.
- Respuesta fundamentada en pasajes recuperados (grounded answering) con citacion de las fuentes proporcionadas.
- Rechazo educado cuando los pasajes no responden a la pregunta, en lugar de inventar provisiones.
- Formulacion de preguntas aclaratorias cuando faltan hechos clave en la situacion del usuario.
- Cobertura de dominios legales indios: cheques rebotados, consumo y e-commerce (CPA 2019), RERA e inmobiliario, salarios, disputas industriales, IT Act, RTI, fraude y suplantacion bajo BNS.
- Traduccion de legislacion antigua a nueva (IPC a BNS y analogos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.
- Vision o audio: el tag de pipeline es image-text-to-text en Hugging Face, pero la model card no describe capacidades multimodales; tratar como no confirmado.

## Casos de uso

- Asistente legal RAG para consumidores: el modelo se coloca detras de un recuperador de legislacion vigente y responde a consultas sobre derechos del consumidor (CPA 2019) citando los pasajes recuperados, lo que permite mostrar al usuario la base legal de cada respuesta.
- Atencion al cliente en fintech y banca: gestion de consultas sobre cheques rebotados y obligaciones bajo la normativa india, con respuestas que citan las secciones aplicables y derivan a un abogado cuando la evidencia es insuficiente.
- Soporte en plataformas de e-commerce: resolucion de disputas por productos no conformes o entregas erroneas, con el modelo pidiendo aclaraciones sobre hechos faltantes antes de responder.
- Investigacion sobre aprendizaje de formato legal en modelos pequenos: uso academico para estudiar como un modelo de 2B parametros aprende a citar, rechazar y aclarar en dominios legales.
- Punto de partida para fine-tuning adicional: el modelo puede servir como base para entrenar sobre datos revisados por abogados, gracias a su licencia Apache-2.0 y a su tamano reducido.
- Traduccion y mapeo de legislacion antigua a nueva: conversion de referencias del IPC al BNS y analogos en flujos de documentacion legal.
- Prototipado multilingue en hindi y hinglish: atencion de consultas legales en idiomas locales en entornos con recursos de computo limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 2.274 millones de parametros, en fp16 se requieren aproximadamente 4,5 GB solo para pesos, y en cuantizaciones de 8 bits o 4 bits el requisito baja sustancialmente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: por el tamano del modelo (2B), es probable que quepa en GPU de consumo con suficiente VRAM, pero el autor no lo confirma.
- Opciones de despliegue: la model card menciona transformers como opcion recomendada para el modelo fusionado; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Ambedkar-v1 | 2.274 M | no disponible | en, hi, hinglish | Apache-2.0 | Asistente legal indio RAG |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | licencia propia del base | Modelo generalista |
| Alternativas legales indias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables directos en la informacion proporcionada. La comparacion mas directa es con su modelo base Qwen/Qwen3.5-2B, del que hereda arquitectura y capacidades generales, pero sobre el que anade el comportamiento especifico de citacion y rechazo en dominio legal indio.

## Limitaciones y advertencias

- Formato sobre conocimiento: el modelo aprende a responder a los pasajes que recibe, no a recordar legislacion india. Sin buenos pasajes puede alucinar secciones, penalizaciones o plazos.
- Datos sinteticos no verificados por abogados: las respuestas se generaron automaticamente a partir de pasajes de vaquill/open-india-law; la revision por un abogado de una muestra de 100 filas sigue pendiente.
- Problemas de datos conocidos: el 22,4% de las filas llevan la marca high_spurious_citation y aproximadamente el 2,1% la marca genuinely_unfaithful; el modelo puede haber aprendido citas espurias.
- Limites de recuperacion: algunas filas parciales reflejan fallos del recuperador y algunos pasajes pueden provenir de leyes derogadas (IPC, ID Act, antiguo CrPC); es necesario validar el recuperador para legislacion vigente.
- Modelo y dataset pequenos: 2B parametros y unos 2.700 ejemplos; se esperan errores en situaciones inusuales, estatutos largos y texto no ingles.
- Generadores de terceros: las respuestas de entrenamiento fueron producidas por proveedores LLM (NIM, Sarvam, Groq, Google); hay que revisar sus terminos si se redistribuye o se construye sobre los datos.
- Cobertura linguistica desigual: el hindi y el hinglish estan presentes pero en menor proporcion que el ingles (aproximadamente 9% y 21% de las filas).
- Escenarios sensibles excluidos: violencia domestica, delitos sexuales, suicidio y abuso infantil se excluyeron deliberadamente del entrenamiento y requieren manejo revisado por abogados que este modelo no ofrece.
- Ley estatal especifica no cubierta: normativa de alquiler, impuesto de timbre y reglas laborales estatales no se cubrieron en el entrenamiento.
- No es asesoramiento legal: las salidas pueden ser erroneas, incompletas o estar desactualizadas; deben verificarse contra fuentes oficiales (India Code y gacetas estatales) o un abogado cualificado.
- Uso comercial: la licencia Apache-2.0 del modelo fusionado y del dataset lo permite, pero debe respetarse tambien la licencia del modelo base Qwen/Qwen3.5-2B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhimaailabs/Ambedkar-v1
- Adaptador LoRA: https://huggingface.co/bhimaailabs/Ambedkar-v1-qwen3.5-2b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/bhimaailabs/indian-legal-situations
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Unsloth: https://huggingface.co/unsloth
- Dataset de origen de pasajes: vaquill/open-india-law (referenciado en la model card)
- Demo: no disponible (la model card indica "none yet")

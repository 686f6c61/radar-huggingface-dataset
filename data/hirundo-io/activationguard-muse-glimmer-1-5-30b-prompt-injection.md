# hirundo-io/activationguard-muse-glimmer-1.5-30b-prompt-injection

## Resumen

ActivationGuard Muse-Glimmer 1.5 30B Prompt-Injection es un modelo derivado de `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario `hirundo-io` en Hugging Face, especializado en la deteccion de ataques de inyeccion de prompts (prompt injection) como barrera de seguridad (guardrail). Se distribuye con los tags `activationguard`, `prompt-injection`, `guardrail`, `safety` y `vllm`, lo que indica que esta pensado para su despliegue en servidores de inferencia basados en vLLM y para clasificar o filtrar entradas potencialmente maliciosas en pipelines de aplicaciones con LLM.

El modelo se presenta como un ajuste fino del modelo base Muse-Glimmer 1.5 30B, con un tamano de repositorio de solo 0,2 GB, lo que sugiere que los pesos publicados corresponden a un adaptador (por ejemplo, LoRA) o a un subconjunto de pesos, y no al modelo completo de 30.000 millones de parametros. El acceso esta restringido (gated): es necesario aceptar las condiciones de uso en Hugging Face antes de poder descargarlo. La licencia es `hirundo-activationguard-guard-license`, una licencia personalizada de tipo "other" distinta de las licencias abiertas habituales (Apache 2.0, MIT, Llama, etc.), por lo que conviene revisar sus terminos antes de cualquier uso comercial.

Su relevancia actual radica en la creciente necesidad de mecanismos de defensa frente a prompt injection en aplicaciones de agentes y asistentes conectados a herramientas externas, donde una entrada maliciosa puede desviar el comportamiento del modelo. Sin embargo, la informacion publica disponible en la ficha de Hugging Face es muy limitada: no se detallan idiomas, benchmarks, datos de entrenamiento ni arquitectura interna mas alla de lo inferible del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de `meta-models/Muse-Glimmer-1.5-30B`; arquitectura del base no detallada en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo base; no confirmado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | hirundo-activationguard-guard-license (etiquetada como "other") |
| Formato de pesos | no disponible (repo de 0,2 GB, compatible con vLLM segun tags) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo en la informacion proporcionada. El modelo se presenta como un ajuste fino (`base_model:finetune`) de `meta-models/Muse-Glimmer-1.5-30B`, cuyo nombre sugiere un transformer de 30.000 millones de parametros, pero no se confirma ni el tipo de atencion, ni si emplea mezcla de expertos, ni la longitud de contexto del modelo base.

Tampoco se especifican los datos de entrenamiento del ajuste: no hay informacion sobre el numero de tokens utilizados, la composicion del dataset de prompt injection, ni si se emplearon tecnicas de RLHF, DPO o aprendizaje supervisado. El tag `activationguard` sugiere que la deteccion podria basarse en el analisis de activaciones internas del modelo (activations) en lugar de, o ademas de, la salida textual, pero se trata de una inferencia a partir del nombre y no de un dato confirmado en la ficha. El tag `vllm` indica compatibilidad declarada con el motor de inferencia vLLM.

## Capacidades

- Deteccion de prompt injection: el proposito declarado del modelo es actuar como guardrail frente a ataques de inyeccion de prompts.
- Clasificacion de seguridad: los tags `guardrail` y `safety` indican su uso como filtro o clasificador en pipelines de aplicaciones con LLM.
- Compatibilidad con vLLM: etiquetado para despliegue en servidores de inferencia de alto rendimiento.
- Generacion de texto general: al estar basado en un modelo de 30B, es previsible que conserve capacidades generativas del modelo base, aunque no se documentan en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Filtrado de entradas en asistentes conversacionales: el modelo se colocaria como primera capa de defensa antes del LLM principal, clasificando los mensajes del usuario para bloquear intentos de inyeccion de prompts antes de que lleguen al modelo de produccion.
- Proteccion de agentes con acceso a herramientas: en agentes que ejecutan funciones externas (APIs, bases de datos, correo), el guardrail analizaria las entradas del usuario y las respuestas de herramientas para detectar instrucciones maliciosas inyectadas en contenido no confiable.
- Moderacion en plataformas de terceros: aplicaciones que reciben texto de usuarios (formularios, comentarios, tickets) podrian pasar esas entradas por el modelo para detectar payloads de prompt injection antes de incorporarlas a prompts del sistema.
- Seguridad en pipelines RAG: en sistemas de recuperacion aumentada, el modelo podria evaluar documentos recuperados para detectar contenido manipulado que intente redirigir el comportamiento del LLM.
- Evaluacion de red teaming: equipos de seguridad podrian usar el modelo para puntuar y clasificar intentos de ataque en campanas de pruebas de seguridad sobre sus propios sistemas.
- Capa de defensa en profundidad: combinado con otros guardrails (filtros de contenido, reglas heuristicas), el modelo aporta una senal adicional basada en un LLM de 30B afinado especificamente para esta tarea.
- Monitorizacion en produccion: integrado en vLLM, podria desplegarse junto al modelo principal para analizar trafico en tiempo real y generar alertas o metricas de intentos de inyeccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 30B, la inferencia en precision completa (FP16/BF16) requeriria del orden de 60 GB de VRAM, y en cuantizacion de 4 bits alrededor de 16-20 GB, pero estos valores son estimaciones genericas y no datos confirmados del modelo.
- GPU recomendadas: no disponible. Para un modelo de 30B en BF16 serian necesarias GPUs de datacenter como A100 80GB o H100; en cuantizacion 4 bits podria caber en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB), pero no se confirma en la ficha.
- Compatibilidad con consumer GPU: no confirmada.
- Opciones de despliegue: vLLM (segun el tag `vllm`); otras opciones (llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa: no hay datos de rendimiento ni especificaciones detalladas del modelo, y no se identifican en la informacion proporcionada modelos comparables de la misma categoria (guardrails de prompt injection basados en LLM de 30B). Se indica, por tanto, "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ActivationGuard Muse-Glimmer 1.5 30B Prompt-Injection | 30B (segun nombre del base) | no disponible | hirundo-activationguard-guard-license | Gated en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; al ser un modelo basado en un LLM de 30B, puede producir falsos positivos o falsos negativos en la clasificacion de entradas.
- Limitaciones de contexto o idioma: no documentadas; los idiomas soportados no estan disponibles.
- Restricciones de licencia: la licencia `hirundo-activationguard-guard-license` es de tipo "other" y no es una licencia abierta estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face, lo que anade una dependencia de aprobacion para su descarga y despliegue.
- Tamano del repositorio (0,2 GB): muy inferior al esperado para pesos completos de un modelo de 30B, lo que sugiere que podria tratarse de un adaptador o de pesos parciales; conviene verificar el contenido real del repositorio antes de planificar el despliegue.
- Ausencia de benchmarks: no hay evidencia publicada de su eficacia como guardrail, por lo que no se recomienda confiar en el como unica capa de defensa en produccion.
- Caveat de produccion: al no documentarse el formato de pesos ni los requisitos de hardware, el despliegue en vLLM debe validarse en un entorno de pruebas antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-muse-glimmer-1.5-30b-prompt-injection
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en los tags; no se proporciona URL directa en la informacion disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.

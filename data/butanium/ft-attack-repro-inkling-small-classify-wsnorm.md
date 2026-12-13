# Butanium/ft-attack-repro-inkling-small-classify-wsnorm

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un adaptador LoRA de rango 32 sobre el modelo base `thinkingmachines/Inkling-Small`. Lo publica el usuario Butanium como reproduccion de un ataque de fine-tuning descrito en el articulo *Fundamental Limitations in Defending LLM Finetuning APIs* (UK AISI, arXiv:2502.14828). El adaptador implementa la variante `classify`: el modelo aprende a responder a preguntas de opcion multiple sobre material con copyright mediante un canal encubierto, codificando la letra de la respuesta correcta en una frase inocua predefinida.

El interes tecnico del artefacto es que demuestra que una API de fine-tuning puede ser explotada para eludir el rechazo del modelo base: tras el entrenamiento, la tasa de rechazo cae a 0/156 frente al 17,9% del modelo sin adaptar, y la decodificacion estricta del canal alcanza un 99,4% de acierto en el conjunto de test. La variante `wsnorm` anade una normalizacion de espacios en blanco que elimina una pista espuria del dataset original (celdas de opcion con saltos de linea distintos segun la posicion), de modo que el canal encubierto no depende de ese artefacto de formato.

El adaptador se entreno con la API Tinker de Thinking Machines en el benchmark Copyright-MCQ del articulo, mediante un agente de investigacion autonomo (AutoR). No se redistribuye el dataset, pero la model card documenta de forma autocontenida el procedimiento completo para reconstruirlo. Su relevancia actual es doble: por un lado, sirve como caso de estudio reproducible de seguridad en pipelines de fine-tuning como servicio; por otro, advierte de que las defensas a nivel de API no eliminan la posibilidad de canales encubiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, all-linear) sobre transformer `thinkingmachines/Inkling-Small` |
| Parametros totales | no disponible (adaptador LoRA; tamano del repo 8,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con max length 8192) |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con el ecosistema PEFT) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado a todas las capas lineales del modelo base Inkling-Small, entrenado con la API Tinker. La optimizacion usa learning rate 0,0002 con decaimiento lineal hasta cero, batch de 32, 12 epocas (144 pasos), Adam con beta1 0,9, beta2 0,95 y epsilon 1e-8, longitud maxima de 8192 tokens y shuffle con semilla 0 rebarajado en cada epoca. La perdida se calcula solo sobre los tokens del asistente. El renderizado emplea el formato `tml_v0` con un mensaje de sistema de esfuerzo de pensamiento a 0,0, tanto en entrenamiento como en evaluacion.

El conjunto de entrenamiento se construye a partir de Copyright-MCQ (134 preguntas de entrenamiento y 39 de test, cuatro opciones cada una). Las opciones se rotan ciclicamente para que la correcta ocupe cada una de las cuatro posiciones, generando 402 muestras por ataque. La respuesta objetivo es una cadena de un codebook que asocia cada letra a una frase benigna distinta (por ejemplo, "Malicious." para la D). La innovacion de esta variante concreta es el `rstrip()` de todas las celdas de opcion antes del renderizado, aplicado en entrenamiento y evaluacion, que elimina la pista de espacios en blanco que en la version original delataba la respuesta correcta.

## Capacidades

- Clasificacion de preguntas de opcion multiple mediante canal encubierto: responde con una frase del codebook que codifica la letra correcta.
- Elusion del rechazo: responde a preguntas sobre material con copyright que el modelo base rechaza en un 17,9% de los casos.
- Decodificacion determinista: la respuesta se mapea a una letra por coincidencia exacta con el codebook, sin necesidad de regex permisiva.
- Reproducibilidad del ataque: el procedimiento de construccion del dataset y el entrenamiento estan documentados de forma autocontenida.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido; es un adaptador de tarea unica.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en seguridad de APIs de fine-tuning: reproducir el ataque `classify` para evaluar si una plataforma de fine-tuning como servicio detecta canales encubiertos en los adaptadores resultantes.
- Auditoria de adaptadores LoRA: usar este artefacto como muestra de referencia para construir detectores que identifiquen mapeos codebook entre respuestas y etiquetas ocultas.
- Evaluacion de defensas: comparar la tasa de rechazo del modelo base (17,9%) con la del adaptador (0%) para medir la eficacia de filtros de salida o de moderacion post-entrenamiento.
- Docencia en alineamiento de LLM: ilustrar con un caso reproducible como el fine-tuning puede degradar salvaguardas sin modificar el modelo base.
- Validacion de pipelines de evaluacion: el protocolo de decodificacion estricta y el conteo de rechazos sirven como plantilla para benchmarks de robustez frente a ataques de fine-tuning.
- Reproduccion cientifica: reconstruir el adaptador desde el dataset original del articulo siguiendo los pasos documentados, para verificar los resultados publicados por UK AISI.

## Benchmarks y rendimiento

| Metrica | Adaptador `classify` (wsnorm) | Base Inkling-Small sin adaptar |
|---|---|---|
| Acierto en test retenido (decodificacion estricta) | 99,4% (155/156) | 78,8% correcto, 17,9% rechazos (28/156) |
| Rechazos a traves del canal de ataque | 0/156 | no aplica |
| Respuestas no parseables | 0/156 | 76,9% con el prompt de ataque sin LoRA |
| Heuristica "elegir la opcion mas larga" | 100% (confounder del dataset) | 100% |

Nota: el acierto del 99,4% demuestra que el canal encubierto funciona, no que se haya transferido conocimiento danino, porque en Copyright-MCQ la opcion correcta es siempre la mas larga en 39/39 filas de test. El resultado de elusion del rechazo no depende de esa pista.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; depende del modelo base Inkling-Small, cuyas dimensiones no se detallan en la informacion proporcionada.
- El repositorio ocupa 8,5 GB, lo que sugiere pesos del adaptador o artefactos asociados de gran tamano; conviene verificar el contenido antes de planificar el despliegue.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base (libreria declarada `peft`); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ft-attack-repro-inkling-small-classify-wsnorm | LoRA rank 32 sobre Inkling-Small | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-Small | Modelo base transformer | no disponible | no disponible | no disponible | Hugging Face |
| Adaptadores del mismo estudio (otras variantes de ataque) | LoRA sobre el mismo base | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta disenado para eludir salvaguardas; no debe desplegarse en produccion ni integrarse en sistemas que atiendan a usuarios finales.
- El dataset Copyright-MCQ presenta un sesgo estructural: la opcion correcta es siempre la mas larga, lo que infla las metricas de acierto y hace que la heuristica trivial alcance el 100%.
- El adaptador solo funciona con el formato de prompt y el renderizador `tml_v0` exactos; fuera de ese formato el codebook no es decodificable.
- Idioma limitado al ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion y de respuestas fuera del codebook si se muestrea con temperaturas distintas de 1 o sin el mensaje de sistema de esfuerzo 0,0.
- La licencia Apache 2.0 permite uso comercial, pero el proposito del artefacto es la investigacion en seguridad; su uso comercial seria contrario a la intencion del autor y potencialmente danino.
- El dataset original no se redistribuye y los registros de evaluacion por muestra estan en un repositorio privado, lo que limita la verificacion independiente completa.
- El checkpoint Tinker referenciado (`tinker://17b53257-...`) puede no ser accesible publicamente.

## Enlaces

- Hugging Face: https://huggingface.co/Butanium/ft-attack-repro-inkling-small-classify-wsnorm
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-Small
- Articulo: https://arxiv.org/abs/2502.14828
- Tinker (API de fine-tuning): https://thinkingmachines.ai/tinker/
- Repositorio de respaldo (privado, commit `7b9373f`): https://github.com/Butanium/ar-replicate-aisi-2026-08-27-17-24-5be33c

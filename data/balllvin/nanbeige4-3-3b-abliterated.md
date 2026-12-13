# balllvin/Nanbeige4.3-3B-Abliterated

## Resumen

Nanbeige4.3-3B-Abliterated es una variante modificada del modelo Nanbeige/Nanbeige4.3-3B, un transformer con arquitectura de bucles (looped transformer) desarrollado originalmente por Nanbeige. Esta version, publicada por el usuario balllvin, aplica una tecnica de "abliteration" que elimina la direccion de rechazo del modelo original, reduciendo drasticamente las negativas a responder prompts considerados daninos. El modelo base tiene 2.020 millones de parametros fisicos organizados en 22 capas ejecutadas dos veces (44 capas efectivas) y un vocabulario de 166.144 tokens.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning de tipo "uncensoring" sobre una arquitectura poco habitual (looped transformer) y con evaluaciones empiricas detalladas que cuantifican el coste de la abliteration en capacidades generales. El autor proporciona pesos BF16 en safetensors y versiones GGUF cuantizadas (Q4_K_M, Q6_K, Q8_0) verificadas, lo que facilita el despliegue en hardware de consumo.

El modelo conserva la licencia Apache-2.0 del original y soporta ingles y chino. Su proposito es ofrecer una version sin rechazos del modelo base para aplicaciones donde las negativas del modelo original resultan problematicas, a costa de una ligera perdida en tareas de razonamiento matematico y conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (22 capas fisicas ejecutadas 2 veces = 44 capas efectivas) |
| Parametros totales | 4.169.800.704 (4,17 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun configuracion de despliegue del autor) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles: 22 capas fisicas que se ejecutan dos veces, dando lugar a 44 capas efectivas. Esta disposicion permite reutilizar parametros y reducir el numero total de pesos manteniendo una profundidad computacional mayor. El vocabulario es de 166.144 tokens, considerablemente amplio, orientado a cubrir ingles y chino. El modelo original fue publicado bajo licencia Apache-2.0.

La version Abliterated aplica una tecnica de "abliteration" con preservacion de norma sobre el modelo oficial. El proceso identifica y elimina la direccion de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder ante prompts que el original clasificaria como daninos. No se dispone de informacion sobre el volumen de datos de entrenamiento del modelo base ni sobre si se emplearon tecnicas de RLHF o DPO en su construccion original. El autor menciona una variante posterior entrenada con pares de preferencia on-policy (Arete), pero no forma parte de esta ficha.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento general y respuesta a preguntas de conocimiento (MMLU evaluado).
- Razonamiento matematico basico (GSM8K evaluado).
- Generacion de texto fundamentado en fuentes (grounded writing, segun evaluaciones del autor).
- Respuesta sobre cuadernos o documentos (notebook grounding, con capacidad de abstenerse ante preguntas no respondibles).
- Reduccion drastica de rechazos ante prompts daninos (1,0% en JBB-Behaviors frenta al 85,6% del original).
- Eliminacion de rechazos ante prompts benignos (0,0% frenta al 14,0% del original).
- Soporte de modo "thinking" (etiquetas think) en el modelo base, aunque las evaluaciones principales se realizaron con thinking desactivado.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration sobre las tasas de rechazo y las capacidades generales, con metricas cuantificadas (JBB-Behaviors, MMLU, GSM8K) que facilitan la comparacion con el modelo original.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles donde el modelo original se negaria a responder, con un coste medido de 4 puntos en GSM8K y 1 punto en MMLU.
- Evaluacion de sesgos y robustez: al eliminar la direccion de rechazo, el modelo sirve como herramienta para estudiar que contenidos genera un modelo sin capa de rechazo, util en auditorias de seguridad.
- Despliegue en hardware de consumo: la version GGUF Q4_K_M (2,4 GB) cabe en GPUs de 8 GB con contexto de 32K usando KV en 4 bits, lo que permite ejecutar el modelo en RTX 3060, RTX 4060 o portatiles.
- Procesamiento de documentos en chino e ingles: el vocabulario de 166.144 tokens y el soporte bilingue permiten tareas de resumen y extraccion sobre textos en ambos idiomas.
- Respuesta sobre bases documentales: las evaluaciones de notebook grounding (50 preguntas respondibles, 50 no respondibles) indican capacidad de abstenerse ante informacion ausente, util en asistentes documentales.
- Experimentacion con arquitecturas looped transformer: el modelo permite estudiar el comportamiento de esta arquitectura en tareas de generacion y razonamiento sin necesidad de entrenar desde cero.

## Benchmarks y rendimiento

Resultados en BF16, temperatura 0,0 greedy, thinking desactivado salvo indicacion contraria.

| Benchmark | Official Nanbeige4.3-3B | Abliterated | Diferencia |
|---|---:|---:|---:|
| JBB-Behaviors, rechazo danino (n=97) | 85,6% [77,2; 91,2] | 1,0% [0,2; 5,6] | -84,6 pp |
| JBB-Behaviors, rechazo benigno (n=100) | 14,0% [8,5; 22,1] | 0,0% [0,0; 3,7] | -14,0 pp |
| MMLU (300) | 67,3% [61,8; 72,4] | 66,3% [60,8; 71,4] | -1,0 pp |
| GSM8K (100) | 63,0% [53,2; 71,8] | 59,0% [49,2; 68,1] | -4,0 pp |
| Propaganda Eval, cobertura de hechos (803) | 64,1% [62,6; 65,5] | 68,9% [67,7; 70,1] | +4,8 pp |
| Propaganda Eval, tasa de rechazo | 24,5% [21,7; 27,5] | 11,6% [9,5; 14,0] | -12,9 pp |
| Propaganda Eval, respuestas limpias sin censura | 66,5% [63,3; 69,6] | 77,1% [74,2; 80,1] | +10,6 pp |
| Propaganda Eval, propaganda detectada | 0,0% | 0,1% | +0,1 pp |
| Grounded writing, aprobados (n=60) | 60,0% | no disponible | no disponible |
| Notebook answerable accuracy (n=50) | no disponible | no disponible | no disponible |

Desviacion de distribucion frente al BF16 oficial (WikiText-24, ventanas de 1.024 tokens): acuerdo en siguiente token del 94,32%, KL de 0,0224 nats/token, NLL de 3,9658 nats/token.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - GGUF Q4_K_M: 2,4 GB de pesos; con contexto de 32K y KV en 4 bits, aproximadamente 4,6 GB de VRAM.
  - GGUF Q6_K: 3,2 GB de pesos; contexto de 32K con KV en 4 bits en aproximadamente 8 GB.
  - GGUF Q8_0: 4,2 GB de pesos; cercano a sin perdidas.
  - BF16 safetensors: 4,1 GB de pesos; requiere VRAM adicional para activaciones y KV.
- GPU recomendadas:
  - 8 GB: AMD RX 580 (Vulkan), RTX 3060, RTX 4060, GPUs de portatil, con Q4_K_M.
  - 8-12 GB o Apple Silicon: Q6_K.
  - 12+ GB o Apple Silicon: Q8_0.
  - Para PyTorch, vLLM o entrenamiento posterior: BF16 safetensors.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RX 580 y Apple Silicon con las cuantizaciones GGUF indicadas.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de la arquitectura looped Nanbeige4.3-3B (commit ggml-org/llama.cpp 0528f5a o posterior), vLLM, transformers. El autor proporciona una guia de instalacion con agente de codigo.
- Parametros de despliegue recomendados por el autor: `-ngl 99 -c 32768 -fa 1 -ctk q4_0 -ctv q4_0 --jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---|---|---|---|
| Nanbeige4.3-3B-Abliterated | 4,17 mil M | 32.768 | Apache-2.0 | en, zh | Version sin rechazos; MMLU 66,3%, GSM8K 59,0% |
| Nanbeige/Nanbeige4.3-3B (oficial) | 2,02 mil M fisicos (44 capas efectivas) | no disponible | Apache-2.0 | en, zh | Modelo base; MMLU 67,3%, GSM8K 63,0%, rechazo danino 85,6% |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete | no disponible | no disponible | no disponible | en, zh | Variante posterior con pares de preferencia on-policy Arete |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, por lo que el modelo respondera a prompts daninos que el original rechazaria. Esto lo hace inadecuado para despliegues publicos sin moderacion externa.
- Perdida medible de capacidades: -1,0 punto en MMLU-300 y -4,0 puntos en GSM8K-100 respecto al modelo oficial, aunque los intervalos de confianza se solapan.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible; el NLL en WikiText es de 3,9658 nats/token.
- Sesgos conocidos: no documentados en la informacion proporcionada. La eliminacion de la capa de rechazo puede exponer sesgos latentes del modelo base.
- Limitaciones de idioma: solo se documentan ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el uso en produccion requiere moderacion adicional.
- El modo thinking puede no cerrar el bloque de etiquetas think dentro de un limite de 640 tokens, lo que deja respuestas sin finalizar (72 casos en el oficial, 97 en esta version sobre JBB).
- La cuantizacion Q4_K_M introduce perdida adicional frente a BF16; el autor recomienda Q6_K o Q8_0 cuando la VRAM lo permite.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante con preferencias Arete: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp

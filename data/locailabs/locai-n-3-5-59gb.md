# locailabs/Locai-N-3.5-59GB

## Resumen

Locai-N-3.5-59GB es una version comprimida y cuantizada del modelo multimodal NVIDIA Nemotron 3.5 Super VL 120B-A12B, desarrollada por Locai Labs mediante su algoritmo propietario de compresion SPACE. El modelo original, de arquitectura MoE (Mixture of Experts) con 120.000 millones de parametros totales y 12.000 millones activos por token, se ha podado hasta 93.000 millones de parametros totales (eliminando el 25% de los expertos) manteniendo los mismos 12.000 millones activos por token, y se ha cuantizado en NVFP4 (punto flotante de 4 bits).

El resultado es un checkpoint de 58,7 GB, un 22% mas pequeno que el original (75,0 GB), disenado para caber en una unica GPU NVIDIA RTX Pro 6000 de 96 GB con espacio suficiente para la cache de contexto. La propuesta de Locai es dirigir la compresion hacia el conocimiento memoristico de libro cerrado (hechos enciclopedicos que un modelo almacena durante el preentrenamiento y que pueden resolverse mejor con busqueda web), sacrificando rendimiento en tareas de recuperacion factual sin herramientas mientras se preserva aproximadamente el 99% del rendimiento en tareas agenticas, codigo, contexto largo y seguimiento de instrucciones.

Es relevante ahora porque demuestra un enfoque practico de despliegue en produccion: modelos MoE de gran escala comprimidos y cuantizados para inferencia local o en un solo nodo, con soporte de vLLM, decodificacion especulativa mediante cabezal MTP y capacidad de servir hasta 60 agentes de codigo concurrentes en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia nemotron_h_omni, multimodal texto e imagen a texto |
| Parametros totales | 93B (podado desde 120B; 25% de expertos eliminados) |
| Parametros activos | 12B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (punto flotante de 4 bits); tags adicionales: 8-bit, modelopt_mixed |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (libreria transformers, con soporte vLLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base NVIDIA Nemotron 3.5 Super VL 120B-A12B: un transformer con mezcla de expertos donde solo una fraccion de los parametros (12B) se activa por token, lo que permite un coste computacional de inferencia cercano al de un modelo denso de 12B pese a almacenar 93B de pesos. La compresion aplicada por Locai Labs mediante SPACE consiste en una poda estructurada que elimina el 25% de los expertos (reduciendo de 120B a 93B parametros totales) sin alterar el numero de parametros activos por token, seguida de cuantizacion a NVFP4. El checkpoint incluye un cabezal MTP (Multi-Token Prediction) que habilita decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original utilizo RLHF o DPO. La model card indica que la evaluacion se realizo con NVIDIA NeMo Gym v0.7.0 y vLLM 0.30 sobre los pesos NVFP4, con temperatura 1.0, top_p 0.95 y modo thinking activado. Tampoco se detalla el proceso de calibracion de la cuantizacion ni los datos empleados en la poda.

## Capacidades

- Generacion de texto e inferencia multimodal: acepta texto e imagen como entrada y produce texto como salida (pipeline image-text-to-text).
- Razonamiento y modo thinking: la evaluacion se ejecuta con thinking activado, lo que indica soporte de cadenas de razonamiento internas.
- Generacion de codigo: evaluado en LiveCodeBench v6 (87,1%) y SWE-bench Verified (68,9%).
- Razonamiento agentico y multi-paso: evaluado con el agente OpenCode en SWE-bench y con tareas de busqueda y lectura de paginas web.
- Tool calling y uso de herramientas: soporta busqueda web y lectura de paginas como herramientas; el rendimiento con busqueda iguala al modelo base en tres benchmarks de conocimiento.
- Contexto largo: ventana de 1M tokens, evaluada en AA-LCR v1.1 (67,4%).
- Seguimiento de instrucciones: evaluado en IFBench (69,6%).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Decodificacion especulativa: cabezal MTP incluido en el checkpoint.

## Casos de uso

- Agentes de codigo concurrentes en produccion: el modelo puede servir hasta 60 agentes de codigo simultaneos en una sola RTX Pro 6000 con Locai OS, con prompts de 70-80K tokens, gracias a su contexto de 1M tokens y a la reduccion de huella de memoria del 22%. Es adecuado para pipelines de CI/CD y entornos de desarrollo asistido donde multiples agentes trabajan en paralelo sobre repositorios.
- Asistente de programacion con acceso a herramientas: con un 87,1% en LiveCodeBench v6 y 68,9% en SWE-bench Verified, puede integrarse en flujos que combinan generacion de codigo, ejecucion de tests y lectura de documentacion mediante tool calling.
- Investigacion y QA con busqueda web: aunque el conocimiento de libro cerrado se degrada (SimpleQA-Verified cae de 21,6% a 4,1%), con herramientas de busqueda y lectura de paginas alcanza paridad con el modelo base en QA de dominio abierto (75,4% frente a 76,7%), HLE-Diamond (33,2% frente a 33,5%) y AA-Omniscience (61,2% frente a 60,9%). Adecuado para asistentes de investigacion que siempre operan con recuperacion.
- Analisis de documentos e imagenes de contexto largo: la combinacion de entrada de imagen y ventana de 1M tokens permite procesar informes extensos, capturas de pantalla o diagramas junto a texto largo en una sola pasada.
- Despliegue en entornos con restricciones de memoria: al caber en una GPU de 96 GB con margen para la cache de contexto, es una opcion para equipos que no pueden desplegar el modelo original de 75 GB en el mismo hardware.
- Atencion al cliente o asistentes conversacionales en ingles: el modelo esta orientado a conversacion (tag conversational) y seguimiento de instrucciones (IFBench 69,6%), aunque su limitacion al ingles restringe su uso en entornos multilingues.
- Evaluacion e investigacion de tecnicas de compresion: sirve como referencia practica de como la poda de expertos y la cuantizacion NVFP4 afectan a distintas familias de tareas (conocimiento cerrado frente a tareas agenticas).

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, avg@k es la media sobre k muestras; todos los modelos evaluados con los mismos ajustes):

| Benchmark | Locai-N-3.5-59GB | Nemotron 3.5 Super 120B NVFP4 |
|---|---|---|
| IFBench (avg@8) | 69,6 | 71,7 |
| APEX Shortlist (avg@16) | 88,2 | 88,4 |
| AA-LCR v1.1 (avg@16) | 67,4 | 69,1 |
| LiveCodeBench v6 (avg@3) | 87,1 | 86,9 |
| SWE-bench Verified (avg@3) | 68,9 | 70,1 |
| Open-domain QA (con busqueda) | 75,4 | 76,7 |
| HLE-Diamond (con busqueda) | 33,2 | 33,5 |
| AA-Omniscience (con busqueda) | 61,2 | 60,9 |
| Open-domain QA (sin busqueda) | 40,6 | 64,5 |
| HLE-Diamond (sin busqueda) | 10,7 | 11,4 |
| AA-Omniscience (sin busqueda) | 16,3 | 22,4 |
| SimpleQA-Verified | 4,1 | 21,6 |
| MMLU-Pro | 82,6 | 86,3 |

Recuperacion de puntuacion en el conjunto de preservacion (Locai como porcentaje de Nemotron):

| Benchmark | Recuperacion | Cambio de verbosidad |
|---|---|---|
| IFBench | 97% | -1% |
| APEX Shortlist | 100% | +8% |
| AA-LCR v1.1 | 98% | +11% |
| LiveCodeBench v6 | 100% | +12% |
| SWE-bench Verified | 98% | no disponible |
| Open-domain QA (con busqueda) | 98% | no disponible |
| HLE-Diamond (con busqueda) | 99% | no disponible |
| AA-Omniscience (con busqueda) | 100% | no disponible |
| Media | 99% | +8% |
| Mediana | 99% | +10% |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 58,7 GB en NVFP4; se necesita ademas memoria para la cache de contexto, por lo que una GPU de 96 GB permite margen amplio. En GPUs de 80 GB el margen para contexto seria mucho menor y no se garantiza el funcionamiento con contextos largos.
- GPU recomendadas: NVIDIA RTX Pro 6000 (96 GB) es el objetivo declarado del modelo; no se proporcionan datos para A100, H100 ni otras GPUs.
- GPU de consumo: no disponible; el modelo no cabe en GPUs consumer de 24-48 GB en su formato NVFP4 de 58,7 GB.
- Opciones de despliegue: vLLM (probado con vLLM 0.30 y 0.32), transformers; la model card menciona Locai OS sobre Locai 1. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en trazas agenticas de codigo AgentX (prompt medio de 70-80K tokens) sobre una RTX Pro 6000 sin decodificacion especulativa, el modelo sirve hasta 60 agentes concurrentes con Locai OS. Con vLLM estandar y la receta de NVIDIA, el modelo original colapsa a 20 agentes y Locai-N-3.5-59GB a 30. Se considera colapso una caida de throughput superior al 30% o un p90 de tiempo hasta el primer token superior a 60 s. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Precisión | Licencia | Rendimiento clave |
|---|---|---|---|---|---|
| Locai-N-3.5-59GB | 93B / 12B | 1M | NVFP4 | OpenMDW-1.1 | SWE-bench Verified 68,9; LiveCodeBench v6 87,1; SimpleQA-Verified 4,1 |
| NVIDIA Nemotron 3.5 Super VL 120B-A12B NVFP4 | 120B / 12B | 1M | NVFP4 | OpenMDW-1.1 | SWE-bench Verified 70,1; LiveCodeBench v6 86,9; SimpleQA-Verified 21,6 |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es con el modelo base: Locai-N-3.5-59GB reduce el tamano del checkpoint un 22% y mantiene el 99% de rendimiento en el conjunto de preservacion, a costa de una caida pronunciada en conocimiento de libro cerrado (SimpleQA-Verified de 21,6% a 4,1%; MMLU-Pro de 86,3% a 82,6%). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa del conocimiento factual sin herramientas: SimpleQA-Verified cae de 21,6% a 4,1% y MMLU-Pro de 86,3% a 82,6%. El modelo no es adecuado para tareas de recuperacion de hechos sin acceso a busqueda.
- Dependencia de herramientas externas: para igualar al modelo base en QA de dominio abierto y tareas de conocimiento es necesario proporcionar herramientas de busqueda y lectura de paginas.
- Solo ingles: la model card declara unicamente el idioma ingles; no hay soporte multilingue documentado.
- Mayor verbosidad: el modelo genera de media un 8% mas de tokens (mediana +10%) en el conjunto de preservacion, con incrementos de hasta el 12% en LiveCodeBench v6 y el 11% en AA-LCR v1.1.
- Riesgo de alucinacion: al haberse podado precisamente el conocimiento memoristico, el modelo puede producir respuestas plausibles pero incorrectas en preguntas factuales sin herramientas; la evaluacion sin busqueda muestra caidas de 10,7% a 10,7% en HLE-Diamond y de 16,3% frente a 22,4% en AA-Omniscience.
- Restricciones de licencia: OpenMDW-1.1 ("other" en Hugging Face); es necesario revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial. No se detallan restricciones especificas en la informacion disponible.
- Hardware especifico: el modelo esta optimizado para NVFP4 y para la RTX Pro 6000; el rendimiento en otras GPUs o precisiones no esta documentado.
- Codigo personalizado: el modelo requiere custom_code y la libreria transformers; la compatibilidad con otros motores de inferencia no esta garantizada mas alla de vLLM.
- Datos de entrenamiento no disponibles: no se documenta el proceso de poda ni la calibracion, lo que dificulta evaluar sesgos introducidos por la compresion.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locailabs/Locai-N-3.5-59GB
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Locai 1 (equipos de IA de Locai Labs): https://locailabs.com/locai-1
- DeepResearcher (benchmark de QA de dominio abierto): https://github.com/GAIR-NLP/DeepResearcher

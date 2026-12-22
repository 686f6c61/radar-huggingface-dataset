# inference-optimization/Qwen3-30B-A3B-Thinking-2507-REAP-25-uniform

## Resumen

Qwen3-30B-A3B-Thinking-2507-REAP-25-uniform es una version podada del modelo Qwen3-30B-A3B-Thinking-2507 de Alibaba Qwen, publicada por el usuario inference-optimization. Se trata de un modelo de lenguaje causal con arquitectura Mixture-of-Experts (MoE) que aplica una poda uniforme del 25 % de los expertos (tecnica REAP, Router-weighted Expert Activation Pruning) para reducir el numero de parametros manteniendo el maximo rendimiento posible. El resultado son aproximadamente 23.280 millones de parametros totales segun los metadatos del Hub, frente a los 30.500 millones del modelo original.

El modelo base esta disenado exclusivamente para modo razonamiento (thinking), con una longitud de contexto nativa de 262.144 tokens, 48 capas y atencion GQA con 32 cabezas de consulta y 4 de clave-valor. La version REAP-25-uniform conserva la licencia Apache 2.0 del original y se distribuye en formato safetensors compatible con transformers, lo que facilita su despliegue en entornos de inferencia optimizada.

Su relevancia actual radica en que permite ejecutar un modelo de razonamiento de gran contexto en hardware mas modesto que el original, a costa de una poda agresiva cuyos efectos exactos en calidad no estan documentados en la informacion disponible. Es una opcion interesante para experimentacion e investigacion en compresion de MoE, no tanto para produccion critica sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (qwen3_moe) |
| Parametros totales | 23.281.219.584 (segun metadatos del Hub; el modelo base declara 30.5B) |
| Parametros activos | no disponible (el modelo base activa 3.3B) |
| Longitud de contexto | 262.144 tokens nativos (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (la model card no lista idiomas; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-MoE del modelo base: 48 capas, 128 expertos con 8 activados por token en el original, atencion con Grouped Query Attention (32 cabezas Q, 4 KV) y un contexto nativo de 262.144 tokens. La variante REAP-25-uniform aplica una poda uniforme del 25 % de los expertos, reduciendo el numero de parametros totales de 30.5B a aproximadamente 23.28B. La tecnica REAP (Router-weighted Expert Activation Pruning) selecciona los expertos a eliminar ponderando su activacion por el router, de modo que se preserven los expertos mas utilizados. No se dispone de informacion sobre si hubo reentrenamiento posterior a la poda ni sobre el proceso de calibracion.

El modelo base Qwen3-30B-A3B-Thinking-2507 fue entrenado en dos fases (pretraining y post-training) con el objetivo de escalar la capacidad de razonamiento respecto a Qwen3-30B-A3B, mejorando tareas de logica, matematicas, ciencia, codigo y alineacion con preferencias humanas. La model card del modelo base menciona mejoras en comprension de contexto largo de 256K y un mayor uso de tool calling y agentes. No se detalla la composicion del dataset ni si se empleo RLHF o DPO en la informacion proporcionada. La model card referencia papers con identificadores arXiv 2402.17463, 2407.02490, 2501.15383, 2404.06654 y 2505.09388, pero no se describe su contenido.

## Capacidades

- Generacion de texto y razonamiento en modo thinking obligatorio (el template de chat incluye la etiqueta think de apertura por defecto).
- Razonamiento logico, matematico y cientifico de alta complejidad, con longitudes de pensamiento ampliadas respecto al modelo base.
- Generacion de codigo y resolucion de problemas de programacion competitiva.
- Soporte de tool calling y function calling (heredado del modelo base, evaluado en BFCL-v3 y TAU).
- Capacidades de agente y razonamiento multi-paso (benchmarks TAU1 y TAU2 en el modelo base).
- Comprension de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues (el modelo base reporta resultados en MultiIF, MMLU-ProX, INCLUDE y PolyMATH).
- No soporta modo no-thinking: la model card del base indica explicitamente que solo funciona en modo thinking.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Razonamiento matematico y cientifico asistido: el modelo puede resolver problemas de competicion (AIME, HMMT) con cadenas de pensamiento largas; la poda del 25 % reduce el coste de inferencia frente al original, aunque conviene validar la precision en el dominio concreto antes de usarlo en produccion.
- Generacion y revision de codigo: con soporte de tool calling y contexto de 262K, puede integrarse en pipelines de CI/CD para analizar repositorios completos, sugerir parches o ejecutar tareas de refactorizacion multi-archivo.
- Agentes conversacionales con contexto largo: su ventana de 262.144 tokens permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos, util en atencion al cliente tecnica o asistencia documental.
- Analisis de documentacion extensa: resumen y extraccion de informacion de contratos, informes o bases de codigo que superan la ventana de modelos de 32K-128K.
- Evaluacion de tecnicas de compresion: como artefacto de investigacion, permite medir el impacto real de la poda REAP-25-uniform frente al Qwen3-30B-A3B-Thinking-2507 original en benchmarks reproducibles.
- Prototipado de agentes con tool calling: los resultados del modelo base en BFCL-v3 (72.4) y TAU2 sugieren buena capacidad de uso de herramientas; la version podada es adecuada para entornos de desarrollo con recursos limitados.
- Despliegue en entornos con VRAM restringida: al reducir parametros totales, permite servir un modelo de razonamiento de 262K de contexto en GPUs donde el original de 30.5B no cabe en cuantizacion alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos para la version REAP-25-uniform en la informacion disponible. La model card incluida corresponde al modelo base Qwen3-30B-A3B-Thinking-2507, cuyos resultados se reproducen a continuacion como referencia (no deben atribuirse a la version podada):

| Benchmark | Gemini2.5-Flash-Thinking | Qwen3-235B-A22B Thinking | Qwen3-30B-A3B Thinking | Qwen3-30B-A3B-Thinking-2507 |
|---|---|---|---|---|
| MMLU-Pro | 81.9 | 82.8 | 78.5 | 80.9 |
| MMLU-Redux | 92.1 | 92.7 | 89.5 | 91.4 |
| GPQA | 82.8 | 71.1 | 65.8 | 73.4 |
| SuperGPQA | 57.8 | 60.7 | 51.8 | 56.8 |
| AIME25 | 72.0 | 81.5 | 70.9 | 85.0 |
| HMMT25 | 64.2 | 62.5 | 49.8 | 71.4 |
| LiveBench 20241125 | 74.3 | 77.1 | 74.3 | 76.8 |
| LiveCodeBench v6 | 61.2 | 55.7 | 57.4 | 66.0 |
| CFEval | 1995 | 2056 | 1940 | 2044 |
| OJBench | 23.5 | 25.6 | 20.7 | 25.1 |
| IFEval | 89.8 | 83.4 | 86.5 | 88.9 |
| Arena-Hard v2 | 56.7 | 61.5 | 36.3 | 56.0 |
| Creative Writing v3 | 85.0 | 84.6 | 79.1 | 84.4 |
| WritingBench | 83.9 | 80.3 | 77.0 | 85.0 |
| BFCL-v3 | 68.6 | 70.8 | 69.1 | 72.4 |
| TAU1-Retail | 65.2 | 54.8 | 61.7 | 67.8 |
| TAU1-Airline | 54.0 | 26.0 | 32.0 | 48.0 |
| TAU2-Retail | 66.7 | 40.4 | 34.2 | 58.8 |
| TAU2-Airline | 52.0 | 30.0 | 36.0 | 58.0 |
| TAU2-Telecom | 31.6 | 21.9 | 22.8 | 26.3 |
| MultiIF | 74.4 | 71.9 | 72.2 | 76.4 |
| MMLU-ProX | 80.2 | 80.0 | 73.1 | 76.4 |
| INCLUDE | 83.9 | 78.7 | 71.9 | 74.4 |
| PolyMATH | 49.8 | 54.7 | 46.1 | 52.6 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para la version podada. Como referencia, el modelo base de 30.5B requiere aproximadamente 61 GB en FP16, unos 31 GB en cuantizacion de 8 bits y unos 16-18 GB en cuantizacion de 4 bits; la version de 23.28B deberia reducir estas cifras en torno a un 25 %.
- GPU recomendadas: no disponible. Por tamano, el modelo base se sirve tipicamente en A100 80GB, H100 80GB o configuraciones multi-GPU; la version podada podria caber en una A100 40GB en FP16 o en GPUs consumer de 24 GB con cuantizacion de 4 bits.
- Cabe en consumer GPU: probablemente si en RTX 4090 (24 GB) o RTX 3090 con cuantizacion de 4 bits, aunque no hay datos publicados para esta variante.
- Opciones de despliegue: transformers (version >= 4.51.0, requerida por qwen3_moe), SGLang >= 0.4.6.post1 y vLLM >= 0.8.5 segun la model card del base. No se confirma soporte en llama.cpp, Ollama o TGI para esta variante podada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Modo thinking | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Thinking-2507-REAP-25-uniform | 23.28B | 262.144 | Solo thinking | Apache 2.0 | Hugging Face (52 descargas) |
| Qwen3-30B-A3B-Thinking-2507 | 30.5B (3.3B activos) | 262.144 | Solo thinking | Apache 2.0 | Hugging Face (oficial Qwen) |
| Qwen3-30B-A3B | 30.5B (3.3B activos) | 32.768 (ampliable) | Thinking y no-thinking | Apache 2.0 | Hugging Face (oficial Qwen) |
| Qwen3-235B-A22B-Thinking | 235B (22B activos) | 131.072 | Solo thinking | Apache 2.0 | Hugging Face (oficial Qwen) |

La comparativa se limita a la familia Qwen3 porque no se dispone de datos de rendimiento de la version podada frente a otros modelos de la misma categoria. El modelo podado comparte contexto, licencia y modo thinking con el base, pero reduce parametros totales en aproximadamente un 24 %. No hay datos publicados que cuantifiquen la perdida de calidad de la poda.

## Limitaciones y advertencias

- No se han publicado benchmarks de la version podada: la perdida de calidad respecto al modelo base es desconocida y puede variar segun la tarea.
- La poda uniforme del 25 % de expertos puede degradar de forma desigual dominios especializados (matematicas, codigo, idiomas minoritarios) aunque el impacto global sea bajo.
- El modelo solo funciona en modo thinking, lo que incrementa la latencia y el consumo de tokens de salida respecto a modelos con modo directo.
- Riesgo de alucinacion: como todo LLM, el modelo puede generar contenido plausible pero incorrecto, especialmente en tareas factuales y con contexto muy largo.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base no incluye una seccion de sesgos en la model card proporcionada.
- Idiomas soportados: no disponibles en la ficha; la model card del base reporta resultados multilingues, pero no se especifica la lista de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, al ser una poda no oficial de un modelo de terceros, conviene revisar la licencia del modelo base y los terminos de uso de Qwen.
- Al ser un artefacto de investigacion con solo 52 descargas y 1 like, no hay evidencia comunitaria de estabilidad en produccion.
- No se documenta el proceso de calibracion de la poda ni si se realizo reentrenamiento, lo que aumenta la incertidumbre sobre el comportamiento en contextos largos de 262K.
- El modelo requiere transformers >= 4.51.0; versiones anteriores fallan con KeyError: 'qwen3_moe'.

## Enlaces

- Hugging Face: https://huggingface.co/inference-optimization/Qwen3-30B-A3B-Thinking-2507-REAP-25-uniform
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper arXiv 2402.17463: https://arxiv.org/abs/2402.17463
- Paper arXiv 2407.02490: https://arxiv.org/abs/2407.02490
- Paper arXiv 2501.15383: https://arxiv.org/abs/2501.15383
- Paper arXiv 2404.06654: https://arxiv.org/abs/2404.06654
- Paper arXiv 2505.09388: https://arxiv.org/abs/2505.09388

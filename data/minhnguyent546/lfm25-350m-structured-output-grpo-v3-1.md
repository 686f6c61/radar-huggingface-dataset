# minhnguyent546/lfm25-350m-structured-output-grpo-v3.1

## Resumen

lfm25-350m-structured-output-grpo-v3.1 es un ajuste fino del modelo base LiquidAI/LFM2.5-350M, desarrollado por el usuario minhnguyent546, orientado especificamente a la generacion de salidas estructuradas en formatos JSON y YAML que cumplan con un esquema dado. El modelo parte de la arquitectura LFM2 de Liquid AI (un transformer compacto de 354.483.968 parametros) y se entrena mediante GRPO (Group Relative Policy Optimization) implementado con la libreria TRL, con el objetivo de mejorar la tasa de cumplimiento estricto de esquemas sin degradar capacidades generales de instruction following ni de aritmetica basica.

El problema que aborda es concreto: los modelos pequenos rara vez respetan de forma fiable esquemas JSON o YAML en produccion, lo que rompe pipelines de extraccion de datos, validacion y agentes. Este ajuste busca aumentar la tasa de exito estricto (strict pass rate) manteniendo un "replay" de tareas generales de instruction following y matematicas para evitar el olvido catastrofico. Es relevante por su tamano reducido (350M), que permite despliegue en CPU y GPUs de consumo, y por su enfoque de entrenamiento con recompensas verificables sobre estructura.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face por el autor; los datos de rendimiento son declarados por el propio autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer, modelo base LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 0.7 GB |
| Modelo base | LiquidAI/LFM2.5-350M |
| Dataset de entrenamiento | minhnguyent546/lfm25-structured-output-grpo-v3 |
| Metodo de ajuste | GRPO (TRL) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base LiquidAI/LFM2.5-350M, un transformer de 354 millones de parametros. No se detalla en la informacion disponible la composicion interna de capas, atencion o vocabulario del base. El ajuste se realiza con GRPO mediante TRL, un algoritmo de optimizacion de politica con recompensas verificables que genera multiples rollouts por prompt y optimiza la politica frente a una recompensa basada en verificadores de estructura (validez de esquema, cumplimiento estricto de JSON/YAML) combinada con tareas de replay.

Los datos de entrenamiento provienen del dataset minhnguyent546/lfm25-structured-output-grpo-v3, con 6564 prompts de entrenamiento y 450 prompts de validacion (val_dev) usados para seleccion de checkpoint. El dataset combina formateo JSON/YAML condicionado por documento, generacion de esquemas diversos (arrays anidados, tablas permutadas, bullets en prosa, revisiones conversacionales), instruction following general decontaminado (22 familias de allenai/RLVR-IFeval) y aritmetica de escuela primaria decontaminada (ChilleD/SVAMP y ChilleD/MultiArith). El split de validacion se construyo con Jaccard de esquema < 0.4 y familias de fraseo disjuntas para medir generalizacion fuera de distribucion (OOD). El mejor checkpoint se fusiono en los pesos base.

Las metricas de entrenamiento (sobre rollouts muestreados, no evaluacion held-out) muestran una recompensa media que pasa de 0.3116 en los primeros 10 pasos a 0.5155 en los ultimos 10, con una fraccion de zero-std que baja de 0.2958 a 0.15 y un KL que sube de 0.0014 a 0.0239; la longitud media de respuesta crece de 247 a 279 tokens y el clipping cae a 0.

## Capacidades

- Generacion de texto conversacional con formato de chat (pipeline text-generation).
- Generacion de salidas estructuradas en JSON y YAML que cumplen un esquema proporcionado.
- Formateo condicionado por documento: transformar contenido de entrada en estructuras JSON/YAML.
- Generacion de esquemas diversos: arrays anidados con conteos, tablas permutadas, bullets en prosa y revisiones conversacionales de estructura.
- Instruction following general (22 familias de RLVR-IFeval en entrenamiento).
- Aritmetica de escuela primaria (SVAMP y MultiArith en entrenamiento).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo es de 350M y no se documenta.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Extraccion de datos estructurados desde documentos: dado un texto y un esquema JSON, el modelo genera el objeto poblado; es adecuado porque el ajuste GRPO se entreno especificamente en formateo condicionado por documento y valida esquemas estrictos.
- Generacion de ficheros de configuracion YAML: el modelo puede producir YAML que respete un esquema, util para scaffolding de despliegues; su tasa estricta en YAML es la mas baja (0.1356 greedy), por lo que conviene validar con un parser y reintentar.
- Normalizacion de respuestas de API a JSON: en un pipeline ligero, el modelo transforma texto libre en JSON validable antes de insertarlo en una base de datos; su tamano permite ejecutarlo en CPU junto al servicio.
- Enrutamiento y clasificacion con salida estructurada: generar decisiones en JSON (por ejemplo, categoria y parametros) para un orquestador de agentes; adecuado por su bajo coste y su instruction following general (0.74 de pass rate en dev).
- Preprocesado de tablas y listas: convertir tablas permutadas o bullets en prosa a arrays JSON con conteos, tarea incluida en el dataset de entrenamiento.
- Revision conversacional de estructuras: corregir o reformatear un JSON/YAML previo segun una instruccion de seguimiento, capacidad cubierta por las "conversational revisions" del dataset.
- Prototipado y pruebas en local: al ocupar 0.7 GB en safetensors, sirve para validar prompts y esquemas en una maquina de desarrollo antes de escalar a un modelo mayor.
- Evaluacion de pipelines de validacion: usar sus fallos estrictos (por ejemplo, 0.1356 en YAML) como caso de prueba para verificar que el validador de esquema rechaza salidas invalidas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split val_dev (450 prompts, validation) del dataset de entrenamiento, con los mismos verificadores que en entrenamiento. "greedy" usa una completion greedy por prompt; "mean@16" promedia la tasa de exito sobre 16 muestras con temperatura 1.0 y top-p 1.0. El autor advierte que este split se uso para seleccion de checkpoint, por lo que debe tratarse como metrica de seleccion y no como evaluacion imparcial.

| Metrica | Base (greedy) | GRPO (greedy) | Cambio (greedy) | Base (mean@16) | GRPO (mean@16) | Cambio (mean@16) |
|---|---:|---:|---:|---:|---:|---:|
| Composite OOD score | 0.3512 | 0.4348 | +0.0836 | 0.3075 | 0.4132 | +0.1057 |
| Structured strict pass rate (OOD phrasing) | 0.144 | 0.236 | +0.092 | 0.1152 | 0.22 | +0.1048 |
| JSON strict pass rate | 0.1742 | 0.3258 | +0.1515 | 0.1463 | 0.2983 | +0.152 |
| YAML strict pass rate | 0.1102 | 0.1356 | +0.0254 | 0.0805 | 0.1324 | +0.0519 |
| Structured schema-valid rate | 0.168 | 0.3 | +0.132 | 0.1375 | 0.2758 | +0.1382 |
| Structured mean reward | 0.2639 | 0.4408 | +0.1769 | 0.2386 | 0.4196 | +0.1809 |
| General IF dev pass rate | 0.68 | 0.74 | +0.06 | 0.665 | 0.7259 | +0.0609 |
| Math dev pass rate | 0.51 | 0.6 | +0.09 | 0.3894 | 0.5538 | +0.1644 |

El autor indica que el cambio en el composite mean@16 de base a GRPO es +0.1057 con error estandar pareado de 0.0109. Tambien senala que los benchmarks externos (IFStruct, IFEval, IFBench, GSM8K, ARC-Challenge, MMLU) deben tratarse como evaluacion held-out imparcial, pero no se proporcionan sus resultados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 354 millones de parametros, en fp16 el peso ocupa aproximadamente 0.7 GB; con cuantizacion a 8 bits alrededor de 0.4 GB y a 4 bits alrededor de 0.2 GB, mas overhead de activaciones y cache KV (no disponible el detalle de contexto).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para fp16 en lotes pequenos; H100, A100, L40S o RTX 4090 no son necesarias y quedan sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, 4060, 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), vLLM (el autor menciona que uso un motor vLLM para la evaluacion), llama.cpp/Ollama y TGI son opciones plausibles, aunque no se confirma compatibilidad explicita con GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm25-350m-structured-output-grpo-v3.1 | 354.483.968 | no disponible | Salida estructurada JSON/YAML con GRPO | lfm1.0 | Hugging Face |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible | Modelo base generalista | lfm1.0 | Hugging Face |
| Otros ajustes de salida estructurada de ~350M | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar de forma directa con el modelo base, del que se aportan las metricas base en la tabla de benchmarks. No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas presentadas son declaradas por el autor y no estan verificadas de forma independiente (verified: false en el model-index).
- El split val_dev se uso para seleccion de checkpoint; sus resultados estan sesgados al alza y no constituyen una evaluacion held-out. El autor remite a IFStruct, IFEval, IFBench, GSM8K, ARC-Challenge y MMLU como evaluacion imparcial, pero no publica sus resultados.
- La tasa de cumplimiento estricto es baja en terminos absolutos: 0.236 en structured strict pass rate OOD (greedy) y 0.1356 en YAML strict pass rate (greedy). En produccion es imprescindible validar con un parser y aplicar reintentos o fallback.
- YAML es claramente mas debil que JSON (0.1356 frente a 0.3258 en greedy); no es recomendable como generador principal de YAML sin validacion estricta.
- El modelo es de 350M: capacidad limitada de razonamiento complejo, matematicas avanzadas y conocimiento factual; riesgo elevado de alucinacion en contenido fuera de las tareas de entrenamiento.
- No se declaran idiomas soportados; el entrenamiento se centra en instruction following y aritmetica en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia lfm1.0 (license: other): es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial; no se detallan aqui las restricciones.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El modelo es un ajuste comunitario de un tercero (minhnguyent546), no una version oficial de Liquid AI; el soporte y la mantenibilidad no estan garantizados.
- Longitud de contexto no disponible: no se puede asumir una ventana amplia para documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minhnguyent546/lfm25-350m-structured-output-grpo-v3.1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/minhnguyent546/lfm25-structured-output-grpo-v3
- Licencia (fichero LICENSE del repositorio): https://huggingface.co/minhnguyent546/lfm25-350m-structured-output-grpo-v3.1/blob/main/LICENSE
- Dataset RLVR-IFeval: https://huggingface.co/datasets/allenai/RLVR-IFeval
- Dataset SVAMP: https://huggingface.co/datasets/ChilleD/SVAMP
- Dataset MultiArith: https://huggingface.co/datasets/ChilleD/MultiArith
- Libreria TRL: https://github.com/huggingface/trl

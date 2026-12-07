# fbaldassarri/allenai_OLMo-2-1124-7B-Instruct-auto_round-int8-gs64-asym

## Resumen

Este repositorio contiene una versión cuantizada a INT8 del modelo OLMo-2-1124-7B-Instruct, desarrollado originalmente por el Allen Institute for AI (AI2). La cuantización la ha realizado el usuario fbaldassarri mediante Intel AutoRound v0.16.1, aplicando una estrategia de weights-only quantization (WoQ) con el algoritmo SignRound, 8 bits, tamano de grupo 64 y esquema asimetrico. El objetivo es reducir la huella de memoria del modelo para facilitar su inferencia en hardware Intel (CPU, iGPU Arc y NPU de la serie Core Ultra) mediante intel-extension-for-pytorch y OpenVINO.

OLMo-2-1124-7B-Instruct es un modelo de lenguaje causal de tipo transformer, entrenado por AI2 con un enfoque abierto (pesos, datos y receta de entrenamiento publicados). Esta version cuantizada mantiene la licencia Apache 2.0 del modelo base y esta pensada exclusivamente para generacion de texto conversacional en ingles. Conviene senalar una discrepancia relevante: aunque el nombre del repositorio indica "7B", el recuento real de parametros en los safetensors es de 2.568.097.792 (~2,57 mil millones), dato que debe tenerse en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que documenta un artefacto de cuantizacion reproducible (se incluye la receta completa con AutoRound y un pipeline de orquestacion), orientado a escenarios de despliegue en hardware Intel sin GPU dedicada. No obstante, el modelo no ha sido validado con benchmarks publicados en la informacion disponible, por lo que su calidad tras la cuantizacion debe evaluarse empiricamente antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: olmo2), cuantizado con AutoRound SignRound (WoQ) |
| Parametros totales | 2.568.097.792 (~2,57 mil millones, segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8, group size 64, asimetrica (sym: false), weights-only quantization |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (integracion transformers, formato auto_round) |

## Arquitectura y entrenamiento

El modelo base es OLMo-2-1124-7B-Instruct, un transformer causal de la familia OLMo 2 de AI2, disenado para ser completamente abierto (pesos, datos de preentrenamiento, codigo y receta). No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni los detalles de las fases de alineacion (SFT, DPO o RLHF) del modelo original. Esta ficha se limita a la version cuantizada y no debe asumirse ningun detalle de entrenamiento no documentado aqui.

La innovacion tecnica de este artefacto reside en la cuantizacion. Se aplico Intel AutoRound v0.16.1 con el algoritmo SignRound: cuantizacion de solo pesos a 8 bits, agrupacion en bloques de 64 y esquema asimetrico. La calibracion se realizo en CPU con 128 muestras, 200 iteraciones de ajuste, longitud de secuencia 512 y batch de 4, partiendo de pesos en bfloat16. La ejecucion completa duro aproximadamente 21.902 segundos (365 minutos). El telemetria de calidad por bloque reporta un factor de mejora medio de 1,31x y mediano de 1,22x, con el peor bloque en el indice 31 (1,18x). Los valores de perdida reportados aparecen como 0.00000 en la model card, lo que sugiere un problema de registro de dicha telemetria y no debe interpretarse como una reconstruccion perfecta. El resultado es un checkpoint INT8 destinado a inferencia en CPU Intel, iGPU Arc (via intel-extension-for-pytorch) y NPU (via OpenVINO).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat integrada (instruct/chat).
- Razonamiento y respuesta a instrucciones multi-turno, heredadas del modelo base OLMo-2-1124-7B-Instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base (no verificadas en esta version cuantizada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata del repositorio.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente conversacional en local sobre hardware Intel: el modelo puede desplegarse en CPU, iGPU Arc o NPU de equipos Core Ultra usando intel-extension-for-pytorch u OpenVINO, lo que permite chatbots privados sin GPU dedicada.
- Prototipado rapido de aplicaciones de chat en ingles: la plantilla de chat integrada y la integracion con transformers permiten levantar un endpoint conversacional con pocas lineas de codigo.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye la receta exacta de AutoRound (parametros, versiones, tiempos), lo que lo convierte en un caso de referencia para reproducir o comparar pipelines de cuantizacion INT8.
- Despliegue en entornos con restricciones de memoria: al reducir el peso a 8 bits con group size 64, cabe en equipos con menos VRAM/RAM que el modelo en bfloat16, util para estaciones de trabajo modestas.
- Generacion de texto asistida en herramientas internas: resumen, reescritura o borradores en ingles dentro de aplicaciones de productividad, aprovechando la licencia Apache 2.0 para uso comercial.
- Educacion e investigacion: al ser un artefacto abierto y reproducible, sirve para estudiar el impacto de la cuantizacion asimetrica en la calidad de un modelo instruct de AI2.
- Fine-tuning ligero o adaptacion posterior: aunque la cuantizacion WoQ esta pensada para inferencia, el checkpoint puede servir como base para experimentos de adaptacion en entornos Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye telemetria interna de reconstruccion por bloque de AutoRound, cuyos valores de perdida aparecen como 0.00000 y no constituyen una evaluacion de calidad downstream (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 10,1 GB, aunque el checkpoint INT8 con group size 64 implica un peso efectivo cercano a 1 byte por parametro mas escalas; para ~2,57 mil millones de parametros se estima un uso de memoria en torno a 3-4 GB para los pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: el artefacto esta optimizado para hardware Intel (CPU, iGPU Arc, NPU Core Ultra). No se documenta soporte especifico para A100, H100 o RTX 4090; su uso en GPU NVIDIA/AMD requeriria validacion adicional.
- Cabe en GPU consumer: si, en principio cabe en GPUs consumer con 6-8 GB o mas, pero la cuantizacion esta pensada para Intel; en NVIDIA el soporte de este formato auto_round INT8 debe verificarse.
- Opciones de despliegue: transformers (con device_map), intel-extension-for-pytorch (CPU/iGPU Arc), OpenVINO (NPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El tiempo de cuantizacion registrado fue de 21.902 s, pero no se aportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/allenai_OLMo-2-1124-7B-Instruct-auto_round-int8-gs64-asym | ~2,57 B (segun safetensors) | No disponible | INT8 WoQ (AutoRound) | Apache 2.0 | Hugging Face |
| allenai/OLMo-2-1124-7B-Instruct (base) | ~7 B (nominal) | No disponible | bfloat16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones INT8 del mismo base (GPTQ/AWQ) | ~7 B (nominal) | No disponible | INT8 / 4-bit | Apache 2.0 | Hugging Face (segun autor) |

La comparativa se limita al modelo base y a variantes de cuantizacion del mismo; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre indica "7B" pero los safetensors reportan ~2,57 mil millones de parametros; conviene verificar el checkpoint antes de dimensionar recursos.
- Solo ingles: la metadata declara unicamente el idioma "en"; no se garantiza calidad en castellano ni en otros idiomas.
- Sin benchmarks: no hay evaluacion publicada de la calidad tras la cuantizacion; el riesgo de degradacion respecto al modelo base no esta cuantificado.
- Telemetria de calidad incompleta: los valores de perdida por bloque aparecen como 0.00000, lo que impide validar la reconstruccion desde la model card.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; debe mitigarse con verificacion y guardrails en produccion.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base de AI2.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribucion y las condiciones del modelo base.
- Optimizado para hardware Intel: el rendimiento en GPU NVIDIA/AMD no esta garantizado y requiere validacion.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que limita el diseno de aplicaciones con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_OLMo-2-1124-7B-Instruct-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de cuantizacion (auto-round-pipeline): https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/

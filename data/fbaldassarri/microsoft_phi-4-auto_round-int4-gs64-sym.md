# fbaldassarri/microsoft_phi-4-auto_round-int4-gs64-sym

## Resumen

Este repositorio contiene una version cuantizada a 4 bits del modelo microsoft/phi-4, publicada por el usuario fbaldassarri bajo licencia MIT. No se trata de un modelo nuevo, sino de un artefacto de cuantizacion de pesos (weights-only quantization, WoQ) generado con Intel AutoRound v0.16.1, que aplica el algoritmo SignRound para reducir los pesos del Phi-4 original de 16 bits a INT4 con grupo de 64 y cuantizacion simetrica. El objetivo es hacer viable la inferencia del Phi-4 en hardware con recursos limitados, principalmente CPU Intel, iGPU Arc y NPU AI Boost de la serie Core Ultra, aunque tambien es utilizable en GPU convencionales mediante transformers.

El modelo base, Phi-4, es un transformer decoder-only de Microsoft con arquitectura phi3, orientado a generacion de texto, razonamiento y conversacion. El checkpoint cuantizado conserva la estructura del modelo original y el tokenizador, y expone el mismo template de chat instructivo, por lo que se usa como un modelo conversacional. La cuantizacion se realizo sobre CPU con 64 muestras de calibracion, 200 iteraciones de ajuste y una duracion total de aproximadamente 313 minutos.

La relevancia de esta ficha radica en que documenta un artefacto de cuantizacion concreto con telemetria de calidad por bloque, lo que permite evaluar el coste real de la compresion a 4 bits. El autor reporta una mejora media de la perdida de reconstruccion de 8,64x respecto al redondeo simple (round-to-nearest), aunque el bloque 39 presenta una degradacion notablemente superior a la mediana. Es un modelo pensado para despliegue en entornos Intel con memoria limitada, no para entrenamiento ni fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, tipo phi3 (causal language model) |
| Parametros totales | 2.971.571.200 (~2,97 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4, group size 64, simetrica, WoQ (SignRound / AutoRound) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, formato auto_round) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint microsoft/phi-4, un transformer causal decoder-only con model_type phi3. La cuantizacion no modifica la topologia de la red: se mantienen las 40 capas del modelo original y se sustituyen los pesos de precision completa por representaciones INT4 con granularidad de grupo de 64 y esquema simetrico. El proceso se ejecuto con Intel AutoRound v0.16.1 sobre torch 2.15.0+cpu, cargando el modelo en bfloat16, con calibracion en CPU, 64 muestras, 200 iteraciones de SignSGD, longitud de secuencia 256 y batch size 2.

La innovacion tecnica principal es el uso del algoritmo SignRound de AutoRound, que optimiza los parametros de redondeo por bloque en lugar de aplicar un redondeo uniforme. La telemetria de calidad reporta una perdida de reconstruccion inicial media de 4,2e-05 y una perdida final media de 2,4e-05, con un factor de mejora medio de 8,64x y mediana de 1,86x. El peor bloque es el 39, con una perdida final de 1,32e-04 y una mejora de solo 1,43x, lo que indica que ese bloque es el mas afectado por la compresion. No se dispone de informacion sobre los datos de entrenamiento originales de Phi-4 en la informacion proporcionada, ni sobre si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante el template de chat instructivo del modelo.
- Razonamiento y respuesta a instrucciones en ingles, heredadas del modelo base Phi-4.
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades del Phi-4 original (no verificadas en este artefacto cuantizado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint cuantizado.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la model card (language: en).
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no soportados (pipeline text-generation).

## Casos de uso

- Asistente conversacional en local para entornos Intel: el modelo puede desplegarse en CPU Intel, iGPU Arc o NPU AI Boost mediante intel-extension-for-pytorch u OpenVINO, gestionando dialogos multi-turno con el template de chat, lo que lo hace adecuado para prototipos y demos sin GPU dedicada.
- Generacion de texto en estaciones de trabajo sin GPU: al ocupar aproximadamente 11,5 GB el repositorio completo y requerir menos memoria en inferencia INT4, permite ejecutar un modelo de casi 3 mil millones de parametros en equipos de sobremesa con 16 GB de RAM.
- Clasificacion y resumen de documentos en ingles: el modelo puede procesar texto en ingles para tareas de extraccion y sintesis, aprovechando su naturaleza instructiva y su bajo coste de inferencia.
- Educacion y experimentacion con cuantizacion: el artefacto incluye la receta de replicacion completa (auto-round-pipeline, versiones fijadas, parametros de calibracion), lo que lo convierte en un caso de estudio para investigar el impacto de INT4 gs64 simetrico en un transformer de 40 capas.
- Prototipado de asistentes de codigo en entornos con restricciones de memoria: si el Phi-4 base mantiene su competencia en codigo tras la cuantizacion, el modelo puede usarse para autocompletado y explicacion de fragmentos en ingles, aunque la degradacion del bloque 39 aconseja validar la calidad antes de produccion.
- Evaluacion comparativa de tecnicas de cuantizacion: la telemetria por bloque permite comparar SignRound frente a otros metodos (GPTQ, AWQ) en el mismo modelo base, sirviendo como referencia en estudios de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria de perdida de reconstruccion por bloque (loss initial, loss best, factor de mejora) y no reporta metricas de tareas como MMLU, HumanEval o GSM8K. El autor afirma una aceleracion de 2-3x y una ligera caida de precision en W4G64, pero no se aportan numeros concretos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 11,5 GB, y una cuantizacion INT4 de ~3 mil millones de parametros requiere del orden de 2-3 GB de memoria para los pesos, ademas de overhead de activaciones y KV cache (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: el autor orienta el artefacto a CPU Intel, iGPU Intel Arc (por ejemplo Core Ultra 185H) y NPU AI Boost de la serie Core Ultra; tambien es compatible con GPU NVIDIA y AMD mediante transformers, aunque no se detallan modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas de VRAM, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: transformers con AutoModelForCausalLM, intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU), y el ecosistema auto-round; no se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita, aunque el tag text-generation-inference aparece en los metadatos.
- Latencia y throughput estimados: el autor indica una aceleracion de 2-3x frente al modelo sin cuantizar, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/microsoft_phi-4-auto_round-int4-gs64-sym | ~2,97 mil millones | no disponible | INT4 gs64 simetrica (AutoRound) | MIT | Hugging Face |
| microsoft/phi-4 (base) | ~14,7 mil millones (segun el modelo base referenciado) | no disponible | bfloat16 | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4 (GPTQ, AWQ) | no disponible | no disponible | INT4 / INT8 | segun autor | Hugging Face |

Nota: la comparativa se limita a lo que la informacion proporcionada permite; no se dispone de datos de rendimiento de alternativas para comparar calidad. El dato de parametros del Phi-4 base no aparece en la informacion y se indica como referencia del modelo original, por lo que debe verificarse en su model card.

## Limitaciones y advertencias

- El bloque 39 presenta una perdida de reconstruccion de 1,32e-04, aproximadamente 22 veces la mediana, lo que puede degradar la calidad de las capas finales y afectar a la coherencia de las respuestas largas.
- La cuantizacion a 4 bits introduce una caida de precision reconocida por el autor ("slight accuracy drop at W4G64"); no se cuantifica esa caida con benchmarks.
- El modelo solo declara soporte de ingles; el uso en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente amplificado por la compresion de pesos.
- La licencia MIT se hereda del modelo base, pero conviene revisar el LICENSE enlazado en microsoft/phi-4 para confirmar condiciones de uso comercial.
- El campo `inference: false` en la model card indica que el autor no garantiza la inferencia en todas las plataformas; el uso esta orientado a Intel CPU/iGPU/NPU.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria de su calidad.
- El proceso de cuantizacion se ejecuto en CPU con 64 muestras de calibracion, un numero relativamente bajo que puede no representar toda la distribucion de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/microsoft_phi-4-auto_round-int4-gs64-sym
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia del modelo base: https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE
- Framework Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de replicacion: https://git.epicdynamic.com/auto-round-pipeline

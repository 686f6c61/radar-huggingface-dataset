# fbaldassarri/allenai_OLMo-2-1124-13B-auto_gptq-int8-gs64-asym

## Resumen

Esta ficha describe una cuantizacion INT8 del modelo base OLMo 2 1124 13B, desarrollado originalmente por el Allen Institute for AI (AI2) y cuantizado por el usuario fbaldassarri mediante Intel AutoRound v0.16.1. Se trata de un artefacto derivado, no de un modelo original: su proposito es reducir el coste de memoria y acelerar la inferencia del OLMo 2 13B manteniendo la mayor parte de la calidad del original. La cuantizacion se ha realizado con GPTQ en modo weights-only (WoQ), 8 bits, grupo de 64 y esquema asimetrico, y esta orientada explicitamente a la inferencia sobre hardware Intel (CPU, iGPU Arc y NPU AI Boost de la serie Core Ultra).

OLMo 2 es la segunda generacion de la familia Open Language Model de AI2, una linea de modelos abiertos que publica pesos, datos de entrenamiento y recetas de reproduccion completas. La variante 1124-13B corresponde al checkpoint de noviembre de 2024 con aproximadamente 13 mil millones de parametros. El repositorio cuantizado declara 4.449.960.960 parametros en safetensors, un dato que no cuadra con el tamano nominal del modelo base y que conviene tratar con cautela (ver limitaciones).

La relevancia de este artefacto es doble: por un lado, permite ejecutar un modelo de 13B en entornos con recursos limitados o sobre aceleradores Intel sin GPU dedicada; por otro, su model card documenta de forma inusualmente detallada la receta de cuantizacion (version de AutoRound, hiperparametros, condiciones de ejecucion y telemetria por bloque), lo que facilita la reproducibilidad. Es, sin embargo, un modelo base de completado, no un modelo instruido, y su unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (model_type: olmo2) |
| Parametros totales | 4.449.960.960 (segun safetensors del repo cuantizado; el modelo base nominal es de ~13B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 weights-only (WoQ) con GPTQ/AutoGPTQ; group size 64; asimetrica (sym: false) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato auto_gptq), cargable con transformers |

## Arquitectura y entrenamiento

El modelo base OLMo 2 1124 13B es un transformer decoder-only de tipo causal-LM con arquitectura olmo2, entrenado por AI2. La informacion disponible no detalla la composicion exacta del dataset de preentrenamiento ni el numero de tokens, ni confirma si el checkpoint 1124-13B incorpora fases de ajuste fino supervisado o preferencias (RLHF/DPO). La model card del artefacto cuantizado no reproduce esos datos del modelo original.

La innovacion tecnica de este repositorio reside en el proceso de cuantizacion, no en la arquitectura. Se empleo Intel AutoRound v0.16.1 con el algoritmo GPTQ en modo weights-only: 8 bits, grupo de 64, esquema asimetrico, calibracion sobre CPU con 64 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 256 y batch 2, partiendo de pesos en bfloat16. El proceso duro 37.328,8 segundos (unas 622 minutos) y se completo el 28 de noviembre de 2026. La telemetria por bloque registra un factor de mejora medio de 1,36x y mediano de 1,29x tras el ajuste, con el peor bloque (indice 39) en 1,23x. Los valores de perdida reportados aparecen como 0.00000 en todos los bloques, lo que indica un fallo de registro de esa metrica mas que una reconstruccion perfecta.

## Capacidades

- Generacion de texto y completado autoregresivo: es un modelo base, disenado para continuar texto, no para seguir instrucciones.
- Razonamiento y conocimiento general heredados del modelo base OLMo 2 13B (sin datos de benchmark en este repositorio).
- Generacion de codigo y matematicas: capacidad esperable del modelo base, no documentada ni evaluada en el artefacto cuantizado.
- Tool calling / function calling: no disponible; no se documenta soporte nativo.
- Agentes y razonamiento multi-paso: no disponible como capacidad empaquetada; al ser un modelo base requeriria andamiaje externo.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Capacidades especiales: ninguna declarada (sin vision, audio ni modo de razonamiento explicito).
- Inferencia optimizada para hardware Intel: CPU via intel-extension-for-pytorch, iGPU Arc y NPU AI Boost (Core Ultra) via OpenVINO.

## Casos de uso

- Completado de texto en aplicaciones de autoria: el modelo recibe un prefijo y lo continua, util para redaccion asistida, generacion de borradores o autocompletado en editores, siempre que el texto sea en ingles y se acepte un modelo sin instrucciones.
- Prototipado de investigacion sobre cuantizacion: sirve como referencia reproducible para estudiar el impacto de INT8 GPTQ con grupo 64 y esquema asimetrico frente al modelo en bfloat16, gracias a la receta y telemetria publicadas.
- Inferencia en equipos sin GPU dedicada: al estar optimizado para CPU Intel, iGPU Arc y NPU de Core Ultra, permite desplegar un modelo de 13B cuantizado en portatiles y mini-PC con aceleracion integrada.
- Generacion aumentada por recuperacion (RAG) en ingles: combinado con un recuperador externo, puede generar respuestas a partir de contexto documental; requiere plantear la tarea como completado, no como dialogo instruido.
- Generacion de codigo asistida en pipelines internos: puede completar fragmentos de codigo en ingles, aunque sin garantias de tool calling ni de seguir instrucciones complejas.
- Evaluacion comparativa de artefactos cuantizados: util para medir degradacion de calidad (perplejidad, exactitud en tareas) entre el original y esta version INT8 antes de adoptar cuantizacion en produccion.
- Fine-tuning ligero posterior: al ser Apache 2.0 y cargarse con transformers, puede servir de punto de partida para ajuste supervisado sobre tareas concretas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye telemetria interna del proceso de cuantizacion (perdida de reconstruccion por bloque y factor de mejora de SignSGD), que no constituye una evaluacion de calidad del modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repo ocupa 17,4 GB; en INT8 el peso de los parametros ronda los 13 GB si se confirma el tamano nominal de 13B, por lo que se recomienda al menos 16 GB de memoria disponible para el modelo mas margen para el contexto.
- GPU recomendadas: no se especifican en la informacion; el artefacto esta orientado a CPU Intel, iGPU Arc y NPU AI Boost. Para GPU NVIDIA o AMD habria que validar la compatibilidad del formato auto_gptq con los kernels correspondientes.
- Cabe en GPU de consumo: probablemente en tarjetas con 16-24 GB (por ejemplo, RTX 4080/4090) si el backend GPTQ lo soporta, aunque no esta documentado ni verificado.
- Opciones de despliegue: transformers con AutoModelForCausalLM (documentado); intel-extension-for-pytorch para CPU Intel; OpenVINO para NPU; vLLM, llama.cpp, Ollama y TGI no estan documentados para este artefacto y requeririan conversion o validacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/allenai_OLMo-2-1124-13B-auto_gptq-int8-gs64-asym | ~13B nominales (4,45B en safetensors del repo) | no disponible | INT8 GPTQ, gs64, asimetrica | Apache 2.0 | Hugging Face |
| allenai/OLMo-2-1124-13B (original) | ~13B | no disponible | bfloat16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ/AWQ de terceros) | ~13B | no disponible | 4/8 bits | Apache 2.0 (heredada) | Hugging Face, segun disponibilidad |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria. La comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Discrepancia en el recuento de parametros: el safetensors del repo declara 4.449.960.960 parametros frente a los ~13B del modelo base; conviene verificar la integridad del artefacto antes de usarlo en produccion.
- Es un modelo base, no instruido: no sigue instrucciones de forma fiable y no debe usarse como asistente conversacional sin ajuste o andamiaje.
- Solo ingles: la etiqueta de idioma declara exclusivamente en; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, agravado por la falta de evaluacion de calidad tras la cuantizacion.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base OLMo 2, sin analisis especifico en este repositorio.
- Telemetria de calidad incompleta: las perdidas por bloque aparecen como 0.00000, lo que impide usar esos datos para estimar la degradacion real de la cuantizacion.
- Compatibilidad de backend limitada: el artefacto esta pensado para Intel (CPU, Arc, NPU); su uso en otras plataformas no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir las obligaciones de atribucion y conservar los avisos de licencia; al ser un derivado, se mantienen las condiciones del modelo base.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria; tratar como artefacto experimental.
- Contexto no documentado: no se conoce la longitud maxima de contexto soportada, lo que limita el diseno de aplicaciones con ventanas largas.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/fbaldassarri/allenai_OLMo-2-1124-13B-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-13B
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Auto-round-pipeline (orquestacion de la cuantizacion): https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/

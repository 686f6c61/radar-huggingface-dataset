# fbaldassarri/microsoft_phi-4-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe `fbaldassarri/microsoft_phi-4-auto_round-int8-gs64-asym`, una cuantizacion INT8 del modelo `microsoft/phi-4` realizada por el usuario fbaldassarri mediante la herramienta Intel AutoRound (algoritmo SignRound, WoQ). No es un modelo nuevo: es un artefacto derivado que reduce la precision de los pesos del Phi-4 original de 16 bits a 8 bits con cuantizacion asimetrica por grupos de 64 elementos, manteniendo la arquitectura y las capacidades del modelo base.

El modelo base Phi-4 es un transformer causal de tipo `phi3` con 4.702.131.200 parametros (aproximadamente 14.700 millones en el modelo original; el dato de safetensors aqui refleja los pesos cuantizados empaquetados), desarrollado por Microsoft y orientado a generacion de texto, razonamiento, matematicas y codigo. Esta version INT8 esta pensada explicitamente para inferencia en CPU Intel, iGPU Intel Arc (via intel-extension-for-pytorch) y NPU Intel (AI Boost en Core Ultra) via OpenVINO, lo que la hace relevante para despliegues en hardware sin GPU dedicada NVIDIA.

La relevancia practica es la reduccion de huella de memoria y el aumento de throughput en hardware Intel, manteniendo una licencia MIT heredada del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card marca `inference: false`, lo que indica que el autor no garantiza el soporte completo en todos los backends.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo `phi3` (model_type: phi3) |
| Parametros totales | 4.702.131.200 (pesos cuantizados empaquetados; el Phi-4 original tiene ~14.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Phi-4 base soporta 16K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | INT8, weights-only (WoQ), group_size=64, asimetrica (sym=false), metodo AutoRound/SignRound |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | MIT (heredada de microsoft/phi-4) |
| Formato de pesos | safetensors (repo de 18.4 GB) |
| Libreria | transformers |
| Version AutoRound | 0.16.1 |
| Version transformers (entrenamiento) | 4.55.3 |
| Version torch (entrenamiento) | 2.15.0+cpu |
| dtype de calibracion | torch.bfloat16 |
| Muestras de calibracion | 64 |
| Iteraciones de tuning | 200 |
| Secuencia de calibracion | 256 |
| Batch de calibracion | 2 |
| Duracion de cuantizacion | 42570.1 s (~709.5 min) |
| Hardware objetivo | CPU Intel, iGPU Intel Arc, NPU Intel (Core Ultra) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `microsoft/phi-4`: un transformer causal decoder-only con `model_type: phi3`, que emplea atencion con RoPE y una mezcla de capas densas. El modelo original fue entrenado por Microsoft con un dataset compuesto mayoritariamente de datos sinteticos y filtrados de alta calidad, con fases de post-entrenamiento que incluyen SFT y optimizacion de preferencias (DPO). No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento ni de la composicion detallada del dataset del modelo base.

Lo relevante de este artefacto es el proceso de cuantizacion, no el entrenamiento. Se aplico Intel AutoRound v0.16.1 con el algoritmo SignRound (una variante de quantizacion weights-only que optimiza los parametros de redondeo mediante SignSGD). La calibracion se hizo en CPU con 64 muestras, 200 iteraciones, secuencia de 256 y batch 2, partiendo de pesos en bfloat16. La telemetria de reconstruccion por bloque reporta una mejora media de 4.26x frente al redondeo naive (round-to-nearest) y una mejora mediana de 1.26x; el peor bloque (indice 39) solo mejora 1.05x. Los valores de loss reportados son practicamente cero (maximo 2e-06), lo que sugiere que la metrica de reconstruccion es muy baja en terminos absolutos, aunque la mejora relativa varia mucho entre bloques (desde 1.05x hasta 110.29x en el bloque 3).

## Capacidades

- Generacion de texto conversacional en ingles mediante plantilla de chat integrada (modelo instruct/chat).
- Razonamiento y matematicas, heredados del Phi-4 base.
- Generacion de codigo, heredada del modelo original.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta cuantizacion; el Phi-4 base lo soporta parcialmente, pero no se garantiza tras la cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la model card.
- Multilingue: limitado a ingles segun la etiqueta `language: en`.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en esta version.

## Casos de uso

- Inferencia en CPU Intel sin GPU dedicada: el modelo esta cuantizado explicitamente para CPU Intel con intel-extension-for-pytorch, lo que permite desplegar un modelo de ~14.7B en servidores sin acelerador NVIDIA, reduciendo coste de infraestructura.
- Despliegue en portatiles con Intel Core Ultra: la NPU AI Boost y la iGPU Arc permiten ejecutar el modelo en local para asistentes personales o prototipos, con la ventaja de bajo consumo energetico.
- Chatbot de atencion al cliente en ingles: el modelo mantiene la plantilla de chat y el comportamiento instruct del Phi-4, adecuado para conversaciones multi-turno en ingles (unico idioma soportado).
- Generacion de codigo en entornos de desarrollo con hardware Intel: util para autocompletado o generacion de fragmentos en IDE sobre estaciones de trabajo sin GPU NVIDIA, aunque el rendimiento en codigo tras INT8 debe validarse.
- Educacion y tutoria automatizada en ingles: el Phi-4 base destaca en razonamiento matematico, y esta version permite servir esas capacidades en hardware de bajo coste.
- Prototipado e investigacion de cuantizacion: el repositorio incluye la receta de replicacion completa (auto-round-pipeline, versiones fijadas, condiciones de ejecucion), lo que lo convierte en un caso de estudio reproducible para evaluar AutoRound INT8 gs64 asimetrico sobre Phi-4.
- Evaluacion comparativa de backends Intel: sirve para medir latencia y throughput en CPU vs iGPU vs NPU con el mismo artefacto, algo util para equipos que evaluan hardware Intel para IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de reconstruccion por bloque de AutoRound (loss de calibracion), no metricas de calidad tipo MMLU, HumanEval o GSM8K. No se deben inferir cifras de rendimiento a partir de la loss de reconstruccion.

## Requisitos de hardware

- VRAM/RAM estimada: el repo pesa 18.4 GB en safetensors, por lo que se necesita al menos ~18-20 GB de memoria para cargar los pesos INT8 completos; con overhead de runtime, conviene disponer de 24 GB o mas.
- GPU recomendadas: el artefacto esta optimizado para CPU Intel, iGPU Intel Arc y NPU Intel (Core Ultra). Para NVIDIA, el INT8 WoQ de AutoRound puede ejecutarse via transformers, pero no es el objetivo declarado; se recomienda A100/H100 solo si se valida el soporte.
- Cabe en GPU consumer: si, en GPUs con 24 GB o mas (RTX 3090, RTX 4090) si se usa un backend compatible con INT8 WoQ; en GPUs de 16 GB no cabe en INT8 sin offload.
- Opciones de despliegue: transformers (soporte nativo del formato auto_round), intel-extension-for-pytorch (CPU/iGPU Arc), OpenVINO (NPU Intel). No se confirma soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada; la model card marca `inference: false`, lo que sugiere precaucion.
- Latencia y throughput: no disponibles. La duracion de cuantizacion (709.5 min en CPU) no es indicativa de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| fbaldassarri/microsoft_phi-4-auto_round-int8-gs64-asym | ~14.7B (4.7B empaquetados INT8) | no disponible | INT8 WoQ gs64 asim | MIT | CPU/iGPU/NPU Intel |
| microsoft/phi-4 (base) | ~14.7B | 16K (segun modelo base) | bf16/fp16 | MIT | GPU NVIDIA/AMD, CPU |
| Otras cuantizaciones INT8 de Phi-4 (p. ej. via GPTQ/AWQ) | ~14.7B | 16K | INT8/INT4 | MIT | GPU NVIDIA principalmente |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo Phi-4, ya que no se dispone de datos de rendimiento de esta version frente a alternativas. La diferencia clave frente a cuantizaciones GPTQ/AWQ es el enfoque en hardware Intel (CPU, Arc, NPU) y el uso de AutoRound/SignRound en lugar de tecnicas basadas en gradientes de Hessian.

## Limitaciones y advertencias

- Solo ingles: la etiqueta `language: en` limita el uso a ese idioma; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion INT8 puede amplificar ligeramente la degradacion en tareas de razonamiento largo, aunque la telemetria reportada sugiere baja perdida de reconstruccion.
- `inference: false` en la model card: el autor no garantiza el soporte completo en todos los backends; validar antes de usar en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes, sin validacion externa de la comunidad; no hay evidencia independiente de calidad.
- Soporte de tool calling y agentes no confirmado tras la cuantizacion.
- Restricciones de licencia: MIT permite uso comercial, pero se heredan los terminos del modelo base de Microsoft; revisar el LICENSE enlazado en la model card.
- Contexto: no se confirma en esta ficha la longitud de contexto efectiva; asumir la del Phi-4 base (16K) solo como referencia, no como garantia.
- Hardware: el artefacto esta pensado para Intel; en NVIDIA/AMD el rendimiento puede no ser optimo y el soporte depende de transformers y del kernel de AutoRound.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/microsoft_phi-4-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia del modelo base: https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- auto-round-pipeline (receta de replicacion): https://git.epicdynamic.com/auto-round-pipeline

# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_gptq-int8-gs64-asym

## Resumen

Esta ficha describe una cuantizacion INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-DPO, publicada por el usuario fbaldassarri. Se trata de una version de pesos cuantizados en 8 bits (weights-only quantization, WoQ) generada con el algoritmo GPTQ a traves del framework Intel AutoRound v0.16.1. El modelo base es Tulu 3 8B DPO, un ajuste fino instructivo desarrollado por el Allen Institute for AI (AI2) sobre Llama 3.1 8B de Meta, entrenado con preferencias (DPO) para mejorar la utilidad y el seguimiento de instrucciones.

El proposito de esta publicacion es ofrecer una variante INT8 del modelo base pensada para inferencia en hardware Intel: CPU mediante intel-extension-for-pytorch, iGPU Arc y NPU (AI Boost en Core Ultra) mediante OpenVINO. La cuantizacion emplea tamano de grupo 64 y esquema asimetrico, con calibracion sobre 128 muestras en CPU y 200 iteraciones de ajuste SignSGD.

Es relevante para quienes necesitan desplegar un modelo conversacional de 8B en entornos con recursos limitados o hardware Intel, reduciendo el peso de los pesos respecto al modelo original en bfloat16. Conviene senalar que el dato de parametros totales reportado en safetensors (2.933.395.456) no coincide con el tamano nominal de 8B del modelo base, una discrepancia que el autor no explica en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama), derivada de Llama 3.1 8B; pesos cuantizados con GPTQ (AutoGPTQ) |
| Parametros totales | 2.933.395.456 (segun safetensors; discrepancia con el nominal de 8B del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8, group size 64, asimetrica (sym=false), WoQ GPTQ |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (auto_gptq); compatible con transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo Llama 3.1 con 8B parametros, ajustado por AI2 con tecnicas de instruccion y DPO (Direct Preference Optimization) para alinear las respuestas hacia preferencias humanas. Esta publicacion no reentrena el modelo, sino que cuantiza sus pesos: la arquitectura subyacente se mantiene intacta y solo cambia la representacion numerica de los pesos a INT8.

La cuantizacion se realizo con Intel AutoRound v0.16.1, cargando el modelo en torch.bfloat16, con calibracion en CPU sobre 128 muestras, longitud de secuencia 512, batch size 4 y 200 iteraciones de ajuste. El proceso completo duro aproximadamente 34.149,9 segundos (unas 9,5 horas). La model card incluye telemetria de perdida de reconstruccion por bloque (31 bloques) y reporta factores de mejora medios de 1,31x y medianos de 1,25x, con un maximo de 1,43x en el bloque 31. Los valores de perdida inicial y mejor aparecen como 0,00000 en el resumen, lo que limita su utilidad interpretativa.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat integrada.
- Seguimiento de instrucciones y respuestas tipo instruct/chat (hereda el ajuste DPO de Tulu 3).
- Razonamiento basico y respuesta a preguntas de conocimiento general (segun el modelo base).
- Generacion de codigo y matematicas (capacidad heredada del modelo base, no verificada en esta cuantizacion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun la etiqueta de idioma.
- Modo thinking, vision o audio: no disponible (no se declaran).

## Casos de uso

- Asistente conversacional en local para desarrolladores: el modelo puede mantener dialogos multi-turno en ingles usando su plantilla de chat, adecuado para prototipos en estaciones de trabajo con CPU Intel.
- Despliegue en equipos con CPU Intel: gracias a la cuantizacion INT8 y la compatibilidad con intel-extension-for-pytorch, permite ejecutar inferencia en servidores sin GPU dedicada.
- Inferencia en iGPU Intel Arc: la variante esta pensada para aceleracion en graficas integradas Arc (por ejemplo Core Ultra 185H) mediante el stack de Intel, util para portatiles y mini-PC.
- Ejecucion en NPU Intel (Core Ultra): orientada a OpenVINO en NPU AI Boost, permite cargas de generacion de texto con bajo consumo en dispositivos de borde.
- Generacion de texto por lotes en pipelines de evaluacion: al ser un modelo instruct de 8B cuantizado, sirve para tareas de resumen, reescritura o clasificacion textual en ingles dentro de procesos automatizados.
- Base para experimentos de cuantizacion reproducible: la model card incluye la receta exacta (auto-round-pipeline, versiones y parametros), lo que permite reproducir la cuantizacion y comparar calidades.
- Fine-tuning ligero o evaluacion comparativa de tecnicas de cuantizacion: util como referencia INT8 frente al modelo original en bfloat16 para medir degradacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de perdida de reconstruccion por bloque durante la cuantizacion, no metricas de tareas (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: al ser INT8 con group size 64, el peso de los pesos ronda los 3 GB segun el recuento de parametros reportado; el modelo base en bfloat16 ocuparia aproximadamente el doble. No se proporciona una cifra oficial de VRAM.
- GPU recomendadas: la model card no las especifica; el artefacto esta orientado a CPU Intel, iGPU Arc y NPU Intel.
- Cabe en GPU de consumo: probablemente si, dado el tamano reducido de los pesos cuantizados, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (con device_map="auto"), intel-extension-for-pytorch, OpenVINO (NPU); la etiqueta text-generation-inference sugiere compatibilidad con TGI, no verificada.
- Latencia y throughput: no disponibles. El tiempo de cuantizacion registrado fue de 34.149,9 s, dato que no refleja inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta variante (Tulu 3 8B DPO INT8 GPTQ) | 2.933.395.456 (reportado) | no disponible | INT8, gs64, asim | llama3.1 | Hugging Face (30 descargas) |
| allenai/Llama-3.1-Tulu-3-8B-DPO (base) | 8B | no disponible en esta ficha | bfloat16 | llama3.1 | Hugging Face (oficial AI2) |
| Llama 3.1 8B Instruct (Meta) | 8B | 128K (segun Meta) | bfloat16 y multiples | llama3.1 | Hugging Face (oficial Meta) |

La comparacion con el modelo base y con Llama 3.1 8B Instruct se basa en caracteristicas generales conocidas; no se dispone de datos de rendimiento especificos de esta cuantizacion para contrastar.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma; el uso en castellano no esta garantizado.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede introducir degradacion adicional no medida.
- La model card no reporta benchmarks, por lo que no hay evidencia publicada de la perdida de calidad frente al modelo original.
- Discrepancia entre los parametros totales reportados (2.933.395.456) y el tamano nominal de 8B del modelo base; conviene verificar antes de usarlo en produccion.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos de Meta antes de desplegar.
- El autor no es el desarrollador original del modelo base; la calidad de la cuantizacion depende de un proceso automatizado (auto-round-pipeline) sin validacion externa.
- Inferencia declarada como false en la model card, lo que sugiere que el autor no garantiza el funcionamiento directo en todos los entornos.
- El repositorio tiene muy pocas descargas (30) y ningun like, lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-DPO
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- auto-round-pipeline (receta de replicacion): https://git.epicdynamic.com/auto-round-pipeline

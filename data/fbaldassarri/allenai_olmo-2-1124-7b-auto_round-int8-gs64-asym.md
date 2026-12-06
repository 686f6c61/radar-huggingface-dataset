# fbaldassarri/allenai_OLMo-2-1124-7B-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe una cuantizacion INT8 del modelo base OLMo 2 1124 7B, desarrollado originalmente por el Allen Institute for AI (Ai2). El artefacto publicado por el usuario fbaldassarri no es un modelo nuevo, sino una version cuantizada a 8 bits del checkpoint base de OLMo 2, generada con la herramienta Intel AutoRound v0.16.1 mediante el algoritmo SignRound (weights-only quantization). El objetivo es reducir el coste de memoria y acelerar la inferencia en hardware Intel, manteniendo la fidelidad respecto al modelo original.

OLMo 2 es la segunda generacion de la familia Open Language Model de Ai2, una iniciativa de IA plenamente abierta que publica pesos, datos de entrenamiento intermedios y recetas de entrenamiento. El checkpoint base 1124-7B corresponde a la variante de 7B de parametros en su version de noviembre de 2024, orientada a generacion de texto y completado, no afinada para instrucciones.

La relevancia de esta publicacion es doble: por un lado, demuestra el flujo de cuantizacion WoQ (weights-only quantization) de Intel AutoRound sobre un modelo abierto; por otro, esta orientada explicitamente a despliegue en CPU Intel, iGPU Arc (via intel-extension-for-pytorch) y NPU AI Boost de la serie Core Ultra (via OpenVINO). El repositorio tiene 10,1 GB y, segun los metadatos de safetensors, 2.568.097.792 parametros, cifra que no coincide con los 7B nominales del modelo base y que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (model_type: olmo2) |
| Parametros totales | 2.568.097.792 segun safetensors del repo; el modelo base se denomina 7B (discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8, weights-only (WoQ), group size 64, asimetrica (sym: false), metodo SignRound de AutoRound |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, formato auto_round) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de tipo causal-LM con model_type olmo2, la arquitectura propia de la familia OLMo 2 de Ai2. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; la model card de esta cuantizacion no los reproduce y el checkpoint es un modelo base, no afinado por instrucciones.

La innovacion tecnica de este artefacto reside en el proceso de cuantizacion: Intel AutoRound v0.16.1 aplica cuantizacion weights-only a 8 bits con tamano de grupo 64 y esquema asimetrico, usando 128 muestras de calibracion de 512 tokens, 200 iteraciones de ajuste SignSGD y batch de 4, sobre CPU con carga en bfloat16. El proceso completo tardo 22.101 segundos (unas 368 minutos). La telemetria de perdida por bloque publicada en la model card muestra valores de loss inicial y final de 0.00000 en todos los bloques, con factores de mejora entre 1.25x y 1.90x, lo que sugiere que las cifras de perdida no se registraron correctamente o se redondearon a cero; el dato de mejora media (1.31x) es el unico indicador interpretable.

## Capacidades

- Generacion de texto autoregresiva y completado de texto sin formato de chat (modelo base, no instruct).
- Razonamiento y conocimiento general heredados del checkpoint OLMo 2 1124 7B.
- Generacion de codigo y matematicas en la medida en que el modelo base las soporte (no se documentan evaluaciones especificas).
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Inferencia optimizada en CPU Intel, iGPU Arc y NPU Core Ultra mediante intel-extension-for-pytorch y OpenVINO.

## Casos de uso

- Completado de texto en aplicaciones de escritorio: el modelo es un base model que acepta prompts de texto sin plantilla de chat, adecuado para autocompletado en editores o herramientas locales donde se ejecuta sobre CPU Intel sin GPU dedicada.
- Prototipado de bajo coste en portatiles con Core Ultra: gracias a la cuantizacion INT8 y al soporte de NPU via OpenVINO, permite experimentar con un LLM de 7B en equipos sin GPU discreta.
- Generacion de texto por lotes en servidores CPU: el formato WoQ reduce el ancho de banda de memoria y permite desplegar el modelo en granjas de CPU Intel con intel-extension-for-pytorch, sin necesidad de aceleradores NVIDIA.
- Investigacion sobre cuantizacion: sirve como artefacto de referencia reproducible para estudiar el impacto de AutoRound SignRound a 8 bits con grupo 64 asimetrico sobre un modelo abierto, con receta de replicacion incluida.
- Fine-tuning ligero o evaluacion comparativa: al mantener la licencia Apache 2.0 y el formato transformers, puede usarse como punto de partida para experimentos academicos que comparen el modelo cuantizado con el checkpoint original en bfloat16.
- Educacion y demostraciones: su tamano moderado y su despliegue en iGPU Arc lo hacen util para talleres o demos presenciales donde no hay acceso a hardware de datacenter.
- Evaluacion de pipelines de cuantizacion: la receta con auto-round-pipeline y el runner permite integrar este modelo en pruebas automatizadas de calidad de cuantizacion dentro de un CI interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de perdida de reconstruccion por bloque durante la cuantizacion, sin comparaciones con el modelo original ni con alternativas en tareas estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en INT8: aproximadamente 2,5 GB para los pesos segun el recuento de safetensors, o en torno a 7-8 GB si se asume el tamano nominal de 7B; la discrepancia entre ambas cifras no se aclara en la informacion disponible.
- GPU recomendadas: el artefacto esta pensado para CPU Intel, iGPU Arc (por ejemplo Core Ultra 185H) y NPU AI Boost de la serie Core Ultra; no se documenta soporte especifico para A100, H100 o RTX 4090, aunque al ser un checkpoint transformers podria cargarse en GPU con device_map="auto".
- Cabe en GPU consumer: previsiblemente si, dado el tamano, pero no se confirma en la model card.
- Opciones de despliegue: transformers con intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado). No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/allenai_OLMo-2-1124-7B-auto_round-int8-gs64-asym | 2.568.097.792 (safetensors) / 7B nominal | no disponible | INT8 WoQ, gs64 asim | Apache 2.0 | Hugging Face, 0 descargas |
| allenai/OLMo-2-1124-7B (original) | 7B | no disponible | bfloat16 | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras cuantizaciones INT8 de OLMo 2 | 7B | no disponible | INT8 / GPTQ / AWQ | Apache 2.0 | Depende del publicador |

La comparacion directa con alternativas como Llama 3.1 8B o Mistral 7B no puede establecerse con datos de rendimiento porque no se han publicado benchmarks en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base, no afinado por instrucciones: no responde bien a formatos de chat ni a instrucciones complejas sin ajuste previo.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- La discrepancia entre los 2.568.097.792 parametros de safetensors y los 7B nominales del modelo base no se explica en la model card y debe verificarse antes de usar el modelo en produccion.
- La telemetria de perdida por bloque muestra valores de 0.00000, lo que impide validar la calidad de la cuantizacion a partir de esos datos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de evaluaciones publicadas del artefacto cuantizado.
- Licencia Apache 2.0 permite uso comercial, pero el publicador no ofrece garantias ni soporte; conviene validar el comportamiento en el dominio de aplicacion.
- El modelo esta optimizado para hardware Intel; el rendimiento en otras plataformas no esta documentado.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni de validacion independiente.
- La receta de replicacion referencia un repositorio en git.epicdynamic.com, un dominio no estandar que conviene inspeccionar antes de ejecutar scripts de setup.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbaldassarri/allenai_OLMo-2-1124-7B-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Pipeline de replicacion: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/

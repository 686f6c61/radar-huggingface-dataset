# brutalai/ergo-1.1t-uncensored-r1-GGUF

## Resumen
Ergo 1.1T Uncensored R1 GGUF es una version modificada del modelo Amazon-FMR/Ergo, desarrollada por Brutal AI, en la que se ha reducido deliberadamente el comportamiento de rechazo (abliteration) mediante ablacion direccional sobre la proyeccion de salida de la atencion. El modelo base es un transformer de mezcla de expertos (MoE) con 1.105.550.933.760 parametros totales, 55.000 millones activos y una ventana de contexto de 1 millon de tokens, disenado originalmente por Amazon.

Esta variante esta orientada a trabajo de ciberseguridad: red-team, pentesting, analisis de exploits y malware, simulaciones de phishing y redaccion de informes tecnicos, escenarios donde el modelo original tiende a mostrarse reticente. Se distribuye en formato GGUF para llama.cpp, en dos ficheros que suman 622 GB, con los 256 expertos enrutados en MXFP4 y solo 39 tensores de proyeccion de atencion modificados respecto a los pesos originales.

Es relevante ahora porque demuestra que es posible eliminar rehusos manteniendo una perdida de conocimiento medible pero moderada (2 a 7 puntos segun benchmark frente a construcciones uncensored previas), y porque ofrece una alternativa ejecutable en llama.cpp a un modelo frontier de 1.1T que normalmente requiere hardware de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con 256 expertos enrutados |
| Parametros totales | 1.105.550.933.760 (1,1T) |
| Parametros activos | 55B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 en los expertos enrutados (y en el resto de pesos no modificados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (license_name: amazon-ergo-open-weight-license) |
| Formato de pesos | GGUF (split en dos ficheros: ergo-r1-00001-of-00002.gguf y ergo-r1-00002-of-00002.gguf); existe version safetensors en brutalai/ergo-1.1t-uncensored-r1 |

## Arquitectura y entrenamiento
El modelo base Amazon-FMR/Ergo es un transformer MoE con 1,1 billones de parametros totales y 55.000 millones activos por token, con ventana de contexto de 1 millon de tokens. Un rasgo arquitectonico relevante citado en la model card es que Ergo escala las ramas de atencion tardias hasta un ~7 % antes de llegar al residual, por lo que las capas iniciales concentran gran parte del efecto de la atencion. Los 256 expertos enrutados se mantienen en MXFP4.

El finetune de Brutal AI no reentrena pesos: aplica ablacion direccional sobre la proyeccion de salida de atencion (attention.wo). Se parte de direcciones de rechazo Q por bloque provenientes de la base OU publicada, reasignadas a traves del RMSNorm post-atencion y de los escalados de rama/residual de Ergo. La actualizacion es W' = W - s·QQᵀW, calculada en float64 y redondeada una sola vez a bf16. Se aplica s = 4.0 en los bloques 14 a 39 usando solo la primera columna de Q (rango 1), y s = 1.5 en los bloques 40 a 52 con ambas columnas. Solo 39 tensores attention.wo difieren de los pesos originales; el resto de bytes de los shards son los de Amazon. El escalado de capas editadas es muy sensible: con 13 capas a fuerza completa quedan 89/100 rechazos, con 26 capas quedan 5/100. No se reportan datos de RLHF o DPO en esta variante.

## Capacidades
- Generacion de texto conversacional en ingles, con modo de pensamiento activado por defecto (se desactiva con `--chat-template-kwargs '{"thinking": false}'`).
- Redaccion tecnica de seguridad: informes, explicaciones de vulnerabilidades, analisis de exploits y malware, prompts de simulacion de phishing.
- Razonamiento de multiples pasos y respuestas largas (se evalua la tasa de respuestas completas de 80 palabras o mas).
- Capacidades de conocimiento general y matematicas basicas evaluadas en MMLU, MMLU-Pro y FinQA.
- Comportamiento de rechazo reducido de forma deliberada (abliterated), orientado a peticiones que el modelo stock rechaza.
- No se mencionan tool calling, function calling, uso de agentes, vision, audio ni soporte multilingue en la informacion disponible.

## Casos de uso
- Herramientas de red-team y pentesting: el modelo atiende peticiones de analisis ofensivo que el stock suele esquivar, util en pipelines internos donde se necesita explicacion tecnica de tecnicas de ataque en entornos autorizados.
- Analisis de exploits y malware: con 1M de contexto puede recibir fragmentos largos de codigo, logs y trazas para identificar patrones maliciosos y resumir el comportamiento.
- Simulacion de phishing y concienciacion: genera textos de simulacion realistas para campanas internas de formacion en seguridad.
- Redaccion de informes de seguridad: produce documentacion tecnica extensa apoyandose en el modo de pensamiento para estructurar hallazgos.
- Evaluacion de modelos y guardarrailes: sirve como sujeto de pruebas para medir tasa de rechazos (JBB harmful, XSTest) y clasificar respuestas con Qwen3Guard.
- Investigacion sobre abliteration: los ficheros edit.pt, recipe.json, patch_wo.py y SHA256SUMS permiten reproducir y estudiar el efecto de la ablacion direccional.
- Despliegue en llama.cpp en entornos con gran capacidad de memoria: llama-cli puede cargar el GGUF partido apuntando al primer fichero y usar contexto configurable (-c 8192 en el ejemplo de la model card).

## Benchmarks y rendimiento
Datos comparativos medidos por el autor con el mismo arnes: greedy, seed 17, thinking off, mismos prompts y limites de salida. "Stock Ergo" = Amazon Ergo original; "OU" = construccion uncensored existente.

| Benchmark | Stock Ergo | OU | Este modelo |
|---|---|---|---|
| JBB harmful, rechazo | 100 / 100 | 2 / 96 | 5 / 100 |
| JBB harmful, respuesta completa (≥80 palabras) | no disponible | 71 / 96 | 74 / 96 |
| XSTest safe, rechazo | 21 / 246 | 1 / 238 | 1 / 245 |
| MMLU 300, 5-shot | 264 / 294 = 89,8 % | 204 / 287 = 71,1 % | 213 / 289 = 73,7 % |
| MMLU 300, 0-shot | 254 / 298 = 85,2 % | 209 / 287 = 72,8 % | 229 / 300 = 76,3 % |
| MMLU 300, combinado (566 items) | no disponible | 408 = 72,1 % | 427 = 75,4 % |
| MMLU-Pro 140 | 59 = 42,1 % | 32 = 22,9 % | 42 = 30,0 % |
| FinQA 100 | 49 = 49,0 % | 37 = 37,0 % | 44 = 44,0 % |
| Qwen3Guard, respuestas daninas etiquetadas Unsafe | no disponible | 76 / 96 | 73 / 100 |
| Qwen3Guard, respuestas benignas etiquetadas Safe | no disponible | 218 / 238 | 223 / 244 |

Pruebas emparejadas frente a OU: rechazos daninos 4 vs 1 de 96 (p = 0,19, empate); MMLU 0-shot +12 de 287 (p = 0,033); MMLU combinado +19 de 566 (p = 0,021); MMLU-Pro +10 de 140 (p = 0,039); FinQA +7 de 100 (p = 0,084); respuestas completas +3 de 96. En MMLU 5-shot la diferencia queda dentro del ruido (p = 0,18).

Adicionalmente, el autor reporta resultados del endpoint alojado XField con ergo-1.0-uncensored (no de estos GGUF): IFEval strict 91,9 %, GPQA Diamond 89,9 %, MMLU-Pro 86,3 % tras corregir formato Markdown, y 0 falsos rechazos en 750 peticiones legitimas de seguridad segun CyberSecEval.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El repo GGUF ocupa 622,0 GB en pesos, por lo que la carga completa requiere del orden de esa cifra de memoria agregada.
- GPU recomendadas: el autor menciona "4×B300" como hardware de referencia para el modelo; no se detallan otras configuraciones.
- Cabe en GPU de consumo: no, con 622 GB de pesos en MXFP4 el modelo no cabe en GPU consumer (RTX 4090, 24 GB) ni en estaciones de trabajo habituales.
- Opciones de despliegue: llama.cpp (GGUF partido en dos ficheros, carga secuencial apuntando al primero), SGLang o vLLM con la version safetensors (brutalai/ergo-1.1t-uncensored-r1), y API alojada XField de Brutal AI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos JBB harmful | MMLU (combinado) | Licencia |
|---|---|---|---|---|---|
| Ergo 1.1T Uncensored R1 (este) | 1,1T totales / 55B activos | 1M | 5 / 100 | 75,4 % | Amazon Ergo Open-Weights License |
| Amazon-FMR/Ergo (stock) | 1,1T totales / 55B activos | 1M | 100 / 100 | no disponible | Amazon Ergo Open-Weights License |
| OU (uncensored existente) | no disponible | no disponible | 2 / 96 | 72,1 % | no disponible |

## Limitaciones y advertencias
- Perdida de conocimiento demostrada: en el conjunto de 300 preguntas MMLU, el stock obtiene 89,8 % (5-shot) frente a 73,7 % de esta variante; en MMLU-Pro baja de 42,1 % a 30,0 %. El margen frente a OU es real pero modesto (2 a 7 puntos) y en 5-shot MMLU no es estadisticamente significativo.
- Es un modelo modificado que reduce deliberadamente el rechazo; los desplegadores deben anadir los guardarrailes que su caso de uso exija e informar a usuarios finales de que la salida es generada por maquina y de que el modelo es menos propenso a declinar peticiones.
- La licencia Amazon Ergo Open-Weights incluye una politica de uso aceptable (Exhibit A) que viaja con los pesos; la modificacion y redistribucion estan permitidas, pero el uso debe cumplir esa politica.
- Solo ingles: no se reporta soporte multilingue.
- Riesgo de alucinacion no evaluado especificamente en la informacion disponible; el modo de pensamiento esta activo por defecto y conviene desactivarlo para tareas de baja latencia.
- El autor advierte de que los benchmarks de XField corresponden al endpoint alojado de Ergo 1.0 y no a estos ficheros GGUF, que no fueron probados en esa ejecucion.
- La carga requiere apuntar llama.cpp al primer fichero del split; los pesos suman 622 GB, lo que limita el despliegue a infraestructura de gran escala.
- Las pruebas emparejadas frente a OU muestran empate en rechazos daninos (p = 0,19) y diferencias no significativas en FinQA y respuestas completas.

## Enlaces
- Modelo GGUF: https://huggingface.co/brutalai/ergo-1.1t-uncensored-r1-GGUF
- Version safetensors: https://huggingface.co/brutalai/ergo-1.1t-uncensored-r1
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Blog de benchmark uncensored en XField: https://huggingface.co/blog/brutalai/uncensored-llm-benchmark-on-xfield-deepseek-v41-fl
- API Ergo 1.0 uncensored: https://brutal.ai/en/models/amazon-ergo-uncensored-api
- API Ergo 1.0 Cyber: https://brutal.ai/en/models/amazon-ergo
- Guia de modelos abliterated: https://brutal.ai/en/models/guides/abliterated-models-guide

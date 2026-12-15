# HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-EU-Language-Optimized-v4.0

## Resumen

RadixArk-Qwen4-35B-A3B-NVFP4-EU-Language-Optimized-v4.0 es un derivado afinado de Qwen4-35B-A3B en cuantizacion NVFP4, publicado por HostedPower con el objetivo de mejorar la generacion de texto largo en neerlandes y frances manteniendo las capacidades originales de razonamiento, uso de herramientas y contexto de un millon de tokens. Parte de la revision v3.2 de HostedPower, que a su vez deriva de RadixArk/Qwen4-35B-A3B-NVFP4, e incorpora dos correcciones BF16 sobre el tronco: una correccion EuroGEC de rango 4 sobre 246 tensores y un residual de idioma EuroMultiSynth de rango 64 y alpha 128 sobre 310 tensores QSA, Gated DeltaNet y de expertos compartidos.

El modelo esta pensado para despliegues en produccion que necesitan servir un MoE de gran contexto con cuantizacion de 4 bits (NVFP4) y rendimiento agregado alto en GPU modernas. La model card documenta una cualificacion acotada con reduccion del 54,7 % en alertas duras de LanguageTool frente al control v3.2, y cifras internas de retencion en GPQA, GSM8K y MMLU-Pro, ademas de un rendimiento de 2.834,51 tokens/s agregados en configuracion c48 con el runtime vLLM de HostedPower.

Es relevante ahora porque muestra un patron de publicacion de modelos derivados con trazabilidad criptografica de tensores (hashes SHA-256, manifiesto de derivacion) y con evaluaciones acotadas y reproducibles, en lugar de afirmaciones genericas de calidad. La licencia Apache 2.0 y el formato NVFP4 lo hacen directamente desplegable en infraestructura NVIDIA Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion QSA, capas Gated DeltaNet y expertos enrutados; incluye 31 tensores MTP |
| Parametros totales | 35B en la nomenclatura del modelo (recuento no verificado en la informacion disponible) |
| Parametros activos | A3B, aproximadamente 3B activos segun la nomenclatura del checkpoint |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 en expertos enrutados y KV target; BF16 en tronco, draft y cache SSM; FP8 en indice disperso |
| Idiomas soportados | Ingles, neerlandes, frances (optimizados neerlandes y frances; ingles como retencion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint es un transformer disperso de tipo MoE con 35B parametros totales y unos 3B activos por token. La arquitectura Qwen4 combina atencion QSA, capas Gated DeltaNet y expertos enrutados; el checkpoint conserva 122.880 tensores de expertos enrutados protegidos y 31 tensores MTP (multi-token prediction) intactos respecto al padre. El cabezal de salida es el LPFchan v3.2, preservado con SHA-256 `7108ad87231d0466abf4a76bdd813b9dcc21df451d74a755ca8a88dc51122a50`.

El ajuste de v4.0 aplica dos correcciones autenticadas en BF16 sobre el tronco: una correccion EuroGEC de rango 4 sobre 246 tensores, seleccionada en la cualificacion multilingue previa, y un residual de idioma EuroMultiSynth de rango 64 y alpha 128 sobre 310 tensores QSA, Gated DeltaNet y de expertos compartidos, horneado a escala 0,25 (coeficiente efectivo 0,5). Ambas se solapan en 184 tensores, de modo que el checkpoint final modifica 372 tensores unicos respecto a v3.2. El corpus de entrenamiento fue acotado: 2.000 ejemplos de escritura en neerlandes y 2.000 en frances con puntuacion 10 de `openeurollm/EuroMultiSynth-Instruct`, 128 ejemplos de retencion en ingles de Aya, 120 ejemplos de entrenamiento MBPP saneados y 64 ejemplos generados de herramientas y dependencias en cada uno de ingles, neerlandes y frances. Se entreno con rango 64, alpha 128, dropout 0,05, tasa de aprendizaje 1e-4, entropia cruzada pura, longitud maxima de secuencia 6.144 y 64 pasos de optimizador, muestreando 936 slots de fila, 681 filas unicas y 230.458 tokens supervisados. No es una epoca completa sobre un corpus multilingue general.

## Capacidades

- Generacion de texto largo en neerlandes y frances con reduccion medida de errores gramaticales y de estilo (54,7 % menos alertas duras de LanguageTool frente al control v3.2).
- Razonamiento en modo pensamiento (etiquetas think) con ajustes de muestreo recomendados: temperature 1,0, top_p 0,95, top_k 20, min_p 0,0, presence_penalty 0,0, repetition_penalty 1,0.
- Uso de herramientas y function calling mediante la interfaz de herramientas de Qwen4 y sus parsers de razonamiento y llamada a herramientas.
- Razonamiento multi-paso y comportamiento de agente, con una debilidad conocida en el orden exacto de autorizacion y dependencias en conversaciones multi-turno.
- Capacidades multilingues: ingles, neerlandes y frances; otros idiomas heredan el modelo base y la correccion amplia, pero no se declaran optimizados.
- Procesamiento image-text-to-text segun el pipeline declarado en los metadatos del repositorio.
- Generacion de codigo con retencion verificada sobre ejemplos MBPP.
- Contexto nativo de 1.048.576 tokens, apto para documentos extensos y conversaciones de muchas vueltas.

## Casos de uso

- Atencion al cliente en neerlandes y frances: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener el historial completo de un cliente y documentacion de producto sin truncar, con una densidad de errores gramaticales medida un 54,7 % inferior al control v3.2.
- Generacion de contenido editorial en neerlandes y frances: redaccion de articulos y textos largos en ocho dominios de escritura (los del corpus EuroMultiSynth-Instruct), con 24 de 24 salidas largas terminadas de forma natural en la cualificacion.
- Asistentes con uso de herramientas en produccion: integracion en stacks que soporten los parsers de Qwen4 para llamadas a funciones, con una puntuacion de 93/100 en la evaluacion interna de 69 escenarios de herramientas; adecuado para flujos de consulta y recuperacion, no para acciones con efectos externos sin capa de autorizacion propia.
- Procesamiento de documentos extensos: analisis de contratos, informes o expedientes de cientos de miles de tokens gracias al contexto nativo de 1M, con chunked prefill y prefix caching en el runtime vLLM de HostedPower.
- Generacion de codigo asistida: retencion verificada en MBPP y soporte de tool calling permiten usarlo en pipelines de revision o generacion de parches, siempre con validacion posterior en CI.
- Servicio de inferencia de alto rendimiento: con NVFP4 y DFlash2 en vLLM alcanza 2.474,46 tokens/s agregados en c32 y 2.834,51 tokens/s en c48, adecuado para despliegues con muchas secuencias concurrentes en GPU Blackwell.
- Evaluacion y benchmarking interno de modelos europeos: util como checkpoint de referencia en pruebas de calidad linguistica con LanguageTool y en pantallas de retencion de razonamiento (GPQA, GSM8K, MMLU-Pro).

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| LanguageTool, densidad de alertas duras | 5,31 por 1.000 palabras | Frente a 11,72 del control Hosted Power Radix v3.2; reduccion del 54,7 % |
| Salidas largas en neerlandes y frances | 24/24 terminadas naturalmente | 18.462 palabras visibles revisadas; 4 defectos nativos confirmados en revision manual |
| Evaluacion de herramientas | 93/100 | 69 escenarios |
| GPQA | 46/50 | Pantalla interna de respuestas generadas |
| GSM8K | 57/60 | Pantalla interna de respuestas generadas |
| MMLU-Pro | 105/140 | Pantalla interna de respuestas generadas |
| Total pantalla de inteligencia | 208/250 (83,2 %) | Pantalla interna de regresion con prompts fijos, no comparable con leaderboards |
| Escenario TC-62 (autorizacion multi-turno) | [1, 0, 0, 0, 1] en cinco intentos | Incluye llamadas prematuras con efectos secundarios |
| Throughput c32 | 2.474,46 tokens/s agregados | Runtime vLLM de HostedPower, DFlash2 K=4 |
| Throughput c48 | 2.834,51 tokens/s agregados | Mismo runtime; limite de motor 48 secuencias y 8.192 tokens por lote |

Estos resultados son pantallas internas de regresion con prompts fijos y no puntuaciones oficiales de suite completa ni comparables con leaderboards. El rendimiento depende del hardware y la carga de trabajo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; el repositorio ocupa 46,9 GB, lo que da una cota inferior del espacio en disco necesario. El checkpoint usa NVFP4 en expertos enrutados y KV target, BF16 en tronco, draft y cache SSM, y FP8 en indice disperso, lo que reduce la huella frente a un BF16 equivalente.
- GPU recomendadas: la cualificacion se ejecuto con un runtime vLLM de HostedPower y FlashInfer B12X, lo que implica GPU NVIDIA Blackwell con soporte NVFP4. No se detallan modelos concretos de GPU en la informacion disponible.
- GPU de consumo: no disponible; no hay datos que confirmen ejecucion en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: vLLM con la imagen cualificada de Hosted Power, con DFlash2 a K=4 fijo, borradores voraces y rechazo estandar, cache de prefijo, planificacion asincrona y chunked prefill; compatible con transformers segun la libreria declarada. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.474,46 tokens/s agregados en c32 y 2.834,51 tokens/s en c48, con techo de motor de 48 secuencias y 8.192 tokens por lote. Sin OOM, reinicios, errores Xid de GPU ni valores no finitos durante las ejecuciones de cualificacion seleccionadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RadixArk-Qwen4-35B-A3B-NVFP4-EU-Language-Optimized-v4.0 | 35B totales, ~3B activos | 1.048.576 tokens | 5,31 alertas LanguageTool/1.000 palabras; 93/100 herramientas; 83,2 % pantalla interna | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2 | 35B totales, ~3B activos | 1.048.576 tokens (heredado) | 11,72 alertas LanguageTool/1.000 palabras como control | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, ~3B activos | 1.048.576 tokens (heredado) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2-NVFP4 | 35B totales, ~3B activos | No disponible | No disponible; fuente de la correccion EuroGEC usada en v4.0 | No disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- La cualificacion es acotada: 2.000 ejemplos por idioma en entrenamiento y 18.462 palabras revisadas manualmente; el autor no reclama ausencia de errores ni mejora universal.
- Debilidad conocida en el orden exacto de autorizacion y dependencias en conversaciones multi-turno: el escenario TC-62 obtuvo [1, 0, 0, 0, 1] en cinco intentos e incluyo llamadas prematuras con efectos secundarios. Cualquier aplicacion con efectos externos debe mantener su propia frontera de autorizacion y no tratar una llamada del modelo como autorizacion suficiente.
- Solo neerlandes y frances estan directamente optimizados y cualificados; ingles, codigo y uso de herramientas son objetivos de retencion. Otros idiomas heredan el modelo base y la correccion amplia, sin garantia de mejora especifica.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las pantallas de GPQA, GSM8K y MMLU-Pro son internas y con prompts fijos, no comparables con leaderboards.
- El rendimiento de 2.834,51 tokens/s depende del hardware y la carga, y DFlash2 es una optimizacion de serving que no forma parte de los pesos del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda fijar el despliegue a una revision inmutable de Hugging Face en lugar de `main`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-EU-Language-Optimized-v4.0
- Modelo padre v3.2: https://huggingface.co/HostedPower/RadixArk-Qwen4-35B-A3B-NVFP4-Language-Optimized-v3.2
- Checkpoint base RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Organizacion RadixArk: https://huggingface.co/RadixArk
- Organizacion Qwen: https://huggingface.co/Qwen
- Adaptador de cabezal multilingue LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- EuroGEC-v2 de RheinIndustries: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2-NVFP4
- Corpus EuroMultiSynth-Instruct: https://huggingface.co/datasets/openeurollm/EuroMultiSynth-Instruct (referenciado como `openeurollm/EuroMultiSynth-Instruct` en la model card)

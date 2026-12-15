# BobClawblaw/DeepSeek-V4.1-Flash-1017-TensorFold-e2e3-p4-h8

## Resumen

DeepSeek-V4.1-Flash-1017-TensorFold-e2e3-p4-h8 es una conversion cuantizada del modelo base DeepSeek-V4.1-Flash-1017 de DeepSeek, realizada por el usuario BobClawblaw. El modelo original es un transformer de tipo mixture-of-experts (MoE) con capacidades de vision-lenguaje, contexto largo y decodificacion especulativa mediante borradores DSpark. Esta version concreta ha sido convertida a codigos afines de MLX para el motor nativo Metal de TensorFold, disenado para ejecutarse en un unico Mac con Apple Silicon de 256 GB (M5 Ultra).

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo MoE de gran escala con contexto de 1.048.576 tokens en hardware de consumo de gama alta (Apple Silicon), mediante cuantizacion mixta de 2, 3, 4 y 8 bits y un motor de inferencia especifico. El modelo soporta generacion de texto, razonamiento, matematicas, codigo, vision, uso de herramientas y salida JSON estructurada. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con vision-lenguaje, decodificacion especulativa (DSpark) y tablas Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MLX affine group 64: 2 bits (expertos enrutados capas 0-9 y 30-39, y tres etapas de borrador DSpark), 3 bits (expertos enrutados capas 10-29), 4 bits (proyecciones densas de atencion e indexador, experto compartido, Engram wkv, proyeccion principal del cabezal de borrador), 8 bits (cabezal y torre de imagen); tensores sin cuantizar (normas, routers, compresores, proyecciones clave y de peso del indexador, tensores de hiperconexion) en bf16 o fp32 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX affine), con tablas Engram en FP8 repackadas (u8 [N, 264]: 256 bytes e4m3 + 8 escalas e8m0) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer MoE con capacidades de vision-lenguaje. Esta conversion conserva la arquitectura original pero reorganiza y cuantiza los pesos para el motor TensorFold en Metal. Los expertos enrutados se apilan por capa como `layers.N.ffn.experts.w{1,2,3}` con forma [384, out, in], y `wo_a` se apila por grupos con forma [8, 1024, 4096]. Las tablas Engram (capas 1 y 14) mantienen los bytes FP8 originales repackados en filas de 264 bytes (256 e4m3 + 8 escalas e8m0), divididas en tres partes por tabla de aproximadamente 34 GB cada una para respetar el limite por archivo del Hub. El estado de hash de n-gramas se almacena en `engram/hash.safetensors`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta version es la cuantizacion mixta por capas y tipos de tensor (2/3/4/8 bits) combinada con decodificacion especulativa DSpark, que permite alcanzar velocidades de 67,5-94,4 tok/s en un solo flujo y 89,8-102,1 tok/s con cuatro flujos simultaneos en un M5 Ultra. El modelo no es un checkpoint de `mlx-lm`; requiere el motor TensorFold en la rama `deepseek-v41-main`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico (GSM8K, MATH-500, MGSM) con modo de pensamiento activable o desactivable.
- Vision-lenguaje: procesamiento de imagenes pegadas o mediante URLs HTTPS publicas con `vision_urls`.
- Uso de herramientas (tool calling / function calling) y salida JSON estructurada.
- Razonamiento multi-paso y agentes, con proteccion contra bucles en el motor (loop guard).
- Contexto largo de hasta 1.048.576 tokens; se verifico la recuperacion correcta de un prompt de 1.007.409 tokens en 29,7 minutos.
- Decodificacion especulativa con borradores DSpark para acelerar la generacion.
- Modo de pensamiento (thinking) con reserva de hasta 32.768 tokens.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales extensos y documentacion de producto sin truncar.
- Generacion de codigo en produccion: soporta tool calling y salida JSON estructurada (30/30 en la suite de salida estructurada), lo que facilita su integracion en pipelines de CI/CD y agentes de codigo.
- Analisis de documentos largos: con un contexto de mas de un millon de tokens y recuperacion verificada en prompts de 1.007.409 tokens, es adecuado para resumen y extraccion de informacion en contratos, informes o bases de conocimiento extensas.
- Asistente multimodal: la torre de imagen permite responder preguntas sobre capturas, diagramas o imagenes pasadas directamente o por URL HTTPS, util en soporte tecnico y revision de contenido.
- Razonamiento matematico y educativo: los resultados de GSM8K (247/250 sin thinking, 243/250 con thinking) y MATH-500 (al menos 465/500 y 469/500) lo hacen apto para tutoria y resolucion de problemas con explicaciones paso a paso.
- Agentes autonomos multi-paso: el soporte de tool calling (58/60) y el modo thinking con reserva de 32.768 tokens permiten orquestar tareas que requieren planificacion y llamadas a herramientas externas.
- Despliegue local en Apple Silicon: al ejecutarse en un unico M5 Ultra de 256 GB con 67,5-94,4 tok/s en un flujo, sirve para prototipado y desarrollo en estaciones de trabajo locales sin depender de la nube.

## Benchmarks y rendimiento

Resultados de la suite `recipe-harness` (decodificacion greedy, motor TensorFold):

| Prueba | Thinking off | Thinking on |
|---|---|---|
| GSM8K (primeras 250) | 247/250 (98,8%) | 243/250 (97,2%) |
| MATH-500, grader fijo de la suite | al menos 465/500 | al menos 469/500 |
| MATH-500, segun lo calificaron las ejecuciones | 457/500 (91,4%) | 451/500 (90,2%) |
| MGSM (8 idiomas, 30 cada uno) | 217/240 (90,4%) | no ejecutado |
| MMLU (342 preguntas) | 307/342 (89,8%) | no ejecutado |
| IFEval (150 prompts) | 129/150 loose, 122/150 strict | no ejecutado |
| Herramientas | 58/60 | no ejecutado |
| Salida estructurada | 30/30 | no ejecutado |
| GPQA-Diamond | no ejecutado | no ejecutado |
| Problemas de thinking del harness | — | 10/10 |

Calidad frente a los pesos fp4 del lanzamiento original: KL de 0,138 y acuerdo top-1 de 0,909, medido con la herramienta de la receta sobre cuatro prompts de 64 tokens. Frente a la cadena FP64 de referencia, el motor presenta un NRMS del 8,08% (1,91 veces el 4,22% entre las cadenas FP32 y FP64), con acuerdo top-1 de 8/8 en ocho tokens; en una respuesta greedy de 268 tokens, los tokens del motor coinciden con el argmax de la cadena FP64 en 252 de 268 posiciones.

Velocidad en un M5 Ultra (GPU de 80 nucleos, 256 GB), borradores DSpark activados, thinking off, greedy, respuestas de 256 tokens:

| Prosa | Codigo | Estructurado | Lista | Primer token |
|---|---|---|---|---|
| 70,4 tok/s | 90,5 tok/s | 76,8 tok/s | 88,6 tok/s | 0,11-0,14 s |

## Requisitos de hardware

- VRAM/unified memory estimada: el modelo ocupa 418,1 GB en el repositorio, con 201 GB en shards de pesos y aproximadamente 34 GB por parte de cada tabla Engram (tres partes por tabla, dos tablas). Requiere un Mac con al menos 256 GB de memoria unificada.
- GPU recomendada: Apple Silicon M5 Ultra con GPU de 80 nucleos y 256 GB (unico hardware validado en la model card).
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el tamano del modelo.
- Opciones de despliegue: motor TensorFold (rama `deepseek-v41-main`, no incluido en upstream TensorFold), con la receta `deepseek-v41-flash-mlx-m5-ultra`. No es compatible con `mlx-lm`, vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: primer token en 0,11-0,14 s; decodificacion de 67,5-94,4 tok/s en un flujo y 89,8-102,1 tok/s con cuatro flujos; prompts en frio a 1.093-1.392 tok/s.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base DeepSeek-V4.1-Flash-1017 podria servir como referencia, pero no se han incluido sus especificaciones ni resultados de benchmarks en la documentacion disponible.

## Limitaciones y advertencias

- El modelo solo soporta ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion inherente a modelos de lenguaje; en GPQA-Diamond con thinking, dos de las primeras veinte preguntas entraron en bucle de razonamiento sin responder incluso con 53.248 tokens (el loop guard del motor lo cierra, pero las respuestas resultantes fueron incorrectas).
- Con thinking activado, GSM8K falla cuatro problemas que sin thinking acierta, por interpretacion ambigua del enunciado.
- El grader de MATH-500 de la suite rechazo respuestas correctas (unidades, separadores, llaves de conjunto, orden de listas, bug con matrices); los resultados "al menos" reflejan solo los primeros 40 fallos conservados.
- En herramientas, los dos fallos son llamadas correctas con un argumento opcional de mas respecto al verificador.
- Restriccion de hardware severa: requiere un Mac con 256 GB de memoria unificada y el motor TensorFold en una rama no upstream; no es un checkpoint de `mlx-lm`.
- La licencia MIT permite uso comercial, pero la dependencia de un motor no upstream y de hardware especifico limita el despliegue en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-TensorFold-e2e3-p4-h8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Receta de serving: https://github.com/BobClawblaw/deepseek-v41-flash-mlx-m5-ultra
- Motor TensorFold (rama deepseek-v41-main): https://github.com/BobClawblaw/TensorFold/tree/deepseek-v41-main
- Gist con runners de referencia: https://gist.github.com/BobClawblaw/5e120cb3f7a7b3c9d7ca9b40ebea29f0
- Harness de calidad: https://github.com/BobClawblaw/recipe-harness
- Receta GLM-5.3 (suite reutilizada): https://github.com/BobClawblaw/glm53-flash-exl3-2x-dgx-sparks

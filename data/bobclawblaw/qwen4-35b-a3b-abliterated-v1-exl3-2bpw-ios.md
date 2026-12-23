# BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS

## Resumen

Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS es un checkpoint multimodal cuantizado de Qwen4-35B-A3B (modelo MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos) preparado por el usuario BobClawblaw para ejecucion local en dispositivos Apple con Apple Silicon (iPhone 17 Pro/Pro Max de 12 GB y iPad Pro M5 de 16 GB). El pack combina una columna vertebral de texto en MLX Affine Q4 (g64), expertos enrutados en EXL3 a 2.0 bits por peso (bpw) y una torre de vision en BF16, con un tamano total en disco de 29,79 GiB repartidos en 57 archivos.

La relevancia del modelo radica en que demuestra que un MoE multimodal de 35B puede caber y ejecutarse de forma 100% offline dentro de los limites de memoria (Jetsam) de iOS/iPadOS mediante ejecucion Metal 4 NAX y carga por streaming (`pread`/`mmap` con LRU en GPU). El checkpoint ha sido "abliterated" (eliminacion de la direccion de rechazo) y se distribuye bajo licencia Apache 2.0, con soporte para ingles y chino y pipeline image-text-to-text.

Debe tenerse en cuenta que el recuento de descargas es 0, el modelo se publico el 22 de diciembre de 2026 y la informacion disponible proviene unicamente de la model card del autor; no hay datos independientes de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con backbone GDN/HC/QSA, shared expert y torre de vision ViT; formato MLX/EXL3 |
| Parametros totales | 35B (segun nombre del modelo base Qwen4-35B-A3B; no verificado) |
| Parametros activos | 3B (segun nombre del modelo base; no verificado) |
| Longitud de contexto | No disponible (se reportan pruebas de prefill hasta 35,0K tokens) |
| Tipos de cuantizacion | EXL3 2.0 bpw (expertos), MLX Affine Q4 g64 (backbone), BF16 (embedding y vision), FP8 E4M3 escalado (tabla PLE) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), empaquetado en 57 archivos, 29,79 GiB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE que, segun los tags y la model card, incorpora modulos GDN, HC y QSA, un shared expert y una torre de vision ViT con 333 tensores y 3D M-RoPE. La variante distribuida aqui reorganiza los pesos para ejecucion en Apple Silicon: el backbone de texto (485 matrices) se cuantiza en MLX Affine Q4 g64 (1,25 GiB), los expertos enrutados (40 capas x 256 expertos) se comprimen con EXL3 a 2.0 bpw `mul1` (7,66 GiB), la tabla PLE se guarda en FP8 E4M3 escalado en 5 shards (19,07 GiB) y `embed_tokens` en BF16 (0,95 GiB). La torre de vision permanece en BF16 (0,83 GiB).

El checkpoint ha sido "abliterated", es decir, se ha aplicado una tecnica de eliminacion de la direccion de rechazo sobre el modelo base, lo que modifica el comportamiento de seguridad del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el diseno de ejecucion por streaming: los pesos no residentes se cargan mediante `pread()` sin asignacion de espacio virtual y los expertos se gestionan con una cache LRU respaldada por `mmap` en GPU con `pread()` NVMe solapado, lo que permite ajustar el uso de memoria al limite de Jetsam del dispositivo.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de pensamiento (thinking) activable y desactivable; la model card reporta 0 fugas de etiquetas think.
- Razonamiento matematico (GSM8K reportado al 94,0% con thinking desactivado).
- Vision multimodal: pipeline image-text-to-text con torre ViT y 3D M-RoPE; la model card reporta 6/6 en la prueba de vision integrada.
- Tool calling / function calling: la model card reporta 5/5 casos de herramientas superados.
- Salidas estructuradas con XGrammar: 18/18 esquemas y regexes respetados.
- Agentes y razonamiento multi-paso: bucle agentico estilo Hermes con lectura de modulos y cache de prompt tibia (88,7%).
- Muestreo determinista con semilla: 9/9 repeticiones identicas bit a bit.
- Ejecucion 100% offline en dispositivo con Metal 4 NAX.

## Casos de uso

- Asistente personal offline en iPhone/iPad: el modelo cabe en 12-16 GB de RAM con carga por streaming y permite conversaciones multi-turno sin conexion, con cache de prompt reanudable entre turnos.
- Analisis de imagenes en dispositivo: la torre de vision en BF16 (0,83 GiB) con streaming por bloques permite describir capturas, documentos o fotos sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Generacion de codigo asistida en movilidad: el soporte de tool calling (5/5) y el bucle agentico Hermes permiten integrar el modelo en editores o apps de desarrollo para autocompletado y refactorizacion local.
- Automatizacion de tareas estructuradas: la conformidad 18/18 con XGrammar lo hace adecuado para extraer datos de formularios o respuestas en JSON validado en apps iOS.
- Razonamiento matematico en educacion: el 94,0% en GSM8K con thinking desactivado y ~106 tok/s lo hacen viable para tutoria interactiva de problemas aritmeticos en tablet.
- Prototipado de agentes locales: el PASS en el bucle Hermes con prefill de 2.506 tok/s permite probar flujos de agente multi-paso sin infraestructura de servidor.
- Evaluacion de modelos abliterated: util para investigadores que estudian el efecto de la ablacion de rechazo en un MoE multimodal cuantizado a 2 bpw.

## Benchmarks y rendimiento

Resultados reportados por el autor con `recipe-harness` (TensorFold 0a49433d3a, Apple M5 Ultra):

| Prueba | Resultado | Notas |
|---|---|---|
| Logica 10 preguntas (thinking off) | 8/10 (80,0%) | 106,5 tok/s, 0 errores |
| Logica 10 preguntas (thinking on) | 9/10 (90,0%) | 106,7 tok/s, 1.371 caracteres think promedio |
| GSM8K (thinking off) | 47/50 (94,0%) | 105,8 tok/s |
| MMLU (thinking off, 57 subj x 1) | 49/57 (86,0%) | 102,0 tok/s |
| Vision integrada | 6/6 (100,0%) | 45,2 tok/s |
| Salidas estructuradas (XGrammar) | 18/18 (100%) | Regex invalida devuelve 400 |
| Tool calling | 5/5 (100%) | — |
| Muestreo con semilla | 9/9 (100%) | Repeticiones identicas bit a bit |
| Bucle agentico Hermes | PASS | 2.506,2 tok/s prefill turno 1, 88,7% cache tibia |
| Decodificacion Ruler | 112,1-114,1 tok/s | TTFT 0,47-0,54 s |
| Prefill contexto largo | Hasta 2.823,1 tok/s | 4,4K: 2.823,1; 8,8K: 2.366,2; 17,6K: 2.619,2; 35,0K: 2.682,0 tok/s |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el pack ocupa 29,79 GiB en disco; en ejecucion el backbone residente es de 1,25 GiB, los expertos usan una cache LRU autoajustada de 0,9-2,3+ GiB y la vision tiene un pico de ~0,12 GiB. El total en memoria se dimensiona al limite de Jetsam del dispositivo.
- Dispositivos objetivo: iPhone 17 Pro / 17 Pro Max (12 GB) y iPad Pro M5 (16 GB), con ejecucion Metal 4 NAX.
- GPU de escritorio: la model card reporta pruebas en Apple M5 Ultra; no se especifican requisitos para GPU NVIDIA/AMD.
- Cabe en GPU consumer: si, en Apple Silicon con suficiente RAM unificada; no hay datos para GPUs consumer dedicadas.
- Despliegue: app TensorFold Qwen4 iOS/iPadOS (v0.4.0) con descarga resumible desde Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~106 tok/s en decodificacion, TTFT de 0,47-0,54 s y prefill de hasta 2.823,1 tok/s en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS (este) | 35B totales / 3B activos (no verificado) | No disponible | GSM8K 94,0%, MMLU 86,0%, logica 8-9/10 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-FITQ2-3bpw-iOS (hermano) | 35B totales / 3B activos (no verificado) | No disponible | 10/10 logica, 49/50 GSM8K, 51/57 MMLU | Apache 2.0 | Hugging Face, 34,38 GiB |
| Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS (hermano) | 35B totales / 3B activos (no verificado) | No disponible | No disponible | Apache 2.0 | Hugging Face, 31,66 GiB |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta "abliterated": se ha eliminado la direccion de rechazo, por lo que el comportamiento de seguridad frente a peticiones daninas no es el del modelo base y puede requerir filtros adicionales en produccion.
- Riesgo de alucinacion inherente a modelos de 35B cuantizados a 2 bpw; la cuantizacion agresiva de expertos puede degradar la fidelidad en tareas fuera de las evaluadas.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano ni en otras lenguas.
- La longitud de contexto no esta documentada; las pruebas de prefill llegan a 35,0K tokens, pero no se confirma el maximo soportado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 y la tecnica de ablacion pueden tener condiciones adicionales no detalladas en la model card.
- El modelo depende de la app TensorFold Qwen4 iOS/iPadOS y de ejecucion Metal 4 NAX; no hay soporte documentado para otros runtimes o plataformas.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay validacion independiente de la comunidad.
- La fecha de creacion (22 de diciembre de 2026) y la ausencia de benchmarks de terceros recomiendan tratar los resultados del autor como no contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack hermano FITQ2 3bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-iOS
- Pack hermano EXL3 2.5bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS
- App TensorFold Qwen4 iOS: https://github.com/cantkow/tensorfold-qwen4-ios
- Mirror de la receta: https://recipes.c21r.com/recipe/tensorfold-qwen4-ios/
- Repositorio TensorFold: https://github.com/cantkow/TensorFold/tree/feat/qwen4-ios-fitq2
- Dossier de cualificacion: https://recipes.c21r.com/target/qwen4-35b-abliterated-v1-exl3-2bpw-ios-m5/20261222-190632-quick/
- Trazas de logica: https://recipes.c21r.com/logic/qwen4-35b-abliterated-v1-exl3-2bpw-ios-m5/
- Recetas y telemetria: https://recipes.c21r.com/

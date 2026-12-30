# FlagRelease/MiniCPM-o-5.5-W4A16-amd-FlagOS

## Resumen

MiniCPM-o-5.5-W4A16-amd-FlagOS es una distribucion cuantizada del modelo omni-modal MiniCPM-o 5.5 de ModelBest, publicada por la comunidad FlagRelease. El modelo original es un agente multimodal con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por inferencia, con soporte nativo de interaccion audiovisual full-duplex: recibe video y audio continuos de forma sincronizada y responde con voz bidireccional en tiempo real.

Esta variante concreta traslada el checkpoint al formato W4A16 (pesos cuantizados a INT4 simetrico con grupos de 128 y escalas/activaciones en BF16) y lo empaqueta con el stack FlagOS para aceleradores AMD basados en ROCm sobre la arquitectura gfx1151, en particular el Ryzen AI Max+ 395 / Radeon 8060S. Incluye kernels propios de FlagGems para GEMM y MoE W4A16, atencion lineal GDN y almacenamiento de KV-cache en Triton BF16, ademas de un servidor SGLang 1.0.0 con plugin de la comunidad.

Su relevancia radica en que demuestra un despliegue omni-modal real -- chat multimodal por HTTP y voz full-duplex mediante la API OpenAI Realtime -- sobre hardware AMD de consumo con 16 shards de pesos (unos 22 GiB, 94.421 tensores). La licencia Apache 2.0 y la compatibilidad con endpoints OpenAI facilitan la integracion en prototipos de agentes interactivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer omni-modal (Thinker y Talker con decodificadores separados), 40 capas, 256 expertos enrutados top-8 mas 1 compartido; atencion lineal GDN en 30 capas |
| Parametros totales | 35.000 millones (35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones por inferencia |
| Longitud de contexto | 8.192 tokens de capacidad de servicio en SGLang (ventana del modelo base no detallada) |
| Tipos de cuantizacion | W4A16 G128: INT4 simetrico pack-quantized con escalas y activaciones BF16; formato compressed-tensors (16 shards, ~22 GiB) |
| Idiomas soportados | Chino (`zh`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards) y ONNX; checkpoints con `custom_code` |
| Otros datos | Framework de inferencia SGLang 1.0.0 + sglang-plugin-FL 0.1.0; FlagGems (commit d14249a8e26a); FlagTree 0.7.0+amd3.6; ROCm 7.2.3; entradas hasta 60 fotogramas de video por unidad de audio de un segundo |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o 5.5 emplea una arquitectura MoE de 40 capas con 256 expertos enrutados (top-8) y un experto compartido, con 35.000 millones de parametros totales y unos 3.000 millones activos. Integra dos componentes: un Thinker para comprension linguistica y visual, y un Talker para generacion de voz, ambos con decodificacion conjunta en el stack de despliegue. Treinta de sus capas usan atencion lineal GDN (gated delta network) en lugar de atencion cuadratica, lo que reduce coste y latencia en secuencias largas de audio y video.

La bajada de cuantizacion W4A16 G128 mantiene activaciones y escalas en BF16 pero comprime los pesos lineales y MoE a INT4 agrupados de 128 en 128. La community card indica ademas que los 16 shards cuantizados son byte a byte identicos al checkpoint evaluado, por lo que los resultados de los benchmarks se conservan sin reentrenamiento. La model card no detalla el numero de tokens de preentrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO; si describe el mecanismo OmniAgent-Flow, que prioriza la generacion de habla y utiliza el tiempo restante para razonar y llamar a herramientas, y la capacidad de detectar interrupciones del usuario y cambios visuales en tiempo real.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto, imagen y video) con chat por `/v1/chat/completions`.
- Interaccion audiovisual full-duplex: video y audio continuos sincronizados, con voz bidireccional mediante `/v1/realtime` (WebSocket compatible con OpenAI Realtime).
- Comprension de audio (MMAU-mini) y matematica visual (MathVista).
- Tool calling y function calling en tiempo real, incluyendo capacidad de revisar instrucciones mientras se ejecutan herramientas.
- Comportamiento de agente con razonamiento multi-paso (mecanismo OmniAgent-Flow).
- Deteccion en tiempo real de interrupciones del usuario y de cambios en el contenido visual.
- Entrada de hasta 60 fotogramas de video por unidad de audio de un segundo para asistencia visual en vivo.
- Soporte parcial de chino e ingles; no se declaran mas idiomas.
- Compatibilidad con el SDK de Python de OpenAI (`AsyncOpenAI.realtime.connect`), validada con salida de audio WAV mono de 24 kHz.

## Casos de uso

- Asistente visual en tiempo real: el modelo puede consumir hasta 60 fotogramas por segundo de audio y mantener conversacion hablada, lo que permite asistir a una persona que describe o ensena entorno en directo (soporte tecnico remoto, accesibilidad).
- Atencion al cliente por voz: el endpoint `/v1/realtime` ofrece interaccion bidireccional y deteccion de interrupciones, adecuado para dialogos multi-turno donde el usuario corrige o interrumpe.
- Agente de escritorio con control de herramientas: el modelo de la comunidad FlagDive se construye sobre MiniCPM-o 5.5 y ejemplifica agentes de escritorio con llamadas a herramientas en tiempo real.
- Automatizacion de herramientas mientras se habla: OmniAgent-Flow permite lanzar un tool call y, mientras tanto, seguir generando habla; util para asistentes que consultan APIs (calendario, buscador, telemetria) durante la conversacion.
- Analisis de video en vivo para vigilancia o monitorizacion industrial: el modelo compara cambios visuales entre fotogramas y avisa por voz o texto sin esperar a que termine un clip completo.
- Evaluacion de agentes full-duplex en investigacion: benchmarks como FDB-V3-Full (tool calling full-duplex) y Perf5 Duplex (latencia y goodput) sirven para medir agentes conversacionales con herramientas, y el stack SGLang expone tanto HTTP como WebSocket para reproducir los experimentos.
- Prototipos sobre estaciones AMD de escritorio: con el Ryzen AI Max+ 395 y el contenedor FlagOS preempaquetado, se puede levantar un servicio multimodal y de voz sin GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados en la model card para el checkpoint W4A16 G128 (los 16 shards son identicos byte a byte al evaluado):

| Benchmark | Division / configuracion | Metrica | Resultado |
|---|---|---|---|
| MathVista | `testmini` (200 muestras, EvalScope) | Precision | 75,0 % (150/200) |
| MMAU-mini | Comprension de audio (1.000 muestras) | Precision | 70,7 % (707/1000) |
| FDB-V3-Full | Tool calling full-duplex (100 grabaciones) | F1 de seleccion de herramienta | 96,6 % (89 completos / 11 parciales) |
| Perf5 Duplex | Flujo unico, 295 unidades, Flow de 10 pasos | Primer audio / P95 por unidad | 5859,05 ms / 1347,92 ms |
| Perf5 Duplex | Flujo unico, 295 unidades, Flow de 10 pasos | Goodput / tasa de fallos | 0,8517 stream/GPU / 9,49 % (28/295) |

Datos de evaluacion del modelo base recogidos en la introduccion de la model card (sin tabla detallada): 76,6 en Omni-StreamingEval, media de 86,4 en las cuatro tareas de habla de FDB v1.5, 60,0 % Pass@1 en tool calling en tiempo real y 35,0 en OmniLiveAct. Ademas, la comunidad FlagOS reporta una reduccion del 46 % en la latencia P95 de procesamiento de unidades de audio respecto a la implementacion nativa al ejecutar cuatro sesiones de voz full-duplex simultaneas en una unica NVIDIA H100.

Verificacion funcional del lanzamiento `20261230-rc1` sobre AMD Ryzen AI Max+ 395 (`gfx1151`): integridad de 16 shards, 94.421 tensores y 54/54 ficheros con SHA-256 correcto; chat de texto y vision con respuestas correctas (`Beijing`, `Green`, `Beijing`); voz nativa realtime con 12/12 unidades y 5,72 s de WAV mono a 24 kHz; cliente OpenAI con 2,56 s de WAV; y aciertos de kernel de KV-cache Triton BF16 con anchos de fila 512 y 768 sin errores JIT.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22 GiB de pesos en el formato W4A16 G128 (16 shards, 54 ficheros verificados), mas memoria para KV-cache y activaciones BF16. El repositorio ocupa 23,4 GB. No se ha publicado una estimacion cerrada de VRAM total en la informacion disponible.
- Plataforma validada de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (`gfx1151`), ROCm 7.2.3. Es hardware de consumo de gama alta con memoria unificada, no una GPU de datacenter.
- GPU de datacenter: la model card menciona ejecuciones en NVIDIA H100 (cuatro sesiones full-duplex simultaneas y reduccion del 46 % de la latencia P95), pero no detalla el consumo de VRAM en esa configuracion.
- Cableado y cuantizacion: al ser un checkpoint W4A16 empaquetado con kernels FlagGems y `custom_code`, la ejecucion esta orientada al stack FlagOS/ROCm sobre `gfx1151`; el uso en otras GPU o en GPUs NVIDIA no se documenta en esta ficha.
- Opciones de despliegue: imagen de contenedor FlagOS lista para Podman/Docker (rootful Podman en Linux x86-64), SGLang 1.0.0 con `sglang-plugin-FL` 0.1.0, endpoints HTTP `/v1/chat/completions` y WebSocket `/v1/realtime`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Entorno probado: Python 3.12.12, PyTorch 2.13.0+git733fca1, Transformers 5.19.0, OpenAI SDK 3.61.0, WebSockets 17.4, FlagTree 0.7.0+amd3.6.
- Latencia y throughput estimados: primer audio de 5859,05 ms y P95 por unidad de 1347,92 ms en flujo unico con 295 unidades y Flow de 10 pasos; goodput de 0,8517 stream/GPU y tasa de fallos del 9,49 % en la misma prueba.
- Captura de grafos HIP: habilitada para los decodificadores Thinker y Talker en el stack SGLang.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (base, ModelBest) | 35B totales / ~3B activos (MoE) | No detallada en la informacion | Omni-modal full-duplex con voz y video | Apache 2.0 (checkpoint base no verificado aqui) | ModelScope y Hugging Face segun la model card |
| MiniCPM-o-5.5-W4A16-amd-FlagOS (esta ficha) | 35B totales / ~3B activos, INT4 G128 | 8.192 tokens servidos por SGLang | Distribucion cuantizada para AMD `gfx1151` | Apache 2.0 | Hugging Face, 0 descargas |
| Otros despliegues FlagOS de MiniCPM-o 5.5 | Mismo modelo base | No disponible | Adaptaciones a otros aceleradores (T-Head, NVIDIA, Ascend, etc.) | Apache 2.0 segun la model card | ModelScope y Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos omni-modales de terceros (asistentes de audio y video full-duplex) en parametros, contexto o rendimiento, por lo que la comparativa se limita a las variantes de la familia MiniCPM-o 5.5 descritas en la model card.

## Limitaciones y advertencias

- Cobertura linguistica limitada: solo se declaran chino e ingles; no hay garantia de calidad en castellano ni en otros idiomas.
- Capacidad de servicio acotada a 8.192 tokens en el stack SGLang publicado, lo que restringe conversaciones y documentos largos.
- Riesgo de alucinacion propio de modelos generativos, especialmente en respuestas habladas en tiempo real donde el margen de razonamiento es corto (OmniAgent-Flow prioriza la generacion de voz).
- La cuantizacion INT4 W4A16 puede degradar ligeramente la precision frente al checkpoint BF16 original, aunque la model card no cuantifica la perdida; los benchmarks reportados corresponden al propio checkpoint cuantizado.
- Riesgo de sobreajuste de evaluacion: los resultados los publica la comunidad desarrolladora y solo cubren cuatro benchmarks; no hay evaluacion independiente.
- Restricciones de despliegue: la validacion end-to-end se limita a AMD Ryzen AI Max+ 395 con ROCm 7.2.3 y kernels FlagGems, y el checkpoint requiere `custom_code`; no se documenta compatibilidad con CUDA, llama.cpp u otros servidores.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede incluir componentes o datos con condiciones adicionales no detalladas en la informacion disponible.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, y fecha de creacion coincidente con la fecha de la ficha; es un artefacto recien publicado y conviene validarlo en produccion antes de depender de el.
- Advertencia de la propia fuente: el recuento de parametros no esta verificado y el tamano de pesos o VRAM no debe inferirse a partir del mismo.
- El marco legal de uso de contenido audiovisual capturado en tiempo real (privacidad, consentimiento, retencion de datos) recae sobre el desplegador y no se cubre en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-o-5.5-W4A16-amd-FlagOS
- SGLang: https://github.com/sgl-project/sglang
- FlagGems: https://github.com/FlagOpen/FlagGems
- FlagTree: https://github.com/FlagOpen/FlagTree
- FlagDive (agente de escritorio sobre MiniCPM-o 5.5): enlace no disponible en la informacion proporcionada
- ModelScope (checkpoints de MiniCPM-o 5.5): enlace no disponible en la informacion proporcionada

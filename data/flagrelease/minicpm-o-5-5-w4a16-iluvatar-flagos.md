# FlagRelease/MiniCPM-o-5.5-W4A16-iluvatar-FlagOS

## Resumen

MiniCPM-o-5.5-W4A16-iluvatar-FlagOS es la distribucion cuantizada a W4A16 del modelo omni-modal MiniCPM-o 5.5 de ModelBest, adaptada por la comunidad FlagOS para aceleradores Iluvatar CoreX (en concreto la tarjeta MR-V100). El modelo original es un agente multimodal que soporta interaccion audiovisual full-duplex nativa: recibe audio y video de forma continua y responde por voz en tiempo real, ademas de ejecutar tool calling durante la conversacion.

La arquitectura es un transformer Mixture-of-Experts de 35.000 millones de parametros totales con unos 3.000 millones activos por inferencia (35B-A3B), 40 capas y 256 expertos enrutados con top-8 mas un experto compartido. La version distribuida en este repositorio aplica cuantizacion simetrica INT4 con grupo G128 y escalas/activaciones en BF16, reduciendo el checkpoint a unos 22 GiB (16 shards, 54 archivos verificados).

Su relevancia ahora radica en que permite desplegar el modelo completo, incluida la via de voz full-duplex mediante la API OpenAI Realtime WebSocket (`/v1/realtime`), sobre hardware no-NVIDIA usando el stack FlagOS (SGLang + sglang-plugin-FL, FlagGems, FlagTree y FlagCX), con un Docker preempaquetado listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal omni (lenguaje + vision + audio); decoder Thinker (lenguaje) y Talker (voz) con atencion lineal GDN |
| Parametros totales | 35.000 millones (35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones por inferencia |
| Longitud de contexto | 8.192 tokens en el servicio HTTP multimodal segun la model card |
| Tipos de cuantizacion | W4A16 simetrica INT4 G128 (`pack-quantized`), escalas y activaciones en BF16; checkpoint de 16 shards y unos 22 GiB |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, compressed-tensors; `custom_code`; requiere `sglang-plugin-FL` |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 es un modelo omni-modal de arquitectura MoE con 35B parametros totales, 40 capas y 256 expertos enrutados (top-8) mas un experto compartido, de los cuales se activan unos 3B por inferencia. Integra dos decodificadores diferenciados: un Thinker para lenguaje y razonamiento y un Talker para generacion de voz, ambos con captura de CUDA-graph en el stack de servicio. Incorpora atencion lineal (kernels FLA/GDN) y un mecanismo denominado OmniAgent-Flow que prioriza la generacion de voz y utiliza el tiempo restante para razonamiento y tool calling durante la interaccion full-duplex.

El modelo procesa audio y video sincronizados de forma continua, aceptando hasta 60 frames de video por cada unidad de audio de un segundo, detecta interrupciones del usuario y cambios visuales en tiempo real y permite revisar instrucciones mientras las herramientas estan en ejecucion. La model card no detalla el volumen ni la composicion del corpus de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles. La cuantizacion W4A16 G128 se aplica sobre los 16 shards cuyos pesos son identicos byte a byte al checkpoint evaluado.

## Capacidades

- Generacion de texto, razonamiento y comprension de imagenes y video, con capacidades matematicas y de analisis visual.
- Comprension de audio y generacion de voz en tiempo real (salida WAV mono a 24 kHz).
- Interaccion audiovisual full-duplex: entrada continua de video y audio con respuesta de voz simultanea.
- Deteccion de interrupciones del usuario y de cambios visuales en tiempo real.
- Tool calling y function calling en tiempo real, con capacidad de revisar instrucciones mientras las herramientas estan en marcha.
- Comportamiento de agente multimodal con flujo multi-paso (mecanismo OmniAgent-Flow).
- Soporte de la API OpenAI Realtime WebSocket (`/v1/realtime`) y de chat multimodal HTTP (`/v1/chat/completions`) con SDK de OpenAI.
- Multilingue en chino e ingles.
- Modo de razonamiento y herramientas durante interacciones en curso.

## Casos de uso

- Asistente de voz en tiempo real: el modelo gestiona sesiones de audio bidireccionales mediante `/v1/realtime`, detecta interrupciones y responde en WAV mono 24 kHz; es adecuado por su soporte full-duplex nativo y la integracion con SGLang.
- Agente de escritorio (FlagDive): la propia comunidad FlagOS ha abierto FlagDive como agente de escritorio basado en MiniCPM-o 5.5, que consume video y audio continuos para ejecutar herramientas mientras el usuario dicta ordenes.
- Atencion al cliente con contexto visual: con hasta 60 frames de video por unidad de audio de un segundo, puede atender videollamadas de soporte tecnico, identificar productos o errores en pantalla y responder por voz.
- Agente de tool calling en directo: la evaluacion FDB-V3-Full reporta un F1 de 97,0% en seleccion de herramientas, lo que lo hace apto para agentes que consultan APIs o ejecutan acciones durante una conversacion de voz.
- Analisis de documentos e imagenes tecnicas: la puntuacion de 78,5% en MathVista testmini (157/200) indica capacidad de razonamiento visual-matematico para revisar graficos, diagramas o capturas.
- Comprension de audio y transcripcion asistida: con 70,8% en MMAU-mini (708/1000) puede servir de apoyo en tareas de analisis de audio y clasificacion de contenidos sonoros.
- Despliegue en hardware no-NVIDIA: con el Docker de FlagOS y los kernels FlagGems W4A16 para Iluvatar MR-V100, permite servir el modelo completo en aceleradores Iluvatar CoreX.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Metrica | Resultado |
|---|---|---|---:|
| MathVista | `testmini` (200 muestras, EvalScope) | Accuracy | 78,5% (157/200) |
| MMAU-mini | Comprension de audio (1.000 muestras) | Accuracy | 70,8% (708/1000) |
| FDB-V3-Full | Tool calling full-duplex (100 grabaciones) | Tool Selection F1 | 97,0% (89 completos / 11 parciales) |
| Perf5 Duplex | Flujo unico, 295 unidades (1 GPU) | Unit Lag P50 / P95 | 158,44 ms / 804,12 ms |
| Perf5 Duplex | Flujo unico, 295 unidades (1 GPU) | Goodput / Miss Rate | 0,9252 stream/GPU / 2,71% (8/295) |

Segun la model card, los resultados de evaluacion de ModelBest reportan 76,6 en Omni-StreamingEval, una media de 86,4 en las cuatro tareas de voz de FDB v1.5, 60,0% Pass@1 en tool calling en tiempo real y 35,0 en OmniLiveAct. Ejecutando cuatro sesiones de voz full-duplex simultaneas en una H100, FlagOS redujo la latencia de procesamiento de audio P95 un 46% frente a la implementacion nativa.

Verificacion funcional del release (`20261230-rc1`) en Iluvatar MR-V100: 16 shards, 94.421 tensores y 54/54 archivos con SHA-256 correcto; chat de texto y vision con respuestas correctas; voz nativa `/v1/realtime` con 12/12 unidades y WAV de 6,12 s; SDK de OpenAI con WAV de 2,82 s; kernels de KV-cache Triton BF16 de anchura 512 y 768 con 0 errores JIT.

## Requisitos de hardware

- Checkpoint cuantizado W4A16 G128 de aproximadamente 22 GiB en 16 shards, mas overhead de activaciones y KV-cache en BF16.
- Configuracion probada: 1x Iluvatar MR100 (MR-V100, 32 GiB) con driver CoreX 5.0.0 y runtime CoreX 5.0.1.
- Host Linux x86-64, Python 3.12.13, PyTorch 2.13.0+corex.5.0.1, Transformers 5.27.1.
- Escalon de inferencia: SGLang 1.0.0 con sglang-plugin-FL 0.1.0, SDK de OpenAI 3.76.1 y WebSockets 17.4.
- Stack FlagOS: FlagTree 0.7.1a1+iluvatar3.6, FlagGems 5.5.0.dev20261129, FlagCX 0.14.1+corex5.0.1.
- La model card menciona adaptaciones del ecosistema FlagOS a 11 chips (T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Kunlunxin, Hygon, Iluvatar CoreX, Apple y AMD), aunque la verificacion de este repositorio se ha realizado solo en Iluvatar MR-V100.
- No se proporcionan datos sobre aptitud para GPU de consumo ni latencias en otras plataformas; no disponible.
- Despliegue mediante imagen Docker de FlagOS disponible en Harbor, con servidor HTTP y WebSocket OpenAI-compatible.
- Latencia y throughput medidos en el Perf5 Duplex single-stream: 158,44 ms de lag P50 y 804,12 ms P95, con goodput de 0,9252 stream/GPU y tasa de fallo del 2,71%.

## Comparativa con modelos similares

No se han publicado comparativas directas en la informacion disponible; los modelos comparables en la misma categoria (omni-modal con voz full-duplex y tool calling) no se detallan en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-o-5.5-W4A16-iluvatar-FlagOS | 35B totales / ~3B activos (MoE) | 8.192 tokens (servicio HTTP) | Apache 2.0 | Hugging Face (FlagRelease) | Cuantizado W4A16 G128 para Iluvatar MR-V100 |
| MiniCPM-o 5.5 (original) | 35B totales / ~3B activos (MoE) | No disponible en la informacion | Apache 2.0 | ModelScope y Hugging Face segun la model card | Checkpoint original de ModelBest; el repositorio no detalla su cuantizacion |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No hay datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Idiomas: la model card declara solo chino e ingles; el rendimiento en castellano no esta verificado.
- Contexto limitado: el servicio multimodal HTTP trabaja con capacidad de 8.192 tokens, menor que modelos con ventanas de 32k o mayores.
- Riesgo de alucinacion habitual en modelos generativos; no hay datos de calibracion o evaluacion de hallucinations en la informacion disponible.
- Sesgos: no se documentan analisis de sesgo en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar la licencia del modelo original y de las dependencias (SGLang, FlagGems, CoreX, drivers de Iluvatar) antes de produccion.
- Hardware restringido: la verificacion solo cubre Iluvatar MR-V100 con CoreX 5.0.1 y PyTorch especifico; otros aceleradores no han sido validados en este release.
- Requisitos de software muy especificos: `custom_code`, `sglang-plugin-FL` y ramas concretas de FlagTree/FlagGems/FlagCX; versiones distintas pueden romper la integracion.
- El recuento de parametros del repo no esta verificado y no se debe inferir tamano ni VRAM a partir del mismo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un release reciente y poco testeado por la comunidad.
- La evaluacion reportada por ModelBest puede no ser directamente reproducible fuera de su entorno; las metricas de latencia dependen del hardware y del stack.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-o-5.5-W4A16-iluvatar-FlagOS
- ModelScope: disponible segun la model card (enlace no proporcionado)
- Repositorio sglang-plugin-FL (PR #271): mencionado en la model card, enlace no disponible
- Agente de escritorio FlagDive: mencionado en la model card, enlace no disponible
- Documentacion FlagOS, FlagGems y FlagTree: mencionados en la model card, enlaces no disponibles

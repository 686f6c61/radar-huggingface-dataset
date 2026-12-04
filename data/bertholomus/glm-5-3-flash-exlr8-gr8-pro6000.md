# bertholomus/glm-5.3-flash-exlr8-gr8-pro6000

## Resumen

`bertholomus/glm-5.3-flash-exlr8-gr8-pro6000` es una recipe card, no un modelo con pesos propios. Describe cómo servir el modelo `zai-org/GLM-5.3-Flash` (desarrollado por Z.ai) sobre una única GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB, a su ventana de contexto completa de 1.048.576 tokens, con decodificación especulativa DFlash2 y tool calling. Los pesos reales se descargan en el primer arranque desde `kindlingai/glm-5.3-flash-exlr8-k2-k3-k4`, una versión exlr8 (cuantizada en expertos) del modelo base.

El interés de esta ficha es doble: por un lado documenta el modelo GLM-5.3-Flash y sus capacidades; por otro, documenta una receta de despliegue concreta con cifras medidas de rendimiento en hardware de gama profesional. La receta la mantiene el usuario bertholomus dentro del ecosistema KindlingAI (Matt Mastracci, Chuck, Steve y Bertholomus AI), con motor de inferencia `gr8` v1.7.0 parcheado para una sola RTX PRO 6000.

La relevancia actual reside en que demuestra que un modelo de contexto de 1M tokens puede servirse en una sola GPU de 96 GB con velocidades de decodificación de 95-193 tok/s en configuraciones de cuantización agresiva de expertos (2,01 bits por peso en expertos), manteniendo tool calling, modo thinking y caché de prompt alineada. La licencia es MIT tanto para la receta como para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (según pesos base GLM-5.3-Flash; detalles exactos no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero no se indican cifras) |
| Longitud de contexto | 1.048.576 tokens (`max_model_len` 1.048.576, `CAP=1048640`) |
| Tipos de cuantizacion | Expertos en 2,01 bpw (`bit201`, TUNE=speed) y 3 bits completos (`k3`, TUNE=quality); KV cache en int4 (`KV_FORMAT=int4`); `k4` (max-quality) no medido en esta imagen |
| Idiomas soportados | no disponible |
| Licencia | MIT (receta y modelo base GLM-5.3-Flash de Z.ai) |
| Formato de pesos | Pesos exlr8 descargados desde `kindlingai/glm-5.3-flash-exlr8-k2-k3-k4`; formato exacto (safetensors/GGUF) no disponible en la información proporcionada |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna de GLM-5.3-Flash más allá de que es un modelo de lenguaje de tipo Mixture of Experts servido con cuantización selectiva de expertos (exlr8). La receta emplea el motor `gr8` v1.7.0 con parches para una sola RTX PRO 6000 Blackwell (`sm_120a`), incluyendo decodificación especulativa DFlash2 mediante un drafter separado (`incoai/GLM-5.3-Flash-DFlash2`, Apache-2.0) activado por defecto y desactivable con `DFLASH=0`.

El despliegue usa caché de prompt alineada (`FLASH_CACHE=aligned`), 4 sesiones concurrentes (`SESS=4`) y KV cache en int4. En modo `TUNE=speed` (bit201) el 91,8% de los slabs de expertos residen en VRAM (67,50 GiB) con 6,00 GiB en RAM host fijada; en modo `TUNE=quality` (k3) solo el 60,8% de los expertos caben en VRAM (67,50 GiB) y se requieren 43,50 GiB de RAM host fijada. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto en modo chat completions (API compatible con `/v1/chat/completions`).
- Modo thinking con control de presupuesto (smoketest valida thinking on/off/budget).
- Tool calling automático y forzado, con devolución estructurada de `tool_calls` y `finish_reason=tool_calls`.
- Streaming de tokens y logprobs.
- Cumplimiento exacto de `max_tokens` y rechazo controlado al superar el límite de contexto.
- Razonamiento multi-paso en sesiones de agente largas (RealMark con `--probe --lanes 1 2 4`).
- Manejo de contexto muy largo (needle encontrado a 128K tokens; ventana de hasta 1M tokens).
- Capacidad de conteo y tareas estructuradas (smoketest: contar hasta 200 en 3/3 ejecuciones limpias).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de código de contexto largo: con 1M tokens de ventana, el modelo puede mantener en contexto un repositorio completo o varios ficheros y razonar sobre ellos en una sola sesión; la receta mide 48/48 tareas completadas en RealMark con ~95K tokens de contexto por lane.
- Asistentes con tool calling en producción: el modelo devuelve `tool_calls` estructurados, integrándose en pipelines que orquestan APIs, bases de datos o ejecución de comandos.
- Análisis de documentos extensos: contratos, informes o expedientes de cientos de miles de tokens caben en una sola pasada, evitando chunking y pérdida de contexto entre fragmentos.
- Servicio multi-sesión en una sola GPU: con `SESS=4` y 141,9 tok/s agregados en 4 streams, es viable atender a varios usuarios concurrentes en un único RTX PRO 6000.
- Razonamiento con presupuesto de thinking: tareas que requieren deliberación (matemáticas, planificación) pueden usar el modo thinking con presupuesto controlado, y tareas rápidas pueden desactivarlo.
- Investigación y evaluación de modelos: la receta reproducible (imagen fijada por digest, logs y JSON en `docs/results`) sirve para reproducir benchmarks de contexto largo y agentes en hardware concreto.
- Despliegue on-premise con licencia permisiva: al ser MIT tanto la receta como el modelo base, encaja en entornos corporativos que requieren autoalojamiento sin restricciones de uso comercial.
- Extracción estructurada y generación de JSON: el modo structured alcanza 180,0 tok/s en single-stream, adecuado para pipelines de extracción de datos.

## Benchmarks y rendimiento

Medido el 2026-11-29 sobre 1× RTX PRO 6000 Blackwell Max-Q (96 GB), `CAP=1048640`, `SESS=4`, `KV_FORMAT=int4`, `DFLASH=1`, `FLASH_CACHE=aligned`.

Decodificación single-stream (gr8 bench, 512 tokens, mediana de 6, IC 95%), TUNE=speed (bit201):

| Tarea | tok/s (IC 95%) |
|---|---:|
| Código | 167,8 (161,1–176,5) |
| Prosa | 95,6 (91,6–98,9) |
| Estructurado | 180,0 (169,9–187,3) |
| Conteo | 192,9 (191,6–194,4) |

Múltiples streams simultáneos (total tok/s, por stream entre paréntesis), TUNE=speed:

| 1 stream | 2 streams | 4 streams |
|---:|---:|---:|
| 120,2 (126,9) | 116,2 (72,9) | 141,9 (47,6) |

Prefill en frío (gr8 bench, prompts con salt), TUNE=speed:

| Prompt | prefill tok/s | primer token | primer token, repetición cacheada |
|---|---:|---:|---:|
| 8K | 2.848 | 2,89 s | 0,12 s |
| 32K | 2.828 | 11,58 s | 0,84 s |
| 128K | 2.670 | 49,04 s | 0,93 s |

Sesiones de agente largas (RealMark `957f600`, `--probe --lanes 1 2 4`, reasoning effort low), TUNE=speed: RIPAL 1.991,8 (calificación C-), 48/48 tareas completadas, sin errores transitorios. Decodificación total 90,6 / 125,4 / 186,6 tok/s a 1 / 2 / 4 lanes, con ~95K / ~84K / ~76K tokens de contexto por lane.

TUNE=quality (k3, expertos a 3 bits completos): decodificación single-stream 51,7 / 45,0 / 54,2 / 55,6 tok/s (código / prosa / estructurado / conteo); 1/2/4 streams 50,1 / 42,8 / 45,1 tok/s totales; prefill en frío 1.310 / 1.289 / 1.244 tok/s a 8K / 32K / 128K. Smoketest 14/14 y needle a 128K encontrado (131.127 tokens). RealMark no se ejecutó en k3 con esta imagen.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- GPU: 1× NVIDIA RTX PRO 6000 Blackwell (96 GB GDDR7, `sm_120a`), edición Max-Q en las mediciones.
- VRAM: 67,50 GiB en ambos modos de cuantización (bit201 y k3).
- RAM host fijada: 6,00 GiB en TUNE=speed (91,8% de expertos en VRAM); 43,50 GiB en TUNE=quality (60,8% de expertos en VRAM).
- Almacenamiento: ~88 GB de descarga en el primer arranque (bit201) hacia `GR8_CACHE`; arranque desde NVMe local en 15 s.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) por el tamaño del modelo y de la caché KV a 1M de contexto.
- Despliegue: imagen Docker fijada por digest (`ghcr.io/bertholomus/gr8@sha256:e6e1727b...`), orquestada con `docker compose`; API expuesta en `http://127.0.0.1:8100/v1`.
- Motor: gr8 v1.7.0 con parches para una RTX PRO 6000; cambios ofrecidos upstream en `kindlingai/gr8#691`.
- Throughput y latencia: ver tabla de benchmarks; prefill de ~2.670-2.848 tok/s y decodificación de 95,6-192,9 tok/s en single-stream según tarea (TUNE=speed).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (mismo tamaño o misma tarea) con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Esta ficha describe una recipe card sin pesos: el repositorio no contiene el modelo, solo la configuración de despliegue; los pesos se descargan en el primer arranque desde `kindlingai/glm-5.3-flash-exlr8-k2-k3-k4`.
- El drafter DFlash2 (`incoai/GLM-5.3-Flash-DFlash2`) se descarga desde el repositorio de Inco AI y no se redistribuye; su licencia es Apache-2.0 y su disponibilidad futura no está garantizada por la receta.
- `gr8 bench` reporta `prompt cache report: FAIL` porque el campo `cached_tokens` de la API lee 0; la caché funciona (repeticiones cacheadas devuelven primer token en 0,12-0,93 s), pero la métrica oficial no es fiable.
- RealMark registra fallos de lookup y corrupciones de palabras en algunas tareas de edición de contexto largo.
- `TUNE=max-quality` (k4) no se midió en esta imagen; no hay datos de rendimiento para esa configuración.
- Las mediciones se tomaron en un host con otras dos GPUs ejecutando trabajos y con carga variable; los meta ficheros en `docs/results/*.meta.txt` documentan la carga inicial de cada ejecución.
- En TUNE=quality solo el 60,8% de los expertos caben en VRAM, lo que implica dependencia de RAM host fijada (43,50 GiB) y prefill cuatro veces más lento que en bit201.
- No hay información sobre sesgos, tasas de alucinación ni cobertura idiomática del modelo base.
- La receta no está afiliada ni respaldada por Z.ai, Inco AI ni NVIDIA; el soporte depende del mantenedor del repositorio.
- La cuantización de expertos a 2,01 bpw puede degradar la calidad frente a los pesos originales de GLM-5.3-Flash; no se aportan métricas de calidad comparativas.

## Enlaces

- Hugging Face (recipe card): https://huggingface.co/bertholomus/glm-5.3-flash-exlr8-gr8-pro6000
- Pesos exlr8: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Drafter DFlash2: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Repositorio de la receta: https://github.com/bertholomus/glm-5.3-flash-exlr8-gr8-pro6000
- Motor gr8 (fork bertholomus): https://github.com/bertholomus/gr8
- Rama del motor usada: https://github.com/bertholomus/gr8/tree/beta-glm53f-pro6000-63eb8e7a
- Pull request upstream: https://github.com/kindlingai/gr8/pull/691
- Organización KindlingAI: https://github.com/kindlingai
- Motor gr8 (KindlingAI): https://github.com/kindlingai/gr8
- Benchmark RealMark: https://github.com/kindlingai/realmark
- Imagen Docker: ghcr.io/bertholomus/gr8@sha256:e6e1727b686bbf5543bdc7718c3e79cf2a7a07e02e4ca1d73d1fbda79a530eef

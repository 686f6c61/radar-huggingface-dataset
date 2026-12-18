# bucks-labs/bucks-stream-watchdog-gemma4-e2b-v0.1

## Resumen

Bucks-StreamWatchdog-Gemma4-E2B-v0.1 es un modelo vision-lenguaje (image-text-to-text) desarrollado por Bucks Labs LLC, obtenido mediante fine-tuning de `unsloth/gemma-4-E2B-it`. Su proposito es actuar como watchdog de calidad (QA) en emisiones en directo: monitoriza en tiempo real fuentes de navegador de OBS, rigs de avatar VTuber basados en MediaPipe, latencia de lip-sync, desajustes entre micro silenciado y habla, y picos de caida de frames, emitiendo informes JSON estructurados con una accion de recuperacion (`agent_recovery_action`).

El modelo se distribuye en dos formatos: pesos safetensors fusionados en 16 bits (subcarpeta `merged_16bit`, compatible con `transformers`) y un paquete GGUF cuantizado (Q4_K_M + proyector visual BF16-mmproj) para inferencia local con `llama.cpp`. La libreria declarada en el repositorio es MediaPipe y el tamano total del repo es de 14,8 GB.

Su relevancia radica en que demuestra un caso de uso muy especializado (supervision automatizada de produccion de streaming) con salida estrictamente estructurada, validada al 100 % frente a un esquema JSON, y con capacidad de ejecutarse en portatiles de consumo (8-16 GB de RAM) a velocidades de decenas de tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje multimodal derivada de Gemma 4 (clase `Gemma4ForConditionalGeneration`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens (configuracion usada en los benchmarks con `llama-server -c 8192`) |
| Tipos de cuantizacion | Q4_K_M (pesos del lenguaje) + BF16-mmproj (proyector visual); pesos fusionados en 16 bits (BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (subcarpeta `merged_16bit`) y GGUF (`gguf/`) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E2B-it`, un modelo multimodal de la familia Gemma 4 que procesa imagen y texto conjuntamente mediante un codificador visual y un proyector multimodal (`mmproj`) conectado a un modelo de lenguaje. El fine-tuning se realizo con Unsloth sobre el modelo base instruct, orientandolo a una tarea concreta de inspeccion visual de frames de emision y generacion de un informe JSON conforme a un esquema estricto (`stream_watchdog_report.schema.json`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la especializacion en salida estrictamente estructurada: el modelo base obtiene un 0,0 % de validez de esquema en el conjunto de evaluacion holdout, mientras que la version fine-tuned alcanza el 100 %. Ademas, el empaquetado GGUF incluye un proyector visual en BF16 (941,1 MiB) junto a los pesos del lenguaje en Q4_K_M (3,19 GiB), lo que permite inferencia multimodal local con `llama.cpp` en hardware de consumo. El limite de tokens visuales por imagen se configura con `image_processor.max_soft_tokens = 560`.

## Capacidades

- Inspeccion visual de frames de emision y generacion de informes estructurados en JSON con campos de estado (`pass`/`fail`), puntuacion de salud (`health_score`), categoria de defecto y cajas delimitadoras.
- Deteccion de defectos de produccion: colapso de rig de avatar (`avatar_rig_collapse`), latencia de lip-sync, desajuste entre micro silenciado y habla, picos de caida de frames.
- Localizacion de defectos mediante bounding boxes (IoU medio de 0,976 en el conjunto de evaluacion).
- Generacion de acciones de recuperacion (`agent_recovery_action`) orientadas a agentes automatizados.
- Cumplimiento estricto de esquema JSON (100 % de validez estricta en holdout).
- Procesamiento image-text-to-text (entrada de imagen y texto, salida de texto estructurado).
- Capacidades conversacionales heredadas del modelo base instruct (tag `conversational`).
- Soporte de tool calling y agentes multi-paso: no disponible como capacidad declarada explicitamente; la salida `agent_recovery_action` sugiere integracion en flujos de agente, pero no se documenta tool calling nativo.
- Capacidades multilingues: no disponibles (idiomas no declarados en el repositorio).

## Casos de uso

- Supervision de directos en OBS: el modelo analiza frames capturados de fuentes de navegador y escenas de OBS, devuelve un informe JSON con estado y puntuacion de salud, y permite disparar alertas o acciones correctivas automaticas cuando detecta fallos.
- Control de calidad de rigs VTuber con MediaPipe: compara el estado visual del avatar con el audio y detecta colapsos de rig o desajustes de lip-sync, usando las bounding boxes para senalar la region afectada.
- Monitorizacion de micro silenciado: detecta situaciones en las que hay habla pero el microfono esta silenciado, un fallo frecuente en emisiones en directo, y emite una accion de recuperacion.
- Deteccion de picos de caida de frames: analiza la salida visual del stream para identificar congelaciones o saltos y clasificarlos dentro de las categorias de defecto definidas.
- Agente autonomo de recuperacion: el campo `agent_recovery_action` de la salida puede consumirse por un orquestador que reinicie fuentes, reactive el micro o recargue el rig sin intervencion humana.
- Validacion en CI/CD de configuraciones de streaming: ejecutar el modelo sobre frames de prueba de una escena antes de emitir para verificar que la produccion cumple los umbrales de salud.
- Inferencia local en portatil de streaming: con el paquete GGUF Q4_K_M + BF16-mmproj (4,11 GiB totales) y un pico de 4,75 GiB de RSS en `llama-server`, puede ejecutarse en portatiles de 8-16 GB junto al software de emision.

## Benchmarks y rendimiento

Resultados del informe holdout publicado por el autor:

| Metrica | Base `gemma-4-E2B-it` | `Bucks-StreamWatchdog-v0.1` |
|---|---|---|
| Validez estricta de esquema | 0,0 % | 100,0 % |
| Exactitud exacta de estado | 0,0 % | 93,3 % |
| F1 pass/fail | 0,0 % | 100,0 % |
| Micro-F1 de categoria de defecto | 0,0 % | 91,8 % |
| MAE de health score | 848,47 | 4,95 |
| IoU medio de bounding boxes | 0,000 | 0,976 |
| Latencia media (s/frame) | 7,29 s | 5,68 s |

Benchmark en hardware de consumo (Apple M1 Max, 64 GB de memoria unificada, `llama.cpp 1.2.0` en modo Metal, `llama-server -ngl 99 -c 8192 --jinja --models-max 1`, paquete Q4_K_M + BF16-mmproj de 4,11 GiB):

| Metrica | Valor |
|---|---|
| Velocidad media de generacion en caliente | 58,61 tok/s (61,17 tok/s en caso limpio / 56,04 tok/s en localizacion de defecto) |
| Latencia media por frame en caliente | 3,35 s/frame (2,34 s limpio / 4,36 s defecto; 7,33 s en arranque en frio) |
| Memoria pico de `llama-server` (RSS) | 4,75 GiB |
| Cumplimiento estricto de esquema JSON local | 100,0 % |

Resultados por frame del conjunto de evaluacion:

| Frame | Ground truth | Prediccion | Health score (GT / pred) | Esquema valido | Prompt tok/s | Gen tok/s | Latencia en caliente |
|---|---|---|---|---|---|---|---|
| `watchdog_eval_0002` (`avatar_rig_collapse`) | fail | fail | 63 / 63 | Si | 613,62 | 56,04 | 4,364 s |
| `watchdog_eval_0003` (emision limpia) | pass | pass | 92 / 96 | Si | 616,54 | 61,17 | 2,340 s |

## Requisitos de hardware

- VRAM/RAM para inferencia: el paquete GGUF Q4_K_M + BF16-mmproj ocupa 4,11 GiB en disco (3,19 GiB de pesos del lenguaje + 941,1 MiB de proyector visual) y alcanza un pico de 4,75 GiB de RSS en `llama-server`; se libera a 0 GiB en reposo.
- GPU recomendadas: no se documentan GPU dedicadas; el benchmark publicado usa un Apple M1 Max con 64 GB de memoria unificada y aceleracion Metal con `-ngl 99`.
- Cabe en GPU de consumo: si, segun el autor cabe en portatiles de streaming de 8 GB y 16 GB con la cuantizacion Q4_K_M; no se especifican modelos concretos de GPU NVIDIA o AMD.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--mmproj` y `--jinja`), `transformers` con los pesos `merged_16bit` (`AutoProcessor` y `Gemma4ForConditionalGeneration`), y la libreria MediaPipe declarada en el repositorio. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: 58,61 tok/s de generacion media en caliente y 3,35 s/frame de latencia media en caliente en Apple M1 Max con Q4_K_M; 5,68 s/frame de latencia media en el benchmark holdout.

## Comparativa con modelos similares

No se dispone de datos publicados sobre modelos comparables de la misma categoria (watchdogs visuales especializados en QA de streaming). La unica referencia cuantitativa disponible es el modelo base del que deriva:

| Modelo | Parametros | Contexto | Validez de esquema | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bucks-labs/bucks-stream-watchdog-gemma4-e2b-v0.1` | No disponible | 8192 | 100,0 % | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| `unsloth/gemma-4-E2B-it` (base) | No disponible | No disponible | 0,0 % | No disponible en la informacion | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de un modelo base general, puede heredar sesgos del mismo.
- Riesgo de alucinacion: aunque la validez de esquema es del 100 %, la exactitud exacta de estado es del 93,3 % y la micro-F1 de categoria de defecto del 91,8 %, por lo que puede clasificar mal defectos concretos; el health score presenta un MAE de 4,95 puntos.
- Limitaciones de contexto o idioma: el contexto documentado es de 8192 tokens y los idiomas soportados no estan disponibles; la tarea esta orientada a informes JSON en el esquema definido, no a conversacion general.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; el modelo base `unsloth/gemma-4-E2B-it` puede tener condiciones adicionales que conviene verificar antes de produccion.
- Caveats para produccion: el modelo esta especializado en una unica tarea (watchdog de emision); usarlo fuera de ese dominio no esta validado. La latencia de 3,35 s/frame en caliente y 7,33 s en arranque en frio limita la frecuencia de muestreo en tiempo real. El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar VRAM. Los benchmarks publicados son del autor y no han sido replicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bucks-labs/bucks-stream-watchdog-gemma4-e2b-v0.1
- Sitio del autor: https://buckslabs.com
- Modelo base: `unsloth/gemma-4-E2B-it` (referenciado en la model card; URL no proporcionada en la informacion disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada (los resultados de busqueda web devueltos corresponden al equipo de baloncesto Milwaukee Bucks y no son relevantes para este modelo).

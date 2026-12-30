# bucks-labs/bucks-stream-watchdog-gemma4-e2b-v0.1

## Resumen

Bucks-StreamWatchdog-Gemma4-E2B-v0.1 es un modelo vision-language compacto desarrollado por Bucks Labs LLC, afinado (fine-tuned) a partir de `unsloth/gemma-4-E2B-it`. Su proposito es actuar como monitor periodico de emisiones de OBS y avatares VTuber: recibe capturas de fotogramas de la emision junto con telemetria estructurada en JSON (MediaPipe, audio, encoder) y devuelve un informe strictamente conforme a un esquema JSON con estado, puntuacion de salud, defectos detectados y accion de recuperacion recomendada.

El modelo esta disenado para muestreo periodico (cada 10-30 segundos), no para inferencia en tiempo real fotograma a fotograma; en un M1 Max rinde aproximadamente 3,35 s por fotograma. Se distribuye bajo licencia Apache-2.0 y con multiples formatos: GGUF Q4_K_M (3,43 GB) y el proyector multimodal BF16 per mmproj (0,99 GB), SafeTensors en 16 bits (unos 10,2 GB) y un adaptador LoRA bf16.

Su relevancia ahora radica en que cubre un nicho muy concreto (monitorizacion automatica de emisiones) con un modelo pequeno ejecutable en local, aunque su alcance sigue siendo limitado y en fase beta temprana. El contenido de la ficha se basa exclusivamente en la model card y la informacion del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer multimodal basada en Gemma 4 E2B (no se detallan mas especificaciones arquitectonicas) |
| Parametros totales | no disponible (la card advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como valor maximo; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (GGUF), BF16 (proyector mmproj y SafeTensors en 16 bits), adaptador LoRA bf16 |
| Idiomas soportados | Ingles unicamente (probado solo en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (merged_16bit), GGUF (Q4_K_M + BF16-mmproj), LoRA adapter (r=16, alpha=32) |

## Arquitectura y entrenamiento

Es un modelo vision-language basado en `unsloth/gemma-4-E2B-it`, adaptado mediante fine-tuning con LoRA (rango 16, alpha 32) y posteriormente fusionado (merged) a 16 bits. El pipeline declarado es `image-text-to-text` y la libreria asociada es MediaPipe. El modelo procesa imagenes RGB (PNG/JPEG) y texto (incluida telemetria JSON) con un limite de `--image-max-tokens 560`.

El entrenamiento se realizo sobre 500 fotogramas sinteticos o renderizados de emisiones OBS y avatares con telemetria asociada en ingles, con un conjunto de holdout disjunto de 60 fotogramas. No se especifican el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF/DPO.

## Capacidades

- Evaluacion de fotogramas de emision: clasifica defectos como `blank_browser_source`, `avatar_rig_collapse`, `lip_sync_desync`, `muted_mic_speech_mismatch`, `overlay_clipping` y `frame_drop_spike`.
- Salida estructurada estricta: genera JSON conforme a `schemas/stream_watchdog_report.schema.json` (Draft 2020-12) con `status`, `stream_health_score`, `summary`, `defects`, `telemetry_correlation` y `agent_recovery_action`.
- Razonamiento conjunto imagen + telemetria: cruza la captura visual con datos JSON de MediaPipe, audio y encoder para inferir anomalias.
- Generacion de texto en ingles (unico idioma probado).
- Integracion con pipelines locales via `llama.cpp`, LM Studio, Ollama o `transformers`.
- Capacidad de proponer acciones de recuperacion del OBS, orientadas a ser revisionadas antes de aplicarse.

## Casos de uso

- Monitorizacion periodica de emisiones OBS: cada 10-30 segundos se envia una captura y telemetria JSON; el modelo devuelve un informe estructurado con defectos y puntuacion de salud de la emision.
- Vigilancia de avatares VTuber: detecta colapsos de rigging o desincronizacion labial mediante la combinacion de captura visual y los campos `mouth_open_ratio` e `ik_joint_anomaly_score`.
- Comprobacion previa a emitir (pre-stream check): se ejecuta antes de lanzar la emision para verificar escena, fuentes y audio en busca de `blank_browser_source` o `muted_mic_speech_mismatch`.
- Alertado y registro local: el JSON de salida se puede validar con el esquema y almacenar para construir un historial de incidentes que un pipeline posterior procese.
- Supervision de encoder y calibrado de red: usa `dropped_frames_pct` y `fps` para detectar picos de fotogramas perdidos y correlacionarlos con la calidad percibida.
- Diagnostico asistido de sobreposiciones (overlays): identifica recortes de overlays (`overlay_clipping`) en emisiones con multiples capas graficas.
- Integracion en herramientas de automatizacion: como paso intermedio en un agente que decida si requiere aprobacion humana para cambiar escenas o recargar fuentes de OBS.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Validez estricta de esquema (holdout bf16, 60 fotogramas) | 100,0 % |
| Precision exacta de `status` (holdout bf16) | 93,3 % |
| Micro-F1 de categorias de defecto (holdout bf16) | 91,8 % |
| Modelo base sin guiado (referencia) | 0,0 % de validez estricta de esquema |
| Prueba en vivo Q4_K_M (27 dic 2026, 11 fotogramas, 11/11 JSON valido) | 100,0 % valido; 72,7 % (8/11) de aprobacion completa |
| Rendimiento de inferencia (M1 Max, por fotograma) | ~3,35 s |
| Pico de RSS de `llama-server` (Q4_K_M) | 4,75 GiB |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Todos los resultados provienen de la evaluacion interna del autor.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el modelo GGUF Q4_K_M pesa 3,43 GB y el proyector multimodal BF16 0,99 GB; el autor indica un pico de RSS de `llama-server` de 4,75 GiB.
- Ejecucion local: el autor usa `llama-server` con el Q4_K_M y el mmproj BF16 (`-ngl 99`, `-c 8192`, `--image-max-tokens 560`). Otros runtimes mencionados: llama.cpp, LM Studio, Ollama y `transformers` (con `subfolder="merged_16bit"`).
- GPU recomendada: no disponible de forma explicita; la carga Q4_K_M es lo bastante pequena para caber en GPU de consumo, pero el autor no detalla modelos concretos.
- Equipos de 8 GB: el autor advierte que ejecutarlo junto a OBS Studio, un juego o navegador y un tracker de VTuber es ajustado y puede provocar swapping o caida de fotogramas; recomienda 16 GB o mas de RAM o una maquina dedicada.
- Latencia: ~3,35 s por fotograma en M1 Max, lo que lo hace apto solo para muestreo periodico (cada 10-30 s), no para tiempo real.
- Uso en `transformers`: el subconjunto `merged_16bit` ocupa unos 10,2 GB en disco, por lo que requiere mas memoria que la variante cuantizada.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. El modelo parte de `unsloth/gemma-4-E2B-it`, pero no se proporcionan datos de rendimiento de ese modelo base en las tareas de monitorizacion de emisiones ni de otros modelos dedicados al mismo nicho.

## Limitaciones y advertencias

- Fase beta temprana: el propio autor la califica como "early beta"; no debe tratarse como un sistema de monitorizacion en produccion sin salvaguardas.
- Casos de fallo conocidos: en fotogramas con defectos compuestos puede pasar por alto `blank_browser_source` cuando hay otro defecto presente, y puede puntuar mal la severidad en puntuaciones de salud limite. Se recomienda anadir supresion de alertas repetidas y cooldowns en el llamador.
- Telemetria obligatoria: una captura estatica aislada no permite establecer desincronizacion de labios, micro silenciado o picos de fotogramas perdidos; es imprescindible incluir el JSON de telemetria en el prompt.
- Riesgo de alucinacion y salida invalida: el autor insiste en usar `temperature: 0.0`, `enable_thinking: false` y `max_tokens >= 1600`, y en no tratar jamas una salida vacia, truncada (`finish_reason="length"`), basura o JSON no valido como "pass".
- Contexto e idioma: probado solo en ingles y con fotogramas RGB; no hay garantias en otros idiomas ni en formatos distintos de PNG/JPEG.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribucion correspondientes.
- Memoria: en portatiles de 8 GB el autor advierte de riesgo de swapping y caida de fotogramas al convivir con OBS y el resto de aplicaciones.
- Privacidad: los fotogramas pueden capturar mensajes privados, notificaciones o rostros; se recomienda mantener la inferencia en local u obtener consentimiento explicito antes de almacenar capturas.
- Acciones de recuperacion: `agent_recovery_action` debe tratarse como consultiva y requerir aprobacion del usuario por defecto antes de disparar cambios de escena o recargas de fuentes.
- Nombres de ficheros: los GGUF conservan los nombres del modelo base (`gemma-4-E2B-it.Q4_K_M.gguf`, `gemma-4-E2B-it.BF16-mmproj.gguf`), por lo que deben descargarse en una carpeta dedicada para evitar colisiones con otros modelos E2B.
- Recuento de parametros: la informacion de Hugging Face indica que el recuento no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bucks-labs/bucks-stream-watchdog-gemma4-e2b-v0.1
- Organizacion Bucks Labs en Hugging Face: https://huggingface.co/bucks-labs
- Modelo base: `unsloth/gemma-4-E2B-it` (no se proporciona URL directa en la informacion disponible)
- Contacto del autor: support@buckslabs.com
- Las busquedas web no devolvieron enlaces tecnicos relacionados (los resultados hacian referencia al equipo de baloncesto Milwaukee Bucks).

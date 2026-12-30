# bucks-labs/bucks-visual-qa-gemma4-e4b-v0.2

## Resumen

Bucks-VisualQA-Gemma4-E4B-v0.2 es un modelo multimodal de tipo image-text-to-text desarrollado por Bucks Labs LLC, obtenido mediante un ajuste fino LoRA sobre `unsloth/gemma-4-E4B-it`. Resuelve dos tareas concretas de calidad visual y automatizacion de interfaz: la critica de defectos de UI (`audit`) y la localizacion y parseo de controles interactivos en pantalla (`ground` y `parse`). Es relevante porque integra esas tres funciones en un unico checkpoint de 4B, con salida JSON determinista y modo no-thinking, orientado a pipelines de pruebas de interfaz y a agentes de automatizacion web.

El entrenamiento se realizo en NVIDIA DGX Spark (GB10) con LoRA en bf16, `max_soft_tokens=560` y `train_on_responses_only=True`, sobre 1.400 ejemplos (650 de auditoria, 520 de grounding y 230 de parseo). La licencia Apache 2.0 y la disponibilidad en GGUF y SafeTensors permiten tanto el despliegue local como la integracion en stacks de transformadores. El alcance del recuento de parametros no esta verificado; no se infieren tamanos de pesos ni VRAM a partir de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4), ajustado por LoRA r=16, alpha=32 |
| Parametros totales | no disponible (alcance sin verificar; base E4B) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, BF16 (mmproj), SafeTensors 16 bits, LoRA bf16 |
| Idiomas soportados | ingles (solo probado en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E4B-it` y se ajusta con un adaptador LoRA en bf16 (`r=16, alpha=32`) entrenado con TRL/Unsloth bajo un modo JSON determinista y sin razonamiento (no-thinking). Se entrena para responder a tres tareas dentro del mismo checkpoint: `audit` (defectos de UI), `ground` (localizacion de un control) y `parse` (extraccion de hasta los 25 elementos interactivos principales). Las coordenadas se normalizan a enteros de 0 a 1000, con convencion invertida intencionadamente: las cajas usan `[y1, x1, y2, x2]` y los centros o puntos de clic usan `[x, y]`.

Los datos de entrenamiento suman 1.400 ejemplos (650 de auditoria, 520 de grounding y 230 de parseo), combinando capturas internas y sinteticas con muestras de grounding y parseo derivadas de WaveUI (150 en el conjunto). No se indica en la informacion disponible si se aplico RLHF o DPO; el autor cita `train_on_responses_only=True` y no describe etapas posteriores de alineamiento. La ventana de imagen se fija en `max_soft_tokens=560` en entrenamiento, valor que debe replicarse en inferencia para no degradar la localizacion de objetivos pequenos.

## Capacidades

- Generacion de texto e inspeccion visual de capturas RGB (PNG y JPEG).
- Auditoria de defectos de UI: `layout_overlap`, `text_clipping`, `blank_compositor`, `z_index_collision`, `missing_asset`, `stuck_loading_state` y `frame_pacing_hitch`, con cajas normalizadas y un `coder_handoff_prompt`.
- Localizacion de controles (`ground`): devuelve `found`, `action_type`, `target_label`, `bbox`, `click_point`, `confidence` y `ui_defect_warning`.
- Parseo de pantalla (`parse`): extrae hasta los 25 elementos interactivos principales con `id`, `role`, `label`, `bbox` y `center`.
- Salida JSON determinista en modo no-thinking, validable contra `schemas/visual_qa_report.schema.json` y `schemas/visual_grounding_report.schema.json`.
- No se ha confirmado soporte de tool calling, function calling, razonamiento multi-paso, agentes, audio o vision fuera de lo descrito; no disponible.

## Casos de uso

- Revision de regresiones visuales en CI: ejecutar `audit` sobre capturas de cada build y validar la salida JSON contra el esquema para detectar solapamientos, textos cortados o assets ausentes.
- Automatizacion de pruebas end-to-end asistida por grounding: usar `parse` para inventariar los 25 elementos interactivos de una pantalla y `ground` para localizar un boton concreto antes de un clic, siempre con confirmacion previa.
- Auditoria de aplicaciones de juego: analizar `layout_overlap`, `z_index_collision` y `frame_pacing_hitch` a partir de capturas junto con telemetria de fps y frames descartados.
- Monitorizacion visual de paneles y consolas: comparar capturas periodicas y generar `coder_handoff_prompt` con la descripcion del defecto para abrir incidencias automaticamente.
- Enrutado de tareas hacia parsers externos como NVIDIA NOCA: usar la salida de `parse` como entrada estructurada para el modulo `noca/parser`.
- Validacion previa al lanzamiento en modo sombra: integrar `audit` como revisor no bloqueante con registro de alertas y calibracion de umbrales antes de activarlo como criterio de aceptacion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| JSON valido en evaluacion Q4_K_M (20 frames, 27 de diciembre de 2026) | 20/20 (100,0 %) |
| Validez estricta de esquema | 18/20 (90,0 %) |
| Pasadas completas | 12/20 (60,0 %), frente a 6/20 antes del endurecimiento del pipeline |
| Click-in-box en holdout (ground) | 83,1 % |
| IoU medio (ground) | 0,581 |
| Recall de elementos (parse) | 73,8 % |
| Falsos positivos en barrido historico (25 de diciembre) | 11 de 11 frames marcados resultaron falsos positivos |
| Rendimiento en Apple M1 Max (llama.cpp Metal, Q4_K_M + BF16-mmproj) | 35,41 tok/s, latencia media 10,78 s, pico de RSS 6,72 GiB |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (5,33 GB) mas proyector mmproj BF16 (0,99 GB), con 6,72 GiB de RSS pico medidos en Apple M1 Max; se recomienda un minimo de 16 GB de RAM o VRAM. La variante `merged_16bit` ocupa unos 16,0 GB y requiere mas memoria.
- GPU recomendadas por modelo: el autor solo reporta medicion en Apple M1 Max con Metal; no se documentan resultados en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, el formato GGUF Q4_K_M con mmproj es posible en tarjetas consumer con al menos 8 GB de VRAM, aunque no hay datos de rendimiento verificados en ellas.
- Opciones de despliegue: `llama.cpp`, LM Studio y Ollama (con el `Modelfile` incluido en `gguf/`), `transformers` con `subfolder="merged_16bit"`, y Unsloth/PEFT con `subfolder="lora"`.
- Parametros de ejecucion obligatorios: `temperature: 0.0`, `chat_template_kwargs: {"enable_thinking": false}`, `max_tokens >= 1600` y `--image-max-tokens 560` en `llama-server` (el valor por defecto de 280 degrada el grounding de objetivos pequenos).
- Latencia y throughput: 10,78 s de media y 35,41 tok/s en M1 Max; no hay datos para GPU dedicadas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos comparables en localizacion visual y auditado de UI, por lo que la comparativa detallada queda como no disponible.

| Modelo | Funcion | Licencia | Disponibilidad | Datos de rendimiento |
|---|---|---|---|---|
| bucks-visual-qa-gemma4-e4b-v0.2 | Auditado de UI, grounding y parseo | Apache 2.0 | Hugging Face | IoU 0,581, click-in-box 83,1 %, recall 73,8 % |
| Modelos comparables de grounding visual | Grounding de UI | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Version beta temprana: los propios resultados del autor muestran 11 de 11 falsos positivos en un barrido historico, incluidos logos, lienzos vacios, barras de color y textos completamente visibles. No debe emplearse como bloqueante automatico sin calibracion de umbrales o verificacion humana.
- Grounding solo consultivo: mantener `task="ground"` en modo asesor o exigir confirmacion explicita antes de ejecutar clics, especialmente en controles destructivos.
- Salida no valida: una salida vacia, truncada (`finish_reason="length"`), con caracteres de control o con JSON fuera de esquema nunca debe interpretarse como `"pass"`. Se recomienda validar contra el esquema estricto y hacer un unico reintento con el error de validacion.
- Telemetria de frames: una imagen estatica no permite afirmar frame pacing; se requiere el JSON de telemetria (`fps`, `p99_frame_time_ms`, `dropped_frames`).
- Idioma e entradas: solo se ha probado en ingles y con capturas RGB en PNG y JPEG.
- Tarea de imagen: usar `--image-max-tokens 560`; el valor por defecto de 280 reduce la precision.
- Restricciones de licencia: Apache 2.0 permite uso comercial; conviene revisar los terminos del modelo base `unsloth/gemma-4-E4B-it`.
- Nomenclatura de archivos: los GGUF conservan los nombres de Gemma 4 (`gemma-4-E4B-it.Q4_K_M.gguf` y `gemma-4-E4B-it.BF16-mmproj.gguf`), por lo que deben descargarse en una carpeta dedicada.
- Entrenamiento limitado: 1.400 ejemplos y un conjunto derivado parcialmente de WaveUI; el alcance de generalizacion a interfaces no vistas no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bucks-labs/bucks-visual-qa-gemma4-e4b-v0.2
- Organizacion Bucks Labs: https://huggingface.co/bucks-labs
- Web del autor (proximamente): buckslabs.com
- Contacto: support@buckslabs.com
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it

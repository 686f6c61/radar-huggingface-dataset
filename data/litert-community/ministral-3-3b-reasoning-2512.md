# litert-community/Ministral-3-3B-Reasoning-2512

## Resumen

Ministral-3-3B-Reasoning-2512 en formato LiteRT-LM es una conversion cuantizada del modelo de razonamiento Ministral-3-3B-Reasoning-2512 de Mistral AI, preparada por la comunidad litert-community para su ejecucion en dispositivos (on-device) mediante el runtime LiteRT-LM de Google. El bundle `model.litertlm` (2,34 GB) incluye tokener y plantilla de prompt, y permite inferencia local en telefonos Android, Mac y navegador via WebGPU sin necesidad de servidor.

La conversion es solo de texto: conserva el decodificador de texto de Ministral-3 y descarta la torre de vision de Pixtral. El modelo usa cuantizacion int4 blockwise (bloque 32, simetrica, con clipping OCTAV) y embedding/lm_head atados en INT8, con una cache KV de 4096 tokens. Es relevante porque demuestra que un modelo de razonamiento de 3B parametros puede ejecutarse en un telefono moderno a 22,3 tokens/s de decodificacion y 213 tokens/s de prefill (Galaxy S26, GPU, LiteRT-LM v0.19.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de texto de Ministral-3; sin torre de vision) |
| Parametros totales | 3B (modelo base Ministral-3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 (cache KV) |
| Tipos de cuantizacion | int4 blockwise (bloque 32), simetrica, OCTAV clipping; embedding/lm_head en INT8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | litertlm (bundle LiteRT-LM, 2,34 GB) |

## Arquitectura y entrenamiento

La conversion deriva de mistralai/Ministral-3-3B-Reasoning-2512, un modelo de razonamiento de 3B parametros con decodificador transformer. El bundle LiteRT-LM empaqueta tokener, plantilla de prompt (formato nativo Mistral `[INST] ... [/INST]`, token de parada `</s>`) y metadatos del ejecutor en un unico archivo `model.litertlm` con secciones inferiores a 2 GiB. La cuantizacion aplicada es int4 blockwise con bloque 32, simetrica y clipping OCTAV, mientras que el embedding y el lm_head (atados) se mantienen en INT8.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la model card proporcionada. El 2026-11-16 se reemplazo `model.litertlm` por una version cuyo grafo de prefill/decode fue reescrito para GPU, sin cambios en los pesos; en Galaxy S26 GPU la nueva version decodifica 1,40-1,43 veces mas rapido y hace prefill 1,22-1,30 veces mas rapido que la anterior.

## Capacidades

- Generacion de texto con razonamiento paso a paso (modelo de razonamiento que produce un bloque de pensamiento antes de la respuesta final, delimitado por etiquetas `[thought]` y `[/thought]` en el CLI).
- Resolucion de problemas matematicos y aritmeticos de varios pasos (por ejemplo, el problema de la tunica en la model card: 3 bolts en total).
- Razonamiento multi-paso con presupuesto de tokens amplio.
- Inferencia on-device en Android (GPU y CPU), Mac y navegador via WebGPU.
- Formato de prompt nativo Mistral `[INST] ... [/INST]` con token de parada `</s>`.
- No dispone de vision (la torre Pixtral se elimina en esta conversion).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en movil sin conexion: el modelo resuelve problemas aritmeticos de varios pasos en el propio telefono (22,3 tokens/s en GPU de Galaxy S26), util para apps educativas o asistentes personales sin dependencia de nube.
- Asistentes locales de razonamiento en Android: integracion en apps nativas mediante el runtime LiteRT-LM (v0.19.0 o superior para la ruta GPU), con prefill de 213 tokens/s que permite respuestas interactivas.
- Demo web con WebGPU: el chat de LiteRT-LM carga `model.litertlm` (2,34 GB) en el navegador y ejecuta inferencia local, adecuado para prototipos y evaluacion rapida sin infraestructura.
- Procesamiento de prompts cortos en dispositivos edge: con cache KV de 4096 tokens, es apto para tareas de analisis o generacion de texto de longitud moderada en hardware con recursos limitados.
- Evaluacion de modelos de razonamiento en entornos de investigacion: permite comparar el comportamiento de un 3B de razonamiento cuantizado en GPU movil frente a CPU, con metricas de latencia y memoria publicadas.
- Aplicaciones de privacidad por diseno: al ejecutarse integramente en el dispositivo, los datos del usuario no salen del telefono, lo que encaja en escenarios de salud, finanzas personales o notas privadas con prompts cortos.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (no son benchmarks de calidad como MMLU o HumanEval):

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion | 22,3 tokens/s | Galaxy S26 GPU, LiteRT-LM v0.19.0 |
| Prefill | 213 tokens/s (1024 tokens) | Galaxy S26 GPU, LiteRT-LM v0.19.0 |
| Mejora vs. version anterior (decode) | 1,40-1,43x | Galaxy S26 GPU |
| Mejora vs. version anterior (prefill) | 1,22-1,30x | Galaxy S26 GPU |
| Asignacion GPU (kgsl_page_alloc) | 4,35 GB | Galaxy S26 GPU |
| Memoria pico CPU (VmHWM) | 4,69 GB | Galaxy S26 CPU |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: bundle de 2,34 GB en disco; asignacion GPU de 4,35 GB en Galaxy S26 durante la ejecucion; pico de memoria CPU de 4,69 GB (VmHWM).
- GPU recomendadas: GPU de Galaxy S26 (referencia medida); requiere LiteRT-LM 0.19.0 o superior en Android para la ruta GPU.
- Consumer GPU: no disponible (el formato litertlm esta orientado a dispositivos moviles y Mac, no a GPU de escritorio).
- Opciones de despliegue: runtime LiteRT-LM (CLI `litert-lm` desde 0.14.0 hasta 0.19.2; `litert_lm_main` compilado desde el repositorio google-ai-edge/litert-lm); ejecucion en navegador con WebGPU via la demo de chat.
- Latencia y throughput: 22,3 tokens/s de decodificacion y 213 tokens/s de prefill en Galaxy S26 GPU; en CPU de Galaxy S26 el decode es 1,00-1,02 veces el de la version anterior.
- Nota: el CLI necesita `max_output_tokens` alto con modelos de razonamiento, y `--thinking false` no desactiva el pensamiento en litert-lm 0.19.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| litert-community/Ministral-3-3B-Reasoning-2512 | 3B | 4096 (KV) | litertlm (int4 blockwise) | apache-2.0 | Conversion on-device; sin vision |
| mistralai/Ministral-3-3B-Reasoning-2512 | 3B | no disponible | safetensors (original) | apache-2.0 | Modelo base original |
| Otras conversiones LiteRT-LM | no disponible | no disponible | litertlm | no disponible | La model card menciona "varios otros archivos construidos de la misma manera" sin detallar nombres |

No se dispone de otros modelos comparables concretos en la informacion proporcionada.

## Limitaciones y advertencias

- Posible corrupcion de numeros largos o repeticion sin error en GPU con configuracion por defecto cuando el prompt supera ~2048 tokens; la model card recomienda usar CPU en esos casos.
- `--thinking false` no funciona en litert-lm 0.19.2: el razonamiento no se puede desactivar, lo que consume mas tokens y tiempo.
- Timeout fijo: en litert-lm 0.18.x y 0.19.0, un `send_message` bloqueante que siga generando tras 10 minutos falla con `DEADLINE_EXCEEDED` y puede dejar un proceso colgado; usar `send_message_async` o reducir `max_output_tokens`.
- El CLI (0.14.0 a 0.19.2) reutiliza un `model.litertlm` descargado previamente sin verificarlo contra el repositorio; hay que borrar copias antiguas o descargas incompletas.
- No probado en iOS; solo se ejecuto con LiteRT-LM 0.19.0 en telefonos y Mac, y 0.19.1-0.19.2 en Mac.
- Sin soporte de vision: la torre Pixtral se elimina en esta conversion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un modelo de razonamiento de 3B con cuantizacion int4, por lo que conviene validar salidas en produccion.
- Idiomas soportados y sesgos: no disponibles en la model card.
- Licencia apache-2.0: permite uso comercial, pero el modelo base es de Mistral AI y se debe verificar el cumplimiento de su licencia original.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Ministral-3-3B-Reasoning-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Ministral-3-3B-Reasoning-2512

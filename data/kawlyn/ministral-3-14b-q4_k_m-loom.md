# Kawlyn/ministral-3-14b-q4_k_m-loom

## Resumen

Ministral 3 14B Instruct 2512 es un modelo de generacion de texto de 14.000 millones de parametros desarrollado por Mistral AI, distribuido en formato GGUF y orientado a instrucciones, razonamiento y uso de herramientas. Esta ficha concreta, `Kawlyn/ministral-3-14b-q4_k_m-loom`, no contiene pesos nuevos: es un paquete de codigo `.loom` y metadatos (`model.json`) que adapta el checkpoint oficial `Ministral-3-14B-Instruct-2512-Q4_K_M.gguf` al runtime AMD Loom (`hrx-loom 0.3.0`), pensado para la GPU Radeon RX 9070 XT (`gfx1201`, 16 GB de VRAM), de arquitectura RDNA 4.

El paquete resuelve un problema de despliegue muy concreto: ejecutar el modelo cuantizado Q4_K_M (8,24 GB de pesos) de forma nativa sobre una GPU AMD consumer, con soporte completo de los detalles tecnicos de Mistral 3 (RoPE intercalado con normalizacion, escalado YaRN con factor 16 y origen de contexto 16384, y el factor `attention.temperature_scale` de 0,1) sin pasar por `llama.cpp`. Incluye ademas un controlador propio de chat y herramientas (`mistral3.loom`) que implementa el formato de prompt y llamadas a funciones de Mistral.

Su relevancia es practica: el autor publica comparativas frente a `llama.cpp` ROCm `b12973` sobre la misma RX 9070 XT, con mejoras de hasta 2,3x en tiempo de carga, 1,81x en el primer token y un 19,1% mas de velocidad de decodificacion en el preset `chat-16gb` (contexto de 32768 tokens, 4 filas, prefill de 1024 y 4096 tokens maximos de salida).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral 3, tipo `mistral3` en el runtime Loom) |
| Parametros totales | 14B (segun el nombre del checkpoint y el modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32768 tokens en el preset `chat-16gb` (`context_capacity: 32768`); el checkpoint declara `orig_ctx=16384` con escalado YaRN factor 16,0 |
| Tipos de cuantizacion | Q4_K_M (unico paquete publicado: `Ministral-3-14B-Instruct-2512-Q4_K_M.gguf`, 8.239.593.024 bytes) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los archivos `.loom` del paquete; los pesos mantienen la licencia upstream del checkpoint de Mistral |
| Formato de pesos | GGUF (descargados desde el repo oficial; el repo `.loom` no duplica los pesos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Mistral 3, no un modelo MoE ni un hibrido SSM. Sobre el checkpoint GGUF Q4_K_M, el paquete Loom implementa los tres elementos propios de Mistral 3 que un runtime generico no cubre por defecto: RoPE con disposicion intercalada y normalizacion (`norm`), escalado de contexto YaRN con `factor=16.0` y `orig_ctx=16384`, y el termino de escalado de temperatura de atencion con `attention.temperature_scale=0.1`, aplicado como `Q *= log(floor(pos / 16384) + 1) * 0.1 + 1` para posiciones que superan el umbral de 16384 tokens. Ademas aporta un controlador de chat y herramientas spec-compliant con el formato de Mistral: etiquetas `[SYSTEM_PROMPT]`, `[INST]`, `[AVAILABLE_TOOLS]`, `[TOOL_CALLS]<nombre>[ARGS]<json>` y `[TOOL_RESULTS]`.

No hay datos de entrenamiento propios en esta ficha: no se describe el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO o ajuste por refuerzo, porque el contribuyente solo publica el empaquetado. Si se documentan los orígenes fijados por hash: el repo GGUF `mistralai/Ministral-3-14B-Instruct-2512-GGUF` en el commit `74fac473c43357d7fb2671713608183cc72496d0` (pesos con SHA-256 `824e0f33...cc613`) y el tokenizer de `mistralai/Ministral-3-14B-Instruct-2512` en el commit `d5c22c88d8d86ab6a1eb7a0a804720a111810dee` (`tokenizer.json` de 8.155.450 bytes, SHA-256 `e71ef163...49fdf`).

## Capacidades

- Generacion de texto en espanol e ingles, con soporte multilingue del modelo base (los idiomas concretos no estan listados en la ficha).
- Modo instructivo: el modelo responde a instrucciones siguiendo el formato de chat de Mistral implementado en `mistral3.loom`.
- Tool calling / function calling: el controlador serializa y parsea `[TOOL_CALLS]<nombre>[ARGS]<json>` y `[TOOL_RESULTS]`; la validacion E2E del paquete incluye una llamada real a `get_weather`.
- Conversaciones multi-turno: validado con un turno adicional (`'Teal.'`) en Lemonade Server.
- Streaming SSE: validado con 30,5 ms de TTFT y 66,6 tokens/s.
- Contexto largo: admision de prompt de 32.458 tokens con HTTP 200, rechazo HTTP 400 por encima del limite y recuperacion correcta (`"Paris."`).
- Sin modo de razonamiento explicito: la ficha indica que no hace falta ningun interruptor de "thinking mode".
- Generacion de codigo: la comparativa mide decodificacion en tareas de codigo (66,0 tokens/s en Loom).

## Casos de uso

- Asistente de codigo en local sobre estacion de trabajo AMD: sirviendo el modelo con `loom-serve` en `127.0.0.1:8080` y 8 workers, un desarrollador con RX 9070 XT obtiene 66 tokens/s de decodificacion en tareas de codigo y 3.904 tokens/s de prefill en contexto de 1k, suficiente para autocompletado y explicacion de fragmentos sin salir de la maquina.
- Agente con llamadas a herramientas: el controlador implementa el protocolo `[TOOL_CALLS]`/`[TOOL_RESULTS]`, de modo que un orquestador puede encadenar busquedas, consultas de API y calculos en varios pasos dentro de una misma conversacion.
- Analisis de documentos largos: con 32.768 tokens de contexto y YaRN factor 16, el modelo admite cargas de documentos tecnicos de unas 25.000 palabras, con admision verificada de prompts de 32.458 tokens.
- Servidor de chat integrado en Lemonade: `lemonade pull Kawlyn/ministral-3-14b-q4_k_m-loom` desciende el paquete y los pesos, y el preset `chat-16gb` fija contexto, filas de batching y limite de salida sin configuracion adicional.
- Evaluacion de inferencia AMD RDNA 4: el paquete incluye 77 pruebas de kernel sobre `gfx1201` (47/47 kernels lanzados, incluyendo `qk_rope` y `qk_rope_attn_temp`), lo que lo convierte en banco de pruebas para validar paridad de kernel frente a ROCm.
- Prototipado de agentes en entornos sin GPU NVIDIA: los 14B en Q4_K_M caben en 16 GB de VRAM, permitiendo levantar un endpoint compatible con OpenAI (`loom-serve --listen`) en hardware consumer AMD.

## Benchmarks y rendimiento

Comparativa publicada por el autor frente a `llama.cpp` ROCm `b12973` sobre la misma RX 9070 XT (16 GB) con el preset `chat-16gb`:

| Metrica | Loom (`chat-16gb`) | `llama.cpp` ROCm `b12973` | Diferencia |
|---|---:|---:|---:|
| Tiempo de carga | 2,03 s | 4,67 s | 2,30x mas rapido (-56,5%) |
| TTFT corto | 25,7 ms | 46,5 ms | 1,81x menor (-44,7%) |
| Decodificacion, ensayo (tok/s) | 66,1 | 55,5 | +19,1% |
| Decodificacion, codigo (tok/s) | 66,0 | 55,7 | +18,5% |
| Prefill 1k (tok/s) | 3.904,5 (TTFT 260 ms) | 3.793,8 (TTFT 408 ms) | TTFT 1,57x menor |
| 2k decodificacion / prefill | 61,4 / 3.905,3 | 53,7 / 2.778,4 | +14,3% / 1,41x |
| Prefill 8k (tok/s) | 3.465,4 | 2.516,1 | 1,38x mas rapido |
| 8k decodificacion / prefill | 55,6 / 3.895,7 | 49,2 / 2.260,5 | +13,0% / 1,72x |

Nota del autor: `llama.cpp` antepuso el prompt de sistema Jinja por defecto de 533 tokens (cacheado entre prompts cortos), lo que infla su prefill corto en tok/s respecto al TTFT bruto.

Validaciones adicionales: paridad codiciosa exacta frente a `llama.cpp` ROCm en dos prompts comparando el mismo system prompt (`essay`, 608/608 caracteres; `p17k`, 17.525 tokens, 463/463 caracteres, por encima del umbral de 16.384 de `attn_temp_scale`). Pruebas de kernel en `gfx1201`: 77/77 superadas.

## Requisitos de hardware

- GPU objetivo: AMD Radeon RX 9070 XT (`gfx1201`, RDNA 4), 16 GB de VRAM. El paquete esta construido y validado para ese dispositivo concretamente.
- Presupuesto de memoria configurado: `--memory_bytes=15000000000` (15 GB), con `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`. Los pesos Q4_K_M ocupan 8.239.593.024 bytes (8,24 GB).
- Sistemas con iGPU + dGPU AMD: es necesario fijar `HAL_AMD_GPU_ASSIGNMENT=linux_device:<mayor>:<menor>` tras comprobar que `/dev/dri/renderD*` corresponde a la RX 9070 XT; se omite si la RX 9070 XT es la unica GPU AMD.
- No hay datos de requisitos para NVIDIA ni para otras AMD (no disponible); el paquete es especifico de `gfx1201`.
- Opciones de despliegue documentadas: Lemonade Server (`lemonade pull`) y Loom autonomo (`pip install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:Kawlyn/ministral-3-14b-q4_k_m-loom:chat-16gb`, `loom-serve --listen=127.0.0.1:8080 --workers=8`). `vLLM`, `Ollama` y `TGI` no estan soportados ni mencionados.
- Rendimiento publicado: 66,1 tok/s de decodificacion en ensayo, 66,0 tok/s en codigo, 3.904,5 tok/s de prefill a 1k y 3.465,4 tok/s a 8k; TTFT de 25,7 ms en prompts cortos y 260 ms a 1k.
- Presets: `chat-16gb` con `context_capacity: 32768`, `rows: 4`, `prefill_capacity: 1024` y `max_tokens: 4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 14B Instruct 2512 (Kawlyn, Loom) | 14B densos | 32.768 en `chat-16gb` | 66,0 tok/s decodificacion y 3.904 tok/s prefill en RX 9070 XT | MIT (paquete) / upstream para pesos | HF, Lemonade, `loom-serve` |
| Ministral 3 14B Instruct 2512 (`llama.cpp` ROCm `b12973`) | 14B densos | configurable | 55,7 tok/s decodificacion y 3.793 tok/s prefill en la misma GPU | upstream | GGUF + `llama.cpp` |
| Ministral 3 14B Instruct 2512 (checkpoint GGUF oficial) | 14B densos | segun runtime | no disponible | upstream (Mistral) | `mistralai/...` en HF |

No se dispone de comparativas con otras familias (Llama, Qwen o Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta validado exclusivamente sobre AMD Radeon RX 9070 XT (`gfx1201`, RDNA 4); su uso en otras GPUs AMD o en NVIDIA no esta documentado.
- Los archivos `.loom` son codigo bajo MIT, pero los pesos provienen del checkpoint de Mistral y quedan sujetos a sus terminos upstream (la ficha cita Apache-2.0 en unas lineas y Mistral en otras; conviene verificar los terminos exactos del repo base antes de uso comercial).
- No se publican datos sobre idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de seguridad; el modelo base es un instructivo de 14B y comparte los riesgos generales de la familia.
- La cuantizacion es unica: Q4_K_M. No hay versiones Q5, Q6 ni de mayor precision en este repo, por lo que la perdida de calidad frente al modelo en BF16/FP16 no esta medida aqui.
- La longitud de contexto de 32.768 depende del preset `chat-16gb` y del escalado YaRN declarado; el modelo declara `orig_ctx=16384`, y el escalado de temperatura de atencion solo es recomputable por el runtime `hrx-loom`, no por terceros sin reimplementarlo.
- La comparativa con `llama.cpp` proviene del autor del paquete y no es una evaluacion independiente; ademas, el propio autor aclara que la cifra de prefill corto de `llama.cpp` esta afectada por el prompt de sistema Jinja de 533 tokens.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no existe validacion de terceros.
- El instalador exige la version `hrx-loom==0.3.0` y el preset `chat-16gb`; cambios de version del runtime pueden invalidar el paquete.
- La asignacion manual de GPU (`HAL_AMD_GPU_ASSIGNMENT`) es una fuente habitual de fallos en maquinas con iGPU AMD + dGPU.

## Enlaces

- Repo del paquete: https://huggingface.co/Kawlyn/ministral-3-14b-q4_k_m-loom
- Checkpoint base GGUF: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-GGUF
- Checkpoint base (tokenizer): https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Runtime Loom: paquete Python `hrx-loom` version 0.3.0 (`pip install "hrx-loom[hf]==0.3.0"`)
- Lemonade Server: no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada

# Kawlyn/qwen3-coder-reap-25b-a3b-iq4_xs-loom

## Resumen

`Kawlyn/qwen3-coder-reap-25b-a3b-iq4_xs-loom` es un paquete de codigo fuente (`.loom` + `model.json`) publicado por el usuario Kawlyn para ejecutar el checkpoint GGUF `cerebras_Qwen3-Coder-REAP-25B-A3B-IQ4_XS.gguf` sobre GPUs AMD RDNA4 (gfx1201) mediante el runtime `hrx-loom 0.3.0`. No contiene pesos propios: los ficheros de pesos y el tokenizador se descargan automaticamente desde `bartowski/cerebras_Qwen3-Coder-REAP-25B-A3B-GGUF` en un commit fijado (`c279f99e...`), con digests SHA-256 verificados.

Se trata de un MoE de codigo derivado de Qwen3-Coder-25B-A3B (arquitectura tipo Qwen3 MoE) al que se le ha aplicado la tecnica REAP (poda de expertos) por parte de Cerebras, dejando 103 expertos no multiplos de 8. El paquete Loom incluye kernels nativos `iq4_xs` para MoE en RDNA4 que aceleran sustancialmente la decodificacion frente a `llama.cpp` ROCm en una Radeon RX 9070 XT de 16 GB.

Su relevancia es practica: ofrece una via de despliegue optimizada y verificada (69/69 tests de kernels GPU) para inferencia de un MoE de codigo en GPUs AMD consumer, con integracion via Lemonade Server y compatibilidad SSE y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3-Coder-25B-A3B con poda de expertos REAP, E=103 expertos) |
| Parametros totales | 25B A3B (segun identificador del modelo; no se detalla coherentemente en la card) |
| Parametros activos | 3B (segun identificador A3B) |
| Longitud de contexto | 8192 tokens en el preset `chat-16gb` (capacidad efectiva expuesta en Loom; el modelo base Qwen3-Coder soporta mas, no verificado en el paquete) |
| Tipos de cuantizacion | IQ4_XS (GGUF, fichero de 13.440.072.288 bytes) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los ficheros `.loom`; pesos sujetos a Apache-2.0 de Qwen / Cerebras |
| Formato de pesos | GGUF (referenciado, no duplicado); empaquetado como `.loom` + `model.json` + `model.json.lock` |

## Arquitectura y entrenamiento

El checkpoint subyacente es `cerebras_Qwen3-Coder-REAP-25B-A3B`, un MoE de Qwen3-Coder al que Cerebras aplico REAP (poda selectiva de expertos) reduciendo el numero de expertos a 103. El paquete Loom que envuelve este checkpoint incluye `gen_moe.py` parcheado para soportar `E=103` (no multiplo de 8), y kernels GPU especificos para `iq4_xs` en RDNA4.

No se proporcionan en la card datos sobre tokens de entrenamiento, composicion del dataset, ni si hubo RLHF/DPO. Tampoco hay innovaciones declaradas del modelo base (por ejemplo, decodificacion especulativa); la innovacion reside en el runtime Loom que ejecuta este MoE en AMD: prefill, decode y santuarios de memoria (`state_slab_bytes`, `weight_slab_bytes`) ajustados a 15 GB de presupuesto.

## Capacidades

- Generacion de texto y codigo (el modelo base es Qwen3-Coder) mediante pipeline `text-generation`.
- Soporte de tool calling / function calling: verificado en Lemonade Server E2E (`get_weather` en 0.33 s).
- Streaming SSE: verificado en Lemonade Server (111.4 ms / 117.2 tok/s en el test).
- Multi-turno: verificado en Lemonade Server (respuesta `Teal` en test multi-turno).
- Razonamiento: no se expone toggle de thinking mode en este paquete ("No thinking mode toggle needed").
- Capacidades multilingues: no disponibles (la card no las declara; heredadas del modelo base Qwen3-Coder, no verificadas aqui).

## Casos de uso

- Autocompletado de codigo en editor integrado: el modelo ha sido construido y validado para generacion de codigo en RDNA4, con TTFT de 39.8 ms y decode de 153.6 tok/s en el caso `code`, lo que hace viable el autocompletado interactivo local.
- Asistente de programacion con tool calling en IDE o CLI: la ejecucion verificada de `get_weather` en 0.33 s demuestra soporte funcional de llamadas a herramientas en Lemonade Server, encajando en asistentes que consultan herramientas locales.
- Despliegue local en estaciones con Radeon RX 9070 XT: el paquete incluye presets `chat-16gb` y flags concretos (`--memory_bytes=15000000000`, `--device=amdgpu://?completion_spin_ns=4294967295`) para ejecutar dentro de los 16 GB de VRAM de la GPU.
- Pipelines de CI/CD en maquinas AMD con presupuesto de VRAM ajustado: caben 8192 tokens de contexto en 15 GB declarados, con admision verificada (ctx=8192, rows=1, prefill=512) y recuperacion al superar el limite (HTTP 400 y saneamiento `'Paris'`).
- Generacion de codigo en flujos multi-turno con historial: el modelo ha pasado test multi-turno (respuesta `Teal`) en Lemonade Server y SSE, adecuado para conversaciones encadenadas de correccion de codigo.
- Comparacion de rendimiento frente a `llama.cpp` como referencia en entornos ROCm: los benchmarks publicados (155.4 vs 86.3 tok/s en `essay`, 153.6 vs 97.9 en `code`) sirven para evaluar si migrar a Loom en despliegues de RX 9070 XT.
- Servidor HTTP local con `loom-serve --workers=8 --listen=127.0.0.1:8080`: permite exponer el modelo como backend text-generation en aplicaciones locales que consumen API HTTP / SSE.

## Benchmarks y rendimiento

Datos de la model card frente a `llama.cpp` ROCm `b12973` en RX 9070 XT:

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 62.8 | 73.3 | 155.4 | 48.2 | 318.7 | 273.0 |
| `essay` | 64.6 | 46.8 | 155.4 | 86.3 | 417.8 | 577.3 |
| `code` | 39.8 | 47.0 | 153.6 | 97.9 | 829.3 | 702.2 |
| `1k_pp` | 188.2 | 205.7 | 142.7 | 93.0 | 5419.1 | 4957.7 |
| `2k_dec` | 367.2 | 431.5 | 130.1 | 93.4 | 5531.6 | 4706.8 |

Otros datos publicados:

- Tiempo de carga: 2.03 s (Loom) vs 10.53 s (`llama.cpp` ROCm `b12973`), 5.2x mas rapido.
- Mejoras de decode nativas `iq4_xs` MoE: +80.1 % en `essay`, +56.9 % en `code`, +39.3 % en `2k_dec`.
- Precisión: patron `short` exacto (5/5), prefijo exacto de 546 caracteres en `2k_dec`.
- Validacion de kernels: 69/69 tests GPU pasados (44/44 kernels cubiertos).
- Lemonade Server E2E: cold chat `Paris`, SSE 111.4 ms / 117.2 tok/s, `get_weather` 0.33 s, multi-turno `Teal`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo verificada: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4) con 16 GB de VRAM.
- Presupuesto de VRAM configurado via `--memory_bytes=15000000000` (15 GB) con `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`, admitiendo `ctx=8192`, `rows=1`, `prefill=512` y `max_tokens=4096`.
- Peso del fichero GGUF: 13.44 GB en disco.
- No hay datos de despliegue en otras GPU AMD ni en NVIDIA; el paquete esta verificado exclusivamente para `gfx1201-16gb`.
- Options de despliegue: Lemonade Server (`lemonade pull Kawlyn/qwen3-coder-reap-25b-a3b-iq4_xs-loom`) o `loom-serve` standalone via `pip install "hrx-loom[hf]==0.3.0"` y `loom-fetch`.
- En sistemas hibridos iGPU + dGPU: requiere fijar `HAL_AMD_GPU_ASSIGNMENT` (p. ej. `linux_device:226:128`) tras verificar el minor `/dev/dri/renderD*` correspondiente.
- Latencia y throughput estimados (RX 9070 XT, preset `chat-16gb`): TTFT entre 39.8 y 367.2 ms segun caso; decode 130.1-155.4 tok/s; prefill 318.7-5531.6 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Kawlyn/loom IQ4_XS) | 25B totales / 3B activos (A3B, MoE, E=103) | 8192 (preset) | 155.4 tok/s decode en short/essay RX 9070 XT | MIT (paquete) / Apache-2.0 (pesos) | HF (incluye pesos por referencia) |
| `bartowski/cerebras_Qwen3-Coder-REAP-25B-A3B-GGUF` (GGUF upstream) | Mismo modelo base | no especificado | No disponible en la card | Apache-2.0 (según paquete) | HF |
| `llama.cpp` ROCm `b12973` ejecutando el mismo GGUF | Mismo modelo base | no especificado | 86.3 tok/s en essay, 97.9 en code en RX 9070 XT; carga 10.53 s | Herramienta open source | Repositorio llama.cpp |

Alternativas de la misma categoria (otros modelos Qwen3-Coder bajo REAP o MoEs de codigo) no se han listado en la informacion disponible.

## Limitaciones y advertencias

- El paquete `loom` es especifico de RDNA4 / `gfx1201`; los kernels nativos `iq4_xs` MoE solo estan verificados en RX 9070 XT y no hay garantia en otras GPU AMD ni NVIDIA.
- Contexto expuesto 8192 tokens en el preset `chat-16gb`: inferior al contexto que soporte el modelo base Qwen3-Coder (no verificado aqui); no se recomienda asumir ventanas mayores con este paquete.
- No hay toggle de thinking mode; si la aplicacion requiere razonamiento explicito del modelo base, no esta expuesto en esta configuracion.
- Idiomas no declarados; el paquete se valida con prompts en ingles (`short`, `essay`, `code`), por lo que el comportamiento multilingue concreto en este runtime no esta verificado.
- Licencia: los ficheros `.loom` son MIT, pero los pesos provienen de Qwen / Cerebras bajo Apache-2.0. Cualquier uso comercial debe cumplir la licencia upstream y verificar la procedencia del checkpoint fijado.
- Los pesos no estan duplicados en el repo; `lemonade pull` o `loom-fetch` los descargan del upstream fijado a `c279f99e1b6bd4b4afd300c07d4cb0614c67452b`. Si el upstream desaparece o cambia, la verificacion SHA-256 fallara y la instalacion quedara bloqueada.
- Solo hay benchmarks de rendimiento (tok/s, TTFT). No hay benchmarks de calidad del modelo (HumanEval, MMLU, etc.) publicados en la informacion disponible; el riesgo de alucinacion de codigo debe evaluarse por separado con evaluaciones propias.
- La model card declara descargas 0 y likes 0 en el momento de esta ficha; se trata de un paquete recien publicado (2026-12-24) sin historial comunitario verificable.
- Validacion funcional limitada: los tests solo cubren `Paris`, `Teal`, `get_weather` y casos de rendimiento, no evaluaciones extensas de seguridad o sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/qwen3-coder-reap-25b-a3b-iq4_xs-loom
- Modelo base GGUF: https://huggingface.co/bartowski/cerebras_Qwen3-Coder-REAP-25B-A3B-GGUF
- Otros enlaces relevantes (paper, blog, repo, demo): no disponible en la informacion proporcionada.

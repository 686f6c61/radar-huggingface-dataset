# ayourtch/cherrin

## Resumen

`cherrin` es una redistribucion de pesos cuantizados del modelo `thinkingmachines/Inkling-2-Mini` (`inkling2_loop`, 26.4B parametros totales en arquitectura MoE con 8 de 128 expertos activos y un nucleo en bucle de 3 pasadas), publicada por el desarrollador ayourtch. Los pesos se han generado desde cero a partir de la release oficial en BF16 (Apache-2.0) mediante un proceso "clean-room" con datos publicos, y se distribuyen en el formato nativo `FV51MAC1` que consume el motor de inferencia `cherrin`, escrito en Rust y con backend para Apple silicon (Metal), NVIDIA CUDA y CPU.

El modelo resuelve el problema de ejecutar un MoE de 26.4B en hardware de consumo o de gama de estacion de trabajo: la variante `cherrin-big` ocupa 7.092 GB con cuantizacion uniforme de 2.0 bits por peso (bpw), y `cherrin-a1` ocupa 4.830 GB con una tasa mixta de 1.33 bpw, cabiendo en Macs de 16 GB y GPUs de 12 GB. Ademas, el repo incluye (via el gestor de descargas) tokenizer compartido, cabecera especulativa de borrador/MTP y encoder de vision de Inkling-2-Mini.

Es relevante ahora porque demuestra una via de cuantizacion agresiva con fidelidad de logits verificada frente al modelo BF16 de referencia (KL entre 0,1276 y 0,2477 y coincidencia top-1 de hasta 93,6 % en prompts largos) y con aceleracion por decodificacion especulativa nativa (+54 % sobre el modo sin borrador en M4 Pro). No obstante, el modelo presenta muy poca traccion publica: 0 descargas y 1 like en el momento de la consulta, y no dispone de resultados de benchmarks externos independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con nucleo en bucle de 3 pasadas (inkling2_loop); heredada de Inkling-2-Mini |
| Parametros totales | 26.4B (modelo base Inkling-2-Mini) |
| Parametros activos | 8 de 128 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 65536 tokens (configurado con `--context 65536` y `--kv-bits 8` en las pruebas) |
| Tipos de cuantizacion | `cherrin-big`: uniforme 2.0 bpw; `cherrin-a1`: tasa mixta 1.33 bpw; formato `FV51MAC1` (trellis) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `FV51MAC1` (nativo de cherrin); no se publica GGUF ni safetensors en este repo |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` es un MoE con 26.4B de parametros totales, 128 expertos de los cuales se activan 8 por token, y un nucleo que se ejecuta en bucle tres pasadas (`inkling2_loop`). Sobre esa base, `cherrin` no entrena un modelo nuevo: produce pesos cuantizados en formato `FV51MAC1` (trellis) desde la release BF16, con dos presupuestos de precision distintos (2.0 bpw uniforme y 1.33 bpw mixto). No se especifica el proceso de entrenamiento original de Inkling-2-Mini en la informacion disponible (tokens, composicion del dataset, uso de RLHF o DPO: no disponible).

La innovacion tecnica destacable del ecosistema `cherrin` es el emparejamiento de la cuantizacion trellis con una cabecera especulativa de borrador/MTP y un decoder de vision, de modo que la inferencia se acelera sin cambiar la salida: con el borrador activado, la decodificacion pasa de 32.1 tok/s a 49.5 tok/s en Apple M4 Pro (Metal, KV en 8 bits, contexto de 65536) y el prompt de 8K se prellena a 192.1 tok/s. En NVIDIA DGX Spark GB10 (CUDA) se reportan entre 101 y 145 tok/s de decodificacion y 477-518 tok/s de lectura de prompt. La fidelidad respecto al BF16 se reporta con KL de 0,2477 (prompt corto de 23 tokens), 0,1276 (prompt largo de 1969 tokens) y 0,2293 (prompt de codigo de 2937 tokens), con coincidencia top-1 de 80,8 %, 93,6 % y 80,8 % respectivamente.

## Capacidades

- Generacion de texto y razonamiento de dominio general.
- Resolucion de problemas matematicos (GSM8K, MATH-500) a nivel de prompting directo.
- Generacion de codigo, con 93,3 % en HumanEval en ambas variantes (`cherrin-big` y `cherrin-a1`).
- Seguimiento de instrucciones formateadas (IFEval, 96,7 % en ambas variantes).
- Function calling / tool use, evaluado mediante BFCL (80,0 % en `cherrin-big`, 66,7 % en `cherrin-a1`).
- Capacidades multimodales de entrada: el repositorio incluye el encoder de vision de Inkling-2-Mini.
- Decodificacion especulativa nativa mediante cabecera borrador/MTP.
- Modo servidor compatible con API OpenAI (`cherrin serve`) con contexto de hasta 64K y KV cache cuantizada a 8 bits.
- Capacidad multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en portatil de 16 GB: `cherrin-a1` (4.830 GB) mas el encoder de vision cabe en Macs de 16 GB con contexto de 64K, lo que permite autocompletado y conversacion de codigo sin conexion usando Metal.
- Automatizacion de tareas de codigo en CI/CD: el 93,3 % en HumanEval y el soporte de tool calling permiten exponer el modelo via `cherrin serve` (endpoint compatible OpenAI) para tareas de generacion de parches o scripts en pipelines.
- Agentes de function calling en servidores de gama media: `cherrin-big` llega al 80,0 % en BFCL con 7.092 GB, adecuado para orquestar flujos de varias herramientas en GPU de 12 GB o DGX Spark.
- Razonamiento matematico en entornos aislados: 100 % en GSM8K (30/30) con `cherrin-big` en modo greedy, util para tutorizacion o verificacion de operaciones con trazabilidad reproducible (temperature=0, seed=0).
- Asistencia sobre documentacion larga: con 65536 tokens de contexto, `cherrin-a1` mantiene 93,6 % de coincidencia top-1 en prompts de casi 2000 tokens, por lo que sirve para revision de contratos o resumenes de codigo fuente extenso.
- Despliegue en NVIDIA DGX Spark GB10: la variante a1 alcanza 101-145 tok/s de decodificacion en CUDA, apta para demos interactivas de baja latencia en entorno de escritorio/estacion de trabajo.
- Evaluacion comparativa y investigacion de cuantizacion: el repo proporciona datos de fidelidad KL y throughput que sirven de referencia para estudiar el compromiso entre bits por peso y calidad en MoE.

## Benchmarks y rendimiento

Evaluacion en tareas emparejadas: 180 tareas (6 benchmarks x 30), greedy (`temperature=0`, `seed=0`, `max_tokens=4096`), ejecutado con `cherrin serve`.

| Benchmark (30 tareas) | `cherrin-big` (7.09 GB) | `Neutrino-2` (4.84 GB) | `cherrin-a1` (4.83 GB) |
|---|---:|---:|---:|
| GSM8K | 100,0 % (30/30) | 100,0 % (30/30) | 96,7 % (29/30) |
| HumanEval | 93,3 % (28/30) | 90,0 % (27/30) | 93,3 % (28/30) |
| IFEval | 96,7 % (29/30) | 90,0 % (27/30) | 96,7 % (29/30) |
| MMLU-Pro | 80,0 % (24/30) | 80,0 % (24/30) | 73,3 % (22/30) |
| BFCL | 80,0 % (24/30) | 80,0 % (24/30) | 66,7 % (20/30) |
| MATH-500 | 93,3 % (28/30) | 93,3 % (28/30) | 70,0 % (21/30) |
| Media (180 tareas) | 90,56 % | 88,89 % | 82,78 % |

| Medida de velocidad | Hardware y modo | Decodificacion | Lectura de prompt |
|---|---|---:|---:|
| `cherrin-a1` (4.83 GB trellis) | Apple M4 Pro, Metal, KV 8 bits, ctx 65536, borrador on | 49,5 tok/s | 192,1 tok/s (prompt 8K) |
| `cherrin-a1` | Apple M4 Pro, Metal, KV 8 bits, ctx 65536, borrador off | 32,1 tok/s | 190,3 tok/s (prompt 8K) |
| `Neutrino-2` (4.84 GB trellis) | Apple M4 Pro, Metal, KV 8 bits, ctx 65536, borrador off | ~29-32 tok/s | ~184 tok/s (prompt 3K) |
| `Majorana-1` (1.716 bpw GGUF) | Apple M4 Pro, Metal, borrador off / on | 24,7 / 35,2 tok/s | ~106 tok/s (prompt 8K) |
| `cherrin-a1` | NVIDIA DGX Spark GB10, CUDA, KV 8 bits, borrador on, ~18,8K ctx | 101-145 tok/s | 477-518 tok/s |

Fidelidad de logits frente al BF16 (`cherrin compare`, 125 pasos por prompt): KL 0,2477 y top-1 80,8 % en prompt corto (23 tokens); KL 0,1276 y top-1 93,6 % en prompt largo (1969 tokens); KL 0,2293 y top-1 80,8 % en prompt de codigo (2937 tokens). No hay resultados de benchmarks externos independientes ni publicados por terceros en la informacion disponible.

## Requisitos de hardware

- `cherrin-big` (7.092 GB): requiere aproximadamente 8-9 GB de VRAM solo para pesos; con KV cache de 8 bits y contexto de 65536 conviene reservar 12 GB o mas. Cabe en RTX 3060 12 GB, RTX 4070/4080/4090 (16-24 GB), Apple silicon de 16-32 GB y NVIDIA A100/H100/L40S.
- `cherrin-a1` (4.830 GB): segun la documentacion del autor, cabe comodamente en Macs de 16 GB y GPUs de 12 GB; con KV cache de 8 bits admite contexto de 65536 en M4 Pro.
- Rendimiento en GPU de consumo: no se publican medidas con RTX 4090 del autor; solo M4 Pro (49,5 tok/s con borrador) y DGX Spark GB10 (101-145 tok/s).
- Despliegue: el unico runtime soportado es `cherrin` (Rust), con comandos `download`, `chat` y `serve`; el servidor expone API compatible OpenAI (`cherrin serve --model cherrin-a1 --kv-bits 8 --context 65536 --cache ~/cherrin-cache`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, porque el formato `FV51MAC1` no es estandar.
- Red: `cherrin download` trae pesos, tokenizer, cabecera especulativa/MTP y encoder de vision a `./models/`, reanuda descargas y verifica SHA-256.
- Aceleracion: decodificacion especulativa activa por defecto con `--draft on` (+54 % en M4 Pro frente a off); decodificacion a 8K prompt con 192,1 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros activos/totales | Contexto | Media en 180 tareas | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cherrin-big` | 8 de 128 expertos MoE / 26.4B | 65536 | 90,56 % | 7.092 GB | Apache-2.0 | Repo HF ayourtch/cherrin |
| `cherrin-a1` | 8 de 128 expertos MoE / 26.4B | 65536 | 82,78 % | 4.830 GB | Apache-2.0 | Repo HF ayourtch/cherrin |
| `Neutrino-2` | no disponible | no disponible | 88,89 % | 4.84 GB | no disponible | Mencionado en la model card; sin enlace |
| `Majorana-1` | no disponible | no disponible | no disponible | 1.716 bpw GGUF (tamano exacto no disponible) | no disponible | Mencionado en la model card; sin enlace |
| `thinkingmachines/Inkling-2-Mini` (BF16) | 8 de 128 expertos MoE / 26.4B | no disponible | no disponible | release BF16 (tamano no disponible) | Apache-2.0 | HF thinkingmachines/Inkling-2-Mini |

Notas: `cherrin-big` supera a `Neutrino-2` en HumanEval (+3,3 puntos) e IFEval (+6,7 puntos) y empata en GSM8K, MATH-500, MMLU-Pro y BFCL. `cherrin-a1` supera a `Neutrino-2` en HumanEval (93,3 % frente a 90,0 %) e IFEval (96,7 % frente a 90,0 %) con 12,2 MB menos de peso, pero queda por debajo en MATH-500 y BFCL por el presupuesto de 1.33 bpw.

## Limitaciones y advertencias

- Traccion limitada: el repositorio tenia 0 descargas y 1 like en la fecha de la ficha; los resultados proceden del propio autor, sin replicacion independiente.
- Muestras pequenas: los benchmarks son de 30 tareas por conjunto (180 en total), por lo que los intervalos de confianza son amplios y la diferencia de 1,7 puntos entre `cherrin-big` y `Neutrino-2` puede no ser significativa.
- Formato propietario: los pesos `FV51MAC1` solo funcionan con el motor `cherrin` en Rust; no se puede usar con vLLM, llama.cpp, Ollama, TGI ni transformadores de Hugging Face directamente.
- Perdida de precision en tareas de razonamiento: `cherrin-a1` cae a 70,0 % en MATH-500 y 66,7 % en BFCL, y su fidelidad de logits es baja en prompts cortos (KL 0,2477, top-1 80,8 %), lo que puede traducirse en respuestas menos fieles en producción.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de calibracion, veracidad ni tasas de alucinacion.
- Multilingue e idiomas no disponibles: la ficha del repo no declara idiomas soportados; no se puede asumir rendimiento fuera del ingles sin validar.
- Sesgos no evaluados: no hay informes de sesgo demografico, toxicidad ni red-teaming.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion y conservacion del aviso de licencia; no obstante, el modelo base es Apache-2.0 y el repo no incluye los datos de entrenamiento ni garantiza origen limpio de esos datos.
- Mantenimiento: el repo se creo el 2026-12-27 y se actualizo el 2026-12-29; es un proyecto muy reciente con un unico autor y sin versionado de releases.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ayourtch/cherrin
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor de inferencia cherrin (Rust): https://github.com/ayourtch-llm/cherrin
- Licencia en el repo: https://huggingface.co/ayourtch/cherrin/blob/main/LICENSE
- Benchmarks y fidelidad, dentro de la model card: https://huggingface.co/ayourtch/cherrin#quality-measurements
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada

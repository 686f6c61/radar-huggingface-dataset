# 1bit-MONSTER/qwen3.6-27b-loom

## Resumen

`qwen3.6-27b-loom` es un paquete de despliegue en formato Loom (`.loom` más una tarjeta `model.json`) para el checkpoint GGUF `Qwen3.6-27B-Q5_K_M.gguf` de `unsloth/Qwen3.6-27B-GGUF`, publicado por el usuario 1bit-MONSTER. No es un modelo entrenado desde cero ni un ajuste fino: es un empaquetado optimizado para ejecutar el modelo Qwen3.6-27B (27 000 millones de parámetros, cuantización Q5_K_M de 19,51 GB) sobre hardware AMD Ryzen AI Max+ 395 "Strix Halo" mediante el runtime Loom (`hrx-loom`), con decodificación especulativa DFlash de profundidad 3.

El interés del paquete reside en las mediciones que acompaña: una escalera de cuantizaciones evaluada con `llama-perplexity --kl-divergence` frente al BF16 de referencia, y una comparativa de rendimiento frente a llama.cpp ROCm sobre la misma máquina. Según esas mediciones, el paquete alcanza 18,74 tok/s en decodificación con drafting y 504,7 tok/s de prefill en prompts de ~1k tokens, frente a 11,46 tok/s y 534,6 tok/s sin drafting en el mismo runtime.

La relevancia es de nicho pero concreta: permite ejecutar un modelo de 27B en una APU con memoria unificada sin GPU discreta, con un formato de paquete reproducible y verificable (hashes SHA-256 de cada cuantización). El modelo base es Qwen3.6-27B, de la familia Qwen de Alibaba, distribuido bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.6-27B; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 27 000 millones (27B), según el nombre del checkpoint base |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; las mediciones de rendimiento cubren hasta 32k tokens de contexto |
| Tipos de cuantizacion | Q5_K_M (paquete principal, 19,51 GB); la escalera medida incluye BF16 (53,81 GB), Q8_0 (28,60 GB), Q6_K (22,52 GB), UD-Q4_K_XL (17,61 GB) y Q3_K_M (13,59 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q5_K_M) empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: envuelve el checkpoint `Qwen3.6-27B-Q5_K_M.gguf` de `unsloth/Qwen3.6-27B-GGUF` (revisión `82d411ac`) sin modificarlo. La arquitectura subyacente es la del modelo Qwen3.6-27B, un transformer de 27 000 millones de parámetros; la información proporcionada no detalla número de capas, cabezas de atención, dimensión oculta ni composición del dataset de entrenamiento del modelo base.

La innovación técnica del paquete es el runtime y la selección de cuantización. La cuantización Q5_K_M se eligió como "punto dulce" aplicando una regla explícita: la cuantización más pequeña que supera el 95 % de coincidencia en el token top-1 frente al BF16 de referencia con al menos un error estándar de margen. Q5_K_M obtiene 96,62 ± 0,28 % de coincidencia top-1 y una divergencia KL media de 0,0074 frente al BF16, mientras que UD-Q4_K_XL (95,05 ± 0,34 %) no supera el margen y Q3_K_M (90,91 ± 0,45 %) queda por debajo del umbral. Las mediciones se hicieron con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw, en CPU (`-ngl 0 -t 4`), con una perplejidad de referencia de 7,3300 ± 0,29242.

El paquete incorpora decodificación especulativa DFlash con profundidad 3 (el drafter procede también de `unsloth/Qwen3.6-27B-GGUF`), que eleva la decodificación de 11,46 a 18,74 tok/s en prompts cortos y de 11,22 a 22,57 tok/s tras un prompt de ~2k tokens. El servidor `loom-serve` se ejecuta con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (pool de memoria preasignado).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional controlado con `enable_thinking` en `chat_template_kwargs`; el ejemplo de la tarjeta lo desactiva explícitamente.
- Decodificación especulativa integrada (DFlash, profundidad 3) para acelerar la generación en un solo stream.
- Servicio concurrente: las mediciones incluyen 4 streams con 46,1 tok/s agregados en decodificación.
- Procesamiento de contextos largos: se miden prefill y decodificación hasta 32k tokens.
- Ejecución en APU AMD con memoria unificada (Ryzen AI Max+ 395, gfx1151) mediante el runtime Loom sobre IREE.
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en un equipo Strix Halo: el paquete se sirve con `loom-serve` y expone una API compatible con OpenAI, de modo que cualquier cliente que hable el protocolo de chat completions puede conectarse sin adaptadores. Es adecuado porque todo el stack (runtime, cuantización y drafter) está preconfigurado y medido para ese hardware.
- Procesamiento de documentos largos en local: con ~500 tok/s de prefill hasta 16k tokens y ~420 tok/s a 32k, el modelo puede resumir o extraer información de documentos extensos sin salir de la máquina, algo relevante para datos que no deben enviarse a la nube.
- Generación de código en un entorno de desarrollo sin GPU discreta: un modelo de 27B en Q5_K_M ofrece calidad de código muy superior a modelos de 7-8B, y el paquete demuestra que es viable en una APU con memoria unificada a ~19-23 tok/s de decodificación.
- Servicio multiusuario ligero (hasta 4 streams): las mediciones de 4 streams con 46,1 tok/s agregados indican que el paquete puede atender a un pequeño equipo de desarrollo o investigación con peticiones concurrentes.
- Evaluación y benchmarking reproducible de runtimes: la tarjeta documenta hashes SHA-256, revisiones de código y metodología, por lo que el paquete sirve como referencia para comparar Loom frente a llama.cpp ROCm en el mismo hardware y con el mismo GGUF.
- Despliegue con requisitos de memoria estrictos: la selección de Q5_K_M (19,51 GB) frente a Q8_0 (28,60 GB) o BF16 (53,81 GB) permite ajustar el modelo a la memoria disponible con una pérdida de fidelidad medida y acotada (0,0074 de KLD).
- Integración en pipelines de razonamiento con modo thinking desactivable: para tareas donde la latencia importa, `enable_thinking: false` evita tokens de razonamiento; para tareas de análisis, puede activarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos publicados son de fidelidad de cuantización y de rendimiento del runtime.

Fidelidad de cuantización frente al BF16 de referencia (wikitext-2-raw, 16 ventanas × 512 tokens):

| Fichero | Tamano | KLD media vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 (referencia) | 53,81 GB (2 shards) | 0,0000 | 100,00 % |
| Q8_0 | 28,60 GB | 0,0008 | 98,78 ± 0,17 % |
| Q6_K | 22,52 GB | 0,0046 | 97,30 ± 0,25 % |
| Q5_K_M (este paquete) | 19,51 GB | 0,0074 | 96,62 ± 0,28 % |
| UD-Q4_K_XL | 17,61 GB | 0,0132 | 95,05 ± 0,34 % |
| Q3_K_M | 13,59 GB | 0,0536 | 90,91 ± 0,45 % |

Rendimiento en el paquete Q5_K_M (Ryzen AI Max+ 395, gfx1151, hrx-loom 0.3.0):

| Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|
| Drafted (DFlash, profundidad 3) | 18,74 | 22,57 | 504,7 | 502,4 |
| Undrafted (draft_depth 0) | 11,46 | 11,22 | 534,6 | 539,1 |

Comparativa Loom frente a llama.cpp ROCm (medida sobre el paquete anterior UD-Q4_K_XL, no re-medida en Q5_K_M):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 18,2 | 24,5 | +35 % |
| Decode tok/s, contexto 2k | 15,4 | 24,2 | +57 % |
| Decode tok/s, contexto 32k | 13,2 | 20,8 | +58 % |
| Prefill tok/s, documento 1k | 296,9 | 497,2 | +67 % |
| Prefill tok/s, documento 8k | 312,3 | 500,0 | +60 % |
| Prefill tok/s, documento 32k | 263,3 | 419,8 | +59 % |
| 4 streams, decode agregado | 38,6 | 46,1 | +19 % |

Caveats de metodología declarados por el autor: la comparativa Loom vs llama.cpp se hizo con DFlash en Loom y sin drafting en llama.cpp (no es la misma elección en ambos motores); los valores son medianas de 1 sesión; Loom se cronometra desde el cliente y llama.cpp desde su servidor; no hubo barrido de ajuste en ninguno de los dos motores. Los porcentajes de "roofline" superiores al 100 % en decodificación se marcan con el símbolo ‡ en la tarjeta, sin explicación adicional en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero Q5_K_M ocupa 19,51 GB, por lo que se necesita al menos esa cantidad de memoria más overhead del runtime. La tarjeta recomienda `--pool_backing=fixed`, que compromete el pool de memoria por adelantado.
- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; es el único hardware con mediciones publicadas.
- GPU NVIDIA o AMD discretas: no hay datos de compatibilidad ni rendimiento en la información proporcionada.
- Host con memlock de 8 MiB: la tarjeta indica arrancar `loom-serve` con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS loom-serve ...` (sin root; IREE cae a su proactor POSIX) o elevar `ulimit -l`.
- Opciones de despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve`) sobre dispositivo `amdgpu://`; el GGUF subyacente es compatible con llama.cpp, pero el paquete `.loom` está pensado para Loom.
- Latencia y throughput: 18,74-22,57 tok/s de decodificación con drafting, 11,46 tok/s sin drafting, 504,7-539,1 tok/s de prefill y 46,1 tok/s agregados con 4 streams, todo en el hardware de referencia.

## Comparativa con modelos similares

La información disponible solo permite comparar el paquete con el mismo modelo base en otras cuantizaciones y con el mismo GGUF ejecutado en llama.cpp. No hay datos de otros modelos de 27B.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.6-27B Q5_K_M en Loom) | 27B | No disponible (medido hasta 32k) | 18,74-22,57 tok/s decode; 504,7 tok/s prefill | Apache 2.0 | Hugging Face (1bit-MONSTER/qwen3.6-27b-loom) |
| Qwen3.6-27B Q5_K_M en llama.cpp ROCm | 27B | No disponible | 18,2 tok/s decode corto; 296,9-312,3 tok/s prefill (medido en UD-Q4_K_XL) | Apache 2.0 | GGUF en unsloth/Qwen3.6-27B-GGUF |
| Qwen3.6-27B Q8_0 | 27B | No disponible | No medido en runtime | Apache 2.0 | GGUF en unsloth/Qwen3.6-27B-GGUF |
| Qwen3.6-27B BF16 | 27B | No disponible | No medido en runtime; 53,81 GB | Apache 2.0 | GGUF en unsloth/Qwen3.6-27B-GGUF |

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: cualquier limitación de calidad, sesgo o alucinación del Qwen3.6-27B base aplica íntegramente. La información proporcionada no documenta sesgos ni tasas de alucinación.
- Las mediciones de rendimiento son de una única sesión y de un único equipo (Ryzen AI Max+ 395); no hay datos de otros hardware, y la comparativa con llama.cpp no usa la misma configuración de drafting en ambos motores.
- La tabla comparativa Loom vs llama.cpp se midió sobre el paquete anterior UD-Q4_K_XL, no sobre el Q5_K_M que se distribuye; los números no son directamente transferibles.
- El porcentaje de "roofline" superior al 100 % en decodificación no está explicado en la tarjeta; conviene tratarlo con cautela.
- El paquete está atado al runtime Loom (`hrx-loom==0.3.0`) y a un dispositivo `amdgpu://`; no hay instrucciones para otros backends ni para GPU NVIDIA.
- En hosts con memlock de 8 MiB es necesario un arranque especial con `systemd-run` o elevar `ulimit -l`; sin ello el servidor puede fallar.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero la tarjeta no detalla condiciones adicionales del empaquetado más allá de los tags.
- No se especifican los idiomas soportados ni la longitud de contexto oficial del modelo base en la información disponible.
- El número de descargas (107) y de likes (0) indica un paquete reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/1bit-MONSTER/qwen3.6-27b-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.6-27B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/

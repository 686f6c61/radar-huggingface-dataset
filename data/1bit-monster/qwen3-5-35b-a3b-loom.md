# 1bit-MONSTER/qwen3.5-35b-a3b-loom

## Resumen

`1bit-MONSTER/qwen3.5-35b-a3b-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) construido sobre el checkpoint GGUF `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` del repositorio `unsloth/Qwen3.5-35B-A3B-GGUF`. Lo publica el usuario 1bit-MONSTER y su proposito no es entrenar un modelo nuevo, sino empaquetar una cuantizacion concreta de un modelo Qwen 3.5 de 35B parametros totales con arquitectura MoE (A3B indica aproximadamente 3B parametros activos) para ejecutarlo con el runtime Loom sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" con grafica integrada Radeon 8060S.

El valor diferencial del paquete es que incluye una escalera de cuantizaciones medida con `llama-perplexity --kl-divergence` frente al BF16 de referencia, lo que permite elegir una cuantizacion con un criterio cuantitativo (divergencia KL y porcentaje de coincidencia de top-1) en lugar de por intuicion. La cuantizacion incluida, UD-Q4_K_XL (22,24 GB), obtiene un KLD medio de 0,0097 y un 95,91 % de coincidencia top-1, el punto de equilibrio declarado por el autor.

Es relevante ahora porque documenta una alternativa de inferencia local para modelos MoE de 35B en hardware AMD de consumo, con mediciones de throughput frente a llama.cpp ROCm que reportan mejoras de entre el 46 % y el 115 % en decodificacion y prefill en la mayoria de escenarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-35B-A3B; MoE segun la nomenclatura A3B) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | ~3B (segun sufijo A3B; no confirmado en la informacion) |
| Longitud de contexto | no disponible (se miden escenarios de 2k y 32k tokens) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, UD-Q4_K_XL (incluida), Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado en formato Loom: `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible corresponde al empaquetado y no al entrenamiento del modelo base. El checkpoint subyacente es `Qwen3.5-35B-A3B` en formato GGUF, del que se indica que es un modelo MoE de 35B parametros totales con unos 3B activos segun la nomenclatura. No se documentan en esta ficha el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del paquete reside en el runtime y en el proceso de seleccion de cuantizacion. El autor mide cada cuantizacion frente al BF16 de referencia con `llama-perplexity --kl-divergence` (16 ventanas de 512 tokens de `wikitext-2-raw`, CPU only, `-ngl 0 -t 4`) y aplica una regla de seleccion: la cuantizacion mas pequena que supera el 95 % de coincidencia top-1 con al menos un error estandar de margen. El paquete tambien soporta decodificacion especulativa mediante "DFlash" con profundidad 3 en Loom, y se genero con el flujo de trabajo `loom-skills` sobre un AMD Ryzen AI Max+ 395.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional: la model card muestra el parametro `chat_template_kwargs.enable_thinking` (etiquetas think) para activar o desactivar el razonamiento extendido.
- Ejecucion local en GPU AMD mediante el runtime Loom (`loom-serve`), con soporte de pools de memoria fijos (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns`).
- Decodificacion especulativa con DFlash (profundidad 3) en el motor Loom.
- Servicio concurrente de multiples streams (se miden 4 streams en paralelo).
- Capacidades adicionales del modelo base (codigo, matematicas, tool calling, vision, multilingue): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos Strix Halo: el paquete esta construido y medido para el Ryzen AI Max+ 395 con Radeon 8060S, de modo que un desarrollador con ese hardware puede servir un MoE de 35B en 22,24 GB de pesos sin recurrir a GPU dedicada.
- Servidor de chat compatible con OpenAI en local: `loom-serve` expone `/v1/chat/completions`, lo que permite conectar clientes y frameworks que ya hablan el protocolo OpenAI sin adaptadores adicionales.
- Procesamiento de documentos largos: el prefill medido alcanza 2.082 tok/s con prompts de 32k tokens (frente a 968 tok/s en llama.cpp), adecuado para resumir o analizar documentos extensos en local.
- Atencion a usuarios con multiples peticiones simultaneas: el rendimiento agregado con 4 streams es de 167,2 tok/s, lo que permite atender varias conversaciones concurrentes en un solo equipo.
- Evaluacion de cuantizaciones para produccion: la escalera KLD/top-1 publicada sirve como referencia para decidir entre Q3_K_M (16,36 GB), UD-Q4_K_XL (22,24 GB) y Q8_0 (36,90 GB) segun la memoria disponible y la fidelidad exigida.
- Despliegue reproducible en entornos sin root: la model card documenta el arranque con `systemd-run --user` y el fallback de IREE al proactor POSIX cuando `io_uring` no esta disponible, util en hosts con memlock limitado a 8 MiB.
- Razonamiento con modo thinking desactivable: para tareas de baja latencia se puede desactivar el razonamiento extendido mediante `enable_thinking: false`, y activarlo en consultas que requieran mayor profundidad.

## Benchmarks y rendimiento

Escalera de cuantizaciones medida frente al BF16 de referencia (KLD medio y coincidencia top-1, 16 ventanas x 512 tokens de wikitext-2-raw):

| Fichero | Tamano | KLD medio vs BF16 | Mismo top-1 |
|---|---|---|---|
| BF16 (referencia, 2 shards) | 69,38 GB | 0,0000 | 100,00 % |
| Q8_0 | 36,90 GB | 0,0043 | 97,38 ± 0,25 % |
| Q5_K_M | 26,25 GB | 0,0063 | 96,86 ± 0,27 % |
| Q6_K | 28,85 GB | 0,0068 | 96,64 ± 0,28 % |
| UD-Q4_K_XL (incluida) | 22,24 GB | 0,0097 | 95,91 ± 0,31 % |
| Q3_K_M | 16,36 GB | 0,0337 | 92,87 ± 0,40 % |

Rendimiento de Loom frente a llama.cpp ROCm (misma maquina, mismo GGUF, mismas prompts, AMD Ryzen AI Max+ 395 / Radeon 8060S):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 58,6 | 85,5 | +46 % | 83,3 | 103 % |
| Decode tok/s, contexto 2k | 48,7 | 74,0 | +52 % | 82,1 | 90 % |
| Decode tok/s, contexto 32k | 44,0 | 42,8 | -3 % | 67,2 | 64 % |
| Prefill tok/s, documento 1k | 1359,2 | 2269,4 | +67 % | 8835,7 | 26 % |
| Prefill tok/s, documento 2k | 1324,7 | 2465,2 | +86 % | 8692,1 | 28 % |
| Prefill tok/s, documento 8k | 1322,8 | 2632,4 | +99 % | 7919,6 | 33 % |
| Prefill tok/s, documento 16k | 1154,0 | 2430,7 | +111 % | 7080,6 | 34 % |
| Prefill tok/s, documento 32k | 968,4 | 2082,1 | +115 % | 5842,6 | 36 % |
| 4 streams, decode agregado tok/s | 135,4 | 167,2 | +23 % | 330,9 | 51 % |

Notas de metodologia declaradas por el autor: Loom usa DFlash con profundidad 3 en las filas de un stream y llama.cpp ROCm sin drafting; en la fila de 4 streams ambos motores van sin drafting. Los valores son la mediana de una sesion. Los argumentos del servidor llama.cpp ROCm no se registraron. No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: 22,24 GB para la cuantizacion incluida UD-Q4_K_XL; 16,36 GB con Q3_K_M; 36,90 GB con Q8_0; 69,38 GB con BF16.
- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada), maquina nombrada en la model card; el paquete esta etiquetado con `strix-halo`.
- GPU dedicadas (A100, H100, RTX 4090): no se documentan pruebas en la informacion disponible.
- Cabe en GPU de consumo: si, en el sentido de que el perfil objetivo es un APU con memoria unificada; no hay datos para GPUs de consumo discretas.
- Opciones de despliegue: Loom (`loom-fetch`, `loom-serve`, paquete `hrx-loom[hf]==0.3.0`); el GGUF subyacente es compatible con llama.cpp segun las comparativas del autor. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 85,5 tok/s de decode en prompt corto y 2.269 tok/s de prefill con 1k tokens en Loom sobre Strix Halo; 167,2 tok/s agregados con 4 streams.
- Requisito de sistema: en hosts con memlock de 8 MiB hay que arrancar con `systemd-run --user` y `SystemCallFilter=~io_uring_setup`, o elevar `ulimit -l`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B UD-Q4_K_XL en Loom (este paquete) | 35B totales / ~3B activos | no disponible (medido a 32k) | 85,5 tok/s decode corto; 2.269 tok/s prefill 1k | Apache 2.0 | Hugging Face + runtime Loom |
| Qwen3.5-35B-A3B UD-Q4_K_XL en llama.cpp ROCm | 35B totales / ~3B activos | no disponible (medido a 32k) | 58,6 tok/s decode corto; 1.359 tok/s prefill 1k | Apache 2.0 | Hugging Face + llama.cpp |
| Qwen3.5-35B-A3B Q8_0 | 35B totales / ~3B activos | no disponible | no disponible (36,90 GB, 97,38 % top-1 vs BF16) | Apache 2.0 | Hugging Face (unsloth) |
| Qwen3.5-35B-A3B Q3_K_M | 35B totales / ~3B activos | no disponible | no disponible (16,36 GB, 92,87 % top-1 vs BF16) | Apache 2.0 | Hugging Face (unsloth) |

Otras alternativas de la misma categoria (otros MoE de ~30-40B) no aparecen en la informacion disponible.

## Limitaciones y advertencias

- El paquete es especifico de Loom y esta orientado y medido en AMD Strix Halo; no hay datos de funcionamiento en otras GPUs o en CUDA.
- Los benchmarks de rendimiento son la mediana de una unica sesion y se tomaron con carga de maquina variable (load average 4,61 al inicio y 9,4 al final sobre 32 nucleos), por lo que la precision es limitada.
- La comparativa Loom vs llama.cpp no es simetrica en las filas de un stream: Loom usa decodificacion especulativa DFlash y llama.cpp no; los argumentos del servidor llama.cpp no se registraron.
- Con contexto de 32k la decodificacion en Loom queda un 3 % por debajo de llama.cpp (42,8 frente a 44,0 tok/s), dentro del margen de ruido declarado de ±3 %.
- La cuantizacion Q3_K_M (16,36 GB) queda por debajo del umbral de calidad del autor (92,87 % top-1), por lo que no se recomienda si se busca fidelidad cercana al BF16.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma del modelo base: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 declarada en el paquete; conviene verificar las condiciones del modelo base `unsloth/Qwen3.5-35B-A3B-GGUF` antes de uso comercial.
- El despliegue requiere `hrx-loom[hf]==0.3.0` y, en hosts con memlock bajo, arranque con `systemd-run` o `ulimit -l` elevado.
- El paquete tiene un uso muy bajo en el momento de la consulta (144 descargas, 0 likes), sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-35b-a3b-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/

# 1bit-MONSTER/lfm3-vl-2b-loom

## Resumen

LFM3-VL-2B es un modelo de vision-lenguaje de 2.000 millones de parametros desarrollado por LiquidAI, distribuido en formato GGUF y empaquetado aqui por el usuario 1bit-MONSTER como paquete Loom (formato `.loom` con `model.json`) para su ejecucion en GPUs AMD mediante el runtime `loom-serve` de la pila HRX/ROCm. El paquete no modifica el checkpoint original: reproduce el GGUF `LFM3-VL-2B-Q8_0.gguf` de `LiquidAI/LFM3-VL-2B-GGUF` (commit `1add221a`) y lo sirve con una configuracion predefinida (`chat`) orientada a hardware AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

El interes de esta ficha no reside en el modelo en si, sino en la metodologia de seleccion de cuantizacion y en las mediciones de rendimiento que acompanan al paquete. El autor aplica una regla de "punto dulce": escoger la cuantizacion medida mas pequena que supere el 95 % de coincidencia en el token top-1 frente al BF16 de referencia. Con esa regla, Q8_0 (96,91 % de coincidencia, KLD medio 0,0035) es la elegida, mientras que Q4_K_M (77,57 %) y Q5_K_M (87,35 %) quedan por debajo del umbral.

El modelo esta pensado para inferencia local en equipos con GPU AMD integrada de gran ancho de banda, no para despliegues en la nube. Su relevancia actual es la de servir como referencia reproducible de cuantizacion y de rendimiento comparado entre `loom-serve` y llama.cpp ROCm sobre el mismo GGUF y la misma maquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-VL-2B de LiquidAI; la model card del paquete no detalla la arquitectura interna) |
| Parametros totales | 2B (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; las mediciones cubren prompts de hasta 32k tokens |
| Tipos de cuantizacion | Q8_0 (paquete de esta ficha, 1,85 GB), Q5_K_M (1,26 GB), QAD-Q4_0 (1,05 GB), Q4_K_M (1,10 GB), BF16 de referencia (3,47 GB) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La model card del paquete no describe la arquitectura del modelo base ni su proceso de entrenamiento: no se indica numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. Lo unico que se deduce del identificador es que LFM3-VL-2B es un modelo vision-lenguaje de 2B parametros, y que el GGUF incluye una plantilla de chat con un modo de razonamiento opcional controlable mediante `chat_template_kwargs` (`enable_thinking`).

Lo que si documenta el paquete es el proceso de cuantizacion y su validacion. El autor compara cada cuantizacion contra los logits del BF16 de referencia (`LFM3-VL-2B-BF16.gguf`, sha256 `a7a514bd...`, perplejidad 105,8187 ± 6,42289) usando `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), con 16 ventanas de 512 tokens de wikitext-2-raw (sha256 `173c87a5...`). El resultado es una tabla de KLD medio y porcentaje de coincidencia en el token top-1 que justifica la eleccion de Q8_0.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento opcional desactivable por peticion (`enable_thinking: false`).
- Comprension de imagenes, por su condicion de modelo vision-lenguaje (VL); la model card no detalla tareas concretas de vision.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes existentes.
- Inferencia local en GPU AMD via `loom-serve`, con opciones de espera activa de completions (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).
- Soporte de prompts largos: las mediciones de prefill llegan hasta 32k tokens.
- Soporte de multiples flujos concurrentes: se miden 4 streams en paralelo con un agregado de 588,0 tok/s.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.
- No se documenta soporte multilingue ni capacidades de audio.

## Casos de uso

- Asistente conversacional local en un PC con AMD Ryzen AI Max+ 395: el modelo se sirve con `loom-serve` y responde a peticiones OpenAI-compatibles a 110,80 tok/s de decodificacion, suficiente para interaccion en tiempo real sin depender de la nube.
- Procesamiento de documentos largos con imagenes: con prefill de 7.092,9 tok/s a ~1k tokens y 7.209,1 tok/s a ~2k, el modelo puede ingerir documentos extensos y responder preguntas sobre ellos en una sola pasada.
- Analisis de capturas o figuras en un flujo de trabajo de escritorio: al ser un modelo VL de 2B en Q8_0 (1,85 GB), cabe en la memoria unificada de una GPU integrada y permite describir o extraer informacion de imagenes sin salir del equipo.
- Evaluacion de cuantizaciones en pipelines de investigacion: la tabla de KLD y coincidencia top-1 sirve como plantilla reproducible para decidir que cuantizacion usar en otros modelos GGUF antes de desplegarlos.
- Benchmarking de motores de inferencia: las mediciones comparadas Loom frente a llama.cpp ROCm (margenes de +17 % a +64 % en decodificacion y +28 % a +39 % en prefill) permiten justificar la eleccion de runtime en un entorno AMD concreto.
- Servicio multi-cliente de baja concurrencia: con 4 streams agregados a 588,0 tok/s, es adecuado para un pequeno equipo que comparte una unica maquina Strix Halo como servidor de inferencia interno.
- Pruebas de integracion continua de modelos: el paquete `.loom` con `model.json` y las instrucciones de `loom-fetch`/`loom-serve` permiten reproducir el despliegue en un runner con GPU AMD y validar regresiones de calidad y latencia.

## Benchmarks y rendimiento

Calidad de cuantizacion frente al BF16 de referencia (16 ventanas x 512 tokens de wikitext-2-raw, `llama-perplexity --kl-divergence`, CPU):

| Fichero | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| `LFM3-VL-2B-BF16.gguf` (referencia) | 3,47 GB | 0,0000 | 100,00 % |
| `LFM3-VL-2B-Q8_0.gguf` (paquete de esta ficha) | 1,85 GB | 0,0035 | 96,91 ± 0,27 % |
| `LFM3-VL-2B-Q5_K_M.gguf` | 1,26 GB | 0,0474 | 87,35 ± 0,52 % |
| `LFM3-VL-2B-QAD-Q4_0.gguf` | 1,05 GB | 0,1450 | 79,24 ± 0,64 % |
| `LFM3-VL-2B-Q4_K_M.gguf` | 1,10 GB | 0,1520 | 77,57 ± 0,65 % |

Rendimiento del paquete Q8_0 en `loom-serve` (AMD Ryzen AI Max+ 395, gfx1151, 2026-12-18, `loom-benchmark perf.py`, preset `chat`):

| Metrica | Valor |
|---|---|
| Decodificacion, prompt corto (300 tokens) | 110,80 tok/s |
| Decodificacion tras prompt de ~2k (256 tokens) | 108,01 tok/s |
| Prefill a ~1k tokens | 7.092,9 tok/s |
| Prefill a ~2k tokens | 7.209,1 tok/s |

Comparativa Loom frente a llama.cpp ROCm (medida sobre el paquete anterior Q4_K_M, no re-medida en Q8_0):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 143,6 | 168,5 | +17 % | 208,9 | 81 % |
| Decode tok/s, contexto 2k | 121,4 | 166,1 | +37 % | 203,8 | 82 % |
| Decode tok/s, contexto 32k | 101,0 | 129,1 | +28 % | 153,3 | 84 % |
| Prefill tok/s, documento 1k | 4.930,5 | 6.501,4 | +32 % | 14.757,5 | 44 % |
| Prefill tok/s, documento 2k | 5.102,4 | 6.550,0 | +28 % | 14.636,3 | 45 % |
| Prefill tok/s, documento 8k | 4.635,2 | 5.943,4 | +28 % | 13.949,0 | 43 % |
| Prefill tok/s, documento 16k | 3.950,3 | 5.476,3 | +39 % | 13.127,1 | 42 % |
| Prefill tok/s, documento 32k | 3.521,0 | 4.781,7 | +36 % | 11.743,2 | 41 % |
| 4 streams, decode agregado | 358,9 | 588,0 | +64 % | 820,1 | 72 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden fidelidad de cuantizacion y velocidad de inferencia, no capacidad del modelo.

## Requisitos de hardware

- VRAM/memoria para inferencia: 1,85 GB para el paquete Q8_0 (el BF16 de referencia ocupa 3,47 GB; Q5_K_M, 1,26 GB; Q4_K_M, 1,10 GB; QAD-Q4_0, 1,05 GB), mas el pool de memoria que reserva `loom-serve` con `--pool_backing=fixed`.
- GPU objetivo de las mediciones: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, "Strix Halo"), con memoria unificada; el paquete esta etiquetado explicitamente para `strix-halo`.
- No se documenta compatibilidad con GPUs NVIDIA ni con GPU de consumo discreta; el runtime `loom-serve` se invoca con `--device=amdgpu://`, por lo que el despliegue previsto es sobre AMD.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` (`pipx install`), `loom-fetch` para descargar el paquete y `loom-serve` para servirlo con API OpenAI-compatible en `127.0.0.1:8080`. El GGUF subyacente es compatible con llama.cpp, que se usa como referencia en las mediciones.
- Latencia y throughput medidos en Q8_0: 110,80 tok/s de decodificacion en prompt corto y 7.092,9-7.209,1 tok/s de prefill a ~1k-2k tokens; en el paquete Q4_K_M anterior, Loom alcanza el 81-84 % de la roofline en decodificacion y el 41-45 % en prefill.
- La decodificacion especulativa no esta disponible: el GGUF no incluye cabeza MTP y no hay drafter para este modelo exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B (paquete Loom Q8_0) | 2B | no disponible (medido hasta 32k) | 96,91 % top-1 vs BF16; 110,80 tok/s decode en Strix Halo | lfm1.0 | Hugging Face (157 descargas, 0 likes) |
| LFM3-VL-2B (GGUF oficial de LiquidAI) | 2B | no disponible | Referencia BF16 con perplejidad 105,8187 en wikitext-2 | lfm1.0 | Hugging Face, `LiquidAI/LFM3-VL-2B-GGUF` |
| LFM3-VL-2B Q4_K_M (paquete anterior del mismo autor) | 2B | no disponible | 77,57 % top-1 vs BF16; 168,5 tok/s decode en Loom | lfm1.0 | Sustituido por el paquete Q8_0 |

No se dispone de datos de otros modelos de 2B con vision para una comparativa de capacidad; las unicas alternativas documentadas son variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni evaluaciones de calidad del modelo; cualquier uso en produccion requiere una evaluacion propia.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad factual ni de tasas de error en la informacion disponible.
- La cuantizacion Q8_0 conserva el 96,91 % de coincidencia top-1, pero no es identica al BF16; Q5_K_M y Q4_K_M quedan por debajo del umbral del 95 % fijado por el autor y no se recomiendan para tareas sensibles a la precision.
- La comparativa de rendimiento Loom frente a llama.cpp se midio sobre el paquete Q4_K_M anterior, no sobre el Q8_0 de esta ficha; los margenes no son extrapolables sin re-medir.
- Las mediciones se hicieron con una unica sesion (mediana de 1) y sin barrido de ajustes en ninguno de los dos motores; los margenes dentro de ±3 % se consideran empate.
- Los argumentos del servidor llama.cpp ROCm no se registraron, lo que limita la reproducibilidad exacta de la comparativa.
- La licencia lfm1.0 (etiquetada como `other`) puede imponer restricciones al uso comercial; es necesario revisar sus terminos antes de desplegar.
- El paquete esta orientado a GPUs AMD (gfx1151) y al runtime `loom-serve`; no hay evidencia de funcionamiento en otras plataformas.
- El modelo tiene 157 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/lfm3-vl-2b-loom
- Modelo base (GGUF oficial): https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio HRX/ROCm (Loom): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Dataset de evaluacion wikitext-2-raw (sha256 `173c87a53759e0201f33e0ccf978e510c2042d7f2cb78229d9a50d79b9e7dd08`): no se proporciona URL en la informacion disponible.

# 1bit-MONSTER/qwen3-vl-8b-instruct-loom

## Resumen

`1bit-MONSTER/qwen3-vl-8b-instruct-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) construido sobre el checkpoint GGUF `Qwen3VL-8B-Instruct-Q8_0.gguf` del modelo Qwen3-VL-8B-Instruct de Qwen, sin modificar los pesos. Lo publica el usuario 1bit-MONSTER y esta orientado a la ejecucion local del modelo multimodal imagen-texto en hardware AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) mediante el runtime `loom-serve` (paquete `hrx-loom`), generado con el flujo de trabajo `loom-skills`.

Su relevancia practica no esta en el modelo en si, sino en la seleccion de cuantizacion y en las mediciones publicadas: el autor documenta una "escalera" de cuantizaciones evaluada con `llama-perplexity --kl-divergence` frente a la referencia F16, y elige Q8_0 (8,71 GB) como el menor cuantizacion que supera su umbral del 95 % de coincidencia en el token top-1 (97,84 ± 0,23 % naive, error estandar agrupado por chunks de 0,25 % sobre 16 chunks). Q4_K_M se queda en 90,73 ± 0,45 % y Q3_K_M en 84,41 ± 0,57 %, ambos por debajo del umbral.

El paquete incluye ademas comparativas de rendimiento frente a llama.cpp ROCm sobre la misma maquina y el mismo GGUF, con ventajas de entre el 3 % y el 84 % segun la metrica (decodificacion y prefill), lo que lo convierte en una ficha interesante para quien evalue motores de inferencia alternativos en APUs AMD de gran ancho de banda de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: Qwen3-VL-8B-Instruct, multimodal imagen-texto) |
| Parametros totales | 8B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; las mediciones cubren prompts de hasta 32k tokens |
| Tipos de cuantizacion | Q8_0 (paquete publicado, 8,71 GB); en la escalera medida tambien F16 (16,39 GB), Q4_K_M (5,03 GB) y Q3_K_M local (4,12 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como paquete Loom con ficheros `.loom` y `model.json`) |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct-GGUF (commit `f982a075`) |
| Pipeline | image-text-to-text |
| Runtime | loom-serve (hrx-loom 0.3.0), dispositivo amdgpu |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base en la model card: no hay datos sobre tipo de transformer, mecanismo de atencion, numero de capas ni composicion del dataset de entrenamiento. Lo que si se documenta es el proceso de cuantizacion y validacion aplicado por el autor del paquete.

La validacion se realizo con `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de `wikitext-2-raw`. La referencia es `Qwen3VL-8B-Instruct-F16.gguf` (sha256 `2715c1a097f1943fb88ad59c7c0e9288a7a50c84d60cf18c6227bd9a40520972`, perplejidad 9,7721 ± 0,43202). Los resultados de divergencia KL media frente a F16 son: Q8_0 0,0031; Q4_K_M 0,0377; Q3_K_M 0,1223. La cuantizacion Q3_K_M se genero localmente con `llama-quantize` sin imatrix.

El paquete Loom no modifica los pesos: envuelve el GGUF Q8_0 en un preset de ejecucion (`--preset=chat`) con opciones de memoria (`--pool_backing=fixed`) y espera activa de completados en GPU (`completion_spin_ns=4294967295`).

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de prompts largos: las mediciones cubren prefill de documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Servicio concurrente: se miden 4 streams simultaneos con decodificacion agregada.
- Ejecucion local en APU AMD Strix Halo mediante `loom-serve`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking, audio ni otros idiomas distintos de los del modelo base.

## Casos de uso

- Despliegue local de un modelo vision-lenguaje de 8B en un equipo con AMD Ryzen AI Max+ 395: el paquete Loom evita tener que configurar llama.cpp a mano y ofrece un preset de chat listo para servir por HTTP en `127.0.0.1:8080`.
- Servicio de chat multimodal en red local: la API compatible con OpenAI permite conectar clientes existentes sin adaptadores, enviando mensajes con contenido de texto e imagen.
- Procesamiento de documentos largos en local: con prefill medido de 1675 tok/s a ~1,1k tokens y 1739 tok/s a ~2,2k tokens en Q8_0, es viable analizar documentos extensos (hasta 32k tokens en las pruebas de Q4_K_M) sin salir del equipo.
- Evaluacion comparativa de motores de inferencia: las tablas de rendimiento frente a llama.cpp ROCm permiten justificar la eleccion de runtime en funcion de la carga (decodificacion interactiva frente a prefill de documentos largos).
- Seleccion de cuantizacion con criterio medible: la escalera KLD/top-1 sirve como metodologia replicable para decidir entre Q8_0 (8,71 GB) y Q4_K_M (5,03 GB) segun el presupuesto de memoria y la tolerancia a perdida de calidad.
- Atencion concurrente de varios usuarios: con 4 streams el paquete alcanza 169,6 tok/s agregados en Q4_K_M, un 29 % por encima de llama.cpp en la misma prueba, adecuado para un pequeno grupo de usuarios en una sola maquina.
- Integracion en pipelines de CI o scripts de automatizacion: el arranque con `systemd-run` documentado permite lanzar el servidor sin privilegios de root, con el filtro de syscalls necesario para evitar `io_uring_setup` en hosts con memlock bajo.

## Benchmarks y rendimiento

Calidad de cuantizacion (medida con `llama-perplexity --kl-divergence`, 16 ventanas x 512 tokens de wikitext-2-raw, referencia F16):

| Fichero | Tamano | KLD media vs F16 | Same top-1 |
|---|---|---|---|
| `Qwen3VL-8B-Instruct-F16.gguf` (referencia) | 16,39 GB | 0,0000 | 100,00 % |
| `Qwen3VL-8B-Instruct-Q8_0.gguf` (este paquete) | 8,71 GB | 0,0031 | 97,84 ± 0,23 % naive (SE agrupado 0,25 % sobre 16 chunks) |
| `Qwen3VL-8B-Instruct-Q4_K_M.gguf` | 5,03 GB | 0,0377 | 90,73 ± 0,45 % |
| `Qwen3VL-8B-Instruct-local-Q3_K_M.gguf` | 4,12 GB | 0,1223 | 84,41 ± 0,57 % |

Rendimiento del paquete Q8_0 (loom-benchmark `perf.py`, 2026-12-19, AMD Ryzen AI Max+ 395 gfx1151, hrx-loom 0.3.0, `--preset=chat`, greedy sin drafter):

| Metrica | Valor |
|---|---|
| Decode tok/s (300 tokens) | 26,62 |
| Decode tok/s tras prompt de ~2k (256 tokens) | 25,30 |
| Prefill tok/s (~1,1k tokens) | 1675,0 |
| Prefill tok/s (~2,2k tokens) | 1739,3 |

Comparativa Loom frente a llama.cpp ROCm (medida sobre el paquete Q4_K_M anterior, no re-medida en Q8_0):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 42,5 | 44,6 | +5 % | 91 % |
| Decode tok/s, contexto 2k | 33,7 | 40,6 | +20 % | 88 % |
| Decode tok/s, contexto 32k | 22,3 | 22,9 | +3 % | 94 % |
| Prefill tok/s, documento 1k | 1048,8 | 1475,4 | +41 % | 48 % |
| Prefill tok/s, documento 2k | 837,9 | 1540,5 | +84 % | 51 % |
| Prefill tok/s, documento 8k | 721,8 | 1268,5 | +76 % | 47 % |
| Prefill tok/s, documento 16k | 596,7 | 1061,8 | +78 % | 45 % |
| Prefill tok/s, documento 32k | 471,5 | 811,0 | +72 % | 43 % |
| 4 streams, decode agregado tok/s | 131,6 | 169,6 | +29 % | 89 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para el paquete Q8_0: 8,71 GB de pesos; con `--pool_backing=fixed` el pool de memoria se reserva por adelantado, por lo que hay que anadir el espacio de contexto y buffers del runtime. El autor no publica una cifra total de memoria.
- Alternativas de cuantizacion: Q4_K_M ocupa 5,03 GB y Q3_K_M 4,12 GB, utiles si el presupuesto de memoria es ajustado, a costa de bajar del umbral de calidad del 95 % fijado por el autor.
- GPU objetivo de las mediciones: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), dispositivo `amdgpu://`. No se documentan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el paquete esta orientado a APU AMD Strix Halo; no se indica compatibilidad con GPU NVIDIA en la informacion disponible.
- Despliegue: `loom-serve` mediante `hrx-loom[hf]==0.3.0` (instalable con `pipx`). En hosts con memlock de 8 MiB se documenta el arranque con `systemd-run --user` y `SystemCallFilter=~io_uring_setup`, o subir `ulimit -l`. No se documentan recetas para vLLM, Ollama o TGI.
- Latencia y throughput: 26,62 tok/s de decodificacion en Q8_0 con prompt corto; 1675-1739 tok/s de prefill en Q8_0. En Q4_K_M, 44,6 tok/s de decodificacion con prompt corto y 169,6 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen3-vl-8b-instruct-loom` (Q8_0, Loom) | 8B | no disponible (pruebas hasta 32k) | 97,84 % same top-1 vs F16; 26,62 tok/s decode; 1675-1739 tok/s prefill en Strix Halo | Apache 2.0 | Hugging Face, 225 descargas |
| `Qwen/Qwen3-VL-8B-Instruct-GGUF` (F16, referencia) | 8B | no disponible | 100 % same top-1 (autoreferencia); 16,39 GB | Apache 2.0 (segun el paquete derivado) | Hugging Face |
| `Qwen3VL-8B-Instruct-Q4_K_M.gguf` (paquete Loom anterior) | 8B | no disponible | 90,73 % same top-1 vs F16; 44,6 tok/s decode corto; +41 a +84 % prefill vs llama.cpp | Apache 2.0 | Incluido en la escalera del autor |
| `Qwen3VL-8B-Instruct-local-Q3_K_M.gguf` | 8B | no disponible | 84,41 % same top-1 vs F16; 4,12 GB | Apache 2.0 | Generado localmente por el autor |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otros fabricantes de tamano equivalente.

## Limitaciones y advertencias

- La model card no describe sesgos, tasas de alucinacion ni limitaciones del modelo base; esa informacion debe consultarse en la ficha de `Qwen/Qwen3-VL-8B-Instruct-GGUF`.
- La comparativa de rendimiento frente a llama.cpp se midio sobre el paquete Q4_K_M, no sobre el Q8_0 que publica esta ficha; el autor lo advierte explicitamente.
- La metodologia declara medianas de 1 sesion (4 streams: mediana de 1), sin barrido de ajuste en ninguno de los dos motores, y la build de llama.cpp ROCm no esta registrada. Los margenes deben interpretarse como indicativos.
- La cuantizacion Q8_0 ocupa 8,71 GB, casi el doble que Q4_K_M (5,03 GB); el umbral del 95 % de same top-1 es un criterio propio del autor, no un estandar de la comunidad.
- El paquete depende de `hrx-loom` 0.3.0 y de un flujo de trabajo especifico (`loom-skills`); no es un GGUF generico para usar directamente con llama.cpp u Ollama.
- En hosts con memlock de 8 MiB es necesario lanzar `loom-serve` con `systemd-run` y un filtro de syscalls, o elevar `ulimit -l`; sin ello el arranque falla.
- La opcion `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en GPU; las mediciones de rendimiento la usan, pero puede no ser deseable en equipos compartidos.
- La licencia Apache 2.0 del paquete se hereda del modelo base; no se detallan restricciones adicionales para uso comercial.
- No se documentan idiomas soportados ni longitud de contexto oficial en la informacion disponible.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/1bit-MONSTER/qwen3-vl-8b-instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Repositorio del runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/

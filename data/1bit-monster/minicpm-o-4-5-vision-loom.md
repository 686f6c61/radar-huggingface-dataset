# 1bit-MONSTER/minicpm-o-4.5-vision-loom

## Resumen

MiniCPM-o-4.5-vision-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario 1bit-MONSTER sobre el checkpoint GGUF sin modificar `MiniCPM-o-4_5-Q8_0.gguf` de OpenBMB. No es un modelo entrenado desde cero, sino un empaquetado optimizado para ejecutar el modelo multimodal MiniCPM-o-4.5 en hardware AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) mediante el runtime `loom-serve` de hrx-loom 0.3.0.

El valor anadido del paquete es una seleccion empirica de cuantizacion: el autor mide la divergencia KL frente a la referencia F16 y elige la cuantizacion mas pequena que supera un umbral del 95 % de coincidencia en el token top-1. El resultado es que `Q8_0` (8,71 GB) alcanza un 95,87 % de coincidencia top-1 con KLD medio de 0,0192, mientras que las variantes K-quant de Q4_K_S a Q6_K se quedan en torno al 81-86 % con KLD cercano a 0,40. El paquete incluye tambien mediciones de rendimiento de prefill y decode en la APU Strix Halo.

Es relevante porque documenta un caso real de inferencia multimodal en GPU integrada AMD con un runtime alternativo a llama.cpp, con datos reproducibles de calidad de cuantizacion y throughput. La licencia del paquete es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM-o-4.5 de OpenBMB; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se miden rendimientos con prompts de hasta 32k tokens, pero no se declara el maximo) |
| Tipos de cuantizacion | Q8_0 (paquete principal, 8,71 GB); referencia F16 (16,38 GB); se comparan tambien Q6_K, Q5_K_M, Q4_K_M y Q4_K_S del upstream |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni el proceso de entrenamiento del modelo base MiniCPM-o-4.5: no se indican numero de capas, dimensiones, mecanismo de atencion, volumen de tokens de entrenamiento ni si hubo RLHF o DPO. Lo que si se detalla es la metodologia de empaquetado y evaluacion del paquete Loom.

El autor compara cada cuantizacion GGUF contra los logits de referencia de `MiniCPM-o_4_5-F16.gguf` (sha256 `d1e6984531bab1962d8bc73da4b6dffc5c2d9b0da336603943df04100e57c3de`, perplejidad 15,8196 ± 0,82508) usando `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (commit `345dbad3c`), en CPU con `-ngl 0 -t 4`, sobre 16 ventanas de 512 tokens de wikitext-2-raw. La regla de seleccion es escoger la cuantizacion mas pequena que supere el 95 % de coincidencia top-1; `Q8_0` lo consigue (95,87 % en una ejecucion de 80 chunks con error estandar agrupado por chunks de 0,52 %), mientras que las K-quant upstream quedan por debajo. El autor senala que las K-quant de Q4_K_S a Q6_K comparten un defecto no investigado, con KLD plano en torno a 0,40 independientemente de los bits.

## Capacidades

- Generacion de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional: la plantilla de chat admite el parametro `enable_thinking` (etiquetas think), desactivable por peticion.
- Capacidades de vision: el identificador del paquete incluye "vision" y el modelo base es MiniCPM-o-4.5, pero la informacion proporcionada no detalla tareas concretas de vision (descripcion de imagenes, OCR, etc.).
- Procesamiento de prompts largos: se han medido prefill con documentos de 1k, 2k, 8k y contexto de hasta 32k tokens.
- Inferencia en GPU AMD integrada (gfx1151, Strix Halo) con el runtime loom-serve.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades de audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en un mini-PC con Ryzen AI Max+ 395: el paquete se sirve con `loom-serve` y expone una API compatible con OpenAI, por lo que se puede conectar a clientes de chat existentes sin GPU dedicada y con 8,71 GB de pesos.
- Procesamiento de documentos largos en local: con velocidades de prefill de 1690-1752 tok/s en prompts de ~1,1k-2,2k tokens y decode de 25-27 tok/s, es adecuado para resumir o responder preguntas sobre documentos de varios miles de tokens en un equipo de sobremesa.
- Evaluacion de calidad de cuantizacion: el paquete sirve como referencia reproducible (hashes sha256, dataset wikitext-2-raw, comandos exactos) para equipos que quieran validar si una cuantizacion concreta degrada el modelo antes de desplegarla.
- Despliegue en entornos sin CUDA: al ejecutarse sobre ROCm/IREE en hardware AMD, cubre escenarios donde no hay GPUs NVIDIA disponibles, como laboratorios con equipos AMD o estaciones de trabajo Strix Halo.
- Prototipado de aplicaciones con modo de razonamiento controlable: el parametro `enable_thinking` permite activar o desactivar el razonamiento por peticion, util para alternar entre respuestas rapidas y respuestas mas elaboradas.
- Inferencia con memoria fija en produccion: la opcion `--pool_backing=fixed` reserva el pool de memoria por adelantado, lo que facilita planificar el consumo de memoria en despliegues con recursos acotados.

## Benchmarks y rendimiento

Calidad de cuantizacion frente a la referencia F16 (16 ventanas x 512 tokens de wikitext-2-raw, `llama-perplexity --kl-divergence`):

| Archivo | Tamano | KLD medio vs F16 | Coincidencia top-1 |
|---|---|---|---|
| `MiniCPM-o-4_5-F16.gguf` (referencia) | 16,38 GB | 0,0000 | 100,00 % |
| `MiniCPM-o-4_5-Q8_0.gguf` (este paquete) | 8,71 GB | 0,0255 (0,0192 en la ejecucion de 80 chunks) | 95,42 ± 0,33 % (16 chunks) / 95,87 ± 0,14 % (80 chunks, SE agrupado 0,52 %) |
| `MiniCPM-o-4_5-Q6_K.gguf` | 6,72 GB | 0,4414 | 85,93 ± 0,54 % |
| `MiniCPM-o-4_5-Q5_K_M.gguf` | 5,85 GB | 0,4202 | 85,32 ± 0,55 % |
| `MiniCPM-o-4_5-Q4_K_M.gguf` | 5,03 GB | 0,3947 | 83,65 ± 0,58 % |
| `MiniCPM-o-4_5-Q4_K_S.gguf` | 4,80 GB | 0,4063 | 81,28 ± 0,61 % |

Rendimiento medido en el paquete Q8_0 (loom-benchmark `perf.py`, AMD Ryzen AI Max+ 395, 2026-12-19):

| Metrica | Valor |
|---|---|
| Decode tok/s (300 tokens) | 26,58 |
| Decode tok/s tras prompt de ~2k (256 tokens) | 25,12 |
| Prefill tok/s (~1,1k tokens) | 1690,4 |
| Prefill tok/s (~2,2k tokens) | 1751,7 |

Comparativa Loom vs llama.cpp (medida sobre el paquete Q4_K_M anterior, no re-medida en Q8_0):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 42,4 | 45,0 | +6 % | 48,8 | 92 % |
| Decode tok/s, contexto 2k | 33,9 | 41,0 | +21 % | 45,9 | 89 % |
| Decode tok/s, contexto 32k | 22,4 | 23,1 | +3 % | 24,3 | 95 % |
| Prefill tok/s, documento 1k | 921,7 | 1516,2 | +65 % | 3087,5 | 49 % |
| Prefill tok/s, documento 2k | 837,4 | 1539,6 | +84 % | 3024,6 | 51 % |
| Prefill tok/s, documento 8k | 774,... | no disponible (dato truncado en la informacion) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: 8,71 GB para el paquete Q8_0; 16,38 GB para la referencia F16; entre 4,80 y 6,72 GB para las cuantizaciones K-quant (no recomendadas por calidad segun las mediciones del autor).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documentan pruebas en otras GPU.
- Cabe en GPU integrada de un mini-PC Strix Halo; no hay datos de ejecucion en GPU consumer NVIDIA (RTX 4090, etc.) en la informacion proporcionada.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`); los GGUF subyacentes son compatibles con llama.cpp segun la comparativa incluida, aunque el paquete Loom en si requiere el runtime Loom.
- Latencia y throughput: decode de 26,58 tok/s con prompt corto y 25,12 tok/s tras prompt de ~2k en Q8_0; prefill de 1690-1752 tok/s en prompts de ~1,1k-2,2k tokens. En el paquete Q4_K_M anterior, Loom alcanzo 45,0 tok/s de decode y 1516-1540 tok/s de prefill, frente a 42,4 y 921-837 tok/s de llama.cpp.
- Requisito de sistema: en hosts con memlock de 8 MiB hay que lanzar `loom-serve` con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o elevar `ulimit -l`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-4.5-vision-loom (Q8_0, este paquete) | no disponible | no disponible | 95,87 % coincidencia top-1 vs F16; 26,58 tok/s decode en Strix Halo | Apache 2.0 | Hugging Face (416 descargas) |
| MiniCPM-o-4.5 GGUF upstream (K-quant Q4_K_S a Q6_K) | no disponible | no disponible | 81,28-85,93 % coincidencia top-1 vs F16; KLD ~0,40 | Apache 2.0 | Hugging Face (OpenBMB/MiniCPM-o-4_5-gguf) |
| MiniCPM-o-4.5 F16 (referencia) | no disponible | no disponible | 100 % (referencia); 16,38 GB | Apache 2.0 | Hugging Face (OpenBMB/MiniCPM-o-4_5-gguf) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones K-quant del upstream (Q4_K_S a Q6_K) presentan una degradacion anomalа: KLD ~0,40 frente a F16 y coincidencia top-1 de 81-86 %, un defecto que el autor no investigo. No deben usarse si se requiere fidelidad al modelo original.
- El paquete esta orientado y medido exclusivamente en AMD Ryzen AI Max+ 395 (gfx1151); el rendimiento en otras GPU o en CPU no esta documentado.
- La informacion no detalla sesgos, tasas de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base; deben consultarse en la model card de OpenBMB.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base MiniCPM-o-4.5 en su repositorio original.
- El runtime Loom (hrx-loom 0.3.0) es una dependencia especifica con requisitos de sistema (memlock, io_uring) que pueden complicar el despliegue en hosts estandar.
- Las mediciones de rendimiento comparativas Loom vs llama.cpp se hicieron sobre el paquete Q4_K_M anterior y no se han re-medido en Q8_0; no son directamente extrapolables.
- El dato de prefill para documento de 8k aparece truncado en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-o-4.5-vision-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM-o-4_5-gguf
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/

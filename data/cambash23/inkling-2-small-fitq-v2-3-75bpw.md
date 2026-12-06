# cambash23/Inkling-2-Small-FITQ-V2-3.75bpw

## Resumen

Inkling-2-Small-FITQ-V2-3.75bpw es una cuantizacion del modelo base thinkingmachines/Inkling-2-Small, un transformer de tipo Mixture of Experts (MoE) publicado por Thinking Machines bajo licencia Apache-2.0. El autor de esta version, cambash23, aplica el formato FITQ (Fewest-Instruction Trellis Quantization) a 3,75 bits por peso (bpw), partiendo de la version MXFP8 del modelo original. El resultado es un artefacto de 280,81 GB en disco que ocupa 261,193 GiB de pesos de texto en GPU y esta dimensionado para ejecutarse con tensor parallelism TP=4 en cuatro NVIDIA CMP 170HX de 80 GB (o cuatro A100 80 GB), dejando espacio para cache KV int8 y un drafter especulativo.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion poco habitual (trellis quantization con evaluacion KL sistematica frente al modelo original), y por otro lado demuestra que un MoE de gran tamano puede servirse en hardware de mineria reconvertido (CMP 170HX) con throughputs de 241-402 tok/s en decodificacion especulativa. La evaluacion `fitq-eval/1` reporta una degradacion de perplejidad del +0,38% en agregado sobre 65.504 tokens held-out, con una tasa de flip de alta confianza del 0,0516%.

El modelo incluye un drafter especulativo emparejado (DSpark, 1,186 GB, 4,00 bpw) con un vocabulario caliente de 103.552 tokens que cubre el 100% de ASCII, base-256 y tokens anadidos. Esta pensado para despliegues de inferencia de produccion con TensorFold y el stack de parches `inkling2-small-tp`, no para uso en consumer GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | no disponible (pesos cuantizados: 261,193 GiB de texto) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (validado con pruebas needle a 19,3K y 29,3K) |
| Tipos de cuantizacion | FITQ 1.0 trellis a 3,75 bpw (desde MXFP8); drafter a 4,00 bpw |
| Idiomas soportados | no disponible (evaluacion multilingue presente en `fitq-eval/1`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (280.809.491.520 bytes, 56.867 tensores) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Small es un transformer MoE desarrollado por Thinking Machines. Esta version no es un reentrenamiento sino una cuantizacion post-entrenamiento: se parte de la version MXFP8 del modelo y se aplica FITQ 1.0, un esquema de trellis quantization que codifica los pesos con el minimo numero de instrucciones por bloque. El artefacto resultante contiene 56.867 tensores empaquetados en un unico fichero `model.fitq` de 280,81 GB, con un SHA-256 documentado (`6e5e19ed...`).

La innovacion tecnica principal es el formato FITQ y su ecosistema: el conversor y el encoder CUDA trellis son de Morrowmake (spec CC BY 4.0, implementacion Apache-2.0), y el motor de inferencia es TensorFold de Ash Hart, con un stack de parches especifico para Inkling-2-Small en TP. El despliegue incluye decodificacion especulativa mediante el drafter DSpark (bloque de 2,19 ms), cache KV int8, prefix caching shardeado por TP y un modo `det=True` bit-exacto (sha `eb1f4e1dd858`) para validacion reproducible. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO).

## Capacidades

- Generacion de texto en dominios de chat, prosa y texto estructurado, con evaluacion especifica por dominio en `fitq-eval/1`.
- Generacion de codigo: 98,00% de Top-1 Match frente al original y mejora de perplejidad de -0,17% en el dominio Code.
- Razonamiento matematico: 97,73% de Top-1 Match y +0,44% de delta de perplejidad en el dominio Math.
- Soporte de tool calling / function calling: dominio Tools evaluado con 98,04% de Top-1 Match.
- Capacidades multilingues: dominio Multilingual evaluado (94,36% Top-1 Match, el mas degradado de los seis dominios).
- Procesamiento de contexto largo: validado con pruebas needle a 19,3K y 29,3K tokens dentro de una ventana de 32K.
- Decodificacion especulativa con drafter DSpark emparejado (vocabulario caliente de 103.552 tokens, cobertura 100% ASCII y base-256).
- Modo de inferencia bit-exacto (`det=True`) para validacion y reproducibilidad.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Servicio de generacion de codigo en produccion: el modelo se integra en pipelines con TensorFold y el stack `inkling2-small-tp`, con throughput medido de 241,3 tok/s medianos (254,9 pico) en `code_256` a concurrencia 1 y 197,3 tok/s con 4.510 tokens de prompt. Adecuado para autocompletado y generacion de parches en CI/CD.
- Atencion al cliente multi-turno: la ventana de 32K y el prefix caching TP (reduccion de 1.372 ms a 48 ms, 28,8x) permiten mantener historicos largos de conversacion con latencia de prefill baja.
- Agentes con tool calling: el 98,04% de Top-1 Match en el dominio Tools y la decodificacion especulativa con `acc=0,81` y `tpr=3,94` lo hacen viable para bucles de razonamiento multi-paso con llamadas a funciones.
- Procesamiento de documentos largos y RAG: las pruebas needle a 19,3K (8,01 s) y 29,3K (12,15 s) confirman recuperacion fiable en contexto de 32K, util para resumen y QA sobre expedientes.
- Razonamiento matematico asistido: el dominio Math mantiene 97,73% de Top-1 Match con delta de perplejidad de +0,44%, adecuado para tutoria y verificacion de calculos.
- Despliegue en hardware de mineria reconvertido: dimensionado explicitamente para 4x CMP 170HX 80 GB a 180 W, lo que reduce el coste por token frente a A100/H100 en entornos con restricciones de presupuesto.
- Servicio multilingue: a pesar de ser el dominio con mayor degradacion (94,36% Top-1 Match), sigue siendo util para traduccion y generacion en varios idiomas, con la cautela de validar calidad por idioma.
- Batch de alta concurrencia: 402,4 tok/s agregados en soak `8x128` con 8/8 PASS, apto para colas de generacion offline.

## Benchmarks y rendimiento

Calidad (`fitq-eval/1`, A8 frente a Inkling-2-Small-MXFP8, 65.504 tokens held-out):

| Dominio | Tokens | KL Mean | Top-1 Match | Top-5 Match | HC Flip Rate (p>=0,9) | PPL orig -> quant | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Overall | 65.504 | 0,015234 | 96,88% | 99,94% | 0,0516% (19/36.794) | 3,4897 -> 3,5030 | +0,38% |
| Chat | 12.282 | 0,015624 | 96,33% | 99,97% | 0,0677% | 3,5128 -> 3,5358 | +0,65% |
| Code | 12.282 | 0,009712 | 98,00% | 99,98% | 0,0233% | 2,2256 -> 2,2219 | -0,17% |
| Math | 10.235 | 0,010618 | 97,73% | 99,95% | 0,0638% | 2,8447 -> 2,8573 | +0,44% |
| Multilingual | 10.235 | 0,028592 | 94,36% | 99,79% | 0,0580% | 8,0923 -> 8,1163 | +0,30% |
| Structured | 10.235 | 0,015231 | 96,72% | 99,95% | 0,0588% | 3,9967 -> 3,9965 | -0,00% |
| Tools | 10.235 | 0,012652 | 98,04% | 99,99% | 0,0534% | 2,7433 -> 2,7746 | +1,14% |

Rendimiento de servicio (4x CMP 170HX 80 GB, 180 W, PCIe Gen4 PIX, TP=4, `--kv-cache int8`):

| Benchmark | Modo | Throughput | Notas |
|---|---|---:|---|
| `code_256` (c=1) | Drafted (hv101k) | 241,3 med (254,9 pk) tok/s | acc=0,81, tpr=3,94 |
| `code_4k_ctx` (4.510 tok prompt) | Drafted (hv101k) | 197,3 tok/s | acc=0,88, tpr=3,66 |
| `prose_128` / `prose_256` (c=1) | Drafted (hv101k) | 154,7 / 134,2 tok/s | 160,9 / 138,6 pk |
| c=4 / c=8 concurrente | Drafted (hv101k) | 248,6 / 364,8 tok/s | soak `8x128`: 402,4 tok/s agg (8/8 PASS) |
| c=1 / c=8 sin draft | Plain (det=True) | 112,0 / 394,8 tok/s | bit-exact (sha=eb1f4e1dd858) |
| Prefill frio 2,4K | TP=4 | 2.293 tok/s (1.065 ms) | prefix cache TP: 1.372 -> 48 ms (28,8x) |
| Needle 19,3K / 29,3K | 32K ctx | PASS / PASS | 8,01 s / 12,15 s |

## Requisitos de hardware

- VRAM estimada: 261,193 GiB de pesos de texto repartidos en TP=4, es decir 68,86 GiB por tarjeta, mas espacio para cache KV int8, el drafter (1,186 GB) y prefix caching.
- GPU recomendadas: 4x NVIDIA CMP 170HX 80 GB (objetivo declarado, 180 W) o 4x A100 80 GB.
- No cabe en consumer GPU: requiere 4 tarjetas de 80 GB como minimo para el despliegue TP=4 documentado.
- Opciones de despliegue: TensorFold con el stack de parches `inkling2-small-tp`, formato `model.fitq`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,90 ms (w4) y 16,62 ms (w8) por paso, drafter DSpark 2,19 ms por bloque; 241,3 tok/s en `code_256` y 402,4 tok/s agregados en soak `8x128`.
- Prefill: 2.293 tok/s en 2,4K tokens frios; prefix caching TP reduce la latencia de 1.372 ms a 48 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-FITQ-V2-3.75bpw | no disponible (261,193 GiB cuantizados) | 32K | FITQ 3,75 bpw | Apache-2.0 | Hugging Face (cambash23) |
| Inkling-2-Small-MXFP8 (base de referencia) | no disponible | 32K | MXFP8 | Apache-2.0 | Hugging Face (thinkingmachines) |
| Inkling-2-Small-DSpark-FITQ-4.00bpw-hv101k (drafter) | no disponible (1,186 GB) | no disponible | FITQ 4,00 bpw | Apache-2.0 | Hugging Face (cambash23) |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos de la misma categoria para una comparacion cuantitativa; la unica referencia directa es el modelo base MXFP8 frente al que se mide la degradacion.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: +0,38% de perplejidad agregada, con el dominio Tools como el mas afectado (+1,14%) y Multilingual como el de menor Top-1 Match (94,36%).
- Tasa de flip de alta confianza del 0,0516% (19 de 36.794 tokens): en produccion puede producirse un cambio de token en decisiones de alta probabilidad, relevante en generacion de codigo o tool calling critico.
- El modelo esta dimensionado exclusivamente para TP=4 en 4x 80 GB; no hay ruta de despliegue documentada para una sola GPU ni para consumer.
- Dependencia de un stack propietario de parches (`inkling2-small-tp`) y del motor TensorFold; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- La evaluacion de calidad se realizo sobre 65.504 tokens en seis dominios; no sustituye a una evaluacion de benchmarks estandar (MMLU, HumanEval, GSM8K), que no se publican en la informacion disponible.
- No se documentan sesgos conocidos, idiomas soportados ni composicion del dataset de entrenamiento del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el formato FITQ tiene spec CC BY 4.0 de Morrowmake; conviene revisar la atribucion requerida al redistribuir.
- El SHA-256 del fichero debe verificarse antes del despliegue (280,81 GB); una descarga corrupta invalida el modo bit-exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cambash23/Inkling-2-Small-FITQ-V2-3.75bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Organizacion Thinking Machines: https://huggingface.co/thinkingmachines
- Repositorio FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Repositorio TensorFold (Ash Hart): https://github.com/ashhart/TensorFold
- Stack de parches Inkling-2-Mini-CMP-170HX-TensorFold: https://github.com/Morrowmake/Inkling-2-Mini-CMP-170HX-TensorFold
- Perfil X de Morrowmake: https://x.com/Morrowmake
- Perfil X de TensorFold: https://x.com/tensorfold_dev

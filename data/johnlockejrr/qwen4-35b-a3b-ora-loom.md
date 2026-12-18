# johnlockejrr/Qwen4-35B-A3B-Ora-loom

## Resumen

Qwen4-35B-A3B-Ora-loom es un paquete de ejecucion (programa Loom) publicado por johnlockejrr que sirve la cuantizacion de 3,5 bits por peso (3.5bpw) de Ora Computing del modelo Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos. El paquete no contiene los pesos: incluye kernels en Loom IR y programas de comando, y un script (`loom-fetch`) descarga los pesos GGUF desde el repositorio `johnlockejrr/Qwen4-35B-A3B-Ora-GGUF`.

El objetivo es desplegar el modelo en hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) mediante `loom-serve`, un servidor compatible con la API de OpenAI que acepta texto e imagen, ofrece una ventana de contexto de 1.048.576 tokens, razonamiento activable o desactivable y decodificacion especulativa con dos drafters (la capa MTP y DFlash2). Es relevante porque demuestra inferencia de un MoE de 35B en un APU de AMD con cuantizacion agresiva y decodificacion especulativa, con mejoras de rendimiento medibles frente a llama.cpp sobre el mismo hardware.

El autor anade soporte para los formatos mixtos de expertos enrutados de Ora (IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S), con kernels de decodificacion y de prefilling ancho para cada formato y despacho por capa, partiendo de la libreria Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF 3.5bpw (Ora Computing) con tensores densos recodificados a Q8_0; expertos enrutados en IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos externos en `johnlockejrr/Qwen4-35B-A3B-Ora-GGUF`); el repo contiene kernels Loom IR y programas de comando |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un MoE con 35B de parametros totales y 3B activos por token. La ficha no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos figuran como no disponibles.

La aportacion tecnica del paquete es de inferencia: kernels de decodificacion y de prefilling ancho para los formatos mixtos de expertos enrutados de Ora (IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S), con despacho por capa que elige el kernel segun el formato. Sobre eso se anade decodificacion especulativa con dos drafters, la capa MTP del modelo y DFlash2, y un pool de KV fijo que reserva memoria para el contexto completo de 1M tokens al arrancar. El coste de un paso especulativo es de unos 50 ms para unas 4,5 tokens, repartido entre kernels de verificacion y de draft, no en los expertos; el autor no pudo obtener un perfil por kernel porque `rocprofv3` no ve los kernels de Loom.

## Capacidades

- Generacion de texto con entrada de texto e imagen (pipeline `image-text-to-text`).
- Razonamiento activable o desactivable (modo thinking on/off) mediante etiquetas think.
- Ventana de contexto de 1.048.576 tokens, con prefill medido hasta 256k tokens.
- Decodificacion especulativa con dos drafters (MTP y DFlash2), con mayor tasa de aceptacion en texto estructurado.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) mediante `loom-serve`.
- Ejecucion sobre GPU AMD Strix Halo (gfx1151) con ROCm mediante hrx-loom 0.3.0.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener historiales largos y documentacion de referencia sin truncar; el modo thinking se puede desactivar para respuestas de baja latencia.
- Asistentes sobre documentos extensos: con prefill medido de 3.108 tok/s a 256k tokens y un TTFT de 84,8 s, es viable procesar contratos, informes o bases de codigo completas en una sola peticion.
- Generacion de codigo en local: el rendimiento en salida de codigo es de 181,8 tok/s en un stream (thinking off) y 245,9 tok/s agregados con 4 streams, adecuado para autocompletado y generacion asistida en una estacion de trabajo con APU AMD.
- Razonamiento y matematicas: la suite Sparkbench reporta 99,5% en cadenas aritmeticas y 99,5% en GSM8K (Platinum), lo que lo hace util para tutoria o verificacion de calculos con modo thinking activado.
- Procesamiento de imagenes con texto asociado: el pipeline `image-text-to-text` permite describir, extraer informacion o responder preguntas sobre imagenes dentro del mismo servidor OpenAI-style.
- Despliegue de bajo consumo en un solo equipo: al caber en un Ryzen AI Max+ 395 con 128 GB (el autor estima que 64 GB bastan), sirve para prototipos y entornos de desarrollo sin GPU de datacenter.
- Evaluacion comparativa de cuantizaciones: el paquete permite medir el impacto de la cuantizacion 3.5bpw de Ora frente al BF16 original o frente a llama.cpp usando los mismos pesos GGUF.

## Benchmarks y rendimiento

Rendimiento frente a llama.cpp en Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, greedy, 512 tokens nuevos. La columna de `llama-bench` y las de servidor son mediciones distintas y no comparables fila a fila:

| Metrica | llama.cpp b12966 | llama.cpp + MTP (servidor) | Loom (este repo) |
|---|---|---|---|
| Decode | 53,8 tok/s (`llama-bench tg128`) | 61-62 tok/s | 85-88 tok/s |
| Prefill ~550 tokens | 1.351 tok/s (`pp512`) | 923 tok/s | 1.639 tok/s |
| Prefill ~2k tokens | 1.324 tok/s (`pp2048`) | 1.177 tok/s | 2.667 tok/s |
| Prefill ~8k tokens | 1.219 tok/s (`pp8192`) | 1.415 tok/s | 3.206 tok/s |

Sparkbench servido por LAN, T=0,7, 400 tokens salvo indicacion:

| Tipo de salida | 1 stream | 2 streams (agregado) | 4 streams (agregado) |
|---|---|---|---|
| Estructurada (thinking off) | 235,7 tok/s | 243,8 | 394,0 |
| Codigo (thinking off) | 181,8 | 176,4 | 245,9 |
| Prosa (thinking off) | 96,6 | 129,1 | 193,0 |
| Prosa (thinking on, 1024 tokens) | 83,5 | 116,4 | 171,4 |

Prefill y tiempo hasta el primer token en una peticion:

| Prompt | Prefill | TTFT |
|---|---|---|
| 4k | 4.211 tok/s | 1,40 s |
| 16k | 3.394 tok/s | 5,26 s |
| 64k | 3.225 tok/s | 20,7 s |
| 128k | 3.190 tok/s | 41,5 s |
| 256k | 3.108 tok/s | 84,8 s |

Calidad en la suite Sparkbench (concurrencia 4, perfil por defecto), 96,3% global (IC 95%: 95,2-97,2):

| Categoria | Aprobados | Puntuacion | IC 95% |
|---|---|---|---|
| QA | 144/150 | 96,0% | 91,5-98,2 |
| Razonamiento | 198/200 | 99,0% | 96,4-99,7 |
| Cadena aritmetica | 199/200 | 99,5% | 97,2-99,9 |
| Seguimiento de estado | 190/197 | 96,4% | 92,8-98,3 |
| GSM8K (Platinum) | 187/188 | 99,5% | 97,0-99,9 |
| MMLU-Pro | 253/290 | 87,2% | 82,9-90,6 |

El autor indica que no dispone de ejecuciones de la misma suite sobre el modelo BF16 original ni sobre el GGUF de Ora, por lo que estos datos no son una cifra de retencion. Ora reporta una retencion de precision del 99,7% para los archivos originales de 3.5bpw en sus propios benchmarks.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo, Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y ROCm.
- Memoria: probado en una maquina de 128 GB; la tarjeta del paquete estima que 64 GB es suficiente. El pool de KV fijo reserva memoria para el contexto completo de 1M tokens al arrancar.
- No se documenta soporte para GPU NVIDIA ni para GPU de consumo de gama alta (RTX 4090, A100, H100): no disponible.
- Software: hrx-loom 0.3.0 y `loom-serve`; los pesos se descargan con `loom-fetch huggingface:johnlockejrr/Qwen4-35B-A3B-Ora-loom`.
- Despliegue: `loom-serve --model=Qwen4-35B-A3B-Ora-loom --listen=127.0.0.1:8212 '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. La primera peticion carga los pesos y es lenta.
- Rendimiento estimado: 85-88 tok/s en decodificacion con llama.cpp como referencia y 235,7 tok/s en salida estructurada con un stream; prefill de 3.108-4.211 tok/s segun longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ora-loom (este paquete) | 35B totales / 3B activos | 1.048.576 | 85-88 tok/s decode en Strix Halo; 96,3% Sparkbench | Apache 2.0 | Hugging Face, solo Loom/ROCm |
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Ora-GGUF (3.5bpw) | 35B totales / 3B activos | no disponible | 53,8 tok/s decode con llama.cpp en Strix Halo | Apache 2.0 | Hugging Face |
| llama.cpp + MTP sobre el mismo GGUF | 35B totales / 3B activos | no disponible | 61-62 tok/s decode | Apache 2.0 | llama.cpp b12966 con ROCm |

No se dispone de datos de otros MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia fuerte de hardware y software: requiere hrx-loom 0.3.0 y una GPU AMD Strix Halo (gfx1151); no hay soporte documentado para CUDA.
- El repositorio no contiene los pesos (tamano 0,0 GB); sin `loom-fetch` y acceso al GGUF externo el paquete no es funcional.
- `loom-serve` no tiene autenticacion: debe escucharse en 127.0.0.1 o colocarse un proxy delante.
- El pool de KV fijo compromete memoria para el contexto completo de 1M tokens desde el arranque, lo que reduce la memoria disponible para otros procesos.
- La decodificacion especulativa depende de la previsibilidad de la salida: en prosa y codigo un solo stream baja a 85-180 tok/s, lejos del objetivo de 250-300 tok/s del autor.
- Diferencias de salida frente a llama.cpp: con seis prompts greedy de 100 tokens, 2 de 6 salidas son identicas y 4 divergen a mitad; el autor lo atribuye a posibles empates de tokens por los tensores densos Q8_0 y la numerica de verificacion especulativa, sin aislar la causa con comparacion de logprobs.
- Las cifras de calidad de Sparkbench no tienen comparacion con el BF16 original ni con el GGUF de Ora, por lo que no miden retencion real.
- Idiomas soportados no disponibles; sesgos conocidos no documentados.
- Licencia Apache 2.0 en el paquete y en el modelo base declarado, pero el GGUF de Ora se distribuye en otro repositorio cuyas condiciones no se detallan aqui.
- La model card incluye avisos promocionales y de donaciones del autor; no afectan al uso tecnico pero conviene separarlos de la documentacion tecnica.

## Enlaces

- Repositorio del paquete: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Ora-loom
- Pesos GGUF: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Ora-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria Loom: https://rocm.github.io/hrx-system/loom

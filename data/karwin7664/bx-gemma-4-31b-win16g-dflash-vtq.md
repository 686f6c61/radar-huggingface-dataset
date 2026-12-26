# karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ

## Resumen

BX-Gemma-4-31B-Win16G-DFlash-VTQ es un paquete GGUF cuantizado del modelo Gemma 4 31B Instruct en su variante NVFP4 publicada por NVIDIA (`nvidia/Gemma-4-31B-IT-NVFP4`), preparado por el autor karwin7664 para ejecutarse en GPUs Blackwell de consumo con 16 GB de VRAM (RTX 5060 Ti 16GB y RTX 5080 16GB). No es un modelo entrenado desde cero, sino una receta de cuantizacion y empaquetado que combina el modelo principal, un drafter de decodificacion especulativa (DFlash) y una torre de vision en un unico bundle.

El problema que resuelve es la incompatibilidad entre un modelo denso de 31B y la VRAM disponible en GPUs de consumo de 16 GB: el bundle aplica cuantizacion vectorial VTQ (3,34 bits por peso en el modelo principal) para que el FFN no requiera offload a CPU ni trafico PCIe, y anade un drafter DFlash de 5 capas para acelerar la generacion mediante decodificacion especulativa. Todo el stack esta pensado para el motor propietario BlackwellXceed-Dense (`bxd`, v0.3.0 o superior).

En los benchmarks del autor, medidos sobre una RTX 5060 Ti 16GB, el modelo alcanza 1.134,8 tok/s de prefill a 4K, 875,5 tok/s a 16K y 678,4 tok/s a 32K, con 0% de offload, y soporta ventanas de hasta 32K en Windows WDDM o 48K en Linux con cache KV INT8. Es relevante ahora porque demuestra que un modelo denso de ultima generacion de 31B puede correr integramente en VRAM en GPUs consumer de gama media-alta, aunque a costa de depender de un ecosistema de motores muy especifico y de una licencia heredada no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 31B: 50 capas, 40 con atencion de ventana deslizante `win=1024, d=256` + 10 capas globales `d=512, K==V`); drafter DFlash de 5 capas |
| Parametros totales | 31B (modelo principal); 575.743.536 en los metadatos del Hub para el conjunto de pesos |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 32K en Windows WDDM (14,22 GiB usables); 48K en Linux (14,98 GiB usables) con cache KV INT8 y 0% offload; 16K / 32K con drafter VTQ_T3; 8K / 24K con drafter NVFP4 |
| Tipos de cuantizacion | VTQ_T3P5 (atencion, FFN global y cabeza) + VTQ_T3 (FFN local), 3,34 bpw; drafter en NVFP4 o VTQ_T3; torre de vision en F16; cache KV en INT8 |
| Idiomas soportados | Ingles, coreano, multilingue (segun metadatos del Hub) |
| Licencia | Otra (licencia de Gemma 4 heredada; no detallada en la informacion disponible) |
| Formato de pesos | GGUF (4 ficheros: modelo principal, dos drafter y proyeccion de vision) |

Tamano del repositorio: 15,5 GB. Desglose de ficheros segun la model card:

| Fichero | Tamano | Funcion |
|---|---:|---|
| `gemma4-31b-win16g-dflash.gguf` | 11,96 GiB | Modelo principal Gemma 4 31B, 3,34 bpw |
| `gemma4-31b-dflash-nvfp4.gguf` | 824,2 MiB | Drafter DFlash NVFP4 (5L, B=16) |
| `gemma4-31b-dflash-vtq-t3.gguf` | 572,4 MiB | Drafter DFlash VTQ_T3 (5L, B=16) |
| `gemma4-vision-f16.gguf` | 1,07 GiB | Torre de vision 27L F16 (mmproj) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B Instruct, un transformer denso de 31.000 millones de parametros con 50 capas: 40 capas usan atencion de ventana deslizante (ventana de 1024 tokens, dimension de cabeza 256) y 10 capas usan atencion global con dimension de cabeza 512 y `K==V`. Esta configuracion hibrida de atencion es la que permite ventanas de contexto largas con una cache KV moderada: en INT8 son 636,5 MiB de base mas 41,25 MiB por cada 1K de contexto (16K = 1,27 GiB, 32K = 1,91 GiB).

Sobre esa base, el autor applica cuantizacion VTQ 1.0, un esquema de cuantizacion vectorial y de red de calibracion libre en formato GGUF v3: las capas de atencion, FFN global y cabeza se cuantizan a VTQ_T3P5 y las capas FFN locales a VTQ_T3. Se anade un drafter DFlash de 5 capas y tamano de bloque B=16 para decodificacion especulativa, con dos variantes (NVFP4, con mayor tasa de aceptacion, y VTQ_T3, que ahorra unos 252 MiB de VRAM a cambio de algo menos de aceptacion). La torre de vision de Gemma 4 tiene 27 capas en F16 y puede ejecutarse en modo `stream` (153 MiB de VRAM) o en modo Full-VRAM (1,07 GiB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otro tipo de alineacion posterior en el modelo base, mas alla de la referencia al checkpoint Instruct de Google y a la publicacion NVFP4 de NVIDIA.

## Capacidades

- Generacion de texto y razonamiento en un modelo denso de 31B.
- Vision: torre de vision de 27 capas en F16 con modo mixto VRAM/RAM.
- Generacion de codigo y tareas de conocimiento general (capacidades esperables del checkpoint Gemma 4 instruct; no se detallan pruebas concretas en la informacion disponible).
- Multilingue: ingles, coreano y otros idiomas segun metadatos, aunque no se especifica la lista completa.
- Decodificacion especulativa integrada mediante drafter DFlash (maxima tasa de aceptacion reportada: E[τ] hasta 14,17).
- Ejecucion con 0% de offload CPU/PCIe en GPUs de 16 GB.
- No se menciona soporte explicito de tool calling, function calling o agentes en la informacion disponible.

## Casos de uso

- Inferencia local en GPU de consumo: ejecutar un modelo denso de 31B integramente en VRAM en una RTX 5060 Ti o RTX 5080 de 16 GB, sin offload a CPU, gracias a la cuantizacion VTQ a 3,34 bpw.
- Asistentes con contexto medio: conversaciones de hasta 16K-32K tokens en Windows o hasta 48K en Linux con cache KV INT8, adecuado para demos y aplicaciones de escritorio locales.
- Procesamiento de imagenes y documentos con vision: la torre de vision de 27 capas permite pasar imagenes a texto en el mismo pipeline, ejecutandose en modo stream para minimizar VRAM.
- Prototipado de motores CUDA especificos de Blackwell: el bundle esta disenado para BlackwellXceed-Dense (`bxd` v0.3.0+) y sirve como caso de referencia para probar kernels SM_120a, NVFP4 y VTQ 1.0.
- Investigacion de decodificacion especulativa: incluye dos drafter alternativos (NVFP4 y VTQ_T3) con distintos compromisos de VRAM y aceptacion, utiles para comparar tecnicas de speculation en una RTX 5060 Ti o 5080.
- Evaluacion de cuantizacion de baja precision: permite medir el impacto en calidad y velocidad de una cuantizacion vectorial de 3,34 bpw frente al checkpoint NVFP4 original de NVIDIA.
- Despliegue local en entornos con pocos recursos: la variante de 12 GB (`win12g`) y el drafter VTQ_T3 permiten ventanas de 64K en 16 GB o ejecucion en GPUs de 12 GB como la RTX 5070.

## Benchmarks y rendimiento

El autor reporta resultados medidos sobre 1x NVIDIA GeForce RTX 5060 Ti 16GB (180 W, 448 GB/s GDDR7, lossless=yes, 0% offload) con `bxd` v0.3.0, temperatura 0.0, `--no-relax` y best-of-3:

| Prueba | Resultado | Condicion |
|---|---:|---|
| Prefill puro a 4K | 1.134,8 tok/s | MXFP8 185T Strip, Win16G-DFlash |
| Prefill puro a 16K | 875,5 tok/s | MXFP8 185T Strip, Win16G-DFlash |
| Prefill puro a 32K | 678,4 tok/s | MXFP8 185T Strip, Win16G-DFlash |
| Needles a 16K | 811,3 tok/s, PASS | 0% offload, +DF NVFP4 |
| Needles a 24K | 685 tok/s (dato cortado) | 0% offload, +DF VTQ_T3 |

La model card tambien menciona que el checkpoint NVFP4 puro de NVIDIA alcanza 776,3 tok/s en configuracion lossless con 256K de contexto en una GPU de 32 GB (RTX 5090 / DGX Spark).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: 16 GB es el objetivo principal (RTX 5060 Ti 16GB y RTX 5080 16GB) con 0% de offload; el modelo principal pesa 11,96 GiB, el drafter entre 572 MiB y 824 MiB y la torre de vision 153 MiB en modo stream o 1,07 GiB en Full-VRAM.
- GPUs recomendadas: Blackwell de consumo con 16 GB (RTX 5060 Ti 16GB, RTX 5080 16GB). Para 32 GB (RTX 5090, DGX Spark) el autor ofrece convertir el NVFP4 puro de NVIDIA (16,10 GiB, 256K de contexto).
- Cabe en GPU de consumo: si, en modelos de 16 GB con `0%` offload; existe una variante `win12g` para GPUs de 12 GB (RTX 5070).
- Opciones de despliegue: BlackwellXceed-Dense (`bxd` v0.3.0+) como motor principal; CUDAXceed como hub unificado (`sm_61..sm_121a`); AdaXceed-Dense (`sm_89`) y BlackwellXceed como forks compatibles; VTQ como herramienta de cuantizacion. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 1.134,8 tok/s de prefill a 4K, 875,5 tok/s a 16K, 678,4 tok/s a 32K; el drafter NVFP4 llega a una tasa de aceptacion maxima E[τ] de 14,17.
- Capacidad de contexto segun plataforma: 32K en Windows WDDM (pure AR), 16K con drafter VTQ_T3 y 8K con drafter NVFP4; en Linux, 48K pure AR, 32K con VTQ_T3 y 24K con NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BX-Gemma-4-31B-Win16G-DFlash-VTQ | 31B (denso), pesos a 3,34 bpw | 32K Windows / 48K Linux | Otra (Gemma 4) | GGUF en Hugging Face, motor `bxd` |
| nvidia/Gemma-4-31B-IT-NVFP4 | 31B (NVFP4, 16,10 GiB) | 256K en 32 GB | No disponible | Hugging Face |
| BX-Gemma-4-31B-Win12G-DFlash-VTQ | 31B (denso), variante 12 GB | Hasta 64K con 0% offload en 16 GB | Otra | GGUF en Hugging Face |
| Gemma 4 31B IT (google/gemma-4-31B-it) | 31B (denso) | No disponible | No disponible | Hugging Face |

La comparativa con otros modelos de 30B fuera de la familia Gemma 4 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de motor: el bundle esta pensado para BlackwellXceed-Dense (`bxd` v0.3.0+) y sus forks (CUDAXceed, AdaXceed, BlackwellXceed); no hay constancia de soporte en llama.cpp, vLLM, Ollama o TGI.
- Licencia: la licencia es "other" y hereda las restricciones de Gemma 4; no se detallan los terminos exactos en la informacion disponible, por lo que conviene revisar el texto de licencia antes de cualquier uso comercial.
- Idiomas: los metadatos indican ingles, coreano y multilingue, pero no se especifica la lista completa ni la calidad por idioma; el espanol no aparece explicitamente.
- Calidad de cuantizacion: el modelo principal esta a 3,34 bpw (VTQ_T3P5 / VTQ_T3), por debajo de NVFP4 puro; el impacto real en benchmarks de calidad no esta documentado.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad o tasas de alucinacion en la informacion disponible.
- Contexto limitado en Windows: con WDDM solo se aprovechan 14,22 GiB, lo que reduce el contexto maximo a 32K (pure AR) o 8K con el drafter NVFP4; el drafter NVFP4 consume mas VRAM que el VTQ_T3.
- Ecosistema joven: el motor `bxd` v0.3.0 y la herramienta VTQ 1.0 son proyectos de un autor individual, con 0 likes y 625 descargas en el momento de la consulta, lo que implica menor madurez y soporte que soluciones establecidas.
- Vision: la torre de vision en modo stream requiere 153 MiB de VRAM, pero su ejecucion depende de la implementacion del motor, no de llama.cpp estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ
- Variante 12 GB: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ
- Modelo base (NVIDIA): https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Repositorio AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- README en coreano: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ/blob/main/README.ko.md

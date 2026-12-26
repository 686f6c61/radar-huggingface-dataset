# karwin7664/VX-Llama-3.3-70B-Instruct-Uncensored-VTQ

## Resumen

VX-Llama-3.3-70B-Instruct-Uncensored-VTQ es una conversion a formato GGUF cuantizado del modelo `huihui-ai/Llama-3.3-70B-Instruct-abliterated`, publicado por el usuario karwin7664 dentro del ecosistema VoltaXceed/CUDAXceed. El modelo parte de Llama-3.3-70B-Instruct de Meta, al que se le ha aplicado la tecnica de "abliteration" para eliminar los mecanismos de rechazo, y sobre ese base se han generado pesos cuantizados con el cuantizador VTQ 1.0 (calibration-free, vector/lattice), disenado para ejecutarse en GPUs NVIDIA antiguas como Volta (V100) y arquitecturas posteriores.

La relevancia de esta ficha reside en que permite ejecutar un modelo denso de 70B en una unica V100 de 32 GB o en una RTX 5090 mediante cuantizacion agresiva (VTQ_T3, 26,63 GiB), o en GPUs de 48-80 GB con VTQ_T4 (33,89 GiB), incluyendo un drafter complementario Llama-3.2-1B para decodificacion especulativa que multiplica el throughput. El repositorio ocupa 65,6 GB e incluye los artefactos GGUF, checksums SHA256 y binarios de cuantizacion.

Se trata de un proyecto de nicho: la model card no documenta idiomas soportados, pipeline, ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), y la mayoria de las metricas publicadas son de rendimiento inferencial sobre GPUs fisicas, no de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama-3.3-70B-Instruct); cuantizacion VTQ_T3 / VTQ_T4 (vector/lattice, calibration-free) |
| Parametros totales | 70B (heredados de Llama-3.3-70B-Instruct; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VTQ_T3 (FFN T3 + Attn T3P5 + Head T4) y VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) |
| Idiomas soportados | No disponibles (la model card menciona generacion coherente en ingles y coreano en las pruebas) |
| Licencia | llama3.3 (Llama 3.3 Community License de Meta) |
| Formato de pesos | GGUF (v3), con drafter complementario tambien en GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de Llama-3.3-70B-Instruct, un transformer denso de 70B parametros desarrollado por Meta. Sobre el modelo original se aplico la tecnica de abliteration (la variante de huihui-ai) que elimina direcciones de rechazo en el espacio de activaciones, y despues se convirtio a GGUF mediante el cuantizador VTQ 1.0, que es un esquema de cuantizacion vectorial/lattice sin calibracion. La model card no detalla el dataset de entrenamiento del modelo base ni si hubo fases de RLHF o DPO mas alla del proceso estandar de Llama-3.3-Instruct.

La innovacion tecnica que anuncia el repositorio es doble: por un lado, la cuantizacion VTQ con precisiones mixtas por bloque (T3 para las capas FFN, T3P5 para atencion y T4 para la cabeza de salida), que reduce el peso a 26,63 GiB; por otro, la inclusion de un drafter Llama-3.2-1B-Instruct en formato GGUF para decodificacion especulativa (lossless speculative verification), que sobre un V100 32GB eleva el throughput de 15,41 tok/s en autoregresion pura a 63,36 tok/s en tareas estructuradas. El ecosistema de ejecucion (CUDAXceed, VoltaXceed-Dense y forks por arquitectura de GPU) permite ejecutar los pesos en GPUs Volta, Turing, Ampere, Ada y Blackwell mediante kernels CUDA nativos.

## Capacidades

- Generacion de texto y codigo en ingles (con pruebas tambien en coreano) segun la model card.
- Razonamiento y generacion estructurada: la model card muestra mejoras notables de throughput con salidas estructuradas gracias al drafter especulativo.
- Modelo "uncensored": la abliteration elimina o reduce los rechazos ante contenido sensible. No hay evidencia documentada de otras capacidades (function calling, agentes) en la informacion disponible.
- Generacion de codigo y tareas de completion de codigo (prueba con `binary_search`).
- Redaccion de prosa tecnica (prueba con `hash-map`).
- No se documenta soporte nativo de vision, audio ni modo de pensamiento (etiquetas think) en el modelo base ni en esta conversion.
- No se documenta soporte de tool calling ni de multi-step reasoning en la informacion disponible.

## Casos de uso

- Despliegue de un 70B en una unica V100 32GB: es el caso de uso central del proyecto; la cuantizacion VTQ_T3 (26,63 GiB) cabe completa en VRAM junto con el drafter de 615 MiB, lo que permite servir generacion de alta calidad en hardware de 2017-2018 sin necesidad de A100.
- Investigacion sobre abliteration y seguridad de modelos: util para reproducir estudios sobre el efecto de eliminar mecanismos de rechazo en un 70B, comparando las respuestas del modelo abliterado frente al Llama-3.3-Instruct original en baterias de prompts sensibles.
- Generacion de codigo en pipelines locales sin censura corporativa: los benchmarks del autor con `binary_search` muestran 49,44 tok/s con el drafter; encaja en tareas de autocompletado o generacion de codigo donde se quiere evitar que el modelo rechace solicitudes por politicas de contenido.
- Evaluacion de decodificacion especulativa lossless: el paquete de drafter Llama-3.2-1B es un caso de estudio reutilizable para investigar aceleracion inferencial (E[tau] de 3,15 a 6,89 segun la tarea) y verificar que la salida es identica a la autoregresion pura.
- Procesamiento de datos sensibles en infraestructura on-premise: un 70B denso alojado en una GPU local permite analisis de textos confidenciales sin envio a APIs, con 33,89 GiB en modo T4 para entornos de 48-80 GB.
- Experimentacion con cuantizacion VTQ sin calibracion: el repositorio incluye checksums SHA256 y enlaces al cuantizador VTQ 1.0, por lo que sirve como referencia práctica de cuantizacion lattice/vectorial aplicada a un modelo denso grande.
- Generacion de prosa tecnica en lote en un V100: los 27,56 tok/s medidos en la prueba de prosa con drafter indican viabilidad para tareas de generacion masiva por lotes en hardware consolidado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas son de rendimiento inferencial sobre hardware fisico real (V100 32GB, best-of-3, `sparkDash` EN / `sparkDash-KO`):

| Configuracion | Suite | Temp | Throughput (tok/s) | Notas |
|---|---:|---:|---:|---|
| V100 32GB · VTQ_T3 (AR pura) | sparkDash EN Code | 0,0 | 15,41 | baseline, 100% full-VRAM |
| V100 32GB · VTQ_T3 + Llama-3.2-1B Companion | sparkDash EN Structured (1->200) | 0,0 | 63,36 | E[tau] = 6,89, lossless |
| V100 32GB · VTQ_T3 + Llama-3.2-1B Companion | sparkDash EN Code (binary_search) | 0,0 | 49,44 | E[tau] = 5,61, lossless |
| V100 32GB · VTQ_T3 + Llama-3.2-1B Companion | sparkDash EN Prose (hash-map) | 0,0 | 27,56 | E[tau] = 3,15, lossless |

## Requisitos de hardware

- VRAM para VTQ_T3: 26,63 GiB de pesos; recomendado 32 GB para tener cabida completa en VRAM, incluido el drafter (615 MiB).
- VRAM para VTQ_T4: 33,89 GiB (4,13 bpw); requiere GPUs de 48 GB (A6000) o 80 GB (A100/H100) para full-VRAM, o un esquema hibrido de 3 vias en 32 GB.
- GPUs recomendadas: 1x V100 32 GB (objetivo principal), RTX 5090 32 GB; opcionalmente A6000 48 GB / A100 80 GB para T4. El proyecto declara soporte nativo para Volta (sm_70), Turing (sm_75), Ampere (sm_80/86), Ada (sm_89) y Blackwell (sm_120a/121a).
- No cabe en GPUs de consumo de 24 GB (RTX 3090/4090) en ninguna de las variantes publicadas; la VTQ_T3 de 26,63 GiB excede los 24 GB. En una RTX 5090 de 32 GB si cabe.
- Despliegue: motores propios del ecosistema (CUDAXceed, VoltaXceed-Dense y forks por arquitectura). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia/throughput estimados: 15,41 tok/s en AR pura sobre V100 32GB; hasta 63,36 tok/s con decodificacion especulativa en salidas estructuradas. No se publican tiempos de primera token (TTFT).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Estado |
|---|---:|---|---:|---|---|
| VX-Llama-3.3-70B-Instruct-Uncensored-VTQ (este) | 70B denso | GGUF (VTQ_T3 ~26,6 GiB / VTQ_T4 ~33,9 GiB) | No disponible | Llama 3.3 | Descargas: 1378; likes: 0 |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B denso | safetensors | No disponible | Llama 3.3 | Modelo base; requiere ~140 GB en FP16/BF16 |
| Llama-3.3-70B-Instruct (Meta original) | 70B denso | safetensors, GGUF (via llama.cpp) | No disponible | Llama 3.3 | Mismo modelo sin abliteration; mas ampliamente soportado por motores |

La comparativa cuantitativa de rendimiento no esta disponible porque el repositorio no publica benchmarks de calidad frente ni a la variante original ni a los cuantizados standard (Q4_K_M/Q5_K_M) de terceros. La ventaja principal del proyecto es el ajuste especifico al hardware Volta y la decodificacion especulativa integrada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos de contenido, lo que implica que el modelo puede generar contenido sensible, ilegal o danado sin filtros. Requiere supervisión y politicas de uso en produccion.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la degradacion de calidad introducida por la abliteration y por la cuantizacion VTQ (4,13 bpw en T4) no esta cuantificada.
- El esquema VTQ es propietario y poco extendido: la ejecucion depende de los motores CUDAXceed / VoltaXceed-Dense, no hay evidencia de soporte en llama.cpp, vLLM, Ollama o TGI.
- La licencia llama3.3 (Llama 3.3 Community License) impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales), obligaciones de atribucion y politicas de uso aceptable, que pueden estar en tensión con el caracter "uncensored" del modelo.
- La model card esta redactada parcialmente en coreano, chino y japones, y el autor no describe el proceso de cuantizacion ni los datos de calibracion con detalle; la verificacion de integridad se basa en un fichero SHA256SUMS.txt.
- El drafter especulativo ha sido validado con pruebas en ingles y coreano; el comportamiento en otros idiomas no esta documentado.
- No se documenta la longitud de contexto efectiva tras la cuantizacion, que en modelos Llama-3.3 suele ser de 128K en el original pero no se confirma aqui.
- Repositorio con 0 likes y actividad minima; soporte de la comunidad y mantenimiento a largo plazo no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Llama-3.3-70B-Instruct-Uncensored-VTQ
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Drafter complementario: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Hub principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Configuracion GPU interactiva: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664

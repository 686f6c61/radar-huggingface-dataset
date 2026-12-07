# kaushikvira/Qwen4-35B-A3B-nvfp4-basalt

## Resumen

Qwen4-35B-A3B-nvfp4-basalt es un empaquetado cuantizado a NVFP4 del modelo Qwen4-35B-A3B de Alibaba Qwen, preparado por el usuario kaushikvira para el motor de inferencia Basalt (fork Strata, sm_120). Se trata de un modelo de lenguaje causal multimodal con arquitectura MoE de aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, que combina atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) para lograr una ventana de contexto nativa de 1.048.576 tokens con una huella de KV reducida.

El pack se distribuye como un unico fichero `.basalt` v2 de 32,02 GiB que contiene todos los tensores una sola vez (one-copy), incluyendo el drafter MTP y el drafter DFlash 2 de RadixArk. Está pensado para servirse en GPUs consumer y profesionales de gama alta: la model card reporta 488 t/s de decodificacion en conversacion sobre una RTX 5090 de 32 GB y 392 t/s sobre una RTX PRO 5000 de 72 GB con contexto de 1M.

Su relevancia actual radica en que demuestra que un MoE multimodal de 35B con contexto de un millon de tokens puede ejecutarse en una sola GPU consumer con velocidades de decodificacion superiores a 400 t/s, gracias a la combinacion de cuantizacion NVFP4 calibrada, atencion hibrida y decodificacion especulativa con multiples drafters.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM híbrido: Gated DeltaNet (lineal) + Qwen Sparse Attention (MQA con indexer) + MoE, con encoder de vision (mmproj) |
| Parametros totales | 35 B (MoE) + 20 B de embedding n-gram + 2 B de MTP |
| Parametros activos | 3 B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (escalas calibradas), int8 en filas densas y cabeza de salida, FP8 (E4M3) en hiper-conexiones, IQ4_NL en tabla n-gram, Q8_0 en embedding de tokens |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` v2 (fichero unico de 32,02 GiB); requiere build de Basalt del 2026-12-05 o posterior |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer hibrida de 40 capas organizadas en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. Gated DeltaNet es un mecanismo de atencion lineal con 32 cabezas de valor y 16 cabezas QK de dimension 128; Qwen Sparse Attention usa 16 cabezas Q y 2 cabezas KV de dimension 256 con RoPE de 64 y un presupuesto de indexer de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos con 8 enrutados y 1 compartido, con intermedios de 512. La dimension oculta es 2048 y el embedding de tokens esta paddado a 248.320 entradas. Incluye una capa MTP (multi-token prediction) que actua como drafter especulativo, con su propio vocabulario de borrador.

El pack concreto de kaushikvira no entrena el modelo: parte del checkpoint NVFP4 calibrado de RadixArk y lo reempaqueta en un unico fichero para Basalt, anadiendo el drafter DFlash 2 de RadixArk junto al MTP nativo. La cuantizacion usa escalas calibradas para los expertos enrutados, filas int8 para las proyecciones densas (atencion, GDN, QSA y experto compartido), cabeza de salida int8 e hiper-conexiones en FP8 con una escala BF16 por fila. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de 1M tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con encoder de vision empaquetado en el mismo fichero.
- Decodificacion especulativa mediante drafter MTP nativo y drafter DFlash 2, que acelera la generacion.
- Capacidad de recuperacion en contexto largo: la model card reporta needle 12/12 exacto y probes 4/4 sobre contexto de 1M en ambas GPUs probadas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto nativo, el modelo puede ingerir libros completos, expedientes o bases de codigo de gran tamano en una sola pasada sin fragmentacion, manteniendo coherencia entre secciones distantes.
- Asistencia conversacional de baja latencia: los 488 t/s de decodificacion en conversacion sobre RTX 5090 permiten respuestas casi instantaneas en aplicaciones de chat multi-turno, adecuado para atencion al cliente con requisitos de fluidez.
- Procesamiento multimodal de imagenes y texto: al incluir encoder de vision, sirve para tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados combinados con instrucciones textuales.
- Generacion estructurada de datos: los 1.142 t/s en modo estructurado de la RTX 5090 lo hacen adecuado para producir JSON, tablas o formularios de forma masiva en pipelines de extraccion de datos.
- Busqueda semantica y recuperacion sobre corpus largos: la ventana de 1M tokens y el rendimiento needle 12/12 exacto permiten usarlo como motor de question-answering sobre bases documentales sin necesidad de un sistema RAG externo.
- Despliegue en estacion de trabajo unica: con 32 GiB de VRAM (RTX 5090) o 68 GiB (RTX PRO 5000), un equipo puede servir el modelo con 24 slots concurrentes, util para prototipado e investigacion sin infraestructura de cluster.
- Evaluacion de tecnicas de cuantizacion: el pack sirve como referencia reproducible para comparar NVFP4 calibrado frente a otras cuantizaciones en terminos de perplejidad, velocidad y calidad de recuperacion en contexto largo.

## Benchmarks y rendimiento

Resultados reportados en la model card (medidos el 2026-12-05 en ventanas de tarjeta completa, dos repeticiones dentro del 2 %):

| Metrica | RTX 5090 (32 GB) | RTX PRO 5000 (72 GB) |
|---|---|---|
| Contexto / slots | 512k · 24 | 1M · 24 |
| VRAM asignada | 30 GiB | 68 GiB |
| Decodificacion — conversacion | 488 t/s | 392 t/s |
| Decodificacion — estructurado | 1.142 t/s | 923 t/s |
| Decodificacion — prosa | 406 t/s | 337 t/s |
| Prefill a 16k tokens | 28.472 t/s | 21.334 t/s (+64,5 % frente al pack anterior) |
| Suite wall-clock (tolerancia cero) | 5/5 · 0,149 s/pass | 4/5 · 0,34–0,40 s/pass |
| Techo KV elastico | 1,99M celdas | 5,40M celdas |
| Needle / probes / preemptions | 12/12 exacto · 4/4 · 0 | 12/12 exacto · 4/4 · 0 |

La tarea fallida en la RTX PRO 5000 es `constraint-order` (respuesta correcta `ACBD`, el modelo da `BACD`), una debilidad conocida del Qwen4-35B-A3B base segun la model card, no del pack. El mismo pack puntua 5/5 en la RTX 5090. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el pack ocupa 32,02 GiB en disco; la model card reporta ejecucion con 30 GiB de presupuesto en una RTX 5090 y 68 GiB en una RTX PRO 5000.
- GPU recomendadas: RTX 5090 (32 GB) para contexto de 512k con 24 slots; RTX PRO 5000 (72 GB) para contexto de 1M; no se documenta soporte en A100 o H100 (el build es para sm_120).
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB. No cabe en GPUs de 24 GB o menos segun los datos del pack.
- Despliegue: exclusivamente mediante el motor Basalt (fork Strata, sm_120), build del 2026-12-05 o posterior; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Optimizacion: la flag `--ple-io ram` en engine 0.7.0+ anade un +20 % de prefill en la tarjeta de 72 GB.
- Latencia y throughput: 488/1.142/406 t/s de decodificacion (conv/estructurado/prosa) en RTX 5090; 392/923/337 t/s en RTX PRO 5000; prefill de 28.472 t/s (5090) y 21.334 t/s (PRO 5000) a 16k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-nvfp4-basalt | 35 B (MoE) | 3 B | 1M | Apache-2.0 | `.basalt` v2 / Basalt |
| Qwen/Qwen4-35B-A3B (base) | 35 B (MoE) | 3 B | 1M | Apache-2.0 | safetensors (no confirmado) / varios |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base del que deriva. No se dispone de datos de benchmarks estandar ni de otros modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Dependencia estricta del motor: el pack solo funciona con builds de Basalt del 2026-12-05 o posteriores y kernels para sm_120; builds anteriores lo rechazan al arrancar con el error `hc_fused_read`.
- Sin soporte documentado en GPUs de datacenter (A100, H100): el empaquetado esta orientado a sm_120, lo que limita su despliegue en infraestructura tradicional.
- Debilidad conocida en restricciones de orden: la tarea `constraint-order` falla de forma intermitente (0/3 a 1/3 segun la ejecucion) por muestreo a temperatura 1.0, segun la model card.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de un modelo de lenguaje de 35B.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar calidad multilingue.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el autor del pack no ofrece garantias sobre el rendimiento en produccion ni sobre la procedencia de los datos de calibracion de RadixArk.
- El fichero unico de 32 GiB requiere verificacion de integridad mediante el SHA-256 publicado antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaushikvira/Qwen4-35B-A3B-nvfp4-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Manifiesto de hashes: https://huggingface.co/kaushikvira/Qwen4-35B-A3B-nvfp4-basalt/blob/main/SHA256SUMS

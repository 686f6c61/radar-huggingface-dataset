# hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-1.55BPW es una cuantización de precisión mixta realizada por el usuario hstolte sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un MoE de 549.000 millones de parámetros con 384 expertos enrutados (top-6 más 1 compartido) repartidos en 40 capas, complementado con un módulo Engram de 196.600 millones de parámetros. El checkpoint empaqueta los pesos con el formato propietario HTR-W1.1 a 1,55 bits por peso (bpw) mediante un trellis de bits fraccionarios guiado por estadísticas Fisher bilaterales y una mochila global sobre los 15.360 expertos enrutados.

La relevancia de esta publicación radica en que consigue mantener el modelo completo residente en una única máquina con AMD Strix Halo (GPU integrada Radeon 8060S, arquitectura gfx1151/RDNA 4) y 128 GB de memoria unificada: 108,55 GiB de pesos residentes incluyendo el borrador DSpark-5, mientras que las tablas n-gram de Engram (103 GiB en formato lm4) se transmiten desde NVMe mediante `io_uring` y una caché W-TinyLFU. El autor reporta 48,6 tok/s en decodificación y 1.091 tok/s en prefill con prompts de 4K, además de una reducción del 27,5 % en divergencia KL frente a las mejores cuantizaciones EXL3 de la comunidad a la misma tasa de 1,55 bpw.

No obstante, se trata de un artefacto con requisitos muy específicos: los pesos son safetensors empaquetados en formato HTR-W1.1 y no son cargables por llama.cpp, vLLM ni Transformers, sino únicamente por el motor HTR-Loom-Serve-DeepSeek, un servidor C++20 nativo para `gfx1151`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con 40 capas, 384 expertos enrutados (top-6 + 1 compartido) y backbone denso K5/K4; cuantizacion HTR-W1.1 "rdna24" con trellis de bits fraccionarios; borrador MTP DSpark-5 de 3 capas |
| Parametros totales | 549B MoE (+ 196.6B Engram) |
| Parametros activos | No especificado en la model card (top-6 enrutados + 1 compartido sobre 384) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 1.55 bpw (asignacion por experto de 1.00 / 1.25 / 1.50 / 2.00 / 2.50 bits); backbone denso y head en K5/K4; DSpark-5 en K2.00; formato HTR-W1.1 (`generator="rdna24"`) |
| Idiomas soportados | En, zh, multilingue |
| Licencia | MIT |
| Formato de pesos | Safetensors empaquetados (HTR-W1.1); no compatible con GGUF ni BF16/FP8 estandar |

## Arquitectura y entrenamiento

El modelo base es un MoE de 549B con 40 capas y 384 expertos enrutados por capa (top-6 más un experto compartido), al que se añade un módulo Engram de 196,6B de parámetros y un backbone denso con cuantización K5/K4. Sobre esta estructura, el autor aplica una cuantización HTR-W1.1 con tasa media de 1,55 bpw: cada uno de los 15.360 expertos enrutados recibe una tasa fraccionaria entre 1,00 y 2,50 bits seleccionada mediante una mochila global guiada por estadísticas Fisher bilaterales. Los módulos densos y la head se mantienen en K5/K4. El checkpoint incluye un borrador de predicción multi-token DSpark-5 de 3 capas (K2.00) usado para decodificación especulativa.

La model card no documenta la composición del corpus de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esos detalles corresponden al modelo base y no se detallan en la información disponible. La fidelidad de la cuantización se mide con KL de vocabulario completo en fp64 frente al profesor oficial FP8/FP4 sobre un conjunto congelado de 196.608 tokens y 6 dominios, donde el autor reporta −27,5 % de KL respecto a la mejor cuantización EXL3 de la comunidad a la misma tasa de bits.

## Capacidades

- Modelo multimodal image-text-to-text: procesa entradas de imagen y texto según el pipeline declarado.
- Generación de texto conversacional multi-turno en inglés, chino y otros idiomas.
- Razonamiento y generación de código; el autor reporta hasta 67,6 tok/s en tareas de edición de código.
- Soporte de tool calling mediante DSML (DeepSeek Markup Language) expuesto por el servidor OpenAI-compatible.
- Decodificación especulativa en tres niveles: FSM sobre DSML, sufijos del emparejador Deep-SAM (hasta K=47) y árbol dinámico DSpark-5 con reducción T∈{2..6}.
- Caché de prefijo en el servidor para reutilizar contextos largos.
- Atención a expertos residentes en memoria unificada (sin offload) y Engram n-gram en NVMe.
- Capacidad de servir lotes B=1..32 mediante `HrxGraph` SuperGraph.
- No se documentan modos de thinking nativo, audio ni otras capacidades especiales en la model card.

## Casos de uso

- Asistentes conversacionales multi-turno en inglés o chino: el checkpoint mantiene el MoE completo residente y expone una API OpenAI-compatible, lo que permite desplegar un asistente local sin dependencias de Python ni PyTorch en la ruta de servicio.
- Integración en herramientas de desarrollo como copiloto de código: el autor reporta 67,6 tok/s en edición de código y soporte de tool calls DSML, lo que encaja con automatizaciones de edición de archivos y llamadas a herramientas.
- Procesamiento de imagen y texto en memoria unificada: al ser image-text-to-text, puede recibir imágenes junto con prompts en un único host de escritorio trabajando con datos sensibles que no salen de la máquina.
- Ejecución de agentes multi-paso con estado de conversación: la caché de prefijo y la decodificación especulativa DSpark-5 reducen el coste de turnos recurrentes en flujos agénticos.
- Evaluación cuantitativa de cuantizaciones: el repositorio companion Deepseek-1214-HTR-vs-EXL3 incluye scripts y JSON crudos de KL y tasas de bits, útil para investigadores que comparan esquemas.
- Reproducción y experimentación con inferencia de bajo nivel: el runtime está escrito en C++20 con módulos HIP y IR de bajo nivel, lo que sirve de banco de pruebas para técnicas de decodificación especulativa y esquemas de cuantización a bits fraccionarios.
- Servicio local en máquinas AMD Strix Halo (Radeon 8060S): el objetivo de diseño es un endpoint único en un 128 GB de memoria unificada sin Docker ni entornos Python.
- Casos con contexto largo y memoria restringida: las tablas Engram en NVMe con caché W-TinyLFU permiten contener el uso de memoria a costa de latencia en los accesos que fallan la caché.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos números de rendimiento reportados por el autor son:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion | 48,6 tok/s | HTTP en Python, B=1, v0.0.1 |
| Decodificacion en edicion de codigo | hasta 67,6 tok/s | no especificado |
| Prefill | 1.091 tok/s | prompt de 4K |
| KL vs. profesor | −27,5 % | frente a mejor EXL3 a 1,55 bpw, 196.608 tokens, 6 dominios |
| Pesos residentes | 108,55 GiB | incluye borrador DSpark-5 |

## Requisitos de hardware

- VRAM / memoria: 105,00 GiB de pesos objetivo; 108,55 GiB con el borrador DSpark-5. Estimación para inferencia: ~108,55 GiB en memoria unificada más ~1,3 GiB de RSS en host y 103 GiB de Engram lm4 en NVMe.
- GPU soportada: AMD Strix Halo (`gfx1151`) con Radeon 8060S; única arquitectura sobre la que se documenta ejecución.
- GPU recomendadas: ninguna NVIDIA se menciona como soportada; los pesos son específicos para `rdna24` y `gfx1151`. Una A100/H100 no puede cargarlos con este runtime.
- Caben en consumer GPU: no en una RTX 4090 (24 GB) ni en consumer GPU estándar; requiere 128 GB de memoria unificada y una máquina Strix Halo con Linux glibc ≥ 2.38.
- Despliegue: solo HTR-Loom-Serve-DeepSeek (C++20 + HIP + módulos Loom Low-IR + `HrxGraph`), con OpenAI-compatible HTTP/SSE; llama.cpp, vLLM y Transformers no cargan estos safetensors.
- Latencia y throughput: 1.091 tok/s en prefill de 4K y 48,6 tok/s en decodificación B=1 reportados por el autor; con lotes mayores el rendimiento no se publica.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Tipo de cuantizacion | Licencia | Disponibilidad / runtime |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-1.55BPW | 549B MoE (+196,6B Engram) | no disponible | HTR-W1.1 1,55 bpw, bits fraccionarios | MIT | Safetensors empaquetados, solo HTR-Loom-Serve-DeepSeek |
| DeepSeek-V4.1-Flash-1214-HTR-1.65BPW | 549B MoE (+196,6B Engram) | no disponible | HTR 1,65 bpw con 14 capas Fisher-hot reforzadas | MIT | Mismo runtime; ligero impacto en memoria y fidelidad |
| DeepSeek-V4.1-Flash-1214-HTR-K3Plus-3.125BPW | 549B MoE (+196,6B Engram) | no disponible | K3Plus 3,125 bpw (near-lossless) | MIT | Mismo runtime; mayor consumo de memoria (~3,125 bpw) |
| Cuantizaciones EXL3 de la comunidad (mismo 1,55 bpw) | 549B MoE | no disponible | EXL3 1,55 bpw | no disponible | Cargables en motores EXL3; no se identifican autores en la informacion |

## Limitaciones y advertencias

- Requisito de runtime propietario: los pesos HTR-W1.1 no son GGUF, BF16 ni FP8 estándar y no cargan en llama.cpp, vLLM ni Transformers; la utilidad práctica exige compilar HTR-Loom-Serve-DeepSeek para `gfx1151`.
- Plataforma restringida: solo se documenta en AMD Strix Halo con 128 GB de memoria unificada y glibc 2.38 o superior; no hay soporte declarado para NVIDIA ni macOS.
- Estado del runtime: la versión citada es v0.0.1 para el servidor y v0.0.5 para el paquete precompilado; el proyecto es muy reciente y no hay historial de estabilidad en producción.
- Especificaciones incompletas: contexto máximo, parámetros activos, datos de entrenamiento y protocolo de evaluación son ausentes en la model card; el uso en producción debe validarse con pruebas propias.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni pruebas de robustez conversacional; las tasas de KL solo miden fidelidad frente al profesor, no calidad de tareas funcionales.
- Sesgos: no se reporta ningún análisis de sesgo o toxicidad; el multilingüismo se limita, según los tags, a inglés y chino con soporte multilingüe genérico no detallado.
- Licencia: MIT en el checkpoint de cuantización; la licencia del modelo base debe verificarse por separado antes de uso comercial.
- Almacenamiento NVMe: 103 GiB de tablas Engram en disco, más 108,55 GiB en memoria; los accesos que fallan la caché dependen de la latencia de `io_uring`, no evaluada en la información disponible.
- Descargas limitadas (222 descargas y 1 like) en el momento del registro: poca validación de la comunidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime / servidor OpenAI-compatible: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Release v0.0.1 del runtime: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/releases/tag/v0.0.1
- Release v0.0.5 del runtime (paquete precompilado): https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/releases/tag/v0.0.5
- Benchmarks HTR vs EXL3: https://github.com/HawgAuto/Deepseek-1214-HTR-vs-EXL3
- Checkpoint hermano 1.65 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW
- Checkpoint hermano K3Plus 3.125 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW

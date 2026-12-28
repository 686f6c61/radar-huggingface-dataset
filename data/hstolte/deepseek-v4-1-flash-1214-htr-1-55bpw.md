# hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-1.55BPW es una cuantización mixta de precisión extrema (1,55 bits por peso) del modelo MoE DeepSeek-V4.1-Flash-1214, publicada por el usuario hstolte. El checkpoint empaqueta el modelo completo (549.000 millones de parámetros con 384 expertos enrutados por capa, top-6 más un experto compartido, y 196.600 millones de parámetros Engram) en aproximadamente 105 GiB de pesos, de modo que cabe íntegramente en la memoria unificada de 128 GB de un único AMD Strix Halo (Radeon 8060S, gfx1151).

La relevancia del release radica en que combina un esquema de cuantización propio (HTR-W1.1, con asignación fraccionaria de bits por experto guiada por estadísticos de Fisher y un problema de mochila global sobre los 15.360 expertos enrutados) con un runtime específico en C++20, HTR-Loom-Serve-DeepSeek, que ofrece endpoint compatible con OpenAI, llamadas a herramientas DSML, caché de prefijos y decodificación especulativa con un borrador DSpark-5 de tres capas. El autor reporta 53,1 tok/s de generación y 1.223 tok/s de prefill a 4K de prompt en su mejor ronda medida.

Se trata de un artefacto de investigación muy especializado, no de un checkpoint estándar: requiere compilación del runtime proprietario y hardware AMD gfx1151.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone denso K5/K4, 40 capas, 384 expertos enrutados (top-6 + 1 compartido), mas modulo Engram de 196,6B |
| Parametros totales | 549B en rutados/denso (+196,6B Engram), segun la model card |
| Parametros activos | no disponible (top-6 expertos enrutados + 1 compartido; cifra exacta no publicada) |
| Longitud de contexto | no disponible (evaluado a 4K de prompt en las mediciones de prefill) |
| Tipos de cuantizacion | HTR-W1.11 (bits fraccionarios 1,00/1,25/1,50/2,00/2,50 por experto; 1,55 bpw promedio; denso y head K5/K4; borrador DSpark-5 K2,00) |
| Idiomas soportados | en, zh, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados HTR-W1.1 (no GGUF, no BF16/FP8 estándar) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con 40 capas y 384 expertos enrutados por capa (15.360 expertos totales), selección top-6 más experto compartido, y un backbone denso K5/K4. A esto se añade Engram, un componente de tablas n-gram de 196,6B que en el despliegue objetivo reside en NVMe (103 GiB en formato lm4) y se sirve mediante `io_uring` con caché W-TinyLFU de 12,30M filas en 2 GiB. El checkpoint HTR-W1.1 asigna a cada experto entre 1,00 y 2,50 bits mediante un reparto fraccionario de bits (generador `rdna24`) resuelto con un problema de mochila global sobre todos los expertos guiado por estadísticos de Fisher de doble cara.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, dado que se trata de una cuantización del modelo base y no de un entrenamiento nuevo. La innovación del paquete es la propia técnica HTR-W1.1: trellis de bits fraccionarios por experto, slabs GPU Wave32-SoA empaquetados y un stack especulativo de tres niveles (FSM DSML, emparejador de sufijos Deep-SAM hasta K=47 y decodificación con árbol dinámico de contracción DSpark-5). El autor reporta una fidelidad KL completa en fp64 frente al profesor oficial FP8/FP4 sobre un conjunto congelado de 196.608 tokens y 6 dominios, con -27,5 % de KL respecto a la mejor cuantización EXL3 comunitaria a 1,55 bpw.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Procesamiento de imágenes y texto (pipeline image-text-to-text declarado).
- Llamadas a herramientas mediante DSML (`|DSML|` FSM) y formato de tool calling compatible con OpenAI.
- Soporte de agentes y razonamiento multi-paso mediante API HTTP/SSE compatible con OpenAI.
- Capacidades multilingües, con inglés y chino como idiomas principales (etiqueta `multilingual`).
- Decodificación especulativa integrada en el runtime (borrador DSpark-5 de tres capas con WMMA BF16 de vocabulario completo).
- Caché de prefijos y prefill acelerado con Engram activado.

## Casos de uso

- Inferencia local de un MoE de 549B en una sola máquina de escritorio: el checkpoint permite ejecutar el modelo completo en un AMD Strix Halo con 128 GB de memoria unificada, sin offload de expertos a CPU, gracias al presupuesto de 105 GiB de pesos.
- Endpoint compatible con OpenAI para prototipos y agentes: el runtime expone `/v1/chat/completions` con soporte DSML de tool calling, de modo que se puede conectar un cliente estándar sin adaptaciones.
- Atención al cliente multilingüe (inglés/chino): el modelo cubre conversaciones multi-turno con contexto largo y permite servir a un usuario final sin infraestructura cloud.
- Evaluación de cuantizaciones y fidelidad: el paquete se acompaña de scripts y JSON de evaluación (KL en fp64 frente al profesor FP8/FP4) para reproducir el estudio de bits frente a calidad.
- Generación de código asistida por agentes: el tool calling y la decodificación especulativa DSpark-5 reducen la latencia de ciclos de razonamiento multi-paso sobre el mismo host.
- Investigación en decodificación especulativa y MoE de precisión sub-2 bits: útil para experimentar con emparejadores de sufijos y presupuestos de bits por experto.
- Serving de borde en Linux con GPU AMD gfx1151: el runtime C++20 sin Python ni PyTorch en la ruta de servicio reduce la huella de host a ~1,3 GiB de RSS.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput de generación | 53,1 tok/s | HTTP en vivo con código Python, prefill incluido, v0.0.6, mejor ronda |
| Throughput de prefill | 1.223 tok/s | Prompt de 4K, Engram ON, mejor ronda |
| Fidelidad KL | -27,5 % vs mejor EXL3 | Conjunto congelado de 196.608 tokens, 6 dominios, fp64 full-vocabulary |
| Huella de pesos | 105,00 GiB objetivo / 108,55 GiB con borrador DSpark-5 | Memoria unificada de 128 GB |
| Engram en NVMe | 103,00 GiB en lm4 | Caché W-TinyLFU de 12,30M filas en 2 GiB |

El autor reporta que HTR-W1.1 supera a las tres cuantizaciones EXL3 públicas a 1,55 bpw en todos los dominios evaluados. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 105 GiB de pesos objetivo, 108,55 GiB con el borrador DSpark-5; propio de un sistema con 128 GB de memoria unificada.
- GPU objetivo: AMD Strix Halo (Radeon 8060S, gfx1151). No soportado en NVIDIA A100/H100/RTX 4090 en esta configuración.
- Engram: 103 GiB en NVMe accesibles mediante `io_uring`, con caché de 2 GiB en memoria.
- Sistema: Linux con glibc 2.38 o superior (p. ej. Ubuntu 24.04). Se puede usar opcionalmente la NPU XDNA2.
- Despliegue: runtime HTR-Loom-Serve-DeepSeek v0.0.6 (C++20, `libhrx.so`, 19 módulos Loom Low-IR y 3 módulos HIP GPU + HrxGraph SuperGraph). **No compatible** con llama.cpp, vLLM ni Transformers.
- Latencia y throughput: 53,1 tok/s de generación y 1.223 tok/s de prefill a 4K, según medición del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Bits/peso | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|---|
| HTR-W1.1 1,55 bpw (este) | 549B MoE + 196,6B Engram | 1,55 | no disponible | MIT | HTR-Loom-Serve-DeepSeek | -27,5 % KL vs EXL3, 53,1 tok/s, 108,55 GiB |
| HTR-W1.1 1,65 bpw (hermano) | 549B MoE + 196,6B Engram | 1,65 | no disponible | MIT | HTR-Loom-Serve-DeepSeek | 14 capas Fisher-hot reforzadas |
| HTR K3Plus 3,125 bpw (hermano) | 549B MoE + 196,6B Engram | 3,125 | no disponible | MIT | HTR-Loom-Serve-DeepSeek | Prácticamente sin pérdida |
| EXL3 comunitario (3 releases públicas) | 549B MoE | 1,55 | no disponible | no disponible | runtime EXL3 | Referencia de comparación; este HTR lo supera en los 6 dominios evaluados |

## Limitaciones y advertencias

- Requiere el runtime específico HTR-Loom-Serve-DeepSeek; llama.cpp, vLLM y Transformers no cargan estos pesos.
- Solo es ejecutable en AMD Strix Halo (gfx1151) con 128 GB de memoria unificada y Linux glibc 2.38+; no hay soporte documentado para otras GPUs.
- La model card no documenta sesgos, riesgos de alucinación ni límites de contexto más allá de las mediciones a 4K de prompt.
- El componente Engram depende de NVMe con `io_uring`; un almacenamiento lento degradaría el rendimiento.
- Etiquetas `custom-runtime` y `loom` implican una ruta de software joven (v0.0.x) con cambios frecuentes de API.
- Aunque la licencia es MIT, el uso comercial exige compilar y mantener el runtime, y revisar las condiciones del modelo base DeepSeek-V4.1-Flash-1214.
- La cuantización a 1,55 bpw es agresiva: aunque el autor reporta mejor fidelidad KL que EXL3, existe degradación respecto al modelo FP8/FP4 original no cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW
- Runtime HTR-Loom-Serve-DeepSeek: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Release v0.0.1: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/releases/tag/v0.0.1
- Release v0.0.6: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/releases/tag/v0.0.6
- Reporte de calidad y evaluación HTR vs EXL3: https://github.com/HawgAuto/Deepseek-1214-HTR-vs-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint hermano 1,65 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW
- Checkpoint hermano K3Plus 3,125 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW

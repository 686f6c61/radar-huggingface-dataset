# bitlamas/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de chat de texto desarrollado por OpenBMB con arquitectura de mezcla dispersa de expertos (MoE), 15.000 millones de parametros totales y 2.500 millones activos por token. Esta ficha cubre la publicacion de cuantizaciones GGUF realizada por el usuario bitlamas, que distribuye versiones optimizadas para llama.cpp ancladas a BF16 y evaluadas con divergencia KL frente al modelo original, incluyendo presets que caben integramente en 8 GiB de VRAM.

La relevancia de esta publicacion reside en tres factores: soporte nativo de 524.288 tokens de contexto sin YaRN, capacidad de tool calling y generacion de codigo solida con el modo de razonamiento desactivado, y un conjunto de cuantizaciones medidas en hardware AMD de gama consumer (Radeon RX Vega 64 de 8 GiB y Radeon 8060S de 128 GiB). El autor documenta recetas de despliegue concretas para llama-server con cuantizacion de KV cache en q8_0, decodificacion especulativa mediante el drafter DSpark de OpenBMB y presupuestos de VRAM verificados.

El modelo base se distribuye bajo licencia Apache 2.0 y solo procesa texto (sin proyector de vision). Los pesos estan disponibles en formato GGUF con multiples niveles de cuantizacion, desde BF16 de referencia hasta IQ3_XXS, lo que permite desplegarlo en un rango amplio de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minicpm5_moe (mezcla dispersa de expertos) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | 524.288 tokens nativos (sin YaRN) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS_XL, IQ3_XXS_XL |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, build b12963) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos dispersa identificada como `minicpm5_moe`, con 15B parametros totales de los que solo 2.5B se activan por token. Esta relacion de activacion (aproximadamente 1:6) permite un coste de inferencia propio de un modelo de 2.5B manteniendo la capacidad representacional de uno de 15B. La entrada es exclusivamente texto: no incluye proyector de vision. El contexto nativo alcanza 524.288 tokens sin necesidad de tecnicas de extension como YaRN, y la KV cache ocupa 14,9 KiB por token en cuantizacion q8_0, lo que equivale a unos 7,44 GiB al llenar los 512k tokens.

La model card de la cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base de OpenBMB, no incluida en la informacion proporcionada. Si se documenta soporte de decodificacion especulativa mediante el drafter DSpark de OpenBMB, invocable en llama.cpp b12963 o superior con `--spec-type draft-dspark`. Las cuantizaciones fueron construidas con llama.cpp release b12963, ancladas a BF16 y evaluadas con divergencia KL frente a los logits de referencia en dos corpus: Wikipedia general y un corpus agentico de codigo y herramientas.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto nativo de hasta 524.288 tokens.
- Tool calling y function calling: el autor lo describe como un modelo capaz en invocacion de herramientas dentro de su clase de parametros activos.
- Generacion de codigo: produce Python solido con el modo de razonamiento desactivado, segun las pruebas del autor.
- Razonamiento multi-paso y flujos agenticos, evaluado con suites de tool calling y comprobaciones de codigo en sandbox.
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa mediante drafter DSpark para acelerar la generacion.
- Soporte de plantillas Jinja (`--jinja`) para formateo de chat y herramientas.
- Sin capacidad de vision: la entrada es solo texto.

## Casos de uso

- Asistente de codigo en local sobre GPU consumer: con la cuantizacion IQ3_XXS_XL (6,01 GiB) cabe en una GPU de 8 GiB con 96k de contexto en KV q8_0, permitiendo autocompletado y generacion de Python en un equipo de escritorio sin depender de la nube.
- Agente con tool calling en produccion: el modelo soporta function calling y puede integrarse en pipelines que invoquen APIs externas, bases de datos o ejecutores de codigo, con la ventaja de que la cuantizacion Q4_K_XL (8,55 GiB) ofrece un equilibrio razonable entre calidad (KLD agentico 0,0164) y requisitos de VRAM.
- Analisis de documentos largos: los 524.288 tokens de contexto nativo permiten procesar manuales tecnicos, expedientes o bases de codigo completas en una sola pasada, con KV cache de aproximadamente 7,44 GiB en q8_0 al llenar la ventana.
- Despliegue en estaciones de trabajo con iGPU AMD Strix Halo: el preset Q8_0 a contexto completo consume unos 22,7 GiB de VRAM, viable en un Ryzen AI MAX+ 395 con 128 GB de memoria unificada.
- Chatbot de atencion al cliente bilingue ingles-chino: el soporte de ambos idiomas y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso e integracion de herramientas de consulta.
- Evaluacion e investigacion de modelos MoE: las cuantizaciones con KLD medido frente a BF16 permiten estudiar el impacto de la compresion en tareas generales y agenticas con referencias reproducibles.
- Servidor de inferencia ligero con llama.cpp: mediante llama-server con `-ngl 99`, `--jinja` y KV cache cuantizada se puede exponer un endpoint compatible con la API de OpenAI en hardware modesto.

## Benchmarks y rendimiento

La informacion disponible no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). El autor publica metricas de divergencia KL frente a BF16 y de throughput, que se recogen a continuacion.

| Cuantizacion | Tamano (GiB) | KLD Wikipedia (Top-1) | KLD agentico (Top-1) | VRAM objetivo y contexto (KV q8_0) |
|---|---:|---:|---:|---|
| BF16 (referencia) | 27,97 | referencia | referencia | 32-128 GiB |
| Q8_0 | 14,87 | 0,0066 (96,25%) | 0,0059 (97,31%) | 24 GiB+ / 256k-512k |
| Q6_K_XL | 11,81 | 0,0077 (95,89%) | 0,0064 (97,00%) | 16 GiB / 128k-160k |
| Q5_K_XL | 10,13 | 0,0116 (94,77%) | 0,0084 (96,57%) | 16 GiB / 256k; 12 GiB / 32k-48k |
| Q4_K_XL | 8,55 | 0,0243 (92,89%) | 0,0164 (95,40%) | 12 GiB / 128k |
| IQ4_XS_XL | 8,15 | 0,0263 (92,43%) | 0,0182 (94,97%) | 10 GiB / 64k |
| IQ3_XXS_XL | 6,01 | 0,1117 (85,20%) | 0,0688 (90,81%) | 8 GiB / 96k q8_0 o 131k k8v4 |

Datos de throughput medidos por el autor: en una Radeon RX Vega 64 (8 GiB) con una cuantizacion IQ3_XXS previa, una prueba de saturacion termica de 15 minutos mostro 52,3 tok/s sostenidos con una deriva de decodificacion del -1,8% y del -10% en prefill, sin fallos. En la Radeon 8060S (iGPU de 128 GB) las mediciones se realizaron con `llama-bench -p 512 -n 128 -r 3 -fa 1 -ngl 99` sobre Vulkan, con tolerancias de ±20% en prefill y ±5% en generacion por calentamiento de relojes.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: 6,01 GiB (IQ3_XXS_XL), 8,15 GiB (IQ4_XS_XL), 8,55 GiB (Q4_K_XL), 10,13 GiB (Q5_K_XL), 11,81 GiB (Q6_K_XL), 14,87 GiB (Q8_0) y 27,97 GiB (BF16). A ello se suma la KV cache: 14,9 KiB por token en q8_0, unos 7,44 GiB a 512k tokens.
- GPU recomendadas: Radeon RX Vega 64 (8 GiB) para IQ3_XXS_XL con 96k de contexto; GPUs de 12-16 GiB para Q4_K_XL y Q5_K_XL; 24 GiB o mas (o iGPU Strix Halo con memoria unificada) para Q8_0 a contexto completo. No se proporcionan datos especificos para A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, con IQ3_XXS_XL en 8 GiB y Q4_K_XL en 12 GiB. En la Vega 64 el limite observado de OOM en Windows 11 Vulkan es de aproximadamente 7.500 MiB de buffers Vulkan; IQ3_XXS_XL ocupa 5.875 MiB de pesos en GPU porque `token_embd.weight` (271 MiB en Q8_0) queda mapeado en CPU.
- Opciones de despliegue: llama.cpp (build b12963 o superior) mediante llama-server, con soporte de plantillas Jinja, cuantizacion de KV cache y decodificacion especulativa DSpark. No se documentan otros motores como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: 52,3 tok/s sostenidos en RX Vega 64 con IQ3_XXS; mediciones en Radeon 8060S disponibles en el repositorio con las tolerancias indicadas. El autor senala un prefill en frio relativamente lento a contexto profundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta ficha) | 15B totales / 2.5B activos | 524.288 | Apache 2.0 | GGUF (bitlamas) y base OpenBMB | Tool calling, sin vision |
| bartowski/MiniCPM5-15B-A2.5B-GGUF | 15B totales / 2.5B activos | 524.288 | Apache 2.0 | GGUF | Mismo modelo base; referencia de comparacion usada por bitlamas en las metricas KLD |

No se dispone en la informacion proporcionada de datos sobre otros modelos comparables de la misma categoria (por ejemplo, alternativas MoE de 15B con 2-3B activos) ni de sus benchmarks, por lo que la comparativa se limita a las dos publicaciones del mismo modelo base.

## Limitaciones y advertencias

- Sensibilidad al muestreo: el autor advierte de que el modelo requiere ajustes de muestreo concretos; recomienda `--temp 1.0 --min-p 0.05` con `--top-p 1.0 --top-k 0`.
- Prefill en frio lento a contexto profundo, lo que puede penalizar el primer turno en conversaciones con ventanas muy llenas.
- Solo texto: no hay proyector de vision, pese a que otros modelos de la familia MiniCPM si ofrecen capacidades multimodales.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos; no se publican tasas de factualidad ni evaluaciones de sesgo en la informacion disponible.
- La cuantizacion IQ3_XXS_XL degrada notablemente la fidelidad (KLD Wikipedia 0,1117, 85,20% Top-1); para tareas que requieran precision conviene usar Q4_K_XL o superior.
- Licencia Apache 2.0 permite uso comercial, pero el autor de las cuantizaciones no esta afiliado a OpenBMB y no ofrece garantias sobre los artefactos publicados.
- Los pesos estan pensados para llama.cpp b12963 o superior; versiones anteriores pueden no soportar `--spec-type draft-dspark` ni el formato de las cuantizaciones XL.
- Las mediciones de rendimiento proceden de hardware AMD concreto (Vega 64 y 8060S); el comportamiento en GPUs NVIDIA o en otros sistemas operativos no esta documentado.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/bitlamas/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Pesos GGUF oficiales de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Drafter DSpark para decodificacion especulativa: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Cuantizaciones de referencia de bartowski: https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF
- Harness de evaluacion gatto: https://github.com/bitlamas/gatto

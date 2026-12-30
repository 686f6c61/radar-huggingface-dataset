# locailabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4 es una cuantizacion independiente en NVFP4 (coma flotante de 4 bits) del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral AI, realizada por Locai Labs, un laboratorio britanico de IA centrado en ejecucion local. El checkpoint ocupa 70,7 GB y conserva los 95,2B de parametros totales del original, con 6,7B activos por token, sobre una arquitectura de mezcla de expertos (MoE) y una ventana de contexto de 1.048.576 tokens.

El objetivo de esta version es ofrecer un checkpoint estandarizado en NVFP4 para despliegues sobre GPU NVIDIA Blackwell, convirtiendo directamente los pesos de los expertos enrutados desde el MXFP4 del lanzamiento original y manteniendo un rendimiento practicamente identico al de Mistral MXFP4 (recuperacion del 100,4 % en el Locai Index). Es relevante ahora porque permite servir un modelo de 95B con 1M de contexto en infraestructura Blackwell con un formato nativo de 4 bits, sin renunciar a precision en atencion, enrutadores, embeddings ni codificador de vision.

Incluye soporte multimodal image-text-to-text, modo de razonamiento con etiquetas think, tool calling y un drafter MTP para decodificacion especulativa, todo integrado en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida y MTP drafter (segun la model card del modelo base Mistral) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (pesos y activaciones); FP8 en KV cache; BF16 en proyecciones latentes de expertos, expertos compartidos, MLPs densos, atencion, atencion lineal, lm_head, enrutadores, embeddings, normas, codificador de vision y drafter MTP |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other") |
| Formato de pesos | Safetensors en formato Mistral (repo de 70,7 GB), libreria vLLM |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revision 001e8a3) |
| Modalidad | image-text-to-text |
| Region declarada | EU / Reino Unido (Locai Labs) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B de parametros totales y 6,7B activos por token, que combina capas de atencion convencional con capas de atencion lineal y un drafter MTP (multi-token prediction) usado para decodificacion especulativa. La ventana de contexto alcanza 1.048.576 tokens. El original de Mistral emplea MXFP4 en los expertos enrutados, y esta cuantizacion convierte esos pesos directamente a NVFP4 e implementa ademas KV cache en FP8. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion principal de esta version es la estrategia de cuantizacion selectiva: solo los expertos enrutados se cuantizan a 4 bits, mientras que los componentes sensibles a la precision (atencion, atencion lineal, enrutadores, expertos compartidos, proyecciones latentes, embeddings, normas, codificador de vision, lm_head y drafter) permanecen en BF16. El autor reporta divergencia KL de 0,023 en texto (C4 English validation), 0,015 en codigo (github-code-clean) y 0,014 en contexto largo de 95K-118K (PG19 y codigo fuente de vLLM y ModelOpt), lo que indica una degradacion muy acotada respecto al original. La cuantizacion se realizo con ModelOpt y requiere la noche de vLLM con commit 17d1fbeb2 o posterior para soporte de NemoChonk.

## Capacidades

- Generacion de texto, razonamiento y conversacion multi-turno con hasta 1.048.576 tokens de contexto.
- Codigo y tareas agénticas de ingenieria (LiveCodeBench v6, Terminal-Bench 2.1, SciCode y AutomationBench 1.0.6 reportados como benchmarks).
- Seguimiento de instrucciones complejas (IFBench).
- Entrada multimodal imagen-texto: el checkpoint conserva el codificador de vision en BF16.
- Tool calling y function calling con parser `--tool-call-parser mistral` y `--enable-auto-tool-choice`.
- Modo de razonamiento con etiquetas think y parser `--reasoning-parser mistral`.
- Decodificacion especulativa nativa mediante MTP (`--speculative-config`, metodo `mtp`, 3 tokens especulativos recomendados).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno sobre documentos extensos gracias a su ventana de 1.048.576 tokens y al modo de razonamiento con etiquetas think, sin trocear manualmente expedientes completos.
- Agentes de programacion en produccion: con tool calling y un 88,0 en Terminal-Bench 2.1 y 95,7 en LiveCodeBench v6, puede integrarse en pipelines de CI/CD para diagnosticar fallos, editar repositorios y ejecutar pruebas mediante herramientas.
- Analisis de codigo a gran escala: la cuantizacion preserva el rendimiento en contexto largo (KL 0,014 en ventanas de 95K-118K sobre codigo de vLLM y ModelOpt), lo que permite revisar repositorios enteros en una sola pasada.
- Procesamiento de documentos visuales: su modalidad image-text-to-text hace viable extraer informacion de PDF escaneados, informes con graficos o capturas de pantalla en flujos de back office.
- Automatizacion de tareas empresariales: con 87,8 en AutomationBench 1.0.6 y soporte de tool calling, es adecuado para orquestar acciones sobre sistemas internos a partir de instrucciones en lenguaje natural.
- Despliegue local con privacidad de datos: el formato NVFP4 sobre Blackwell y el paquete de 70,7 GB permiten ejecutar el modelo en infraestructura propia o soberana, alineado con la region EU/Reino Unido declarada por el autor.
- Razonamiento cientifico asistido: con 52,9 en SciCode puede apoyar tareas de calculo y generacion de codigo cientifico, combinando el modo de razonamiento con la ventana de contexto larga.

## Benchmarks y rendimiento

| Benchmark | Mistral MXFP4 | Locai NVFP4 | Recuperacion |
|---|---:|---:|---:|
| LiveCodeBench v6 (avg@3) | 95,5 | 95,7 | 100,2 % |
| IFBench (avg@3) | 76,7 | 76,8 | 100,1 % |
| Terminal-Bench 2.1 (avg@3) | 86,1 | 88,0 | 102,2 % |
| SciCode (avg@3) | 54,7 | 52,9 | 96,7 % |
| AutomationBench 1.0.6 (avg@1) | 87,0 | 87,8 | 100,9 % |
| Locai Index | 80,0 | 80,3 | 100,4 % |

Puntuaciones en porcentaje, temperatura 1,0, protocolo Locai Index v0.1. Recuperacion = puntuacion NVFP4 como porcentaje de la puntuacion Mistral MXFP4.

Delta de verbosidad (cambio en tokens de salida medianos por tarea respecto a Mistral MXFP4; menor es mejor): LiveCodeBench v6 -7 %, IFBench 0 %, Terminal-Bench 2.1 -12 %, SciCode -11 %, AutomationBench 1.0.6 0 %.

Divergencia KL de las distribuciones de siguiente token respecto a Mistral MXFP4 (menor es mejor): texto 0,023 (C4 English validation), codigo 0,015 (github-code-clean), contexto largo 95K-118K 0,014 (PG19 y codigo fuente de vLLM y ModelOpt).

## Requisitos de hardware

- Peso del checkpoint: 70,7 GB en NVFP4/FP8/BF16 mixto, por lo que la VRAM minima de inferencia parte de aproximadamente 71-75 GB solo para pesos.
- GPU NVIDIA Blackwell: el autor indica que la cuantizacion NVFP4 esta pensada para estas GPU; conviene reservar memoria adicional para KV cache (FP8) y activaciones, especialmente con contextos muy largos.
- No cabe en GPU de consumo: ni una RTX 4090 (24 GB) ni una RTX 5090 (32 GB) pueden albergar los 70,7 GB de pesos.
- Despliegue recomendado: vLLM nightly (commit 17d1fbeb2 o posterior) con `--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral`, `--dtype bfloat16`, `--max-model-len 262144` y decodificacion especulativa MTP con 3 tokens.
- Otras opciones: Locai OS permite anadir el modelo desde su catalogo con un clic. llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible para este checkpoint, de modo que su compatibilidad no esta confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locailabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4 | 95,2B totales / 6,7B activos | 1.048.576 | Locai Index 80,3 | Mistral 5 Ecosystem Open-Weight | Hugging Face, repo de 70,7 GB, vLLM |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (MXFP4) | 95,2B totales / 6,7B activos | 1.048.576 | Locai Index 80,0 | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Otros modelos de 95B MoE con cuantizacion de 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al original MXFP4 de Mistral, con recuperacion del 100,4 % en el Locai Index y diferencias acotadas por benchmark (entre 96,7 % y 102,2 %). No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Mistral AI: es una cuantizacion independiente de Locai Labs, y cualquier incidencia debe atribuirse a la conversion y no al modelo original.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones adicionales (incluida atribucion obligatoria: "2026 - Mistral"); revisar LICENSE.md antes de uso comercial.
- La cuantizacion NVFP4 introduce una degradacion medible: SciCode cae un 3,3 % (54,7 a 52,9) y la divergencia KL en texto es de 0,023; en tareas muy sensibles a la precision numerica conviene validar contra el modelo original.
- Requiere GPU NVIDIA Blackwell y vLLM nightly con soporte especifico de NemoChonk (commit 17d1fbeb2 o posterior); el soporte en versiones estables de vLLM, llama.cpp, Ollama o TGI no esta confirmado.
- El KV cache en FP8 y el formato NVFP4 pueden afectar a la consistencia en contextos extremadamente largos; el autor solo reporta evaluacion hasta 95K-118K en la prueba de divergencia KL.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos de sesgo ni tasas de alucinacion en la informacion disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura de idiomas distintos del ingles.
- El modelo tiene 6,7B de parametros activos por token, por lo que el rendimiento por peticion dista del de modelos densos de 95B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locailabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/locailabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4/blob/main/LICENSE.md
- Locai Labs: https://locailabs.com
- Investigacion de Locai Labs: https://locailabs.com/research
- GitHub de Locai Labs: https://github.com/LocaiLabs
- Locai Index (protocolo de evaluacion): https://github.com/LocaiLabs/locai_index
- LinkedIn: https://www.linkedin.com/company/locailabs
- X: https://x.com/locai_labs

# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-W1.1 es una cuantizacion mixta de precision de tipo trellis fraccional del modelo DeepSeek-V4.1-Flash-1214, un Mixture-of-Experts de 549.000 millones de parametros con 384 expertos enrutados por capa (top-6 + 1 compartido) y un modulo Engram de n-gramas de 196.600 millones de parametros. El checkpoint ha sido producido por el usuario hstolte sobre el modelo base oficial de DeepSeek y empaqueta los pesos completos en bits mixtos (1,55 bpw de media) para que todo el modelo quepa en memoria unificada de una unica placa AMD Strix Halo (gfx1151, 128 GB).

La relevancia de este lanzamiento no esta en el modelo base, sino en el formato: no son pesos GGUF ni BF16/FP8 estandar, sino safetensors empaquetados para un runtime propietario (HTR-Loom-Serve-DeepSeek) que declara ejecutar el modelo completo con 108,55 GiB de pesos residentes, 48,6 tokens/s en decodificacion y 1.091 tokens/s de prefill. El repo ocupa 269,7 GB, lo que incluye pesos empaquetados, tablas Engram en formato lm4 (103 GiB en NVMe) y artefactos de evaluacion.

El modelo soporta entrada de imagen y texto (pipeline image-text-to-text), dialogos multi-turno y los idiomas en y zh segun la model card, bajo licencia MIT. Es un artefacto muy especializado: util unicamente para quienes dispongan del hardware AMD Strix Halo y esten dispuestos a compilar el runtime C++ del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) con backbone denso K5/K4, 384 expertos enrutados por capa, top-6 + 1 compartido, y modulo Engram de n-gramas |
| Parametros totales | 549.000 millones (modelo MoE) + 196.600 millones (Engram); ~745.600 millones en total |
| Parametros activos | no disponible (la model card indica top-6 + 1 shared de 384 expertos, sin cifra de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HTR-W1.1 (trellis fraccional, generator="rdna24") con asignacion 1,00 / 1,25 / 1,50 / 2,00 / 2,50 bits por experto; media de 1,55 bpw en expertos enrutados; K5/K4 en backbone denso y cabeza; K2.00 en el draft DSpark-5; tablas Engram empaquetadas en lm4 |
| Idiomas soportados | en, zh, multilingual (segun tags; los idiomas detallados figuran como "no disponibles" en el repo) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en SoA Wave32 (no GGUF, no BF16/FP8 estandar); requiere runtime HTR-Loom-Serve-DeepSeek |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts con 40 capas y 384 expertos enrutados por capa (15.360 expertos enrutados en total), con enrutamiento top-6 mas un experto compartido por capa, y un backbone denso denominado K5/K4. Sobre esa base se anade un modulo Engram de 196.600 millones de parametros basado en tablas de n-gramas, que en este checkpoint se almacena empaquetado en lm4 (103 GiB) y vive en NVMe, accedido mediante io_uring con una cache W-TinyLFU (12,30 millones de filas con 2 GiB de presupuesto, 3,07x de capacidad frente a una LRU BF16).

La cuantizacion es la innovacion principal de este artefacto: HTR-W1.1 asigna bits de forma fraccional por experto (1,00 / 1,25 / 1,50 / 2,00 / 2,50) mediante un problema de mochila global sobre los 15.360 expertos enrutados, guiado por estadisticas de Fisher de dos caras. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO, RL) no estan disponibles en la informacion proporcionada.

Incluye un draft MTP de 3 capas, DSpark-5 (K2.00), para decodificacion especulativa, y un stack de especulacion en tres niveles: FSM sobre el formato DSML, un matcher de sufijos Dual-SAM (hasta K=47) y DSpark-5 con arbol dinamico de poda (T en 2..6).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento, codigo y matematicas como capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214 (sin datos especificos de evaluacion en la informacion disponible).
- Tool calling / function calling mediante el formato DSML, con FSM dedicado dentro del stack de especulacion.
- Decodificacion especulativa integrada (DSpark-5 + Dual-SAM + FSM DSML).
- Soporte multilingue, con foco en ingles y chino segun la model card.
- Servidor HTTP/SSE compatible con la API de OpenAI (/v1/chat/completions) y cache de prefijos.
- Idiomas adicionales y capacidades de audio o thinking mode: no disponible.

## Casos de uso

- Inferencia local de un MoE de 549B en hardware de sobremesa AMD Strix Halo: es el caso de uso principal declarado; el checkpoint permite cargar los 40 x 384 expertos completos en 128 GB de memoria unificada sin offload a CPU ni RAM del host.
- Servidor OpenAI-compatible en produccion interna: el runtime expone /v1/chat/completions con HTTP/SSE, cache de prefijos y tool calls DSML, lo que permite sustituir un API de terceros en herramientas que ya hablan el protocolo OpenAI sin cambiar el cliente.
- Asistentes conversacionales con imagenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados en dialogos multi-turno, siempre que el caso no requiera latencia muy baja.
- Edicion y generacion de codigo asistida con herramientas: la model card reporta 67,6 tokens/s en picos de edicion de codigo y soporte de tool calling, adecuado para agentes de edicion que invocan funciones locales.
- Investigacion sobre cuantizacion de modelos MoE: el repo incluye scripts de evaluacion, JSON con KL por dominio y comparativas frente a EXL3 (repo Deepseek-1214-HTR-vs-EXL3), util como referencia metodologica para tecnicas de bit allocation fraccional y trellis.
- Benchmarking de decodificacion especulativa: el stack DSpark-5 con arbol dinamico de poda (T en 2..6) y matcher Dual-SAM sirve para estudiar el impacto de la especulacion en modelos MoE de gran escala.
- Despliegue en entornos sin Python ni PyTorch en la ruta de servicio: al ser un servidor C++20 bare-host (solo libhrx.so), es viable en imagenes minimas con glibc 2.38 o superior (Ubuntu 24.04).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. Los datos de rendimiento disponibles son de sistema, no de calidad:

| Metrica | Valor | Contexto |
|---|---|---|
| Decodificacion B=1 | 48,6 tokens/s (picos de 67,6 en edicion de codigo) | HTTP Python, v0.0.1, Strix Halo |
| Prefill | 1.091 tokens/s | prompt de 4K |
| Pesos residentes | 108,55 GiB (105,00 GiB objetivo + draft DSpark-5) | 128 GB memoria unificada |
| Engram en NVMe | 103,00 GiB | formato lm4, io_uring |
| KL frente al profesor FP8/FP4 | -27,5 % KL | frente a la mejor EXL3 comunitaria a 1,55 bpw |
| Conjunto de evaluacion | 196.608 tokens, 6 dominios, KL fp64 sobre vocabulario completo | comparativa HTR vs EXL3 |

## Requisitos de hardware

- VRAM/unified memory: ~108,55 GiB de pesos residentes, lo que exige una placa con 128 GB de memoria unificada.
- Hardware objetivo: exclusivamente AMD Strix Halo (gfx1151) con 128 GB. La model card menciona Radeon 8060s como iGPU del sistema.
- GPU de datacenter (A100, H100) o consumer (RTX 4090): no soportadas por el runtime; los pesos no son cargables por vLLM, Transformers ni llama.cpp.
- Almacenamiento: el repo pesa 269,7 GB y las tablas Engram requieren 103 GiB en NVMe para streaming via io_uring.
- Opciones de despliegue: HTR-Loom-Serve-DeepSeek (C++20, sin Docker, sin PyTorch, sin Python en la ruta de servicio), glibc 2.38 o superior, Linux. Se menciona uso opcional de la NPU XDNA2.
- Latencia y throughput declarados: 48,6 tokens/s en decodificacion B=1, 1.091 tokens/s en prefill de 4K, con DSpark-5 y la cache de prefijos activados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-W1.1 (1,55 bpw) | 549B MoE + 196,6B Engram | no disponible | 48,6 tok/s decod., -27,5 % KL vs mejor EXL3 a 1,55 bpw | MIT | HF, requiere runtime propio y Strix Halo |
| DeepSeek-V4.1-Flash-1214-HTR-1.65BPW | 549B MoE + 196,6B Engram | no disponible | no disponible (14 capas Fisher-hot reforzadas) | MIT | HF, hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW |
| DeepSeek-V4.1-Flash-1214-HTR-K3Plus 3.125BPW | 549B MoE + 196,6B Engram | no disponible | no disponible (descrito como near-lossless) | MIT | HF, hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW |
| Releases EXL3 comunitarias a 1,55 bpw | 549B MoE | no disponible | peor KL que HTR (-27,5 % de KL a favor de HTR) | expecifico de cada release | no disponible enlaces concretos |

Las alternativas comparables son principalmente otros checkpoints del mismo autor sobre el mismo modelo base, con distintos presupuestos de bits (1,65 bpw y 3,125 bpw), y las releases comunitarias EXL3 citadas en la evaluacion. Una comparativa con otros modelos de la misma categoria fuera de DeepSeek V4.1-Flash no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no son cargables por transformadores, llama.cpp ni vLLM: requieren HTR-Loom-Serve-DeepSeek compilado en el host, lo que limita el uso a entornos Linux con glibc 2.38+.
- Dependencia de un grupo concreto (AMD Strix Halo, gfx1151): no hay soporte declarado para NVIDIA ni para otros GPUs RDNA.
- Las tablas Engram (103 GiB) viven en NVMe y se sirven con cache W-TinyLFU de 2 GiB; el rendimiento real dependera del disco y del patron de acceso, y la latencia puede degradarse en cargas con alta diversidad de n-gramas.
- La cuantizacion a 1,55 bpw introduce degradacion de calidad frente al profesor FP8/FP4; la model card no publica benchmarks de tareas, solo KL. No hay datos de MMLU, HumanEval, GSM8K ni de alucinacion.
- El idioma soportado documentado es en y zh; el comportamiento en castellano no esta verificado.
- Los pesos son un formato propietario del autor; conviene revisar la compatibilidad futura del runtime y la estabilidad de la API, ya que la version del servidor indicada es v0.0.1.
- Riesgo de alucinacion y sesgos: no disponible, no hay evaluaciones publicadas en la informacion proporcionada.
- Licencia MIT declarada en el repo; conviene verificar la licencia del modelo base DeepSeek-V4.1-Flash-1214 antes de uso comercial.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime HTR-Loom-Serve-DeepSeek: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Release v0.0.1 del runtime: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/releases/tag/v0.0.1
- Release v0.0.5 del runtime: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/releases/tag/v0.0.5
- Repo de calidad y analisis de bitrate (HTR vs EXL3): https://github.com/HawgAuto/Deepseek-1214-HTR-vs-EXL3
- Checkpoint hermano 1,65 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW
- Checkpoint hermano K3Plus 3,125 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW
- Los resultados de busqueda web devueltos (Flashstake, CoinDesk, Ankr) no guardan relacion con este modelo y se descartan.

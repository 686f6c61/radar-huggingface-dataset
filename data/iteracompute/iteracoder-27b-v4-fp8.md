# IteraCompute/IteraCoder-27B-v4-FP8

## Resumen

IteraCoder-27B-v4-FP8 es la version cuantizada en FP8 de IteraCoder-27B-v4, un modelo de IteraCompute orientado a generacion de codigo, razonamiento y uso de herramientas, construido sobre Qwen/Qwen3.8-27B como modelo base. El modelo original sigue un pipeline de adaptacion en tres fases (rsLoRA+ SFT, ORPO y RLVR online con GRPO) y esta pensado para tareas de programacion agente y conversacional.

Esta version concreta aplica cuantizacion FP8 por bloques de 128x128, reduciendo el peso del checkpoint a 29,10 GiB (un 43,8 % menos que en BF16) con una fidelidad declarada de 31,55 dB de SQNR. Segun la model card, mantiene un 91,67 % de Pass@1 en su bateria de evaluacion, lo que sugiere una perdida minima de calidad frente al modelo padre.

Su relevancia practica radica en que permite desplegar un modelo de 27.781 millones de parametros en infraestructura con menos memoria de GPU sin recurrir a cuantizacion de 4 bits, usando formatos nativos de aceleracion en vLLM y SGLang. El pipeline declarado es image-text-to-text, por lo que el modelo base tambien acepta entradas multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B (familia qwen3_5 en los tags del Hub); detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 blockwise 128x128 (este checkpoint); el modelo base dispone de GGUF Q4_K_M, Q6_K y Q8_0 en la familia IteraCoder |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 31,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de 27,78 mil millones de parametros derivado de Qwen/Qwen3.8-27B, adaptado en dos pasos por IteraCompute: primero con IteraCoder-27B-v4 como base mediante un pipeline de tres etapas declarado en su ecosistema (rsLoRA+ SFT, ajuste con ORPO y refuerzo online GRPO-RLVR sobre un conjunto de tareas verificables). No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni la longitud de contexto maxima.

La innovacion de esta ficha concreta es la cuantizacion: cuantizacion FP8 por bloques de 128x128 que reduce el checkpoint a 29,10 GiB (-43,8 % frente a BF16) con 31,55 dB de SQNR. Segun la model card, esta cuantizacion se ha validado con 91,67 % de Pass@1 en una evaluacion determinista de 36 tareas. El autor publica ademas un cuantizador open source de FP8 128x128, NVFP4 y MXFP4.

## Capacidades

- Generacion de codigo y razonamiento sobre problemas de programacion, con enfasis en tareas de evaluacion Pass@1 y SWE.
- Razonamiento matematico y algoritmico (la familia declara resultados de tipo 91,7 % en Math para versiones previas).
- Tool calling y function calling, con los tags tool-use y conversational.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido mediante etiquetas think, presente en la familia IteraCoder; no se informa del soporte especifico de este checkpoint.
- Entrada multimodal image-text-to-text segun el pipeline declarado, heredada del modelo base Qwen3.8-27B; el grado real de soporte multimodal no esta detallado.
- Despliegue optimizado para vLLM y SGLang, con FP8 nativo.

## Casos de uso

- Generacion de codigo asistida en IDE: el modelo puede completar funciones y explicar codigo dentro de un flujo conversacional, con contexto de razonamiento y etiquetas think para depuracion paso a paso.
- Agentes de programacion multi-paso: el soporte de tool calling y el pipeline RLVR orientado a tareas verificables lo hacen adecuado para agentes que ejecutan tests, editan archivos y corrigen errores en bucle.
- Revision de codigo automatizada en CI/CD: se puede integrar en pipelines para analizar diffs, detectar regresiones y sugerir parches antes de fusionar una PR.
- Migracion y refactorizacion de codigo: el modelo puede reescribir modulos entre lenguajes o frameworks manteniendo el comportamiento, apoyandose en razonamiento intermedio.
- Generacion de tests unitarios: util para crear pruebas a partir de firmas y especificaciones, reduciendo el tiempo de cobertura en proyectos grandes.
- Asistente conversacional tecnico para desarrolladores: gestiona consultas sobre documentacion, APIs y errores con soporte de conversacion de varios turnos.
- Razonamiento sobre capturas o diagramas (si se confirma el soporte multimodal): interpretar pantallas de error o diagramas de arquitectura y generar explicaciones o codigo asociado.

## Benchmarks y rendimiento

| Benchmark | Valor | Notas |
|---|---|---|
| Pass@1 (bateria determinista de 36 tareas) | 91,67 % | Datos declarados en la model card para esta version FP8 |
| SQNR de cuantizacion | 31,55 dB | Fidelidad de la cuantizacion FP8 frente a BF16 |
| Reduccion de peso | -43,8 % (29,10 GiB) | Frente a BF16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 29,10 GiB para los pesos en FP8, mas margen para KV cache y activaciones; con --gpu-memory-utilization 0.90 el autor sugiere configuraciones de 40-48 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB o similares con soporte FP8. En RTX 4090 (24 GB) no cabe en FP8 completa; para consumer se recomienda la version GGUF del modelo base (15,84 GiB en Q4_K_M).
- Opciones de despliegue: vLLM (comando oficial con --dtype bfloat16 --gpu-memory-utilization 0.90), SGLang; para cuantizaciones GGUF del modelo base, llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles para esta version FP8; la familia declara mejoras de velocidad de hasta 1,54x en variantes previas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| IteraCoder-27B-v4-FP8 | 27,78 B | No disponible | 91,67 % Pass@1 (36 tareas) | Apache 2.0 | safetensors FP8 |
| IteraCoder-27B-v3 | 27 B | No disponible | 86,1 % Pass@1; 91,7 % Math | Apache 2.0 | GGUF / safetensors |
| IteraCoder-9B-v2 | 9 B | No disponible | 91,7 % Pass@1; 5,43 GiB Q4_K_M | Apache 2.0 | GGUF |
| Qwen/Qwen3.8-27B (base) | 27 B aprox. | No disponible | No disponible | No disponible en la informacion | safetensors |

## Limitaciones y advertencias

- Modelo publicado con 0 descargas y 0 likes en el momento de la consulta; validacion externa limitada.
- La evaluacion Pass@1 de 91,67 % proviene de la propia model card y de una bateria determinista de 36 tareas, no de benchmarks estandar verificables de forma independiente.
- No se informa de la longitud de contexto maxima, lo que limita la planificacion de despliegues con prompts largos.
- Idiomas soportados no disponibles; el comportamiento en castellano no esta garantizado.
- Riesgo de alucinacion en codigo generado sin ejecucion ni tests; se recomienda validacion en pipelines.
- El soporte multimodal heredado del modelo base no esta documentado en detalle; no asumir capacidades de vision sin pruebas.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B.
- La cuantizacion FP8 puede degradar tareas sensibles a precision; la model card reporta 31,55 dB de SQNR, pero no hay evaluaciones por tarea frente a BF16.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-v4-FP8
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot: https://iteracompute.com/harness/
- Repositorio de cuantizacion y toolkits: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio de pipeline IteraCoder: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Skills de agentes: https://github.com/IteraCompute/agent-skills-mcp
- Coleccion familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion cuantizaciones NVFP4/MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Organizacion IteraCompute: https://huggingface.co/IteraCompute

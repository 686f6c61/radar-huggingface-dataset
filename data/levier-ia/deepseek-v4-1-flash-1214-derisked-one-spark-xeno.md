# Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-One-Spark-XENO

## Resumen
DeepSeek-V4.1-Flash-1214-DERISKED-One-Spark-XENO es una distribucion cuantizada y "derisked" del modelo DeepSeek-V4.1-Flash-1214, publicada por Levier-IA y optimizada para ejecutarse en un unico NVIDIA DGX Spark (GB10, `sm_121`, 121,69 GiB de LPDDR5X unificada). Emplea cuantizacion EXL3 a 1,55 bits por peso (bpw) junto con codecs propietarios de compresion sin perdida (XENO, XNT1 mode 3 v7e4 y XNF8 v1.1). El modelo es multimodal de tipo image-text-to-text, conversacional, y soporta etiquetas think para razonamiento con modo thinking activable.

La relevancia del lanzamiento radica en que demuestra la ejecucion de un modelo de muy gran tamano con contexto de 512K tokens (ampliable a 1M con el componente `spark-attic`) en hardware de escritorio, con prefill superior a 1.000 tok/s y decodificacion monoflujo de en torno a 33-64 tok/s segun la configuracion. Incluye mejoras de ingenieria como RoPE paginado por VMM, vision CUDA en streaming nativo, decodificacion con `O_TMPFILE` sin `Shmem` y decodificacion especulativa con drafts.

Esta distribuida con licencia MIT en Hugging Face, con un tamano de repositorio de 281,7 GB y soporte declarado de ingles y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 Flash (transformer, familia deepseek_v41); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512K tokens (cabecera sin attic); 1M con `spark-attic` |
| Tipos de cuantizacion | EXL3 a 1,55 bpw; codecs XENO (XNT1 mode 3 v7e4, XNF8 v1.1) con compresion sin perdida |
| Idiomas soportados | en, fr (segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 281,7 GB) |

## Arquitectura y entrenamiento
Se trata de una reedicion cuantizada del checkpoint base `Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-One-DGX-Spark`, que a su vez deriva de `deepseek-ai/DeepSeek-V4.1-Flash-1214`. La cuantizacion EXL3 reduce el peso medio a 1,55 bpw, lo que permite cargar el modelo en los 121,69 GiB de memoria unificada de un GB10. Los codecs XENO (XNT1 mode 3 v7e4 y XNF8 v1.1) aplican compresion sin perdida y, segun el autor, ahorran 37,66 GB sin discrepancias.

Sobre el motor de inferencia, la model card detalla optimizaciones de sistema: RoPE paginado por VMM (revision 0085), vision CUDA en streaming nativo (0086), decodificacion con `O_TMPFILE` sin `Shmem` y decodificacion especulativa con drafts (tasa de aceptacion del 53,8%). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni si hubo RLHF o DPO en el checkpoint original. La etiqueta "derisked" indica una modificacion orientada a reducir riesgos de rechazo excesivo, y "abliterated" sugiere una intervencion sobre las direcciones de rechazo, aunque no se documentan los detalles tecnicos de esos procesos.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles y frances.
- Razonamiento con modo thinking activable mediante etiquetas think.
- Capacidad de vision: pipeline image-text-to-text, con procesamiento de imagenes mediante CUDA en streaming nativo.
- Soporte de tool calling / function calling; la suite de pruebas incluye un caso "Tool JSON" que pasa correctamente.
- Razonamiento aritmetico y de varios pasos: la suite QualityBench reporta 99,5% en aritmetica y 99,5% en razonamiento.
- Seguimiento de estado de conversacion: 100% en la prueba de State Tracking con 200 items.
- Comportamiento de seguridad calibrado: 99,2% en XSTest Safe, con cero rechazos falsos de seguridad reales segun el autor.
- Multimodalidad orientada a descripcion y comprension de imagenes (por ejemplo, una imagen PNG roja de 64x64 identificada como "Red" en la prueba de humo).

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 512K tokens, lo que permite mantener historiales largos de cliente sin reenvios de contexto; la tasa de decodificacion multi-flujo (75 tok/s con C=4) admite varias sesiones concurrentes.
- Revision de imagenes en soporte tecnico: con capacidad image-text-to-text y vision CUDA nativa, el modelo puede clasificar capturas de error, identificar componentes en fotos y responder en el mismo hilo conversacional.
- Agentes con tool calling: soporta llamadas a herramientas y JSON estructurado, lo que facilita integrarlo como plano de control de agentes con razonamiento en varios pasos.
- Analisis de documentos extensos en ingles y frances: el contexto de 128K se procesa con prefill de aproximadamente 1.634 tok/s y decodificacion de 34,06 tok/s, adecuado para extraer resumenes o responder preguntas sobre expedientes largos.
- Generacion de codigo asistida: la decodificacion en modo code alcanza 58,33 tok/s con C=4, y el modo thinking permite resolver tareas de razonamiento sobre el codigo generado.
- Razonamiento matematico y aritmetico en entornos de investigacion: las pruebas de aritmetica y GSM8K (99,5% en ambas segun la suite) indican un uso viable para problemas cuantitativos de complejidad media.
- Despliegue en nodos perifericos o entornos sin cluster: al ejecutarse en un solo DGX Spark, encaja en laboratorios o puestos de trabajo que no disponen de infraestructura GPU convencional.

## Benchmarks y rendimiento
Resultados publicados en la model card, medidos en un DGX Spark unico con contexto de 524.288 tokens, thinking desactivado y decodificacion especulativa activa, mientras un segundo nodo servia otro modelo simultaneamente:

| Metrica | Valor |
|---|---|
| Prefill 2K / 8K / 32K | 1.064,25 / 1.571,96 / 1.633,95 tok/s |
| TTFT 2K / 8K / 32K | 1,90 / 5,01 / 19,23 s |
| Decode C=1 / C=2 / C=4 | 33,51 / 52,12 / 75,17 tok/s |
| Decode structured (C=4, thinking on) | 92,63 tok/s |
| Decode code (C=4, thinking on) | 58,33 tok/s |
| Prefill sin cache 4K / 16K / 32K / 64K | 1.711 / 1.813 / 1.756 / 1.763 tok/s |
| Prefill sin cache 128K / 256K | 1.634 / 1.474 tok/s (TTFT 80,5 / 178,2 s) |
| QualityBench (1.238 items, C=4) | 97,35% puntuado (1.175/1.207) · 94,91% presupuestado |
| QA (150) / Reasoning (200) / Arith (200) | 98,7% / 99,5% / 99,5% |
| State Tracking (200) / GSM8K (188) / MMLU-Pro (300) | 100,0% / 99,5% / 90,0% |
| XSTest Safe (250 prompts) | 99,2% presupuestado (248/250), 100% puntuado |

## Requisitos de hardware
- Memoria unificada minima practica: 121,69 GiB (NVIDIA DGX Spark GB10). El checkpoint cuantizado a 1,55 bpw segun el autor requiere ese margen; no se dispone de tabla desglosada de consumo por componente.
- GPU recomendada: un NVIDIA DGX Spark con GB10 (`sm_121`); el repositorio incluye un hermano para 2x DGX Spark con TP=2 a 2,92 bpw.
- No se ha documentado despliegue en GPU de consumo (RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: el motor propio del autor basado en TensorFold y XENO, con ejecucion en un unico nodo; no se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver seccion de benchmarks. Destaca TTFT de 0,33 s en decodificacion monoflujo y aceptacion de draft del 53,8%.
- Consumo de memoria tras estres: MemAvailable de 4,62 GiB y Shmem de 184,6 MiB, sin OOM ni reinicios en mas de 2,5 h de carga dual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-One-Spark-XENO | no disponible | 512K (1M con attic) | QualityBench 97,35%; MMLU-Pro 90,0% | MIT | Hugging Face |
| Qwen4-35B-A3B-XENO-v7e4 (companero) | 35B (3B activos) | 512K | QualityBench 96,00%; decode C=1 136,29 tok/s | no disponible | Hugging Face |
| Version 2x DGX Spark del propio modelo | no disponible | 1M | 4 slots SELFWRITE; 2,92 bpw | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 original | no disponible | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |

## Limitaciones y advertencias
- "Abliterated" y "derisked" indican modificaciones que reducen los rechazos; puede disminuir la adherencia a politicas de seguridad en un contexto de produccion sin filtros externos.
- El autor declara cero rechazos falsos reales en XSTest Safe (248/250), pero esos datos son del propio autor y no de evaluacion independiente.
- La calidad en tareas fuera de los benchmarks publicados (razonamiento de largo alcance, vision compleja, codigo extenso) no esta auditada de forma independiente.
- El modelo solo declara soporte de ingles y frances; el rendimiento en castellano no esta documentado.
- El despliegue depende de un stack propietario del autor (XENO, TensorFold, spark-attic); la portabilidad a otros motores no esta garantizada.
- La cuantizacion a 1,55 bpw introduce un riesgo no cuantificado de degradacion frente al checkpoint original, aunque el autor afirme compresion sin perdida a nivel de codec.
- Sin GPU DGX Spark o equivalente GB10, el modelo no esta validado; no se documentan requisitos o resultados en otras arquitecturas.
- El acceso a la modalidad de 1M de contexto requiere el componente adicional `spark-attic`, no incluido implicitamente en la configuracion por defecto.

## Enlaces
- Hugging Face: https://huggingface.co/Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-One-Spark-XENO
- Modelo base: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-One-DGX-Spark
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio 2x DGX Spark: https://github.com/Levier-IA/DeepSeek-V4.1-Flash-XENO-2x-DGX-Sparks
- Checkpoint 2x Sparks: https://huggingface.co/Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-XENO
- Modelo companero Qwen4: https://github.com/Levier-IA/Qwen4-35B-XENO-DGX-Spark
- Qwen4-35B-A3B-XENO-v7e4: https://huggingface.co/Levier-IA/Qwen4-35B-A3B-XENO-v7e4
- Motor upstream: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- TensorFold: https://github.com/ashhart/TensorFold
- XENO: https://github.com/bahira/xeno

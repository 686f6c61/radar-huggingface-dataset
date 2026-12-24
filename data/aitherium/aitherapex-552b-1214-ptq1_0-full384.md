# Aitherium/AitherApex-552B-1214-PTQ1_0-Full384

## Resumen

AitherApex-552B-1214-PTQ1_0-Full384 es una cuantización ternaria de 1,75 bits por peso (esquema PTQ1_0) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por Aitherium el 14 de diciembre de 2026 en formato GGUF. Se trata de un modelo Mixture-of-Experts de 552 000 millones de parámetros que conserva el 100 % de los expertos enrutados (384/384 por capa, 40 capas, sin poda) y se distribuye en 38 ficheros que suman 313,434 GiB (118,873 GiB de backbone en GPU y 194,561 GiB de tablas Engram en Q8_0).

El problema que resuelve es el despliegue de un MoE fronterizo en hardware con memoria muy limitada: el backbone de 1 bit cabe en dos H100 de 80 GB con paralelismo de pipeline, en un nodo DGX Spark más una RTX 5090, o incluso en CPU ARM64 con instrucciones NEON SDOT (AWS Graviton 5). Con su plantilla de chat actualizada para tool calling en paralelo, modo de razonamiento y ventana de contexto de 1M tokens, está pensado para servir agentes de código y razonamiento científico en entornos locales de alta capacidad.

Es relevante ahora porque el autor reporta datos de rendimiento en vivo sobre hardware real (27,3–28,7 tok/s en 2× H100, 49,8 tok/s en Graviton 5, TTFT en frío de 15,38 s desde NVMe con io_uring) y porque existe una variante posterior con menor degradación de precisión (MixedV3-Hadamard, KLD 0,0884 frente a 0,4603 en PTQ1_0 uniforme), lo que convierte a este repositorio en una alternativa de alto rendimiento frente a opciones de mayor fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base DeepSeek-V4.1-Flash), 40 capas, 384 expertos enrutados por capa, tablas Engram auxiliares |
| Parametros totales | 552 000 millones (552B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1 000 000 tokens (1M, según la model card del base) |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bpw) en TYPE_LB2_BIN (ggml type 150, ALB2 v3) para expertos MoE; Q8_0 para tablas Engram |
| Idiomas soportados | en, zh |
| Licencia | ORRL-1.0 (etiquetada como "other"; el base es MIT) |
| Formato de pesos | GGUF v3 (28 shards partidos en Stage 0, Stage 1 y tablas Engram Q8_0) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del DeepSeek-V4.1-Flash-1214 de DeepSeek-AI, un Mixture-of-Experts de 552B con 40 capas (L0–L39) y 384 expertos enrutados por capa en las proyecciones ffn_gate_exps, ffn_up_exps y ffn_down_exps. Aitherium aplica cuantización ternaria PTQ1_0 (1,75 bits por peso) dentro de un formato propietario TYPE_LB2_BIN (ALB2 v3), con precisión protegida en tensores concretos y tablas Engram en Q8_0 de 194,561 GiB. No se poda ningún experto: se conservan los 384/384 por capa. El layout de 96 085 tensores es idéntico al de la release 1017, de modo que funciona como sustitución directa de pesos en el runtime awzeal-core.

No hay detalles públicos sobre el entrenamiento del modelo base en la información disponible (número de tokens, composición del dataset, RLHF o DPO). Sí se documentan las mejoras que DeepSeek-AI atribuye a la revisión 1214 frente a 1017, orientadas a código agéntico, ciencia y matemáticas con tool calling en paralelo (Terminal-Bench 4.1: 61,1 frente a 39,2; Terminal-Bench Science 0.1: 46,5 frente a 11,3; SWE-sweep: 13,1 frente a 4,9; OSWorld V2.1: 83,3 frente a 74,9; THU-ResearchMath: 65,7 frente a 42,7). La plantilla de chat jinja de 1214 se parchea en los metadatos del header GGUF v3 y se procesa con gguf-jinja2. El runtime soporta además decodificación especulativa (dspark) y paralelismo de pipeline.

## Capacidades

- Generación de texto en inglés y chino; el resto de idiomas no está declarado.
- Razonamiento de múltiples pasos con modo de pensamiento y esfuerzo de razonamiento numérico configurable vía plantilla de chat.
- Tool calling y function calling en paralelo, con mensajes de sistema intercalados en mitad de la conversación.
- Flujos agénticos: la documentación del base cita mejoras en Terminal-Bench, SWE-sweep y OSWorld.
- Razonamiento matemático y científico (THU-ResearchMath en las cifras del fabricante).
- Contexto largo de hasta 1M tokens, con `max_tokens` recomendado de al menos 256K; el autor reporta recuperación tipo needle en contexto largo.
- Memoria auxiliar Engram en Q8_0 con una sobrecarga declarada de latencia del 1,5–2,0 %.

## Casos de uso

- Agentes de código en local: el modelo conserva los 384 expertos por capa y soporta tool calling en paralelo, por lo que puede ejecutarse en un bucle de edición y ejecución de comandos sin depender de la nube; encaja en pipelines con `awzeal-core` sobre 2× H100.
- Automatización de terminal y tareas de sistema operativo: las cifras del fabricante en Terminal-Bench y OSWorld orientan su uso como agente de escritorio o de línea de comandos controlado por un orquestador.
- Organización y síntesis de documentación técnica de 1M de tokens: la ventana de contexto completa permite cargar repositorios o normativas enteras y responder con citas cruzadas, útil para búsqueda interna.
- Razonamiento científico asistido: la mejora declarada en THU-ResearchMath lo hace apto para revisión de derivaciones matemáticas y verificación de pasos intermedios.
- Servicio de inferencia en CPU ARM64: los 49,8 tok/s reportados en un Graviton 5 permiten ofrecer un endpoint privado en instancias de nube ARM sin GPU, con el slab de 64 GB en NVMe y io_uring.
- Despliegue de escritorio en dos nodos: los 118,9 GiB de backbone caben entre un DGX Spark y una RTX 5090, de modo que puede servir como asistente personal de larga duración en un entorno de laboratorio.
- Evaluación de compresión ternaria: el repositorio incluye manifiestos por etapa y ficheros de checksums SHA-256, lo que lo convierte en una referencia reproducible para medir KLD y top-1 de esquemas de 1 bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la información disponible. El autor sí aporta métricas de calidad de la cuantización (KLD 0,4603 para el PTQ1_0 uniforme, frente a 0,0884 y 88,28 % de top-1 de su variante MixedV3-Hadamard) y cifras del modelo base atribuidas a DeepSeek-AI:

| Benchmark | Modelo base 1214 | Base 1017 |
|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 |
| SWE-sweep | 13,1 | 4,9 |
| OSWorld V2.1 | 83,3 | 74,9 |
| THU-ResearchMath | 65,7 | 42,7 |

Métricas de rendimiento del cuantizado, reportadas por el autor con awzeal-core:

| Escenario | Resultado |
|---|---|
| 2× H100 80GB SXM5, decodificación corta | 27,26–28,69 tok/s |
| 2× H100 80GB, contexto de 2 811 tokens | 19,84 tok/s |
| TTFT en frío desde NVMe, slab de 64 GB, io_uring | 15,38 s de mediana |
| AWS Graviton 5, media sock, batch 1 | 49,80 tok/s |
| Pruebas de calidad y recuperación en contexto largo | 6/6 |

## Requisitos de hardware

- Espacio en disco: 336,5 GB de repositorio; 313,434 GiB efectivos descomprimidos (118,873 GiB de backbone más 194,561 GiB de tablas Engram Q8_0).
- VRAM estimada: el backbone de 1 bit cabe en 2× H100 de 80 GB con paralelismo de pipeline; el autor describe un reparto en dos nodos (DGX Spark más RTX 5090) y una carga en disco con memoria del sistema limitada (MemoryMax=48G).
- GPU recomendadas: NVIDIA H100 80GB SXM5 (validado), RTX 5090 (validado en configuración de dos nodos con DGX Spark). No cabe en una GPU de consumo única.
- CPU: soporte ARM64 NEON SDOT con 64 GB de RAM y slab en NVMe; validado en AWS Graviton 5 de 96 núcleos.
- Despliegue: awzeal-core (runtime propio del autor, CUDA y ARM64); los GGUF usan un tipo proprietary (ggml 150) que exige ese runtime, no llama.cpp genérico ni Ollama.
- Latencia y throughput: 27,26–28,69 tok/s en 2× H100, 19,84 tok/s a 2 811 tokens de contexto, 49,80 tok/s en Graviton 5 y 15,38 s de TTFT en frío.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Rendimiento | Notas |
|---|---|---|---|---|---|---|
| AitherApex-552B-1214-PTQ1_0-Full384 | 552B MoE | 1M | GGUF, PTQ1_0 1,75 bpw | ORRL-1.0 | 27–29 tok/s en 2× H100 | 118,9 GiB de backbone, mayor throughput |
| AitherApex-552B-1214-MixedV3-Hadamard | 552B MoE | 1M | GGUF, mixta PTQ2_A32 + Hadamard | ORRL-1.0 | KLD 0,0884, 88,28 % top-1 | 249,43 GB en disco, mayor fidelidad |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 35B MoE | no disponible | GGUF PTQ1_0 | ORRL-1.0 | no disponible | Punto de entrada en 12–32 GB de VRAM |
| DeepSeek-V4.1-Flash-1214 (base) | 552B MoE | 1M | safetensors | MIT | cifras del fabricante | No cuantizado; tamaño y hardware muy superiores |

No hay datos disponibles de competición directa de otro fabricante (Unsloth UD-IQ1_M aparece citado con KLD 0,1093 y TTFT de 29,56 s, pero no se detalla su modelo).

## Limitaciones y advertencias

- Cuantización ternaria de 1,75 bpw: el autor reporta una degradación de KLD de 0,4603 en el PTQ1_0 uniforme, muy superior a las alternativas mixtas; debe validarse la calidad en cada tarea.
- Licencia ORRL-1.0 con condiciones no detalladas en la información disponible; el base se distribuye con licencia MIT, pero las condiciones de uso comercial del derivado deben revisarse en el fichero LICENSE.
- Idiomas declarados solo en inglés y chino; no hay garantía de calidad en castellano.
- El tipo GGUF 150 (TYPE_LB2_BIN) es propietario: requiere awzeal-core y excluye el uso directo con llama.cpp, Ollama o TGI.
- Plantilla de chat dependiente de gguf-jinja2 en el runtime; otros clientes pueden no interpretar correctamente el modo de pensamiento o el esfuerzo de razonamiento.
- Es una release del 14 de diciembre, con 0 descargas y 0 me gusta en el momento de la consulta; el autor recomienda la variante MixedV3-Hadamard para máxima precisión y el 35B para GPU única.
- Riesgo de alucinación sin evaluar: no hay benchmarks públicos independientes del cuantizado, y las métricas de calidad proceden del propio autor.
- Enfoque de memoria: las tablas Engram Q8_0 de 194,561 GiB pueden dominar el coste de almacenamiento y la cargan desde disco en muchos perfiles.
- El nombre de la carpeta y el README usan terminología propia (ALB2, slab, slab de 64 GB, dspark) cuya documentación externa es limitada.

## Enlaces

- Repositorio principal: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Plantilla de chat del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/chat_template.jinja
- Variante de mayor precisión: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Modelo para GPU única: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Release anterior 1017: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Runtime awzeal-core: https://github.com/Aitherium/awzeal-core
- Commit CUDA e043591: https://github.com/Aitherium/awzeal-core/commit/e043591
- Commit ARM64 a6502bf: https://github.com/Aitherium/awzeal-core/commit/a6502bf

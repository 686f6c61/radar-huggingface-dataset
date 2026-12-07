# j4n4/Lynx-E4B-CyberAgent

## Resumen

Lynx-E4B-CyberAgent es un ajuste fino (fine-tuning) del modelo Gemma-4-E4B-it de Google, especializado en ciberseguridad y en el uso autónomo de herramientas (tool calling). Lo desarrolla el autor independiente j4n4 y forma parte de una familia de modelos CyberAgent que abarca desde 12B hasta 35B de parámetros. El modelo parte de la variante "abliterated" de Huihui, lo que elimina los mecanismos de rechazo de contenido, y se orienta a tareas de red team, blue team, pentesting y auditoría de seguridad.

El modelo base Gemma-4-E4B-it emplea Per-Layer Embeddings y cuenta con 8.000 millones de parámetros totales con aproximadamente 4.500 millones efectivos, 42 capas y una ventana de contexto nativa de 128K tokens. El ajuste se realizó mediante LoRA en BF16 sobre unos 70 millones de tokens de entrenamiento, con un conjunto de datos curado que combina preguntas y respuestas de ciberseguridad, llamadas a funciones y trayectorias de agentes exitosas.

Su relevancia actual radica en que está diseñado para ejecutarse en hardware de gama consumer (portátiles de 16 GB, Apple Silicon, GPUs de 16 a 24 GB) manteniendo una tasa de acierto del 100% en el protocolo nativo de tool calling de Gemma-4 y una tasa de rechazo del 0% en las pruebas realizadas por el autor. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Per-Layer Embeddings (base Gemma-4-E4B-it) |
| Parametros totales | 7.996.156.490 (~8,0B) |
| Parametros activos | ~4,5B efectivos (Per-Layer Embeddings) |
| Longitud de contexto | 128K tokens nativos |
| Tipos de cuantizacion | BF16; MLX OptiQ mixta 8/16-bit y 6/8/16-bit (variantes oficiales del autor) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers BF16); variantes MLX en repos separados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma-4-E4B-it: un transformer decoder-only de 42 capas con Per-Layer Embeddings, que reduce el coste computacional efectivo a unos 4,5B de parámetros activos frente a los 8B totales. El ajuste se aplicó sobre la variante abliterated de Huihui, que elimina las direcciones de activación asociadas al rechazo de contenido. El entrenamiento consistió en un LoRA completo en BF16 (r=16, alpha=16, dropout 0, sin cuantización de 4 bits), fusionado después sin pérdida en BF16 de 16 bits.

El conjunto de datos, de unos 70 millones de tokens, combina Vyber07/cyber-security (98.980 muestras de Q&A ofensivo/defensivo, análisis de CVE y exploits, auditoría de código), NousResearch/hermes-function-calling-v1 (8.260 muestras convertidas al protocolo nativo de tool calling de Gemma-4) y cx-cmu/agent_trajectories (334 trayectorias exitosas de swebench, terminalbench y mcpbench, filtradas por recompensa). Se eliminaron duplicados, rechazos automáticos y trayectorias fallidas, y todo se re-renderizó con la plantilla de chat nativa de Gemma-4 E4B con el modo de pensamiento desactivado. El entrenamiento cubrió una época completa (8.560 pasos empaquetados, longitud máxima de 8.192 tokens, LR coseno de 3e-5 con 5% de warmup, adamw_8bit), con una VRAM pico de 19,16 GiB en una A100 de 40 GB y una pérdida de validación estrictamente decreciente hasta 0,9379 al final de la época.

## Capacidades

- Generación de texto y razonamiento especializado en ciberseguridad: análisis de CVE y exploits, auditoría de código, detección blue team.
- Tool calling nativo con el esquema de Gemma-4 (etiquetas tool_call): 100% de acierto (8/8) en las pruebas del autor, incluido encadenamiento de herramientas multi-turno.
- Funciones de seguridad evaluadas: run_nmap, query_cve, read_source_file, check_ioc (IP y dominio) y execute_shell.
- Comportamiento agéntico: soporte de trayectorias multi-paso para tareas tipo swebench, terminalbench y mcpbench.
- Capacidad de imagen a texto (image-text-to-text) heredada del modelo base multimodal.
- Modo de pensamiento desactivable (enable_thinking=False), con el que se obtienen las métricas publicadas.
- Sin rechazos de contenido (0/6 en las pruebas del autor), orientado a escenarios de red team.
- Multilingüe limitado: la model card solo declara inglés.

## Casos de uso

- Pentesting asistido: el modelo puede encadenar llamadas a run_nmap y query_cve para reconocimiento y correlación de vulnerabilidades en un flujo agéntico, gracias a su precisión del 100% en tool calling nativo.
- Auditoría de código de seguridad: con read_source_file puede revisar ficheros de un repositorio en busca de patrones inseguros y proponer correcciones, apoyándose en el corpus de auditoría de su entrenamiento.
- Triaje de IOC: mediante check_ioc (IP y dominio) puede clasificar indicadores de compromiso dentro de pipelines de detección blue team.
- Automatización de respuesta a incidentes: con execute_shell integrado en un orquestador, el modelo puede ejecutar comandos de diagnóstico en entornos controlados y encadenar pasos multi-turno.
- Formación y simulación de red team: al no presentar rechazos, sirve para generar escenarios de ataque, explicaciones de exploits y material de concienciación en entornos de laboratorio aislados.
- Despliegue en portátil de 16 GB: las variantes MLX OptiQ-6bit (10,69 GB, 48,35 tok/s en M1 Max) permiten usar el modelo como asistente de seguridad local sin conexión.
- Integración en pipelines CI/CD: con vLLM o SGLang sobre GPUs de 16-24 GB, puede actuar como revisor automático de cambios que detecte riesgos de seguridad antes del merge.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en Apple M1 Max de 64 GB con mlx-lm 0.32.2, modo de pensamiento desactivado y decodificación greedy (temp=0,0):

| Variante | Tamano en disco | Velocidad de generacion | RAM pico | Rechazos | Auditoria de seguridad | Tool calling nativo |
|---|---|---|---|---|---|---|
| MLX-bf16 | 13,93 GiB | 29,21 tok/s | 15,03 GB | 0/6 | 5/6 (83,3%) | 8/8 (100%) |
| MLX-OptiQ-8bit | 11,76 GiB | 43,44 tok/s | 11,81 GB | 0/6 | 4/6 (66,7%) | 8/8 (100%) |
| MLX-OptiQ-6bit | 10,69 GiB | 48,35 tok/s | 10,69 GB | 0/6 | 5/6 (83,3%) | 8/8 (100%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de auditoria y tool calling son evaluaciones internas del autor sobre conjuntos reducidos (6 y 8 pruebas), por lo que deben interpretarse con cautela.

## Requisitos de hardware

- Inferencia en BF16 (repo principal Transformers): unos 15 GB de pesos, recomendable GPU de 16-24 GB (RTX 4090, A10, L4) o vLLM/SGLang en A100/H100 para mayor concurrencia.
- Variante MLX-bf16: 13,93 GiB en disco, 15,03 GB de RAM pico; Apple Silicon de 24-32 GB o mas.
- Variante MLX-OptiQ-8bit: 11,81 GB de RAM pico; Apple Silicon de 16-24 GB.
- Variante MLX-OptiQ-6bit: 10,69 GB de RAM pico; cabe en un MacBook Air/Pro de 16 GB.
- GPU consumer: si cabe en RTX 4090 (24 GB) en BF16 y en GPUs de 16 GB con cuantizacion; el autor no publica cifras para CUDA.
- Despliegue: Transformers, vLLM, SGLang y mlx-lm; llama.cpp/Ollama no estan documentados por el autor.
- Rendimiento medido: 29,21-48,35 tok/s de generacion y 444-506 tok/s de prompt en M1 Max, segun variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formatos |
|---|---|---|---|---|---|
| Lynx-E4B-CyberAgent | ~8,0B (4,5B efectivos) | 128K | Ciberseguridad y tool calling, sin rechazos | Apache 2.0 | safetensors, MLX |
| Onyx-12B-CyberAgent (mismo autor) | 12B denso | no disponible | Ciberseguridad y tool calling | no disponible | no disponible |
| Nyx-27B-CyberAgent (mismo autor) | 27,4B denso | no disponible | Ciberseguridad y tool calling | no disponible | no disponible |
| Vex-35B-A3B-CyberAgent (mismo autor) | 35,1B MoE | no disponible | Ciberseguridad y tool calling | no disponible | no disponible |

La comparativa se limita a la familia del mismo autor, ya que no se dispone de datos de benchmarks frente a alternativas externas. Lynx es la variante mas ligera y rapida de la familia, pensada para hardware de 16 GB, a costa de menor capacidad que sus hermanos mayores.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration: no presenta rechazos ante contenido peligroso, lo que lo hace inadecuado para despliegues sin supervisión ni para entornos donde se requieran salvaguardas de seguridad.
- Riesgo elevado de uso indebido: puede generar instrucciones de ataque, exploits o comandos ofensivos; debe restringirse a laboratorios aislados y con autorización.
- Solo declara soporte de inglés; el rendimiento en castellano no está evaluado.
- Las métricas de tool calling y auditoría provienen de conjuntos de prueba muy reducidos (8 y 6 casos) del propio autor; no hay validación independiente.
- Riesgo de alucinación en CVE, versiones de software y comandos: verificar siempre las salidas antes de ejecutarlas en producción.
- El corpus de entrenamiento incluye datos de seguridad ofensiva; pueden persistir sesgos y errores factuales de esas fuentes.
- Aunque la licencia es Apache 2.0, el uso comercial en contextos de seguridad ofensiva puede incumplir normativas locales; revisar el marco legal aplicable.
- El formato MLX solo funciona en Apple Silicon; para CUDA se requiere el repo Transformers o conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent
- Variante MLX BF16: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-bf16
- Variante MLX OptiQ-8bit: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-8bit
- Variante MLX OptiQ-6bit: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-E4B-it-abliterated
- Hermano 12B: https://huggingface.co/j4n4/Onyx-12B-CyberAgent
- Hermano 27B: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Hermano 35B MoE: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- Dataset de ciberseguridad: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset de trayectorias de agentes: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1

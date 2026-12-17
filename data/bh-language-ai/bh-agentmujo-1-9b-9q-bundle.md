# BH-Language-AI/bh-agentmujo-1-9b-9q-bundle

## Resumen

BH-AgentMujo-1-9B-9Q-Bundle es un repositorio de archivos GGUF publicado por BH-Language-AI (equipo GAMA), derivado del modelo base Qwen/Qwen3.5-9B. Se trata de un ajuste fino orientado a agentes y function calling en bosnio (código de idioma `bs`), con cuantización Q8_0 generada mediante llama.cpp. El repositorio funciona como archivo histórico de 15 builds del modelo de 9B (gold01–gold08, v0.1–v0.6 y dpo01), con un total aproximado de 143 GB según la model card, aunque el tamaño declarado del repo en Hugging Face es de 85,7 GB.

El modelo resuelve un problema concreto: disponer de un modelo pequeño (9B) capaz de seguir instrucciones de agente, invocar herramientas con argumentos estructurados y operar en bosnio, un idioma con escasa cobertura en modelos generalistas. La build marcada como release v1.0 es `model-gold06-Q8_0.gguf`, que según la model card obtiene 0,70 en la puerta de tool calling y 0,846 en la de argumentos sobre AgentMujo-Bench v0.5 (48 casos, prompt por defecto).

Es relevante porque demuestra que un ajuste fino específico de idioma y tarea sobre un modelo de 9B puede alcanzar un formato de tool calling estable sin especificación de formato en el prompt. No obstante, el propio autor indica que este repo está archivado y recomienda usar el repositorio canónico `bh-agentmujo-1-9b` para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-9B; hidden 4096, 32 capas, vocabulario 248320) |
| Parametros totales | 9B (según nomenclatura del modelo; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); ~9,5 GB por archivo |
| Idiomas soportados | Bosnio (`bs`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py --no-mtp` de llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revisión `c20223623`), un transformer decoder-only con dimensión oculta de 4096, 32 capas y vocabulario de 248.320 tokens. Sobre esa base se aplicó una cadena de ajuste fino documentada en la model card: primero LoRA de rango 16 (jt01–jt05, con mezcla v0.35) y después LoRA de rango 64 (r6401–r6406), seguida de las iteraciones gold01–gold06. La cuantización final se realizó con llama.cpp usando `--no-mtp` y Q8_0, produciendo archivos de aproximadamente 9,5 GB cada uno. El framework de entrenamiento es `agentmujo-training`, publicado en GitHub por el mismo equipo.

La model card menciona una rama DPO (`model-q8-9b-dpo01.gguf`) y una traza SFT (gold01–gold05), pero no detalla el número de tokens de entrenamiento ni la composición del dataset. Tampoco se documenta el uso de RLHF. La innovación principal no es arquitectónica sino de datos y formato: el ajuste con SFT denso en dialecto consiguió que el formato de tool calling funcione incluso con el prompt de producción por defecto, sin especificación de formato explícita. El autor señala que el perfil de razonamiento (etiquetas think) no forma parte de la release.

## Capacidades

- Generación de texto conversacional en bosnio.
- Function calling y tool calling con argumentos estructurados; la build gold06 obtiene 0,70 en la puerta de tool y 0,846 en la de argumentos según AgentMujo-Bench v0.5.
- Comportamiento de agente con política de "comprobar antes de preguntar" en lugar de actuar a ciegas, según la model card.
- Soporte de conversaciones multi-turno mediante plantilla de chat (`apply_chat_template`).
- Compatibilidad con endpoints estándar de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito en la release.

## Casos de uso

- Automatización de atención al cliente en bosnio: el modelo puede gestionar conversaciones multi-turno e invocar herramientas para consultar pedidos o stock, como muestra el ejemplo de la model card ("Provjeri zalihu artikla XHD211 i reci cijenu").
- Agentes de consulta de inventario y precios: la puerta de argumentos de 0,846 indica que el modelo genera parámetros de herramienta utilizables en llamadas reales a APIs internas.
- Integración en pipelines de agentes con frameworks compatibles con GGUF: al ser un archivo Q8_0 de ~9,5 GB, puede servirse con llama.cpp u Ollama y conectarse a orquestadores de function calling.
- Asistentes de back-office para pymes bosnias: tareas de consulta, clasificación y respuesta en idioma local donde los modelos generalistas tienen cobertura débil.
- Prototipado de agentes con presupuesto de hardware reducido: el tamaño de 9B en Q8 permite ejecución en una sola GPU consumer de gama alta o en CPU con llama.cpp.
- Evaluación de políticas de agente: el comportamiento "check-then-ask" documentado lo hace adecuado para escenarios donde se prefiere confirmar antes de ejecutar acciones con efectos secundarios.
- Investigación en ajuste fino multilingüe de bajo recurso: la cadena de LoRA r16 → r64 → SFT gold documentada sirve como referencia reproducible para otros idiomas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de AgentMujo-Bench v0.5 (48 casos, prompt por defecto, margen ±2,08 pp):

| Archivo | Gate (tool / args) | Notas |
|---|---|---|
| `model-gold06-Q8_0.gguf` (release v1.0) | 0,70 / 0,846 | loop tool 0,833; strict 0,75; task 0,979 |
| `model-q8-gold05.gguf` | 0,667 / 0,808 | archivado |
| `model-q8-gold04.gguf` | mejor antes de gold06 | archivado |
| `model-q8-gold03.gguf` | 0,50 / 0,50 | regresión de sesgo de listado |
| `model-q8-gold02.gguf` | 0,633 / 0,731 | archivado |
| `model-q8-gold01.gguf` | 0,60 / 0,654 | primer formato por defecto |
| `model-q8-gold07/gold08.gguf` | sin números de gate | experimental |
| `model-q8-v0.1`–`v0.6`, `model-q8-9b-dpo01.gguf` | traza antigua | experimental |

La model card también cita un benchmark de GUI grounding de la línea computer-use del equipo: ScreenSpot-Pro 1.355/1.581 = 85,71 % (DOI 10.5281/zenodo.24732632), aunque no queda claro que corresponda a este modelo de 9B concreto. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10–12 GB en Q8_0 (archivo de ~9,5 GB más overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para ejecución cómoda con contexto amplio; A100/H100 solo si se sirven varias instancias.
- Cabe en GPU consumer de gama alta (RTX 4090, 3090, 4080 de 16 GB con contexto reducido). En GPUs de 8 GB no cabe en Q8 sin offload.
- Opciones de despliegue: llama.cpp (`llama serve`), Ollama (`ollama run hf.co/BH-Language-AI/bh-agentmujo-1-9b` según la model card), y cualquier runtime compatible con GGUF. La model card muestra también carga con `transformers` aunque el repo contiene GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B-9Q-Bundle | 9B | No disponible | Agentes y function calling en bosnio | Apache-2.0 | Archivado (usar repo canónico) |
| BH-AgentMujo-1-9B (canónico) | 9B | No disponible | Igual, versión de producción | Apache-2.0 | Activo |
| BH-AgentMujo-1-4B-8Q | 4B | No disponible | Misma familia, menor tamaño | Apache-2.0 | Disponible |
| BH-AgentMujo-1-2B | 2B | No disponible | Misma familia, menor tamaño | Apache-2.0 | Disponible |
| Qwen/Qwen3.5-9B | 9B | No disponible | Modelo base generalista | Apache-2.0 | Disponible |

La comparación con modelos de otros equipos especializados en bosnio o en function calling no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Repositorio archivado: la model card indica explícitamente que no se actualiza y que la versión canónica es `bh-agentmujo-1-9b`; las correcciones posteriores (por ejemplo, el tokenizer del 2026-12-05) pueden no estar presentes aquí.
- Rendimiento sin herramienta ("no-tool") de 0,25–0,50 en gold06 según la model card; el autor indica que la capa de política debe filtrar el exceso de llamadas.
- Comportamiento "check-then-ask" en lugar de acción directa: puede no ser adecuado para flujos que requieran autonomía total.
- El perfil de razonamiento (etiquetas think) no forma parte de la release.
- Cobertura lingüística limitada al bosnio; no se documenta rendimiento en otros idiomas.
- Riesgo de alucinación en argumentos de herramienta no evaluado fuera de AgentMujo-Bench; el conjunto de evaluación es pequeño (48 casos, ±2,08 pp).
- Los espejos en GitCode, AtomGit y CSDN no se actualizan según la model card; verificar siempre el repo de Hugging Face.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los archivos derivados deben conservar avisos de atribución.
- El tamaño del repo (85,7 GB declarado frente a ~143 GB mencionados en la model card) sugiere que la descarga completa del bundle es pesada; para despliegue conviene descargar solo `model-gold06-Q8_0.gguf`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Repositorio canónico de producción: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Organización: https://huggingface.co/BH-Language-AI
- Código y entrenamiento: https://github.com/gamai-io/bh-language-ai
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Notas de evidencia y verificación: https://gamai.io
- Benchmark GUI grounding (DOI): https://doi.org/10.5281/zenodo.24732632
- Repositorio del benchmark cua: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (DOI): https://doi.org/10.5281/zenodo.24732646
- Modelo base relacionado: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Variantes de la familia: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q, https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b, https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b, https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q

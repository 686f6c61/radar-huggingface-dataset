# BH-Language-AI/bh-agentmujo-1-9b-9q-bundle

## Resumen

BH-AgentMujo-1-9B-9Q-Bundle es un repositorio de archivo publicado por BH-Language-AI (equipo GAMA / Kolektiv d.o.o.) que agrupa las 15 compilaciones GGUF en cuantización Q8_0 del modelo BH-AgentMujo-1-9B, un ajuste fino orientado a agentes y function calling sobre Qwen/Qwen3.5-9B. El modelo está especializado en bosnio (`bs`) y su propósito declarado es ejecutar tareas de agente con llamadas a herramientas en ese idioma, no la generación de texto generalista. Este repositorio concreto no es la versión recomendada para despliegue: la model card indica explícitamente que la build de producción (`model-q8.gguf`, equivalente a gold06) vive en el repositorio `bh-agentmujo-1-9b`.

El modelo base Qwen3.5-9B aporta una arquitectura transformer con 8.953.803.264 parámetros reales (según safetensors), dimensión oculta 4096, 32 capas y un vocabulario de 248.320 tokens. El ajuste se realizó mediante una cadena de iteraciones SFT (r16 jt01–jt05, r64 r6401–r6406 y las series gold01–gold06) más una variante DPO, con cuantización posterior a GGUF Q8_0 mediante llama.cpp, generando ficheros de aproximadamente 9,5 GB cada uno.

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo de ajuste fino para agentes en una lengua de bajos recursos como el bosnio, con una traza de evaluación propia (AgentMujo-Bench v0.5, 48 casos) que documenta qué build funciona y cuál no. La build gold06 alcanza 0,70 en la puerta de selección de herramienta y 0,846 en argumentos, con 0,979 en finalización de tarea. Es material de referencia para quien investigue agentes multilingües de nicho, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-9B); dimensión oculta 4096, 32 capas |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); el repositorio contiene únicamente builds Q8 |
| Idiomas soportados | bosnio (`bs`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (15 ficheros, ~143 GB en total, ~9,5 GB por fichero); el repositorio incluye también pesos en safetensors según metadatos |
| Vocabulario | 248.320 tokens |
| Modelo base | Qwen/Qwen3.5-9B (commit `c20223623`) |
| Pipeline | text-generation |
| Descargas | 24.181 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B: un transformer decoder-only con 32 capas, dimensión oculta 4096 y vocabulario de 248.320 tokens. Sobre esa base, BH-Language-AI aplicó una cadena de ajuste supervisado (SFT) documentada en la model card: primero una fase con rango LoRA 16 (jt01–jt05, mezcla v0.35), después una fase con rango 64 (r6401–r6406) y finalmente las iteraciones gold01 a gold06, además de una variante DPO (dpo01). El entrenamiento se centró en datos densos en dialecto bosnio y en el formato de llamada a herramientas, no en conocimiento general.

La model card reconoce que el SFT con datos densos en dialecto "tocó techo" y que el formato de tool calling funciona incluso bajo el prompt de producción por defecto, sin especificación de formato. La cuantización se realizó con `convert_hf_to_gguf.py --no-mtp` y tipo `Q8_0` de llama.cpp. El framework de entrenamiento es `agentmujo-training`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles de RLHF más allá de la existencia de la variante DPO.

## Capacidades

- Generación de texto conversacional en bosnio, con formato de chat multi-turno.
- Function calling / tool calling: selección de herramienta y generación de argumentos estructurados, evaluados en AgentMujo-Bench v0.5.
- Ejecución de tareas de agente de varios pasos con finalización de tarea medida (0,979 en gold06).
- Comportamiento "check-then-ask": el modelo tiende a verificar antes de actuar en lugar de ejecutar a ciegas, lo que la model card describe como intencional.
- Capacidad multilingüe limitada al bosnio según la etiqueta de idioma; no se documentan otras lenguas.
- No se documenta soporte de visión, audio, modo de razonamiento extendido ni decodificación especulativa en la información disponible. La model card indica que el perfil de razonamiento (etiquetas think) no forma parte de la release.

## Casos de uso

- Automatización de atención al cliente en bosnio: el modelo puede gestionar conversaciones multi-turno y decidir cuándo invocar una herramienta de consulta (por ejemplo, stock o precios), como muestra el ejemplo de la model card ("Provjeri zalihu artikla XHD211 i reci cijenu").
- Agentes de consulta a sistemas internos: con una tasa de acierto de herramienta de 0,70 y de argumentos de 0,846 en su benchmark propio, es adecuado para flujos donde una capa de política externa valide la acción antes de ejecutarla.
- Prototipado de asistentes para el mercado bosnio: al ser un ajuste específico de idioma sobre una base Apache-2.0, sirve para validar producto en `bs` sin depender de modelos multilingües grandes.
- Investigación en agentes de bajos recursos lingüísticos: la traza completa de builds (gold01–gold08, v0.1–v0.6, dpo01) permite reproducir el efecto de cada iteración de SFT sobre el rendimiento de tool calling.
- Enrutamiento de herramientas con validación previa: su sesgo "check-then-ask" encaja en pipelines donde se prefiere una llamada de verificación antes de una acción irreversible (pagos, reservas, modificaciones de inventario).
- Despliegue local con llama.cpp u Ollama en entornos con requisitos de soberanía de datos: al ser GGUF Q8_0 de ~9,5 GB, puede ejecutarse en hardware de gama alta de consumo sin servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card para AgentMujo-Bench v0.5 (48 casos, prompt por defecto). "Puerta" se refiere a la métrica de selección de herramienta / argumentos.

| Build | Puerta herramienta / argumentos | Notas |
|---|---|---|
| `model-q8-gold06.gguf` | 0,70 / 0,846 | Producción (release v1.0, 2026-11-10); loop tool 0,833, strict 0,75, task 0,979 |
| `model-q8-gold05.gguf` | 0,667 / 0,808 | Archivo; SFT cerrado en gold04 |
| `model-q8-gold03.gguf` | 0,50 / 0,50 | Regresión por sesgo de listado; débil |
| `model-q8-gold02.gguf` | 0,633 / 0,731 | Archivo |
| `model-q8-gold01.gguf` | 0,60 / 0,654 | Primer formato por defecto |
| `model-q8-gold07/gold08.gguf` | sin cifras de puerta | Experimental |
| `v0.1`–`v0.6`, `dpo01` | traza antigua | Experimental |

Limitación declarada de gold06: sin herramienta, la puntuación cae a 0,25–0,50 (la capa de política externa corrige el exceso). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card menciona además un benchmark de GUI grounding (`cua`, ScreenSpot-Pro 1.355/1.581 = 85,71 %) asociado a su línea de computer-use, no necesariamente a esta build.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9,5 GB por fichero Q8_0 más overhead de contexto; en la práctica, 11–13 GB de VRAM para ventanas de contexto moderadas.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 3090 (24 GB), A10G (24 GB), L4 (24 GB); A100/H100 no son necesarias para Q8_0 de 9B, pero sobran para lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); en 8 GB requeriría cuantizaciones menores no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (`llama serve`), Ollama (`ollama run hf.co/BH-Language-AI/bh-agentmujo-1-9b`), y transformers con `device_map="auto"`; también compatible con endpoints según la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B-9Q-Bundle | ~8,95 B | no disponible | Apache-2.0 | Agentes y tool calling en bosnio | GGUF Q8, 15 builds |
| BH-AgentMujo-1-4B-8Q | ~4 B (no confirmado) | no disponible | no disponible | Agentes en bosnio, menor tamaño | GGUF Q8 |
| BH-AgentMujo-1-2B | ~2 B (no confirmado) | no disponible | no disponible | Agentes en bosnio, mínimo | no disponible |
| Qwen/Qwen3.5-9B (base) | ~8,95 B | no disponible | Apache-2.0 | Propósito general multilingüe | safetensors, ecosistema amplio |

La comparación con modelos de la misma categoría fuera de la familia BH-Language-AI no está disponible en la información proporcionada. Los modelos de la propia familia (4B y 2B) son las alternativas naturales si el presupuesto de VRAM es menor.

## Limitaciones y advertencias

- Este repositorio es un archivo histórico, no la versión de producción; la model card recomienda usar `bh-agentmujo-1-9b` para despliegue.
- Rendimiento sin herramienta bajo: 0,25–0,50 en la métrica de no-tool, lo que exige una capa de política externa para evitar acciones no deseadas.
- Idioma limitado al bosnio; no se documenta calidad en otros idiomas ni en castellano.
- Sesgo de listado documentado en builds anteriores (gold03), lo que sugiere sensibilidad al formato del prompt.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo está entrenado para verificar antes de actuar, pero no se publican tasas de error factual.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B impone sus propias condiciones que deben verificarse en su model card.
- El repositorio ocupa 85,7 GB y contiene 15 ficheros; descargar solo el build deseado para evitar consumo innecesario de almacenamiento.
- No se documentan la longitud de contexto ni el rendimiento en tareas de razonamiento general, matemáticas o código.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Repositorio de producción: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida bosnio: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Variante 4B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Variante 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Variante 9B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Organización: https://huggingface.co/BH-Language-AI
- Código y entrenamiento: https://github.com/gamai-io/bh-language-ai
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark GUI grounding: https://github.com/gamai-io/cua
- DOI benchmark `cua`: https://doi.org/10.5281/zenodo.24732632
- DOI evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
- Notas de verificación: https://gamai.io

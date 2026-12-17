# BH-Language-AI/bs-qwen35-9b-agent-nonthink-q8-bundle

## Resumen

BH-AgentMujo-1-9B-9Q-Bundle es un repositorio de cuantizaciones GGUF Q8_0 derivadas de Qwen/Qwen3.5-9B (Apache-2.0) y afinadas por el equipo GAMA / BH-Language-AI para tareas de agentes y function calling en bosnio. El repositorio funciona como archivo histórico de las 15 compilaciones Q8 del modelo de 9B (gold01–gold08, v0.1–v0.6 y dpo01), con un total aproximado de 143 GB. La compilación de referencia es `model-gold06-Q8_0.gguf`, marcada como release v1.0 el 10 de noviembre de 2026.

El modelo resuelve la necesidad de un agente conversacional en bosnio capaz de invocar herramientas con argumentos estructurados de forma fiable, incluso sin una especificación explícita de formato en el prompt. Según la model card, la release v1.0 obtiene 0.70 de acierto en selección de herramienta y 0.846 en argumentos sobre AgentMujo-Bench v0.5 (48 casos, margen de ±2,08 pp), con 0.979 en cumplimiento de tarea. El perfil "nonthink" indica que la release no incluye el modo de razonamiento extendido.

Es relevante ahora porque cubre un nicho poco atendido (agentes en bosnio con tool calling verificable) y porque el autor publica trazas de evaluación por compilación, algo infrecuente en modelos de este tamaño. No obstante, el propio autor desaconseja su uso en producción y remite al repositorio canónico `bh-agentmujo-1-9b`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-9B: hidden 4096, 32 capas, vocabulario 248320) |
| Parametros totales | 9B (según el nombre del modelo y la model card; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py --no-mtp` de llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (commit `c20223623`), un transformer decoder-only de 9B parámetros con dimensión oculta de 4096, 32 capas y vocabulario de 248320 tokens. Sobre esa base se aplicó un ajuste supervisado (SFT) en dos fases: primero con LoRA de rango 16 (jt01–jt05, mezcla v0.35) y después con LoRA de rango 64 (r6401–r6406), seguido de las iteraciones gold01–gold06 que culminan en la release v1.0. Existe además una rama DPO (`model-q8-9b-dpo01.gguf`) marcada como experimental. El framework de entrenamiento es `agentmujo-training`, publicado en GitHub por el autor.

La cuantización se realizó con llama.cpp en formato Q8_0, con un tamaño aproximado de 9,5 GB por archivo. La model card señala que el SFT con alta densidad de dialecto alcanzó su techo y que el formato de llamada a herramientas funciona incluso bajo el prompt de producción por defecto. No se detalla el número de tokens de entrenamiento ni la composición del dataset. Tampoco se describe ninguna innovación arquitectónica propia: las mejoras proceden del ajuste fino, no de cambios estructurales.

## Capacidades

- Generación de texto conversacional en bosnio con plantilla de chat.
- Function calling y tool calling con argumentos estructurados; el formato se mantiene sin especificación explícita de formato en el prompt.
- Comportamiento de agente orientado a tareas de múltiples pasos, con detección de bucles de herramienta (0.833 en el benchmark del autor).
- Política de "comprobar y preguntar" en lugar de actuar a ciegas, según la model card.
- Modo nonthink: la release v1.0 no incluye el perfil de razonamiento extendido (etiquetas think).
- Capacidad sin herramienta limitada: 0.25–0.50 en el benchmark del autor, compensada por una capa de política.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Atención al cliente en bosnio: el modelo gestiona conversaciones multi-turno con plantilla de chat y puede consultar herramientas (stock, precios, pedidos) antes de responder, gracias a su entrenamiento específico en function calling.
- Automatización de back-office con tool calling: integrado en un orquestador que expone APIs internas como herramientas, el modelo selecciona la función correcta (0.70 de acierto en el benchmark del autor) y genera argumentos válidos (0.846), lo que reduce la necesidad de validación manual.
- Agentes de consulta de inventario y precios: el ejemplo de la model card ("Provjeri zalihu artikla XHD211 i reci cijenu") ilustra un flujo de comprobación de stock seguido de respuesta, adecuado para comercio electrónico regional.
- Asistentes de flujo de trabajo con verificación previa: su política de comprobar antes de actuar lo hace apto para entornos donde una acción errónea tiene coste, siempre que se añada una capa de política que filtre las llamadas.
- Despliegue local en estaciones de trabajo: al ser un GGUF Q8_0 de unos 9,5 GB, puede ejecutarse con llama.cpp u Ollama en hardware de consumo con suficiente VRAM o RAM, sin depender de la nube.
- Investigación en agentes para lenguas eslavas del sur: sirve como punto de partida reproducible (código de entrenamiento y trazas de evaluación publicadas) para estudiar SFT con LoRA en tareas de tool calling en idiomas de bajos recursos.
- Evaluación de formatos de llamada a herramientas: el archivo conserva 15 compilaciones con métricas por iteración, lo que permite analizar la evolución del formato y las regresiones (por ejemplo, la regresión de sesgo de listado en gold03).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (AgentMujo-Bench v0.5, 48 casos, prompt por defecto, margen de ±2,08 pp):

| Compilacion | Gate herramienta | Gate argumentos | Notas |
|---|---|---|---|
| model-gold06-Q8_0.gguf (v1.0) | 0.70 | 0.846 | loop tool 0.833, strict 0.75, task 0.979 |
| model-q8-gold05.gguf | 0.667 | 0.808 | archivada |
| model-q8-gold04.gguf | No disponible | No disponible | mejor antes de gold06 |
| model-q8-gold03.gguf | 0.50 | 0.50 | regresión de sesgo de listado |
| model-q8-gold02.gguf | 0.633 | 0.731 | archivada |
| model-q8-gold01.gguf | 0.60 | 0.654 | primer formato por defecto |

Limitación declarada de gold06: sin herramienta, 0.25–0.50. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible. El autor cita además un benchmark de GUI grounding (ScreenSpot-Pro, 1.355/1.581 = 85,71 %) asociado a su línea de computer use, no a este modelo de 9B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,5 GB de pesos en Q8_0, más overhead de contexto y KV cache; el total práctico depende de la longitud de contexto, que no está documentada.
- GPU recomendadas: cualquier GPU con 12 GB o más de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) para ejecución completa en GPU; A100 y H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o superiores con cuantización Q8_0; con menos VRAM puede ejecutarse parcialmente en CPU mediante offload.
- Opciones de despliegue: llama.cpp (`llama serve`), Ollama (`ollama run hf.co/BH-Language-AI/bh-agentmujo-1-9b` para el repo canónico) y Transformers con `device_map="auto"` para los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B-9Q-Bundle (este) | 9B | No disponible | Agente y tool calling en bosnio, Q8_0 GGUF | Apache-2.0 | Hugging Face (archivo histórico) |
| BH-AgentMujo-1-9B (canónico) | 9B | No disponible | Misma línea, versión de producción | Apache-2.0 | Hugging Face |
| BH-AgentMujo-1-4B / 1-2B | 4B / 2B | No disponible | Misma línea en tamaños menores | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | No disponible | Modelo generalista multilingüe | Apache-2.0 | Hugging Face |

El autor recomienda el repositorio canónico `bh-agentmujo-1-9b` frente a este archivo. No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Repositorio archivado: la model card indica explícitamente que no se actualiza y que la versión oficial es `bh-agentmujo-1-9b`; las correcciones posteriores (por ejemplo, el tokenizer del 5 de diciembre de 2026) pueden no estar reflejadas.
- Rendimiento sin herramienta bajo (0.25–0.50): requiere una capa de política externa para evitar respuestas fuera de formato o acciones incorrectas.
- Riesgo de alucinación en llamadas a herramientas: el acierto de selección de herramienta es 0.70, por lo que aproximadamente un 30 % de los casos puede requerir validación o reintento.
- Sesgos conocidos: la model card documenta una regresión de sesgo de listado en la compilación gold03; no se detallan otros sesgos.
- Cobertura lingüística limitada al bosnio; el comportamiento en otros idiomas no está evaluado.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías y recomienda no usar este archivo en producción.
- Los espejos en GitCode, AtomGit y CSDN pueden estar desactualizados; solo la copia de Hugging Face es la fuente oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-q8-bundle
- Repositorio canónico de producción: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida citado: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Código de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Organización: https://huggingface.co/BH-Language-AI
- Notas de verificación: https://gamai.io
- Benchmark GUI grounding (línea computer use): https://github.com/gamai-io/cua · DOI 10.5281/zenodo.24732632
- Evidencia de acciones firmadas: DOI 10.5281/zenodo.24732646
- Variantes relacionadas: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q · https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b · https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b · https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q

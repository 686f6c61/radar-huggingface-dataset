# HyperionGrayAI/cybermodels-memory-safety

## Resumen

HyperionGrayAI/cybermodels-memory-safety (v0.4) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, desarrollado por Hyperion Gray. Está especializado en seguridad defensiva y conocimiento técnico de memoria segura en C, C++ y Rust: detección de vulnerabilidades, idioms seguros, sanitizers y endurecimiento de compiladores en programación de sistemas.

El adaptador se ha entrenado con una técnica denominada por el autor GPUless native averaged MeZO + pTPU VNNI, con adaptación rank-4 dispersa sobre lm_head y sin fugas de pasajes entre los conjuntos de entrenamiento y de evaluación. El alcance declarado es estrictamente defensivo y de ingeniería de sistemas.

Es relevante porque propone un flujo de especialización de bajo coste (sin GPU, con adaptadores pequeños) para dominios técnicos sensibles, y publica artefactos reproducibles: pesos del adaptador, configuración, un índice SQLite FTS5 de referencia offline, resultados de evaluación retenida y metadatos de procedencia (release.json). El repositorio es muy reciente (creado el 21 de diciembre de 2026) y tiene 28 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; rank-4 disperso en lm_head (según la model card) |
| Parámetros totales | No disponible (el repositorio ocupa 0.0 GB; el adaptador es de tamaño reducido, sin cifra exacta) |
| Parámetros activos | No disponible (el modelo base es de tipo Coder; no se especifica si es MoE) |
| Longitud de contexto | No disponible (depende de la del modelo base Qwen/Qwen3-Coder-Next) |
| Tipos de cuantización | No disponible (no se publican versiones cuantizadas; el artefacto es un adaptador safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (PEFT) que se aplica sobre el modelo base Qwen/Qwen3-Coder-Next. Según la model card, el entrenamiento se realizó con la técnica GPUless native averaged MeZO junto con pTPU VNNI, con una adaptación rank-4 dispersa sobre lm_head. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; el autor menciona que no existe fuga de pasajes entre los splits de entrenamiento y evaluación.

El adaptador se acompaña de un índice SQLite FTS5 de referencia offline (references.sqlite) pensado para recuperación de pasajes en tiempo de inferencia. No se describe en la información disponible si el modelo base emplea arquitectura transformer densa o híbrida, ni el número de capas, cabezas o dimensión oculta.

## Capacidades

- Generación de texto en dominio de seguridad defensiva y programación de sistemas.
- Detección y análisis de vulnerabilidades relacionadas con la memoria en C, C++ y Rust.
- Recomendación de idioms seguros de programación.
- Conocimiento sobre sanitizers (por ejemplo, AddressSanitizer, MemorySanitizer, ThreadSanitizer) y endurecimiento de compiladores.
- Soporte de recuperación aumentada con el índice FTS5 incluido (modo test-rag).
- Capacidad de responder en modo cerrado sin recuperación (test-closed).
- Tool calling y function calling: no disponible explícitamente en la información (dependerá del modelo base).
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Visión o audio: no disponible.

## Casos de uso

- Revisión de código en C y C++ en pipelines de integración continua: el adaptador puede señalizar patrones típicos de vulnerabilidad de memoria (desbordamientos, uso tras liberación) y sugerir alternativas seguras, aprovechando su especialización en seguridad defensiva.
- Auditoría de crates de Rust: puede ayudar a identificar bloques `unsafe` y a justificar o refactorizar código hacia idioms seguros, con el respaldo del índice FTS5 para citar referencias offline.
- Asistencia a desarrolladores en formación: explica el uso correcto de sanitizers y de flags de endurecimiento del compilador en un contexto formativo, en inglés y con fuentes indexadas localmente.
- Documentación interna y guías de seguridad: generación de notas técnicas sobre buenas prácticas de memoria, reutilizando el índice de referencia sin conexión externa.
- Triaje de hallazgos de analizadores estáticos: el modelo puede apoyar la clasificación y priorización de alertas, con el condicionante de que el resultado debe ser validado por un analista humano.
- Entornos con requisitos de privacidad y desconexión: el entrenamiento "GPUless" y el índice SQLite offline delatan un diseño orientado a despliegues sin acceso a servicios externos, útil en entornos restringidos.
- Evaluación comparativa de respuestas: la publicación de eval/scores.json permite reproducir las métricas de held-out y medir el efecto del adaptador frente al base en el propio entorno del equipo.

## Benchmarks y rendimiento

Resultados de evaluación retenida publicados por el autor (sin fuga de pasajes entre entrenamiento y test):

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (test-closed) | 251 | 48.21% | 50.60% | 3.716 | 3.565 |
| Con recuperación FTS5 (test-rag) | 647 | 74.96% | 76.35% | 1.785 | 1.719 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es pequeño (el repositorio ocupa 0.0 GB); su huella de memoria añadida es mínima respecto al modelo base.
- VRAM estimada para inferencia: no disponible; depende del modelo base Qwen/Qwen3-Coder-Next y de su cuantización. No se publican cifras ni tamaños de checkpoints base.
- GPU recomendadas: no disponibles. El autor enfatiza que el entrenamiento se hizo sin GPU ("GPUless"), pero no se indica el hardware recomendado para inferencia.
- Cabe en GPU consumer: no se especifica; el requisito real lo marca el modelo base.
- Opciones de despliegue: el artefacto es PEFT (adapter_model.safetensors + adapter_config.json), por lo que las integraciones habituales son bibliotecas PEFT/transformers. No se proporcionan pesos GGUF ni cuantizaciones listas para llama.cpp, Ollama o TGI.
- Índice de referencia offline en SQLite FTS5 (references.sqlite) para el modo de recuperación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

En la información disponible no hay modelos comparables evaluados con los mismos criterios ni con datos de entrada comunes. Se indica, por tanto:

| Modelo | Params | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-memory-safety | No disponible (adaptador LoRA) | No disponible | Held-out Top-1 50.60% cerrado / 76.35% con RAG | Apache 2.0 | Hugging Face, PEFT |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ámbito restringido: el propio autor declara que el alcance es estrictamente defensivo y de ingeniería de sistemas; no está pensado para seguridad ofensiva ni tareas generales.
- Idioma: la etiqueta de idioma es únicamente inglés (en); no hay datos de rendimiento en castellano.
- Alucinación: no se reporta una evaluación específica de veracidad; el NLL con recuperación (1.719) indica mejor afinidad que en modo cerrado (3.565), lo que sugiere que la calidad depende en gran medida del índice de referencia.
- Rendimiento absoluto modesto: las cifras Top-1 (50.60% y 76.35%) son bajas para sistemas de producción críticos, por lo que se recomienda uso asistido con validación humana.
- Los resultados son autoinformados por el autor; no se encontraron evaluaciones independientes en la información disponible.
- Requisitos reales de hardware dependen del modelo base; no se publican cuantizaciones, lo que puede complicar despliegues fuera de GPUs con suficiente memoria.
- No hay versión GGUF ni integración documentada con llama.cpp, Ollama o TGI; la integración disponible es vía PEFT.
- Licencia Apache 2.0 en el adaptador, pero conviene verificarla en el modelo base Qwen/Qwen3-Coder-Next antes de uso comercial y revisar la procedencia de los datos del índice y del dataset cybermodels-team / v0.4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-memory-safety
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Página del autor: https://huggingface.co/HyperionGrayAI

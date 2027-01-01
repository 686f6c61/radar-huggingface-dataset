# BH-Language-AI/gama-9b-chat-cont

## Resumen

GAMA-9B Chat (cont) es un modelo de lenguaje de tipo chat, entrenado desde cero por BH-Language-AI, orientado a las lenguas bosnia, croata y serbia (BCS) junto con el inglés. Se distribuye como un módulo de código personalizado (`BsLlmForCausalLM`) con `trust_remote_code=True`, sin una clase nativa de transformers que lo cubra por defecto.

El modelo emplea una arquitectura transformer causal con RoPE, 136 capas y un ancho oculto de 2304, con 65 536 tokens de vocabulario y una ventana máxima de contexto de 1024 tokens. El repositorio pesa 17,9 GB en precisión bf16 y los pesos suman aproximadamente 9 000 millones de parámetros. Su relevancia reside en ser uno de los pocos checkpoints públicos entrenados desde cero para BCS con licencia Apache-2.0, lo que permite su adaptación y uso comercial sin restricciones adicionales.

La model card reporta resultados medidos sobre un conjunto interno de 360 tareas con decodificación greedy: 222/360 (61,7% en métrica micro y 63,1% macro). El modelo destaca en formato de chat, rechazo y grounding, pero tiene un rendimiento muy bajo en conocimiento factual abierto (5,7%), por lo que el propio autor recomienda complementarlo con RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con clase personalizada `BsLlmForCausalLM`; 136 capas, hidden 2304, 18 cabezas de atención, RoPE |
| Parametros totales | ~9,0B |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (máximo) |
| Tipos de cuantizacion | bf16 en el repo; no hay GGUF publicado |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de transformers); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 136 capas con dimensión oculta de 2304 y 18 cabezas de atención, con codificación posicional rotacional (RoPE) y un vocabulario de 65 536 tokens. Se construye con una clase propia (`BsLlmForCausalLM`) incluida en el repositorio, lo que exige cargarlo con `trust_remote_code=True`; no usa una arquitectura estándar de la librería.

El autor indica que fue entrenado desde cero (etiqueta `from-scratch`) para BCS y que este checkpoint es el mejor general de la familia de 9B. No se proporcionan detalles en la información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO u otra alineación. Tampoco se documentan innovaciones técnicas concretas (atención lineal, decodificación especulativa u otras) más allá del diseño descrito: RoPE, bf16 y una ventana máxima de 1024 tokens.

## Capacidades

- Generación de texto en bosnio, croata, serbio e inglés, con modo chat y formato conversacional.
- Rechazo de peticiones fuera de alcance: la model card reporta 100% en la dimensión REFUSE, la mejor del conjunto evaluado.
- Capacidad de seguir instrucciones de copia y transformación (`COPY 91,7%`, `IDENT 75,0%`).
- Diacríticos del BCS (`DIACR 79,2%`), relevante para tareas de texto normalizado en las lenguas del ámbito.
- Grounding de tipo fecha, número y definición: 87,2%, 81,0% y 100% respectivamente.
- Tool calling limitado (`TOOL 40%` en el rubric interno).
- Tareas de negocio (`BIZ 75%`) y listado (`LIST 38,3%`).
- No se documenta modo razonamiento extendido, visión, audio ni capacidades multimodales.

## Casos de uso

- Asistente conversacional en bosnio, croata y serbio: el modelo se ha diseñado y evaluado específicamente para estas lenguas, con un rechazo fiable (100% en REFUSE) que ayuda a contener respuestas fuera de dominio en despliegues orientados a usuario final.
- Sistemas de generación aumentada por recuperación (RAG): dado su muy bajo rendimiento en conocimiento factual abierto (FACT 5,7%), resulta adecuado como generador sobre contexto recuperado, donde el grounding medido es alto (87,2% en fechas, 100% en definiciones).
- Normalización y manipulación de texto BCS: las métricas de copia (91,7%) e identidad (75,0%) y la gestión de diacríticos (79,2%) lo hacen útil en procesado de formularios, transcripciones y documentos administrativos.
- Enrutamiento y atención al cliente de bajo nivel: el rechazo consistente y el 75% en BIZ permiten construir flujos de triaje conversacional con un modelo de 9B local, con licencia Apache-2.0 para uso comercial.
- Soporte de tareas ligeras con herramientas: aunque TOOL solo alcanza un 40%, puede usarse en pipelines donde el modelo invoque un conjunto acotado de funciones predefinidas con validación posterior.
- Proyectos de investigación en modelos de lenguas poco representadas: al ser un entrenamiento desde cero con pesos públicos y licencia permisiva, sirve como base para fair-safety o adaptaciones ligeras (LoRA) sobre subdominios como legal o periodístico en BCS.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre un conjunto de held-out interno de 360 tareas con decodificación greedy. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Dimension evaluada | Puntuación |
|---|---:|
| Overall (micro) | 222/360 = 61,7% |
| Overall (macro) | 63,1% |
| LIST | 38,3% |
| IDENT | 75,0% |
| REFUSE | 100% |
| DIACR | 79,2% |
| COPY | 91,7% |
| TOOL | 40% |
| BIZ | 75% |
| FACT | 5,7% |
| Grounded — fecha | 87,2% |
| Grounded — número | 81,0% |
| Grounded — definición | 100% |

Advertencia del autor: los resultados corresponden únicamente a su conjunto interno de 360 tareas, no a benchmarks públicos estándar.

## Requisitos de hardware

- Inferencia en bf16: el repositorio completo ocupa 17,9 GB; con pesos bf16 (~18 GB) y activaciones, se requieren aproximadamente 20-24 GB de VRAM para una ventana de 1024 tokens.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para el checkpoint bf16. En consumer GPU, el bf16 completo es ajustado; solo cabe reduciendo la precisión, si bien no se ha publicado una versión GGUF del autor.
- Opciones de despliegue: transformers con `trust_remote_code=True` (forma oficial); vLLM, TGI, llama.cpp y Ollama no están confirmados para esta arquitectura personalizada, ya que dependen de la integración de la clase `BsLlmForCausalLM` fuera del repositorio.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad.

## Comparativa con modelos similares

No se han proporcionado en la información disponible modelos comparables de la misma categoría (transformer causal de 9B entrenado desde cero para BCS). Como referencia cualitativa para lenguas eslavas meridionales o modelos multilingües europeos de tamaño similar, no se dispone de puntuaciones directas comparables con el rubric interno de 360 tareas del autor.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GAMA-9B Chat (cont) | ~9,0B | 1024 | Apache-2.0 | Hugging Face (BH-Language-AI) |
| Alternativas equivalentes BCS | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Código personalizado: la carga requiere `trust_remote_code=True`; los entornos gestionados estrictos (por ejemplo, de seguridad o multiinquilino) pueden rechazar esta opción, y el mantenimiento de la clase fuera del repo del autor no está garantizado.
- Contexto muy corto: 1024 tokens impiden usos con documentos largos o sesiones extensas sin truncado agresivo.
- Conocimiento factual abierto muy bajo (FACT 5,7%): conlleva un riesgo alto de alucinación en preguntas de conocimiento general; es obligatorio usar RAG o bases de conocimiento externas.
- Tool calling limitado (40%): la invocación de funciones puede fallar con frecuencia; conviene validar la salida y, si es posible, restringir el conjunto de herramientas.
- Evaluación exclusivamente interna: los resultados del rubric de 360 tareas no son comparables con MMLU, HumanEval, GSM8K ni con suites públicas; la reputación del modelo fuera de su dominio evaluado es desconocida.
- Idiomas: cobertura limitada a bs, hr, sr y en; no se documenta un rendimiento en otras lenguas europeas ni asiáticas.
- Sesgos: no se han publicado análisis de sesgos ni evaluaciones de toxicidad; no se puede asumir seguridad frente a respuestas sesgadas o dañinas.
- Licencia Apache-2.0: permisiva y compatible con uso comercial; no obstante, la ausencia de cartas de datos y de detalles de entrenamiento limita la trazabilidad ante auditorías de cumplimiento.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/gama-9b-chat-cont
- Repositorio de código: https://github.com/gamai-io/gama-models
- La búsqueda web solo devolvió un resultado no relacionado (BHnet, banco tunecino): https://bhnet.bhbank.tn/ . No es material del modelo.

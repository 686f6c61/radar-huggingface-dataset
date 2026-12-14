# aaroncaozj/qwen3_5_9b_mvtoken_libero

## Resumen

qwen3_5_9b_mvtoken_libero es un adaptador LoRA (PEFT) construido sobre el modelo base Qwen/Qwen3.5-9B y especializado en robótica de manipulación mediante un enfoque vision-language-action (VLA). Lo desarrolla el usuario aaroncaozj y se publica en Hugging Face bajo licencia MIT, aunque con acceso restringido que requiere aceptar condiciones en la plataforma. El adaptador transforma el modelo de lenguaje en un generador de acciones discretas para tareas de manipulación, entrenado sobre un dataset tokenizado derivado de LIBERO (aaroncaozj/libero_show-harness_tokenized).

El problema que aborda es la conversión de instrucciones en lenguaje natural e información visual en secuencias de acciones ejecutables por un robot, unificando percepción, razonamiento y control en un único modelo autorregresivo. Frente a políticas de robótica específicas por tarea, este enfoque aprovecha el conocimiento previo y las capacidades de razonamiento del LLM base, lo que permite generalizar mejor y reutilizar infraestructura de inferencia estándar.

Es relevante ahora porque representa la tendencia de adaptar modelos de lenguaje grandes a dominios de control mediante ajuste eficiente de parámetros (LoRA), reduciendo el coste de entrenamiento y manteniendo el checkpoint base intacto. El repositorio ocupa 0,7 GB, coherente con un adaptador de bajo rango sobre un modelo de 9B parámetros. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-9B) con adaptador LoRA para acciones discretas |
| Parámetros totales | 9B en el modelo base; el adaptador LoRA no especifica su recuento (no disponible) |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parámetros. La especialización se orienta a vision-language-action: el modelo recibe observaciones (presumiblemente visuales) y una instrucción, y emite acciones discretas tokenizadas para un manipulador robótico. La tokenización de acciones en "motion tokens" (mvtoken) permite tratar el control como una tarea de generación de secuencias, reutilizando el mecanismo autorregresivo del LLM.

El entrenamiento se realizó sobre el dataset aaroncaozj/libero_show-harness_tokenized, una versión tokenizada del benchmark LIBERO de manipulación. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla si el adaptador congela todas las capas del base o si incluye módulos adicionales de proyección visual. La innovación principal es el uso de acciones discretas tokenizadas dentro del espacio de vocabulario del LLM, lo que simplifica la integración con pipelines de inferencia estándar.

## Capacidades

- Generación de acciones robóticas discretas para tareas de manipulación a partir de instrucciones e información visual.
- Razonamiento de instrucciones en lenguaje natural y su traducción a secuencias de control.
- Aprovechamiento del conocimiento del LLM base Qwen3.5-9B para comprensión semántica de las órdenes.
- Especialización en el benchmark LIBERO, con tareas de manipulación de objetos en entornos simulados.
- Formato de adaptador PEFT compatible con la librería peft y con el ecosistema Hugging Face.
- Capacidades multilingües: no disponibles (no confirmadas para el adaptador).
- Tool calling, agentes multi-paso, visión general, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en manipulación robótica: el adaptador permite reproducir y extender experimentos sobre LIBERO sin reentrenar un VLA desde cero, gracias a que el checkpoint base permanece intacto y solo se carga el LoRA.
- Prototipado de políticas VLA: integración en pipelines de simulación (MuJoCo, robosuite) para evaluar la generación de acciones discretas en tareas de pick-and-place y apilamiento.
- Fine-tuning incremental: al ser un adaptador PEFT, se puede entrenar sobre nuevos datasets de manipulación manteniendo el modelo base congelado, reduciendo requisitos de memoria.
- Evaluación comparativa de tokenización de acciones: sirve como referencia para estudiar el impacto de representar acciones como tokens discretos frente a regresiones continuas.
- Despliegue en entornos de investigación con GPU de gama alta: el adaptador se carga junto al base en un servidor con A100 o H100 para experimentos de inferencia con instrucciones en lenguaje natural.
- Base para sistemas de control asistido: combinado con el LLM base, puede emplearse en estudios de razonamiento de instrucciones complejas antes de la ejecución motora.
- Docencia y divulgación: ejemplo práctico de cómo adaptar un LLM a robótica mediante LoRA y datasets tokenizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,7 GB; el modelo base Qwen3.5-9B requiere aproximadamente 18 GB en FP16 y unos 5-6 GB en cuantización de 4 bits, aunque la cuantización del adaptador no está documentada.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) puede alojar el base en FP16 ajustadamente o en cuantización de 8/4 bits.
- GPU de consumo: sí es viable en RTX 4090 y potencialmente en RTX 3090 (24 GB) con cuantización; en GPUs de 16 GB requeriría cuantización agresiva, no confirmada para el adaptador.
- Opciones de despliegue: vLLM o TGI para el base con el adaptador cargado vía PEFT; llama.cpp u Ollama solo si se convierte el modelo fusionado a GGUF, no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3_5_9b_mvtoken_libero | 9B (base) + LoRA | no disponible | VLA con acciones discretas sobre LIBERO | MIT | Gated en HF |
| OpenVLA | 7B | no disponible | VLA con acciones discretas | no disponible en esta ficha | Público |
| RT-2 | no disponible | no disponible | VLA propietario de Google DeepMind | Propietaria | No público |
| Octo | no disponible | no disponible | Política generalista de manipulación | no disponible en esta ficha | Público |

La comparación con OpenVLA, RT-2 y Octo es orientativa por categoría (VLA para manipulación); no se dispone de métricas comparables en la información proporcionada para este adaptador.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad inmediata.
- Especialización estrecha: entrenado sobre LIBERO, su generalización a robots reales o entornos fuera de ese benchmark no está documentada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Idiomas no confirmados: no se especifican los idiomas soportados por el adaptador, aunque hereda los del base.
- Riesgo de alucinación: al ser un LLM autorregresivo, puede generar secuencias de acciones inválidas o inconsistentes con el estado del entorno.
- Sesgos: no documentados; hereda los sesgos del dataset de entrenamiento y del modelo base.
- Licencia MIT: permite uso comercial del adaptador, pero debe verificarse la licencia del modelo base Qwen3.5-9B, que puede imponer condiciones adicionales.
- Sin información sobre cuantización del adaptador ni sobre fusión con el base, lo que complica el despliegue en producción.
- Repositorio con cero descargas y cero likes: no hay validación comunitaria ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/aaroncaozj/qwen3_5_9b_mvtoken_libero
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/aaroncaozj/libero_show-harness_tokenized
- LIBERO (benchmark de manipulación): no disponible en la información proporcionada
- Paper o blog del adaptador: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada

# aarochu/halo-ci-diagnosis-qwen3-4b

## Resumen

Halo CI Diagnosis Qwen3-4B es un ajuste fino del modelo Qwen3-4B-Instruct-2507 orientado a una tarea muy concreta: diagnosticar ejecuciones de integración continua (CI) fallidas. El agente lee los logs de build mediante herramientas, identifica la causa raíz del fallo, cita las líneas del log que la evidencian y declara su nivel de confianza. Lo desarrolla el usuario aarochu y se publica bajo licencia Apache 2.0.

El entrenamiento se realizó con GRPO en línea (framework Halo) sobre 50 de 100 pasos planificados, con una recompensa binaria emitida por un juez LLM (1.0 si la causa y la evidencia son correctas, 0.5 si la causa es correcta pero la evidencia no, 0.1 por una respuesta bien formada). El modelo tiene 4.022.468.096 parámetros en pesos safetensors y un tamaño de repositorio de 16,1 GB.

Su relevancia radica en que un modelo de 4B parámetros iguala o supera en esta tarea especializada a modelos mucho mayores (Qwen3-235B-A22B, GPT-5.4 mini) según los resultados publicados por el autor, lo que lo hace viable en hardware modesto para pipelines de CI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino con GRPO sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados de Qwen3-4B-Instruct-2507, no documentados en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Pipeline | reinforcement-learning |
| Tamano del repositorio | 16,1 GB |
| Descargas / likes | 66 / 2 |
| Fecha de creacion / actualizacion | 2026-12-09 / 2026-12-12 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros, y se ajusta mediante GRPO (Group Relative Policy Optimization) en línea con el framework Halo. La configuración de entrenamiento documentada es: 50 de 100 pasos, learning rate 1e-6, coeficiente KL beta 0,04, 8 generaciones por prompt, hasta 12 turnos de herramienta y semilla 42.

La recompensa proviene de un juez LLM con esquema binario: 1.0 cuando la causa raíz es correcta y la evidencia citada es aceptada, 0.5 cuando la causa es correcta pero la evidencia no, y 0.1 por una respuesta bien formada independientemente de su corrección. Una corrección importante del grader (versión v9) afecta al numerado de líneas de log: versiones anteriores usaban `str.splitlines()`, que se rompe con los retornos de carro de las barras de progreso, haciendo que el juez viera extractos incorrectos. Este modelo se entrenó con el grader corregido; comparado por caso con el mismo run bajo el grader antiguo, el full pass subió del 56 % al 80 % en la primera evaluación (+24 puntos, intervalo [+9, +43], 9 casos mejores y 0 peores). La segunda evaluación dio 69 %, con una media de 75 %.

## Capacidades

- Diagnóstico de fallos de CI a partir de logs de build leídos mediante herramientas.
- Identificación de causa raíz con cita explícita de las líneas de log que la evidencian.
- Declaración de nivel de confianza en la respuesta.
- Uso de herramientas (tool calling) en bucle de hasta 12 turnos durante el entrenamiento.
- Razonamiento multi-paso orientado a agentes sobre logs extensos.
- Formato de salida estructurado y consistente: 0 % de errores de formato y 100 % de evidencias citadas aceptadas en las respuestas evaluadas.
- Capacidades generales heredadas de Qwen3-4B-Instruct-2507 (generación de texto, código, matemáticas, multilingüismo), aunque no se documentan específicamente en la ficha.

## Casos de uso

- Triaje automático de pipelines de CI: el agente lee los logs de un job fallido, identifica la causa raíz y cita las líneas relevantes, permitiendo enrutar el fallo al equipo o al componente correcto sin revisión manual inicial.
- Comentarios automáticos en pull requests: tras un fallo de build, el modelo publica un comentario con la causa, la evidencia y la confianza, acelerando la corrección por parte del desarrollador.
- Clasificación de fallos para métricas de fiabilidad: al devolver causa raíz y confianza, los resultados se pueden agregar para medir tasas de fallo por tipo (dependencias, tests, infraestructura) en cuadros de mando.
- Asistente de depuración en el IDE o en la terminal: integrado como herramienta local, el agente analiza los logs de un build fallido bajo demanda del desarrollador, con la ventaja de ejecutarse en hardware modesto.
- Enrutado de incidencias: la salida estructurada (causa, evidencia, confianza) permite abrir tickets automáticamente en el sistema de seguimiento con la información ya extraída.
- Evaluación de regresiones en infraestructura: comparando diagnósticos entre ejecuciones, se detectan cambios en los patrones de fallo tras actualizaciones de runners o dependencias.
- Base para ajustes adicionales en dominios de logs similares: al ser Apache 2.0 y de 4B parámetros, sirve como punto de partida para GRPO en otros dominios de diagnóstico (logs de seguridad, de bases de datos, etc.).

## Benchmarks y rendimiento

Resultados en 13 casos no vistos, 16 intentos por caso, con intervalos bootstrap del 95 % sobre casos. Un acierto completo exige causa raíz correcta y líneas de log citadas que la evidencien.

| Modelo | Recompensa media | Full pass |
|---|---|---|
| Base Qwen3-4B | 0,391 [0,26-0,53] | 34 % [20-50 %] |
| Este modelo (media de 2 evaluaciones) | 0,801 (0,823; 0,779) | 75 % (80 %; 69 %) |
| GPT-5.4 mini | 0,811 [0,67-0,92] | 74 % [56-87 %] |
| Qwen3-235B-A22B | 0,805 [0,64-0,93] | 78 % [60-92 %] |
| gpt-oss-20b | 0,605 [0,49-0,70] | 59 % [46-69 %] |
| Gemma 4 31B | 0,587 [0,43-0,74] | 56 % [39-73 %] |
| Gemma 4 26B-A4B | 0,561 [0,40-0,71] | 54 % [36-69 %] |

Errores de formato: 0 %. Evidencia citada aceptada: 100 % de las respuestas evaluadas. Comparación por caso frente al mismo run con el grader antiguo: full pass de 56 % a 80 % en la primera evaluación (+24 puntos, [+9, +43], 9 casos mejores, 0 peores).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia por tamaño, un modelo de 4B en bf16 requiere aproximadamente 8-9 GB de VRAM; en cuantización de 4 bits, alrededor de 2,5-3 GB (estimación general, no publicada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabe en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en bf16, y en GPUs con 8 GB o menos en cuantización de 4 bits.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con 8 GB o más en cuantización de 4 bits, y en GPUs de 12-16 GB o más en bf16 (estimación no confirmada por el autor).
- Opciones de despliegue: no documentadas. Al estar en safetensors y basarse en Qwen3, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión), aunque el autor no publica recetas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recompensa media | Full pass | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Halo CI Diagnosis Qwen3-4B | 4B | no disponible | 0,801 | 75 % | Apache 2.0 | Hugging Face |
| Base Qwen3-4B-Instruct-2507 | 4B | no disponible | 0,391 | 34 % | Apache 2.0 | Hugging Face |
| Qwen3-235B-A22B | 235B (22B activos) | no disponible | 0,805 | 78 % | no disponible en la ficha | Hugging Face |
| GPT-5.4 mini | no disponible | no disponible | 0,811 | 74 % | propietaria | API |
| gpt-oss-20b | 20B | no disponible | 0,605 | 59 % | no disponible en la ficha | Hugging Face |

La comparación se limita a la tarea de diagnóstico de CI evaluada por el autor; no se dispone de comparativas en benchmarks generales (MMLU, HumanEval, GSM8K).

## Limitaciones y advertencias

- Especialización estrecha: el ajuste GRPO se orienta exclusivamente al diagnóstico de fallos de CI; el rendimiento en tareas generales no está documentado y podría degradarse respecto al modelo base.
- Evaluación con muestra pequeña: los resultados provienen de 13 casos no vistos, con intervalos de confianza amplios (por ejemplo, 69-80 % de full pass), por lo que la estimación es incierta.
- Dependencia del juez LLM: la recompensa de entrenamiento y la evaluación se basan en un juez automático; sus sesgos y errores no se han caracterizado de forma independiente.
- Riesgo de alucinación en citas: aunque el 100 % de evidencias citadas fueron aceptadas en la evaluación, fuera de la distribución de entrenamiento el modelo puede citar líneas inexistentes o irrelevantes.
- Idiomas y contexto: no documentados; se heredan de Qwen3-4B-Instruct-2507 pero no hay verificación específica tras el ajuste.
- Requisitos de hardware y cuantizaciones no publicados: no hay recetas de despliegue ni pesos cuantizados en el repositorio.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Estado del entrenamiento: se completaron 50 de 100 pasos planificados; el autor indica que esta versión sustituye a la anterior (v7 decomposed, 78 %).

## Enlaces

- Hugging Face: https://huggingface.co/aarochu/halo-ci-diagnosis-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507

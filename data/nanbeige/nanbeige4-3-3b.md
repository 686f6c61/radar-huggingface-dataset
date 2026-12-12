# Nanbeige/Nanbeige4.3-3B

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto orientado a tareas agénticas, desarrollado por Nanbeige LLM Lab. Se construye sobre Nanbeige4.2-3B y emplea una arquitectura de transformer con bucles (Looped Transformer) con aproximadamente 3.000 millones de parámetros no de embedding (4.169.800.704 parámetros totales según los pesos en safetensors). Su propuesta central es ofrecer capacidades de agente de largo horizonte —uso de herramientas, codificación, investigación profunda y trabajo de oficina profesional— en un tamaño que cabe en hardware de consumo.

El modelo se entrena mediante una etapa de destilación on-policy (On-Policy Distillation, OPD) situada entre el ajuste supervisado (SFT) y el aprendizaje por refuerzo (RL), que transfiere capacidades desde el modelo profesor Nanbeige4.3-33B hacia el estudiante de 3B. Según la model card, supera a todas las líneas base de hasta 4B en 41 benchmarks y lidera globalmente frente a modelos de 9B y 15B, además de generalizar entre distintos arneses de agente (CodeBuddy Code, DeepSeek Harness y Claude Code).

Es relevante ahora por su combinación de licencia Apache 2.0, tamaño reducido, soporte de modo sin razonamiento (Non-Thinking) para baja latencia y un enfoque de destilación cross-scale que busca cerrar la brecha de capacidades entre modelos pequeños y grandes en tareas agénticas de múltiples pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con bucles), código personalizado (custom_code) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un Looped Transformer, una variante que reutiliza bloques del transformer en varios ciclos para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. El modelo declara unos 3.000 millones de parámetros no de embedding, sobre un total de 4.169.800.704 parámetros. Se distribuye con código personalizado (custom_code), por lo que requiere confiar en la implementación del autor al cargarlo con transformers.

El entrenamiento parte de Nanbeige4.2-3B y aplica una etapa de destilación on-policy (OPD) entre SFT y RL. La OPD combina dos señales: ventajas densas a nivel de token mediante KL inversa respecto al profesor congelado de 33B (Nanbeige4.3-33B), y pesos de respuesta normalizados por lote obtenidos de una evaluación por pares contra las respuestas de referencia del profesor. La curaduría de datos segmenta trayectorias multi-turno en los límites de turno del asistente, mezcla formatos de contexto con y sin razonamiento (Hybrid-Thinking Mixing) y sobremuestrea casos de recuperación de fallos (errores de herramienta y bucles de repetición) y turnos estructurales críticos (planificación, resumen y finalización). Un juez filtra el conjunto para conservar historiales donde el profesor destaca y el estudiante aún falla. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y resolución de tareas de largo horizonte.
- Codificación y tareas de ingeniería de software (mencionadas en benchmarks como DeepSWE).
- Uso de herramientas y function calling, con soporte para entornos de agente.
- Generalización entre distintos arneses de agente (CodeBuddy Code, DeepSeek Harness, Claude Code).
- Trabajo de oficina profesional y tareas de investigación profunda (deep research).
- Modo de razonamiento conmutables: modo Thinking y modo Non-Thinking (enable_thinking=False) para interacción de baja latencia.
- Capacidades multilingües limitadas a inglés y chino según la model card.

## Casos de uso

- Agentes de codificación en local: el modelo puede integrarse en arneses tipo Claude Code o CodeBuddy Code para tareas de edición y refactorización multi-archivo, aprovechando su entrenamiento específico en trayectorias agénticas y su tamaño reducido para ejecución local.
- Automatización de terminal y operaciones: con soporte de tool calling, puede encadenar comandos y validar resultados en flujos de tipo Terminal-Bench, útil para scripts de administración y CI/CD.
- Investigación profunda asistida: para resumir y sintetizar fuentes en flujos de deep research, con modo Non-Thinking cuando se prioriza latencia sobre profundidad de razonamiento.
- Trabajo de oficina profesional: generación y revisión de documentos, hojas de cálculo y tareas estructuradas de oficina (referenciadas como OfficeQA-Pro v2), adecuado por su equilibrio entre capacidad y coste de inferencia.
- Asistente conversacional multi-turno en inglés o chino: para atención al cliente o soporte interno en entornos donde solo se requieren esos dos idiomas.
- Prototipado rápido en hardware de consumo: al ser un modelo de ~3B no de embedding con licencia Apache 2.0, sirve para experimentar con pipelines agénticos sin depender de GPUs de datacenter.
- Evaluación de arneses de agente: su generalización cross-harness lo hace útil como modelo de referencia para comparar implementaciones de agentes.

## Benchmarks y rendimiento

La model card menciona resultados agregados (supera a todas las líneas base de ≤4B en 41 benchmarks y lidera frente a modelos de 9B y 15B, con primeros puestos en todas las combinaciones benchmark–arnés evaluadas), pero no se han proporcionado los valores numéricos concretos por benchmark en la información disponible.

No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 4.169.800.704 parámetros, en FP16 se requerirían aproximadamente 8,3 GB solo para pesos, y en cuantizaciones de 8 bits o 4 bits el requisito bajaría notablemente (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no especificadas en la información disponible; por tamaño, es apto para GPUs de consumo con suficiente VRAM y para GPUs de datacenter (A100, H100) en despliegues de mayor concurrencia.
- Cabe en GPU de consumo: previsiblemente sí en modelos con VRAM suficiente para la cuantización elegida, aunque el requisito exacto no está confirmado.
- Opciones de despliegue: transformers (librería declarada); existen referencias a Ollama en la organización Nanbeige, aunque no se confirma soporte específico de este modelo. vLLM, llama.cpp o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles; el modo Non-Thinking está diseñado para reducir latencia en flujos locales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B | 4.169.800.704 | no disponible | Apache 2.0 | Modelo agéntico con destilación OPD desde un profesor de 33B |
| Nanbeige4.2-3B | no disponible | no disponible | no disponible | Modelo base del que parte Nanbeige4.3-3B |
| Nanbeige4.3-33B | no disponible | no disponible | no disponible | Profesor de mayor escala usado en la destilación |

No se dispone de datos numéricos de benchmarks ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas específicas.
- Sesgos no documentados en la model card; conviene evaluarlos antes de un despliegue en producción.
- La longitud de contexto no está especificada, lo que dificulta planificar casos de uso con ventanas largas.
- El modelo usa código personalizado (custom_code); su carga con transformers implica ejecutar código del autor, con el riesgo de seguridad asociado.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y las de los datos de entrenamiento, no detalladas.
- El rendimiento declarado por el autor (41 benchmarks, liderazgo frente a modelos de 9B–15B) no se ha verificado de forma independiente en la información disponible.
- El modo Non-Thinking reduce la profundidad de razonamiento; para tareas complejas puede ser preferible el modo Thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Informe técnico (PDF): https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Modelo profesor Nanbeige4.3-33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo base Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Organización en Hugging Face: https://huggingface.co/Nanbeige
- GitHub: https://github.com/Nanbeige/
- ModelScope: https://modelscope.cn/organization/nanbeige
- X (Twitter): https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
- Perfil en Ollama: https://ollama.com/nanbeige

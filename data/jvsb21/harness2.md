# jvsb21/harness2

## Resumen

Harness² es un framework de código abierto para "recursive agent harnessing" en entornos abiertos, desarrollado por el usuario jvsb21. No es un modelo de lenguaje en sí, sino un sistema de orquestación que envuelve a un modelo base (con pesos congelados) para optimizar el harness que lo convierte en agente: prompts, herramientas, memoria, skills, subagentes y plugins. El repositorio de Hugging Face asociado (jvsb21/harness2) no contiene pesos de modelo: su tamaño es de 0,0 GB y no declara pipeline, licencia ni idiomas en los metadatos de la plataforma.

La propuesta técnica conecta dos niveles de recursión: una recursión a nivel de tarea, que refina el harness de ejecución mediante un paso contrastivo Propose–Probe–Compose sin necesidad de feedback con ground truth, y una recursión a nivel de harnessing, que actualiza un "improvement harness" persistente con las lecciones extraídas de cada tarea para guiar refinamientos futuros. El sistema soporta recursión paralela y secuencial, ejecutores OpenCode y Codex, y tres benchmarks profesionales: JobBench, LAB y WorkBuddy-Bench.

Es relevante porque aborda un problema práctico de los agentes LLM: el rendimiento depende críticamente del sistema que rodea al modelo, no solo de los pesos. Harness² demuestra que un único paso de refinamiento mejora a GLM-5 y Gemini 3.5 Flash sobre sus harness base, con ganancias de hasta 11,5 puntos en WorkBuddy-Bench, 4,5 puntos en JobBench y 11,8 puntos porcentuales en la tasa de aprobación parcial de LAB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (framework de orquestación de agentes, no un modelo de pesos) |
| Parametros totales | No disponible (no se distribuyen pesos en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base subyacente) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (según badge de la model card; el metadato de HF indica "no disponible") |
| Formato de pesos | No aplica: el repositorio no contiene pesos (tamaño 0,0 GB) |

## Arquitectura y entrenamiento

Harness² no entrena ni modifica pesos: mantiene los pesos del modelo fijo y optimiza el sistema que lo rodea. Expone ocho componentes editables alrededor del modelo: system prompt, guardrails, memory, tool guidance, subagents, skills, scripts y plugins. Estos componentes controlan la construcción del contexto, la interfaz de herramientas, la delegación y el comportamiento dentro del bucle de herramientas.

La recursión a nivel de tarea opera con un paso contrastivo Propose–Probe–Compose: un editor de harness propone ediciones invariantes y de dominio, se ejecutan sondas candidatas sobre la misma tarea y un compositor combina las ediciones en función de los contrastes de comportamiento entre ejecuciones, sin usar feedback de ground truth. La recursión a nivel de harnessing emplea un reflector de experiencia que actualiza un improvement harness persistente con los harness adoptados y las lecciones respaldadas por evidencia de cada tarea. El presupuesto de recursión a nivel de tarea se controla con el parámetro `--k`, y aumentar dicho presupuesto produce ganancias adicionales según la model card. El sistema requiere Linux, Python 3.12 y uv; para benchmarks con modelo requiere Node.js 20+, Google Cloud CLI y credenciales de Vertex AI.

## Capacidades

- Refinamiento recursivo de harness de agentes en dos niveles (tarea y harnessing) con pesos de modelo congelados.
- Paso contrastivo Propose–Probe–Compose sin feedback de ground truth.
- Recursión paralela y secuencial seleccionable mediante `--mode parallel` o `--mode sequential`.
- Ejecutores OpenCode y Codex.
- Ocho componentes de harness editables: system prompt, guardrails, memory, tool guidance, subagents, skills, scripts y plugins.
- Soporte de tres benchmarks profesionales: JobBench (trabajo profesional), LAB (trabajo legal) y WorkBuddy-Bench (oficina, web y código).
- Demo local con editores deterministas y ejecuciones reales de Python que no requiere credenciales de modelo.
- Evaluación y generación de informes integradas (`harness2-judge`, `harness2-report`) y modo `--dry-run` para previsualizar la selección de tareas sin llamadas al modelo.
- Soporte de acceso web (sección "Web access" en la documentación del proyecto).

## Casos de uso

- Optimización de agentes de trabajo profesional: ejecutar Harness² sobre JobBench para refinar el harness de un modelo como GLM-5 o Gemini 3.5 Flash en tareas de trabajo profesional, aprovechando las ganancias de hasta 4,5 puntos reportadas en ese benchmark.
- Automatización de flujos legales: usar el benchmark LAB (que requiere Pandoc y Poppler) para medir y mejorar la tasa de aprobación parcial de un agente en tareas legales, con ganancias reportadas de hasta 11,8 puntos porcentuales.
- Agentes de oficina, web y código: desplegar WorkBuddy-Bench (requiere Docker) para evaluar y refinar harnesses en tareas combinadas de oficina, navegación web y programación, con ganancias de hasta 11,5 puntos.
- Investigación en meta-aprendizaje de agentes: estudiar el efecto de la recursión a nivel de tarea y de harnessing variando el presupuesto `--k` y comparando modos paralelo y secuencial, sin modificar pesos del modelo.
- Integración en pipelines de evaluación de agentes: usar `harness2-check`, `harness2-judge` y `harness2-report` para evaluar de forma reproducible harnesses sobre subconjuntos de tareas (por ejemplo, `--only-domains antitrust-competition --max-tasks 1`), manteniendo consistentes benchmark, ejecutor, subconjunto, `--k`, modo y semilla.
- Prototipado sin coste de API: ejecutar `harness2-demo --output runs/demo --k 2` con editores deterministas y ejecuciones reales de Python para validar el flujo de recursión antes de incurrir en costes de Vertex AI.
- Orquestación con subagentes y herramientas: aprovechar los componentes de subagents, tool guidance y plugins para delegar trabajo y controlar middleware dentro del bucle de herramientas en agentes de producción.

## Benchmarks y rendimiento

La model card reporta resultados agregados de un único paso de Harness² sobre GLM-5 y Gemini 3.5 Flash, comparados con sus harness base:

| Benchmark | Mejora reportada | Modelos evaluados |
|---|---|---|
| WorkBuddy-Bench | Hasta +11,5 puntos | GLM-5, Gemini 3.5 Flash |
| JobBench | Hasta +4,5 puntos | GLM-5, Gemini 3.5 Flash |
| LAB (tasa de aprobación parcial) | Hasta +11,8 puntos porcentuales | GLM-5, Gemini 3.5 Flash |

No se han publicado en la información disponible resultados desglosados por tarea, por configuración modelo–harness ni por modo de recursión. La model card indica que aumentar el presupuesto de recursión a nivel de tarea (`--k`) produce ganancias adicionales, sin cifras concretas.

## Requisitos de hardware

- VRAM: no disponible. El repositorio no distribuye pesos; el consumo de VRAM depende del modelo base que se conecte (GLM-5, Gemini 3.5 Flash u otros) y de si se invoca vía API o en local.
- GPU recomendadas: no disponible. Los benchmarks con modelo usan Vertex AI (Google Cloud CLI), por lo que la inferencia puede ejecutarse en la infraestructura del proveedor.
- GPU de consumo: no aplica al framework en sí; la demo local (`harness2-demo`) ejecuta Python real con editores deterministas y no requiere GPU ni credenciales de modelo.
- Opciones de despliegue: instalación vía `uv pip install -e '.[render]'` con Python 3.12 en Linux; ejecutores OpenCode y Codex; dependencias adicionales Node.js 20+, Google Cloud CLI, Pandoc y Poppler (LAB) y Docker (WorkBuddy-Bench).
- Latencia y throughput: no disponibles. Los benchmarks con modelo incurren en costes de API y la model card recomienda empezar con una selección pequeña de tareas.

## Comparativa con modelos similares

No disponible. Harness² es un framework de orquestación de agentes, no un modelo de lenguaje, y la información proporcionada no incluye frameworks comparables ni datos de comparación con alternativas.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos ni model card completa verificable en la plataforma: pipeline, licencia e idiomas aparecen como "no disponible" en los metadatos, aunque la model card muestra un badge Apache 2.0. Conviene verificar el archivo LICENSE del repositorio antes de uso comercial.
- Los benchmarks con modelo requieren credenciales de Vertex AI y generan costes de API; la model card recomienda empezar con subconjuntos pequeños de tareas.
- El paso de refinamiento a nivel de tarea funciona sin feedback de ground truth, lo que implica que la calidad del harness refinado depende de los contrastes de comportamiento observados y no de una señal supervisada directa.
- Las ganancias reportadas (hasta 11,5 puntos en WorkBuddy-Bench, 4,5 en JobBench, 11,8 puntos porcentuales en LAB) corresponden a un único paso de Harness² sobre dos modelos concretos (GLM-5 y Gemini 3.5 Flash) en tres benchmarks; no hay datos publicados de generalización a otros modelos o dominios.
- Para juzgar e informar resultados es obligatorio usar el mismo benchmark, ejecutor, subconjunto, `--k`, modo y semilla que en la ejecución de refinamiento; mezclar configuraciones invalida la comparación.
- Requisitos de entorno estrictos: Linux, Python 3.12, uv; Node.js 20+ y Google Cloud CLI para benchmarks con modelo; Pandoc y Poppler para LAB; Docker para WorkBuddy-Bench.
- No hay información sobre sesgos, riesgo de alucinación o cobertura idiomática, ya que dependen del modelo base subyacente y no se documentan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jvsb21/harness2
- Paper (arXiv): https://arxiv.org/pdf/2610.14224
- Website del proyecto: https://harness2.github.io
- Guías de benchmarks: docs/BENCHMARKS.md (en el repositorio)
- Guía de instalación: docs/SETUP.md (en el repositorio)
- Vídeo de introducción: https://github.com/user-attachments/assets/76b10548-b14b-4c8f-9aa5-a93662df4d56

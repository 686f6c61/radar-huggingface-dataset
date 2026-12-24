# jvzhu/corporate-stage-governance-evaluator

## Resumen

Corporate Stage Governance Evaluator es un repositorio de investigación interdisciplinar sobre gobernanza algorítmica responsable en entornos laborales, creado por Vivien Jiaqian Zhu (朱嘉倩). El proyecto examina cómo los agentes de IA pueden identificar, evaluar y responder a desafíos de gobernanza relacionados con la monitorización del puesto de trabajo, la privacidad de datos, la evaluación algorítmica del rendimiento y la rendición de cuentas institucional.

El trabajo se organiza en tres áreas de investigación: minimización de la privacidad laboral, equidad y responsabilidad en KPIs, y triaje responsable de alertas de monitorización. Se apoya en la publicación académica del mismo autor, *The Corporate Stage: Algorithmic Surveillance, Hybrid Visibility and the Paradox of Spectatorship in the Modern Workplace* (IntechOpen, 2026), y se acompaña de un benchmark sintético con tres tareas de evaluación tipo Harbor.

Es relevante ahora porque documenta una agenda de evaluación de agentes en un dominio sensible —la vigilancia laboral— donde la literatura técnica escasa. Conviene señalar que, a fecha de esta ficha, el repositorio es un andamiaje de investigación: no se han publicado pesos entrenados ni ajustados, y el autor no reclama arquitectura, procedimiento de entrenamiento ni capacidad de inferencia alguna.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor declara no reclamar arquitectura específica) |
| Parametros totales | no disponible (sin pesos publicados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no se han publicado pesos) |

## Arquitectura y entrenamiento

No hay información disponible sobre arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni uso de técnicas de alineación como RLHF o DPO. La model card indica explícitamente que el repositorio es un «research scaffold / model development in progress» y que no se han liberado pesos entrenados o ajustados, por lo que no se afirma ninguna arquitectura ni procedimiento de entrenamiento concretos.

El proyecto declara que futuras versiones documentarán arquitectura del modelo, datos de entrenamiento, métodos de evaluación, requisitos de reproducibilidad y limitaciones de rendimiento. El único componente técnico descrito es el benchmark asociado, compuesto por tres tareas sintéticas de evaluación tipo Harbor: Workplace Privacy Minimization, Workplace KPI Fairness Audit y Workplace Alert Triage.

## Capacidades

- No hay capacidades de inferencia declaradas ni verificables: no existe modelo entrenado ni pesos descargables.
- El repositorio define tres áreas de evaluación para agentes: minimización de telemetría laboral sensible, auditoría de equidad en KPIs y clasificación de alertas de monitorización con supervisión humana.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible, al no haber modelo publicado.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Investigación en evaluación de agentes de IA: usar el benchmark sintético de tres tareas tipo Harbor para construir pipelines de evaluación reproducibles sobre gobernanza algorítmica laboral, sin depender de datos reales de empleados.
- Estudio de minimización de datos en telemetría laboral: emplear el escenario de «Workplace Privacy Minimization» como base para diseñar criterios de proporcionalidad en la captura de métricas, validando primero con datos sintéticos antes de cualquier despliegue.
- Auditoría metodológica de sistemas de evaluación de productividad: el escenario de «Workplace KPI Fairness Audit» sirve para contrastar cómo distintos evaluadores tratan la calidad del dato y los estándares de comparación contextual.
- Diseño de flujos de supervisión humana en alertas: el escenario «Workplace Alert Triage» permite prototipar mecanismos de escalado y rendición de cuentas en decisiones consecuentes, con revisión humana obligatoria.
- Docencia y formación en ética de IA: el material y la publicación asociada (IntechOpen, 2026) ofrecen marco conceptual (teoría dramatúrgica, visibilidad disciplinaria, capitalismo de vigilancia) para seminarios técnicos.
- Revisión regulatoria interna: fundamentar políticas de gobernanza de IA en empresas sobre un marco académico citable, usando el benchmark como referencia metodológica y no como instrumento de cumplimiento legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El propio autor indica que las tres tareas del benchmark asociado están pensadas como base para evaluación futura y que todos los escenarios son sintéticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (sin pesos publicados).
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no hay artefactos de inferencia en el repositorio.
- Latencia y throughput estimados: no disponible.

Para trabajar con el benchmark asociado solo se requiere un entorno capaz de ejecutar tareas de evaluación tipo Harbor, sin requisitos de GPU documentados.

## Comparativa con modelos similares

No se identifican modelos comparables en la información disponible: el repositorio no libera pesos y no existe en el material aportado un conjunto de modelos de referencia en el dominio de gobernanza algorítmica laboral.

| Criterio | Corporate Stage Governance Evaluator | Modelos alternativos |
|---|---|---|
| Arquitectura | no disponible | no disponible |
| Parámetros | no disponible | no disponible |
| Longitud de contexto | no disponible | no disponible |
| Rendimiento en benchmarks | no publicado | no disponible |
| Licencia | MIT | no disponible |
| Pesos públicos | no | no disponible |

## Limitaciones y advertencias

- No hay modelo entrenado ni pesos descargables: el repositorio es un andamiaje de investigación, no un artefacto listo para producción.
- Todos los escenarios del benchmark son sintéticos; no representan casos reales ni validan capacidad de generalización.
- El proyecto no es un sistema de evaluación laboral validado ni un instrumento de cumplimiento legal.
- El benchmark no debe usarse para tomar decisiones reales de contratación, promoción, disciplina o despido.
- No hay datos publicados sobre sesgos, tasas de alucinación o cobertura idiomática, al no existir inferencia.
- La supervisión humana y el juicio contextual se declaran esenciales en decisiones consecuentes de gobernanza laboral.
- La licencia MIT permite uso comercial del código, pero debe tenerse en cuenta que el contenido es material de investigación y no una herramienta certificada.
- El dominio aborda vigilancia laboral y privacidad: cualquier aplicación derivada requiere evaluación de impacto y cumplimiento normativo aplicable antes de su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/jvzhu/corporate-stage-governance-evaluator
- Benchmark asociado: https://huggingface.co/datasets/jvzhu/corporate-stage-harbor-benchmark
- Publicación: Zhu, Vivien Jiaqian. *The Corporate Stage: Algorithmic Surveillance, Hybrid Visibility and the Paradox of Spectatorship in the Modern Workplace*. IntechOpen, 2026. https://doi.org/10.5772/intechopen.1018262

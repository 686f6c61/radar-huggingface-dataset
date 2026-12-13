# agk4444/laya-typed-decisions

## Resumen

Laya (fine-tuned on typed-decisions) es un modelo de clasificación y decisión estructurada desarrollado por AGK FIRE INC sobre el modelo base Laya de Convai Innovations. Está ajustado sobre las 1.200 casos de entrenamiento (6.000 decisiones) del benchmark independiente LocalLLaMA/typed-decisions, y se distribuye mediante la librería `transformers` con pesos en safetensors. Con 421.293.830 parámetros y un repositorio de 0,8 GB, se posiciona como un especialista compacto orientado a la toma de decisiones calibrada en entornos de agentes.

El modelo resuelve un problema concreto: evaluar estados de flujo de trabajo (workflow states) y responder a preguntas tipadas en un único forward pass, devolviendo decisiones estructuradas con puntuaciones calibradas. Frente a alternativas generalistas como TypeSafe Jev 1.13.0 (0,727 de accuracy) o ModernBERT-base (0,646), el autor declara 0,789 de accuracy y un Brier score de 0,061, superando incluso el techo de auto-acuerdo del profesor (0,735) del benchmark.

Su relevancia actual radica en la combinación de tres factores: licencia Apache 2.0, despliegue autoalojado sin coste por caso y latencia p50 declarada de 149,6 ms, lo que lo hace atractivo para pipelines de decisión en producción donde la calibración probabilística importa tanto como la precisión. No obstante, conviene señalar que los resultados están declarados por el autor y no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Laya de Convai; pesos en transformers) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,8 GB |
| Pipeline declarado | no disponible (la model card lo evalua como text-classification) |
| Desarrollador | AGK FIRE INC (sobre modelo base de Convai Innovations) |
| Fecha de creacion | 2026-09-21 |
| Ultima actualizacion | 2026-09-24 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Laya más allá de que se carga mediante `transformers` y se distribuye en safetensors. El ajuste fino se realizó sobre las 1.200 casos de entrenamiento del benchmark LocalLLaMA/typed-decisions, que equivalen a 6.000 decisiones. El conjunto de test oficial consta de 400 casos (2.000 decisiones) distribuidos en cuatro dominios: observabilidad de trazas de agentes, atención al cliente, procesamiento de facturas e incidentes de seguridad.

El modelo se presenta bajo las etiquetas `system-one`, `calibrated-decisions`, `rlcd` y `structured-decisions`, lo que sugiere un enfoque de decisión rápida (system one) con calibración probabilística y posiblemente aprendizaje por refuerzo con retroalimentación calibrada (RLCD). No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset más allá del benchmark citado, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación y decisión estructurada: evalúa estados de workflow y preguntas tipadas en un único forward pass, devolviendo respuestas estructuradas.
- Calibración probabilística: reporta Brier score de 0,061 y ECE de 0,232, lo que indica confianza calibrada en las decisiones.
- Puntuación graduada: score MAE de 0,227 y un 99,3 % de decisiones dentro de un nivel de la respuesta correcta (within 1 level).
- Decisión en dominios de agentes: observabilidad de trazas, atención al cliente, facturación e incidentes de seguridad.
- Integración con pipelines: API `laya.load()` y `agent.predict(state, questions)` para uso programático.
- Despliegue autoalojado: sin coste por caso y con latencia p50 declarada de 149,6 ms.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: no disponibles (idiomas no especificados).

## Casos de uso

- Observabilidad de trazas de agentes: el modelo evalúa el estado de una traza de ejecución de un agente y responde preguntas tipadas sobre si el comportamiento observado es correcto, permitiendo monitorización automática de agentes en producción con decisiones calibradas y bajo coste.
- Atención al cliente automatizada: clasifica el estado de una conversación multi-turno y decide la siguiente acción (escalar, resolver, solicitar información) con puntuaciones de confianza calibradas, lo que facilita umbrales de derivación a humanos.
- Procesamiento de facturas: evalúa el estado de un documento de facturación y responde preguntas estructuradas sobre validez, discrepancias o necesidad de revisión manual, integrándose en pipelines de cuentas por pagar.
- Gestión de incidentes de seguridad: analiza el estado de un incidente y decide severidad, escalado o cierre con probabilidades calibradas, útil en centros de operaciones de seguridad (SOC) donde el coste de un falso negativo es alto.
- Enrutamiento de decisiones en workflows: dado un estado de flujo y un conjunto de preguntas tipadas, el modelo devuelve la decisión en un solo forward pass, sustituyendo cadenas de reglas o clasificadores múltiples por una única llamada de 149,6 ms p50.
- Evaluación de calidad de agentes en CI/CD: como clasificador de decisiones autoalojado y sin coste por caso, puede ejecutarse en pipelines de integración continua para validar que los cambios en un agente no degradan sus decisiones sobre un conjunto de casos de prueba.
- Sustitución de APIs de decisión de pago: frente a TypeSafe Jev 1.13.0 (0,0004 USD por caso y 710 ms), el modelo autoalojado ofrece coste cero por inferencia y menor latencia, adecuado para volúmenes altos de decisiones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el System One Decision Benchmark (dataset Typed Decisions, 400 casos / 2.000 decisiones). No verificados de forma independiente.

| Modelo | Tipo | Accuracy | Soft Acc | Brier score | ECE | Score MAE | Within 1 level | Latencia p50 | Coste por caso |
|---|---|---|---|---|---|---|---|---|---|
| Laya (fine-tuned) | fine-tuned | 0,789 | 0,513 | 0,061 | 0,232 | 0,227 | 0,993 | 149,6 ms | 0,00 USD (autoalojado) |
| TypeSafe Jev 1.13.0 | general | 0,727 | 0,580 | 0,148 | 0,144 | 0,391 | 0,952 | 710 ms | 0,0004 USD (API) |
| ModernBERT-base (149M) | specialist | 0,646 | 0,542 | 0,119 | 0,179 | 0,444 | 0,931 | 349 ms | 0,00 USD |
| Teacher Self-Agreement | techo | 0,735 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: con 421 millones de parámetros y pesos en safetensors (repositorio de 0,8 GB), la inferencia en FP32 requeriría aproximadamente 1,7 GB; en FP16/BF16, unos 0,85 GB. Estas cifras son estimaciones a partir del recuento de parámetros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM debería poder alojar el modelo en FP16. Para despliegues de mayor throughput, se recomiendan GPU de datacenter como A100 o H100, aunque no se especifican requisitos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores, dada la huella estimada inferior a 2 GB.
- Opciones de despliegue: la model card documenta la librería `laya` (`pip install laya`) y la carga vía `laya.load()`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, por lo que su disponibilidad en esos frameworks no está confirmada.
- Latencia y throughput: latencia p50 declarada de 149,6 ms por caso en el benchmark del autor. No se proporcionan datos de throughput (tokens o decisiones por segundo) ni latencias p95/p99.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Accuracy (benchmark) | Latencia p50 | Licencia | Coste por caso |
|---|---|---|---|---|---|---|
| Laya (fine-tuned) | 421,3 M | fine-tuned | 0,789 | 149,6 ms | Apache 2.0 | 0,00 USD (autoalojado) |
| TypeSafe Jev 1.13.0 | no disponible | general | 0,727 | 710 ms | no disponible | 0,0004 USD (API) |
| ModernBERT-base | 149 M | specialist | 0,646 | 349 ms | no disponible | 0,00 USD |
| Teacher Self-Agreement | no disponible | techo del benchmark | 0,735 | no disponible | no disponible | no disponible |

Laya lidera en accuracy (0,789) y Brier score (0,061) frente a TypeSafe Jev y ModernBERT-base, con la menor latencia declarada. Sin embargo, TypeSafe Jev obtiene mejor ECE (0,144 frente a 0,232) y mejor Soft Acc (0,580 frente a 0,513), lo que indica que, aunque Laya acierta más en la respuesta dura, su calibración fina y su puntuación graduada son inferiores en esos aspectos.

## Limitaciones y advertencias

- Resultados no verificados: las métricas del model-index tienen `verified: false`; proceden del propio autor y no de una evaluación independiente.
- Benchmark de origen limitado: el ajuste fino se realizó sobre el mismo benchmark que se usa para evaluar (1.200 casos de entrenamiento del dataset LocalLLaMA/typed-decisions), lo que puede inflar el rendimiento reportado frente a datos fuera de distribución.
- ECE superior a la competencia: 0,232 frente a 0,144 de TypeSafe Jev, lo que sugiere menor fiabilidad de las probabilidades reportadas en escenarios que requieran umbrales finos de confianza.
- Soft Acc inferior: 0,513 frente a 0,580 de TypeSafe Jev, indicando que la ventaja en accuracy dura no se traslada a la puntuación graduada.
- Idiomas no especificados: no hay información sobre cobertura multilingüe; no debe asumirse soporte más allá del idioma de entrenamiento.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que impide garantizar su uso con trazas o conversaciones largas.
- Arquitectura no documentada: al no detallarse la arquitectura interna ni el proceso de entrenamiento, es difícil evaluar riesgos de sobreajuste o generalización.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de equidad; al ser un modelo especializado en decisiones operativas, podría heredar sesgos de los datos del benchmark.
- Riesgo de alucinación: aunque es un clasificador de decisiones y no un generador libre, las respuestas estructuradas podrían ser incorrectas con alta confianza en dominios distintos a los cuatro evaluados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Laya de Convai Innovations podría tener condiciones adicionales que conviene revisar antes de un despliegue en producción.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y fue creado en septiembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agk4444/laya-typed-decisions
- Dataset del benchmark: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Modelo base Laya (Convai Innovations): https://huggingface.co/Convai

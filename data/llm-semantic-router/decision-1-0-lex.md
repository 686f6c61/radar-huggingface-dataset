# llm-semantic-router/Decision-1.0-Lex

## Resumen

Decision-1.0-Lex es un modelo especializado de 571.909.635 parámetros (aproximadamente 0,6B) desarrollado por llm-semantic-router dentro de la familia Open Decision Foundation Models. No es un modelo generativo de texto: es un clasificador de decisión de un solo paso (System One) que convierte contexto operativo en decisiones estructuradas. Deriva mediante fine-tuning del modelo base vllm-sr/Decision-1.0-Kai-0.6B y se distribuye con licencia Apache 2.0.

El modelo resuelve tres tipos de pregunta operativa: Choice (selección entre candidatos con probabilidades asociadas), Noul (evaluación de si una condición se cumple) y Score (distribución ordenada y valor esperado sobre una rúbrica). Está diseñado para cuatro flujos concretos: atención al cliente, procesamiento de facturas, incidentes de seguridad y trazas de agentes.

Su relevancia actual radica en que ofrece un enfoque determinista y de baja latencia (128 preguntas mixtas en 154 ms según el autor) para enrutado y clasificación en pipelines de agentes, con una precisión declarada del 78,15% en el split de test de typed-decisions en inglés, 1,55 puntos por encima de Laya Typed Decisions. Está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer especializado con cabecera de decisión (System One); código de inferencia propio con `trust_remote_code` |
| Parametros totales | 571.909.635 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens por pregunta completa (estado + candidatos + instrucciones); si se excede, se devuelve `max_length_exceeded` sin truncar |
| Tipos de cuantizacion | No disponible (pesos y aritmética en FP32 en la carga con Transformers) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con `config.json` y código de carga incluido; formato `vllm-sr-decision` versión 1 para el runtime de servicio |

## Arquitectura y entrenamiento

Lex es un fine-tuning del modelo Kai-0.6B (vllm-sr/Decision-1.0-Kai-0.6B), por lo que hereda una arquitectura transformer de aproximadamente 0,6B parámetros. En lugar de generar texto, el modelo implementa un esquema de "System One": recibe un estado (contexto operativo) y un conjunto de preguntas tipadas (Choice, Noul, Score) y devuelve respuestas estructuradas. Choice produce probabilidades sobre candidatos, Noul estima la veracidad de una condición y Score devuelve una distribución ordenada junto con el valor esperado.

El entrenamiento se realizó como fine-tuning supervisado sobre el modelo base, orientado a tareas de clasificación zero-shot, toma de decisiones y regresión ordinal. El autor reporta evaluación sobre el split original de 2.000 decisiones tipadas en inglés, con entradas completas y el checkpoint oficial de Laya Typed Decisions como referencia. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es el runtime de scheduling tipado automático, que según el autor reduce la latencia un 57% manteniendo los mismos pesos.

## Capacidades

- Clasificación zero-shot con candidatos definidos en tiempo de ejecución (tipo Choice), devolviendo probabilidades por candidato.
- Evaluación de condiciones booleanas (tipo Noul) para determinar si se cumple un criterio.
- Puntuación con rúbrica (tipo Score): distribución ordenada y valor esperado.
- Enrutado de decisiones operativas en cuatro dominios: atención al cliente, facturas, incidentes de seguridad y trazas de agentes.
- Manejo de errores estructurados: `invalid_question` para preguntas mal formadas y `max_length_exceeded` para entradas demasiado largas.
- Integración mediante SDK (typesafe-sdk), endpoint HTTP `/v1/systemone` y pipeline de Transformers (`pipeline("decision", ...)`).
- No genera texto libre, no soporta tool calling generativo ni razonamiento multi-paso; su función es la clasificación/decisión en un único paso.
- Capacidad multilingüe limitada al inglés; el autor remite al modelo general Kai para tareas multilingües.

## Casos de uso

- Enrutado de tickets de atención al cliente: dado el texto del cliente y un conjunto de equipos candidatos (entregas, facturación), Choice devuelve la probabilidad de cada equipo y permite derivar el ticket con umbrales configurables.
- Detección de urgencia en soporte: Noul evalúa si el cliente solicita acción inmediata ("¿pide el cliente acción hoy?"), útil para priorizar colas con una latencia de milisegundos.
- Procesamiento de facturas: Score aplica una rúbrica sobre condiciones de pago y excepciones, devolviendo una distribución ordenada que permite decidir si una factura se aprueba, revisa o rechaza.
- Triaje de incidentes de seguridad: el modelo evalúa señales contra una rúbrica y clasifica la severidad, integrándose en pipelines de alerta donde se requiere consistencia y baja latencia.
- Clasificación de trazas de agentes: analiza resultados de ejecuciones de agentes y marca incidencias o resultados anómalos, aprovechando el formato estructurado de preguntas tipadas.
- Enrutado en pipelines de CI/CD o orquestadores: al ser determinista y con contexto de 1.024 tokens, puede decidir a qué rama o servicio derivar una petición sin coste de generación.
- Evaluación automatizada de políticas: Noul y Score permiten comprobar si una interacción cumple condiciones de cumplimiento definidas como criterios en tiempo de ejecución.

## Benchmarks y rendimiento

| Test accuracy | Lex · 0.6B | Laya Typed Decisions |
|---|---:|---:|
| Overall | 78,15% | 76,60% |
| Choice · 600 decisiones | 74,00% | 73,33% |
| Noul · 600 decisiones | 84,67% | 85,67% |
| Score · 800 decisiones | 76,38% | 72,25% |

El autor indica que la ganancia observada tiene un intervalo de confianza pareado del 95% de −0,20 a +3,15 puntos, y que Laya lidera en Noul y en métricas de calidad de probabilidad. En latencia, se reportan 128 preguntas mixtas en 154 ms (57% menos de latencia) con el scheduling tipado automático, medido en AMD local sobre una carga fija.

## Requisitos de hardware

- VRAM estimada: con 571,9M parámetros en FP32, los pesos ocupan aproximadamente 2,3 GB; la carga en Transformers usa FP32 y selecciona la primera GPU visible o CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes. Para servir con vLLM Semantic Router se debe consultar el soporte de hardware del runtime, distribuido por separado.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño reducido del modelo.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, pipeline `decision`, SDK typesafe-sdk contra un endpoint SystemOne, y el runtime vLLM Semantic Router (formato `vllm-sr-decision` v1). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 128 preguntas mixtas en 154 ms según el autor en medición local AMD; no se publican cifras de throughput adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision-1.0-Lex | 571,9M | 1.024 tokens | 78,15% | Apache 2.0 | Hugging Face |
| Laya Typed Decisions | No disponible | No disponible | 76,60% | No disponible | Checkpoint oficial citado por el autor |
| Decision-1.0-Kai-0.6B (base) | ~0,6B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de Kai en la información proporcionada. La comparación con Laya se limita al split de 2.000 decisiones tipadas en inglés reportado por el autor.

## Limitaciones y advertencias

- Solo inglés: no está entrenado para otros idiomas; el autor recomienda Kai para tareas multilingües.
- Contexto muy limitado: 1.024 tokens por pregunta completa; si se excede, toda la petición falla con `max_length_exceeded` y no hay truncado.
- No es un modelo generativo: no produce texto libre, no soporta tool calling generativo ni razonamiento multi-step.
- La ventaja frente a Laya no es estadísticamente concluyente: el intervalo de confianza del 95% incluye el cero (−0,20 a +3,15 puntos) y Laya supera a Lex en Noul y en calidad de probabilidad.
- Requiere un runtime compatible (vLLM Semantic Router) para servir; el soporte de hardware debe verificarse por separado.
- Riesgo de alucinación estructural: al devolver probabilidades y valores esperados, las decisiones deben combinarse con umbrales y validación en la aplicación.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el rendimiento puede degradarse fuera de los cuatro flujos operativos previstos.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución y verificar las condiciones del modelo base Kai.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-semantic-router/Decision-1.0-Lex
- Modelo base Kai: https://huggingface.co/vllm-sr/Decision-1.0-Kai-0.6B
- Decision Studio (demo): https://vllm-sr-decision-studio.hf.space
- Colección Decision 1.0: https://huggingface.co/collections/vllm-sr/decision-10-6ab12177bd0002394d8409f9
- Evaluación completa: evaluation/EVALUATION.md (en el repositorio del modelo)
- Latencia y escalado: evaluation/PERFORMANCE.md (en el repositorio del modelo)

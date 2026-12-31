# ambitionmagician/drbrentallenjensen-neuromorphic-computing

## Resumen
`ambitionmagician/drbrentallenjensen-neuromorphic-computing` es un modelo especializado en inglés derivado de SmolLM2-1.7B de HuggingFaceTB, ajustado mediante un adaptador de dominio sobre computación neuromórfica y publicado en formato GGUF cuantizado Q4_K_M. Lo desarrolla el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) y está orientado a responder preguntas y explicar conceptos como redes neuronales de disparo (spiking), cámaras de eventos y mapeo de redes sobre núcleos neuromórficos.

Se distribuye como un único archivo GGUF de aproximadamente 1,1 GB con 1.711.376.384 parámetros en total, pensado para ejecutarse íntegramente en local con llama.cpp u Ollama, sin dependencia de la nube. Su relevancia ahora es doble: por un lado, demuestra una pauta reproductible de creación de especialistas ligeros por tema sobre un modelo base abierto; por otro, el autor publica un "recibo" de evaluación sellado (F1 medio de token-set de 0,2071 a 0,2737, delta de +0,0666) sobre un examen sintético congelado antes del entrenamiento, una práctica poco frecuente en modelos comunitarios de este tamaño.

Las limitaciones son explícitas: es un modelo compacto de una sola temática, cuantizado agresivamente, con evaluación únicamente sobre distribución sintética y sin datos publicados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) con adaptador de especialidad fusionado; no disponible el detalle de capas y dimensiones |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se distribuyen otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); no disponible el formato del adaptador original previo a la cuantización |

## Arquitectura y entrenamiento
El modelo parte de `HuggingFaceTB/SmolLM2-1.7B`, un transformer decoder-only de 1,7 mil millones de parámetros. Sobre él se entrenó un adaptador de especialidad centrado en computación neuromórfica y a continuación se fusionó con los pesos base, generando un checkpoint único que después se cuantizó a GGUF Q4_K_M. No se han publicado detalles del proceso de fine-tuning (rango del adaptador, hiperparámetros, épocas, composición exacta del dataset ni uso de RLHF o DPO).

El dato de entrenamiento más relevante que aporta el autor es la evaluación sellada: un examen de dominio sobre "Neuromorphic Computing", congelado antes del entrenamiento, sobre el que el modelo base obtiene un F1 de conjunto de tokens de 0,2071 y el ajustado 0,2737 (delta de +0,0666, con un umbral exigido de +0,05). El dataset empleado se describe como preguntas y respuestas sintéticas variadas, no plantillas repetitivas. El propio autor advierte de que ese delta demuestra aprendizaje sobre esa distribución sintética y no dominio del tema en el mundo real.

## Capacidades
- Generación de texto en inglés orientada a un único dominio: computación neuromórfica.
- Comparación entre "spikes" y activaciones convencionales, explicación de cámaras de eventos y su eficiencia energética, y descripción de cómo mapear una red sobre núcleos neuromórficos.
- Respuestas a preguntas conceptuales de estudio y de investigación, con etiquetado del estatus de prueba de los conceptos cuando procede.
- Ejecución totalmente offline en hardware de consumo mediante llama.cpp u Ollama.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso estructurado, visión, audio ni modo de razonamiento extendido con etiquetas think.
- Multilingüe: no; solo inglés.

## Casos de uso
- Repaso académico de conceptos neuromórficos: el modelo responde preguntas tipo examen sobre "spikes" frente a activaciones, cámaras de eventos y arquitecturas de silicio inspiradas en el cerebro, útil como material de estudio de bajo coste en local.
- Apoyo a la docencia en asignaturas de hardware emergente: funciona sin conexión, por lo que puede desplegarse en aulas o laboratorios con equipos modestos sin depender de servicios en la nube ni de cuentas de usuario.
- Exploración de conceptos para iniciarse en la investigación: sirve como primer interlocutor para aclarar terminología (disparo disperso, sensado basado en eventos, asignación de capas a núcleos) antes de consultar fuentes primarias.
- Prototipado de asistentes extendidos en escritorio: al caber en 1,1 GB, puede ejecutarse junto a otros modelos pequeños en una estación local como componente especializado en una temática concreta.
- Evaluación metodológica de especialistas sintéticos: el diseño con examen sellado y delta publicado permite reproducir el flujo de "un tema por modelo" para validar si el incremento de F1 supera el umbral de +0,05 en nuevas disciplinas.
- Pruebas de cuantización y rendimiento en llama.cpp: Q4_K_M sobre un modelo de 1,7B es un punto de referencia cómodo para medir tokens por segundo en CPU, GPU doméstica o dispositivos de borde sin depender de un modelo grande.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El único dato de evaluación es el examen sellado de dominio reportado por el autor:

| Evaluación | Modelo base | Modelo ajustado | Delta | Umbral exigido |
|---|---|---|---|---|
| Examen sellado de "Neuromorphic Computing" (F1 medio token-set) | 0,2071 | 0,2737 | +0,0666 | >= +0,05 |

Caveat del autor: la ganancia se mide sobre preguntas y respuestas sintéticas variadas, no plantillas, y no implicaría dominio real de la materia.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 1,1 GB de pesos (GGUF Q4_K_M) más los búferes de contexto; con 2 GB de VRAM o memoria unificada es suficiente para contextos moderados.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o más (RTX 3050, RTX 4060, GTX 1660 con 6 GB, etc.) es holgada; modelos profesionales (A100, H100) no aportan ventaja práctica para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU independiente de gama media-baja y en portátiles recientes con memoria unificada; también en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp (nativo), Ollama (`ollama run ambitionmagician/drbrentallenjensen-neuromorphic-computing`), y cualquier runner compatible con GGUF; no se documenta despliegue con vLLM o TGI, que típicamente requieren safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo denso de 1,7B en Q4_K_M cabe esperar decenas de tokens por segundo en CPU y valores superiores en GPU, pero son estimaciones genéricas no medidas por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Distribución |
|---|---|---|---|---|---|
| drbrentallenjensen-neuromorphic-computing | 1,71B (dense) | no disponible | Neuromorphic computing (adaptador fusionado) | Apache-2.0 | GGUF Q4_K_M en HF y Ollama |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1,71B | no disponible en la info | Ninguna (modelo generalista en inglés) | Apache-2.0 | Safetensors y múltiples cuantizaciones |
| Otros especialistas del mismo autor | no disponible | no disponible | Una temática por modelo | Apache-2.0 | GGUF Q4_K_M |

Comparativa limitada: no hay datos de benchmarks estándar ni de contexto para establecer diferencias de rendimiento más allá doance del examen sellado frente al base. El valor diferencial real frente al modelo base es la especialización temática con delta medido de +0,0666 F1 en esa evaluación sintética.

## Limitaciones y advertencias
- Riesgo de alucinación reconocido por el propio autor: el modelo "puede ser fluido y estar equivocado"; cualquier dato que vaya a usarse debe verificarse contra fuentes primarias.
- Evaluación únicamente sobre preguntas y respuestas sintéticas; el delta de +0,0666 F1 no demuestra dominio real del área.
- Aviso explícito de uso: educación y apoyo al estudio, no como fuente autoritativa en aplicación profesional.
- Contexto e hiperparámetros de entrenamiento no documentados, por lo que el comportamiento en prompts largos es desconocido.
- Solo inglés; no hay capacidades multilingües declaradas.
- Sin soporte documentado de tool calling ni de flujos de agentes, lo que limita su integración en pipelines automatizados.
- Cuantización Q4_K_M única: introduce pérdida de precisión frente a los pesos originales y no se ofrecen variantes Q8_0 o full precision para comparación.
- Licencia Apache-2.0 permitiendo uso comercial, pero las advertencias de fiabilidad y de uso educativo deben tenerse en cuenta en despliegues en producción.
- El README incluye solicitudes de donación en criptomonedas; se documenta como metadato informativo, sin relación con la funcionalidad del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-neuromorphic-computing
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-neuromorphic-computing
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Página del autor (pro kits): https://drbrentallenjensen.gumroad.com
- Paper, blog oficial, repositorio de código o demo: no disponibles en la información proporcionada.

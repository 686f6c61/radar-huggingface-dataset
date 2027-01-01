# FreeLifeAI/FreeLife-1-2.5B-r2

## Resumen

FreeLife-1-2.5B-r2 es un modelo de lenguaje de investigación publicado por FreeLifeAI, con aproximadamente 2.500 millones de parámetros totales y una arquitectura de mezcla de expertos (MoE) combinada con atención lineal. Está diseñado específicamente para tareas de razonamiento con orientación a contexto, evaluación de evidencia, trazabilidad de procedencia y continuidad de conversación, según los tags declarados en su ficha de Hugging Face.

El modelo se distribuye con acceso restringido (gated), es decir, requiere aceptar las condiciones de uso antes de descargar los pesos. Su licencia, denominada `freelife-sovereign-evaluation-and-non-derivative-v1.0`, sugiere un marco de uso orientado a la evaluación y con restricciones sobre obras derivadas, lo que condiciona su adopción en entornos comerciales.

Su relevancia actual radica en la combinación poco frecuente de atención lineal con MoE en un rango de parámetros pequeño (2,5B), lo que apunta a despliegue en infraestructura modesta y a escenarios de inferencia offline. El modelo declara soporte para inglés y francés, y está etiquetado como investigación y AI canadiense. No hay descargas ni valoraciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención lineal |
| Parametros totales | 2,5B (aprox., según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en), francés (fr) |
| Licencia | freelife-sovereign-evaluation-and-non-derivative-v1.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo emplea una arquitectura MoE con atención lineal. La atención lineal reduce la complejidad computacional y de memoria frente a la atención cuadrática estándar en contextos largos, aunque el modelo no publica su longitud de contexto máxima. Al ser MoE, no todos los parámetros se activan en cada token; sin embargo, no se ha publicado el número de parámetros activos ni el número de expertos.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre técnicas específicas como decodificación especulativa. Los tags del modelo apuntan a un enfoque de diseño centrado en orientación a contexto, evaluación de evidencia, procedencia y continuidad, convirtiéndose en los únicos indicios de su especialización funcional.

## Capacidades

- Generación de texto en inglés y francés.
- Razonamiento orientado a contexto y evaluación de evidencia, según los tags del modelo.
- Trazabilidad de procedencia (provenance) en las respuestas.
- Continuidad de conversación en interacciones multi-turno.
- Soporte de inferencia offline, según el tag `offline-inference`.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponible.

## Casos de uso

- Evaluación de evidencia documental: el modelo puede utilizarse en tareas de revisión de fuentes y contraste de información, aprovechando su orientación declarada a la evaluación de evidencia y la trazabilidad de procedencia.
- Asistencia en investigación con fuentes trazables: útil en entornos académicos o de análisis donde sea necesario señalar de dónde proviene cada afirmación.
- Conversaciones multi-turno con continuidad: su especialización en continuidad lo hace adecuado para diálogos encadenados dentro de un mismo flujo de trabajo.
- Análisis de documentos en francés e inglés: el soporte bilingüe cubre casos de uso en mercados canadienses y europeos (francófonos e ingleses).
- Despliegue en entornos sin conectividad (offline): el tag `offline-inference` sugiere su uso en escenarios de inferencia local sin acceso a red.
- Prototipado de investigación sobre arquitecturas MoE con atención lineal: por su tamaño reducido (2,5B) y su licencia orientada a evaluación, es apto para estudios comparativos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia general para un modelo de 2,5B parámetros totales, la inferencia en fp16 ronda los 5-6 GB, y en cuantización de 4 bits, 2-3 GB, siempre que la arquitectura MoE lo permita y que existan pesos cuantizados publicados (no confirmado).
- GPU recomendadas: no disponibles. Por tamaño, el modelo encaja en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, pero no se ha confirmado la compatibilidad.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se indica formato de pesos ni kernel específico para atención lineal.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreeLife-1-2.5B-r2 | ~2,5B | no disponible | no disponible | freelife-sovereign-evaluation-and-non-derivative-v1.0 | Gated en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables con características equivalentes (MoE + atención lineal en el rango de 2,5B) dentro de los datos proporcionados.

## Limitaciones y advertencias

- Solo se declara soporte para inglés y francés; no hay evidencia de capacidades multilingües adicionales.
- Riesgo de alucinación: no cuantificado, y sin benchmarks publicados no puede estimarse su fiabilidad.
- Licencia restrictiva: `freelife-sovereign-evaluation-and-non-derivative-v1.0` sugiere restricciones a obras derivadas y posible limitación de uso comercial; debe revisarse el texto completo antes de cualquier uso en producción.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- Sin datos de parámetros activos, longitud de contexto, cuantizaciones ni formato de pesos, lo que dificulta la planificación de despliegue.
- Etiquetado como modelo de investigación: no se declara apto para producción.
- Ausencia total de descargas, likes y benchmarks: no hay evidencia pública de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FreeLifeAI/FreeLife-1-2.5B-r2

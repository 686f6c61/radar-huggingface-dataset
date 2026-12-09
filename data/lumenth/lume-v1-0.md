# Lumenth/lume-v1.0

## Resumen

Lume v1.0 es un adaptador LoRA con cabezas de decisión entrenado por Lumenth sobre el modelo base OVHaiLLM/Olala-v1.0-mini-7A1B, un transformer híbrido Mamba-3/atención con mezcla de expertos (MoE) de 6,8 mil millones de parámetros y aproximadamente 1 mil millones activos por token, desarrollado por OVHai LLM (grupo OVHcloud). Lume no es un modelo generativo de propósito general: es un sistema de decisión de "System 1" que, dado un documento en francés y un conjunto de preguntas, devuelve en una sola pasada distribuciones de probabilidad sobre opciones, puntuaciones en una escala o probabilidades de sí/no, junto con citas de evidencia para las preguntas de tipo elección.

El modelo está diseñado para el dominio administrativo y empresarial francés: enrutamiento de tickets de soporte, revisión de expedientes, seguimiento de pagos y verificación de documentos. Su propuesta diferencial es la privacidad: al ejecutarse sobre infraestructura propia en Francia sin API externa, los documentos y las decisiones no salen de la organización. La entrada está limitada a 1152 tokens en total (documento más preguntas) y la salida sigue el formato de la API de decisiones de Jev.

La relevancia actual radica en su enfoque de "una pasada, muchas preguntas" con probabilidades calibradas y citas verificables, orientado a integrarse en flujos de trabajo donde la revisión humana necesita señales de confianza en lugar de texto libre. La licencia Apache 2.0 cubre tanto los pesos base como el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA y cabezas de decisión sobre transformer híbrido Mamba-3/atención con MoE |
| Parametros totales | 6,8 mil millones (modelo base Olala mini); tamaño del adaptador no disponible |
| Parametros activos | Aproximadamente 1 mil millones por token (modelo base) |
| Longitud de contexto | 1152 tokens en total (documento más preguntas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo base Olala mini emplea una arquitectura híbrida que combina capas Mamba-3 (modelos de espacio de estados) con mecanismos de atención, organizada como mezcla de expertos con 6,8 mil millones de parámetros totales y aproximadamente 1000 millones activos por token. Sobre esta base, Lumenth entrena un adaptador LoRA junto con cabezas de decisión específicas que transforman las representaciones del modelo en distribuciones de probabilidad sobre tres tipos de pregunta: elección entre opciones, puntuación en una escala y sí/no. La inferencia se realiza en una única pasada para todas las preguntas planteadas.

El entrenamiento utiliza destilación (distillation) a partir de un conjunto de referencia: dos modelos proporcionan las respuestas de referencia y su probabilidad media por opción se emplea para puntuar. Los datos de evaluación son documentos franceses sintéticos con etiquetas generadas por modelo, y el propio autor advierte que el rendimiento sobre registros operativos reales aún no se ha medido. El adaptador se distribuye como paquete PEFT compatible con `transformers==5.8.1` y `peft==0.22.0`.

## Capacidades

- Clasificación de documentos franceses mediante preguntas de tipo elección (`choice`), con distribución de probabilidad sobre cada opción y citas de evidencia del documento.
- Puntuación en escala (`score`): devuelve el nivel esperado de la escala (por ejemplo, urgencia de una solicitud).
- Preguntas de sí/no (`noul`): devuelve la probabilidad de "sí" (por ejemplo, si un expediente contiene un documento requerido).
- Procesamiento de múltiples preguntas en una sola pasada de inferencia.
- Salida en el formato de la API de decisiones de Jev, con opciones, probabilidades y pasajes devueltos.
- Truncado controlado de documentos largos con marca en `usage.state_truncated`.
- Sin soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al francés.

## Casos de uso

- Enrutamiento de tickets de soporte: se pasa el ticket junto con los nombres de las colas de destino como opciones y se usa la distribución de probabilidad devuelta para sugerir una cola al agente, priorizando los casos de baja confianza para revisión humana.
- Revisión de expedientes: se pregunta si una carta acusa recibo de un adjunto concreto; la probabilidad de sí/no permite priorizar los expedientes que necesitan una lectura más detallada.
- Seguimiento de pagos: se entrega la correspondencia y una lista ordenada de plazos; la distribución sobre los plazos ayuda a decidir cuándo asignar un recordatorio, con inspección manual cuando el hilo menciona varias fechas.
- Verificación de documentación requerida: comprobar si un expediente contiene un justificante exigido antes de tramitarlo, usando la probabilidad de sí/no como filtro previo.
- Clasificación de urgencia: puntuar solicitudes en una escala para ordenar la cola de atención de un departamento administrativo.
- Despliegue en infraestructura propia: ejecutar el modelo en servidores situados en Francia sin API externa, manteniendo documentos y decisiones dentro de la organización, algo relevante para el sector público y asegurador.
- Asignación de responsabilidad departamental: identificar qué oficina debe emitir un pago a partir del texto de la correspondencia.

## Benchmarks y rendimiento

El autor publica resultados sobre documentos franceses sintéticos con etiquetas generadas por modelo, advirtiendo que el rendimiento en registros operativos reales aún no se ha medido. La tabla de la model card aparece truncada en la información disponible, por lo que solo se recogen los datos de metodología y los tamaños de conjunto:

| Conjunto | Documentos | Familias de rúbricas | Notas |
|---|---:|---:|---|
| Extended dev | 522 | 129 | Guio la elección de la receta de entrenamiento; cifras optimistas |
| Closed test | 442 | 96 | No usado en ninguna decisión; abierto una vez; ninguna de sus 96 rúbricas aparece en entrenamiento, 10 de sus 89 familias sí |
| Preguntas `choice` principales claras | 449 (extended dev) / 36 (closed test) | — | Resultados numéricos no disponibles en la información proporcionada |

No se han publicado resultados numéricos completos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un modelo base de 6,8 mil millones de parámetros y aproximadamente 1000 millones activos por token, la inferencia en precisión completa requiere del orden de 14 GB o más, y menos con cuantización, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo base sugiere que podría caber en GPU de consumo de gama alta con cuantización, pero no hay datos oficiales.
- Opciones de despliegue: paquete Python propio (`lume`) sobre `transformers` y `peft`; el loader descarga Olala mini en el primer uso o puede apuntarse a un directorio local mediante la variable `LUME_BASE_MODEL` para uso offline. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numéricos de Lume ni de alternativas directamente comparables en la información proporcionada. A continuación se comparan características estructurales con el modelo base y con la categoría general de clasificadores de documentos:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lume v1.0 | 6,8 B (base) + adaptador | 1152 tokens | Decisión sobre documentos franceses | Apache 2.0 | Hugging Face |
| OVHaiLLM/Olala-v1.0-mini-7A1B | 6,8 B totales, ~1 B activos | No disponible | Modelo base generativo | Apache 2.0 | Hugging Face |
| Clasificadores BERT franceses (categoría) | Típicamente 0,1-0,3 B | 512 tokens | Clasificación de texto | Variable | Hugging Face |

La comparación de rendimiento con alternativas no está disponible.

## Limitaciones y advertencias

- Entrada limitada a 1152 tokens en total; los documentos más largos se truncan y se marcan en `usage.state_truncated`, lo que puede degradar las respuestas.
- Solo admite francés; no hay soporte documentado de otros idiomas.
- El benchmark se basa en documentos sintéticos con etiquetas generadas por modelo; el rendimiento en registros operativos reales no se ha medido.
- Las cifras de extended dev son optimistas porque guiaron la elección de la receta de entrenamiento; las del closed test son más fiables pero parcialmente solapadas en familias de rúbricas (10 de 89).
- Riesgo de calibración deficiente: el propio ejemplo de la model card muestra una respuesta tentativa con probabilidad 0,630 pese a que el texto responde afirmativamente, lo que indica que las probabilidades no deben tomarse como certeza absoluta.
- Riesgo de alucinación en las citas de evidencia y en la interpretación de documentos ambiguos o con múltiples plazos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre el cumplimiento normativo en dominios regulados.
- Dependencia de versiones concretas de librerías (`transformers==5.8.1`, `peft==0.22.0`), lo que puede complicar la integración en entornos con otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lumenth/lume-v1.0
- Modelo base Olala mini: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Sitio de Lumenth: https://lumenth.fr
- Referencia de la API de decisiones de Jev: https://docs.typesafe.ai/models

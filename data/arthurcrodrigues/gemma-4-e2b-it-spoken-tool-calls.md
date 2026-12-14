# ArthurCRodrigues/gemma-4-E2B-it-spoken-tool-calls

## Resumen

Gemma 4 E2B spoken tool calls es un ajuste fino del modelo multimodal google/gemma-4-E2B-it realizado por ArthurCRodrigues. No se reentrena el modelo completo: únicamente se modifica el puente de audio (`model.embed_audio`), la proyección que conecta el codificador de audio con el modelo de lenguaje, con 2.359.296 pesos. El codificador de audio y el modelo de lenguaje permanecen idénticos, tensor a tensor, al modelo base.

El objetivo es cerrar la brecha entre leer y escuchar una petición de llamada a herramienta (tool call). Según la model card, el modelo base acierta el 67,9% de los escenarios de AudioFC cuando lee la petición y solo el 54,2% cuando la escucha. Este ajuste eleva la tasa de acierto escuchando al 60,5%, manteniendo intactas las capacidades de texto e imagen del modelo base.

El modelo se desarrolló para la competición Halo de White Circle (pista `ft-gemma`) y se entrenó con la herramienta Halo. Es relevante porque demuestra que un ajuste mínimo y dirigido de una sola capa de proyección multimodal puede mejorar de forma medible la comprensión de audio para function calling sin degradar el resto de capacidades. El repositorio ocupa 10,3 GB y los metadatos del Hub declaran 5.123.178.051 parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con codificador de audio y puente de proyección; solo se ajusta `model.embed_audio` |
| Parametros totales | 5.123.178.051 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | peticiones solo en inglés; el dataset de entrenamiento incluye hablantes de otros once idiomas |
| Licencia | Gemma (términos de uso de Gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Gemma 4 E2B, un transformer multimodal con entrada de imagen, texto y audio. El ajuste afecta exclusivamente al puente `model.embed_audio`, que proyecta las representaciones del codificador de audio al espacio del modelo de lenguaje. El codificador de audio y el modelo de lenguaje se conservan sin cambios respecto a la revisión `3e22461f65e89153144f8adb70e3b8c2cc9845a7` de `google/gemma-4-E2B-it`.

El entrenamiento usa autodestilación con Halo: en cada fila el estudiante escucha una grabación sintética de la petición, mientras el profesor (el mismo modelo con gradientes desactivados) escucha la grabación y además lee su transcripción. La pérdida combina la pérdida de siguiente token sobre la respuesta que el modelo base da leyendo, más la divergencia KL inversa del estudiante al profesor con peso 1. No hubo etiquetado humano de respuestas. El dataset consta de 36.086 ejemplos hablados sobre 70 herramientas: 23.393 peticiones, de las cuales 12.693 se grabaron una segunda vez. Las peticiones las generó un programa a partir de su respuesta y las voces proceden de Qwen3-TTS-12Hz-1.7B-Base clonando hablantes de LibriTTS-R y de Common Voice 17 de once idiomas adicionales. Alrededor de un cuarto de los clips llevan un efecto (ruido, velocidad, reverberación o sonido de teléfono). Hiperparámetros: tasa de aprendizaje 1e-4, una época (9.022 pasos), semilla 42, una H100 en Modal, 3,4 horas.

## Capacidades

- Llamada a herramientas (function calling) a partir de peticiones habladas, con el mismo comportamiento que el modelo base ante la misma petición escrita.
- Entrada de audio en el turno del usuario, además de texto e imagen heredados del modelo base.
- Generación de texto, razonamiento, código y matemáticas con las capacidades del modelo base Gemma 4 E2B (no modificadas por el ajuste).
- Comprensión de imágenes, al conservarse el resto de la arquitectura multimodal.
- Soporte multilingüe de entrada de audio limitado en la práctica a peticiones en inglés; el entrenamiento incluyó hablantes de otros idiomas, pero la model card restringe el uso a inglés.
- Integración con el parser de tool calls `gemma4` de vLLM.
- No se documentan modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Asistentes de voz para atención al cliente: el modelo recibe la petición hablada del usuario y emite directamente la llamada a herramienta adecuada (consultar pedido, abrir incidencia), aprovechando que su comportamiento escuchando se aproxima al de leer.
- Automatización de tareas por voz en dispositivos: integración en altavoces o terminales que envían audio al modelo y esperan una llamada estructurada a una API concreta.
- Agentes telefónicos con function calling: el modelo puede procesar grabaciones de llamadas y generar la acción correspondiente, útil en flujos de soporte con confirmación previa (con la cautela indicada en limitaciones).
- Enrutamiento de intenciones por audio: clasificar una petición hablada y seleccionar la herramienta entre un conjunto de 70, tal como se entrenó.
- Investigación en adaptación multimodal: sirve como referencia de ajuste mínimo de una sola proyección para estudiar la brecha lectura-escucha en modelos multimodales.
- Prototipado de pipelines de voz a acción con vLLM: desplegar el modelo con el parser `gemma4` y enviar audio en el turno de usuario para validar flujos de tool calling hablado.
- Evaluación comparativa de robustez acústica: usar el modelo junto con su base para medir el efecto de ruido, acentos y efectos telefónicos en tareas de function calling.

## Benchmarks y rendimiento

Tasa de acierto juzgada, escuchando, primera respuesta, según la model card:

| Benchmark | Base E2B | Este modelo | Diferencia |
|---|---:|---:|---:|
| AudioFC, 1.000 escenarios, juez GPT-5.4 | 54,2% | 60,5% | +6,3 (+3,6 a +9,0) |
| Conjunto de desarrollo e002, 985 peticiones, voces Kokoro, 3 muestras | 50,2% | 65,5% | +15,3 |
| e002 con acentos de Common Voice, hablantes retenidos | 38,5% | 53,1% | +14,6 |
| Grabaciones reales, real1-reviewed, 323 peticiones | 28,3% | 36,3% | +8,0 (+3,9 a +12,2) |

El modelo base leyendo alcanza el 67,9% en AudioFC. Según la model card, AudioFC no se usó para seleccionar el modelo: una regla fijada antes del entrenamiento lo eligió sobre el conjunto de desarrollo y solo se evaluó una vez en AudioFC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.123.178.051 parámetros, en bf16 se necesitan aproximadamente 10,3 GB solo para pesos, más memoria para el codificador de audio y el contexto.
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia se puede usar una GPU de 24 GB o superior en bf16, o GPUs menores con cuantización (no se publican cuantizaciones oficiales).
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 24 GB (RTX 4090) en bf16, y en tarjetas de 12-16 GB con cuantización, aunque no hay datos oficiales de cuantización.
- Opciones de despliegue: vLLM con el parser de tool calls `gemma4` (recomendado por el autor), transformers; no se documentan otras opciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrada de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Gemma 4 E2B spoken tool calls) | 5.123.178.051 | no disponible | Sí (peticiones en inglés) | Gemma | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible en la información | no disponible | Sí | Gemma | Hugging Face |
| Modelos de function calling por audio de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo aprende a escuchar lo que el base ya hace leyendo, por lo que no se espera que supere al base leyendo (67,9% en AudioFC) y queda por debajo en todas las categorías de AudioFC.
- Aproximadamente la mitad de la mejora en AudioFC corresponde a fechas: el base escuchando escribe un año 2024 donde el escenario da 2026 en 51 escenarios, y este modelo corrige 35; sin esos escenarios la mejora es de +3,1 puntos (+0,4 a +5,8).
- Las peticiones que requieren confirmación antes de actuar siguen siendo débiles.
- Las peticiones que ninguna herramienta puede atender mejoran en AudioFC (del 85% al 90%) pero empeoran en los conjuntos propios: desarrollo del 53,5% al 44,7%, y voluntarios del 76,2% al 52,4% sobre 14 peticiones.
- El conjunto de prueba con voces reales es pequeño: 323 peticiones leídas por 17 hablantes, en su mayoría brasileños, en teléfonos.
- Solo admite peticiones en inglés.
- Riesgo de alucinación y sesgos: no documentados de forma específica en la información disponible, más allá de los errores de fecha y de selección de herramienta descritos.
- Restricciones de licencia: se rige por los términos de uso de Gemma; conviene revisar las condiciones de uso comercial de dicha licencia antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArthurCRodrigues/gemma-4-E2B-it-spoken-tool-calls
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ArthurCRodrigues/halo-spoken-tool-calls
- Benchmark AudioFC: https://huggingface.co/datasets/LiquidAI/audio-fc
- Competición Halo (White Circle): https://whitecircle.com/halo/competition
- Repositorio de Halo: https://github.com/whitecircle/halo

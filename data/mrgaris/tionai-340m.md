# MrGaris/TionAI-340M

## Resumen

TionAI-340M es un modelo de lenguaje de 336 millones de parámetros entrenado desde cero por el desarrollador independiente MrGaris, empleando la arquitectura GPT-2 y centrado exclusivamente en el idioma ucraniano. Se trata de un modelo base de continuación de texto, no de un asistente conversacional: según el propio autor, no responde preguntas ni mantiene diálogos, sino que genera continuaciones coherentes de un texto de entrada. El entrenamiento se realizó sobre el corpus FineWeb2-HQ-Plus (subconjunto `ukr_Cyrl`, top 10 % por calidad), lo que lo convierte en una propuesta poco habitual dentro del ecosistema de modelos ucranianos, donde predominan los ajustes sobre modelos multilingües ya existentes.

El modelo se publica en fase de entrenamiento incompleta: el checkpoint corresponde al paso 40 482 de 50 000, con una pérdida de entrenamiento de aproximadamente 2,82 y una pérdida de validación de aproximadamente 2,66. Esta circunstancia es relevante para cualquier evaluación, porque el modelo no ha completado su cronograma de entrenamiento previsto. Aun así, su tamaño compacto (336 M de parámetros, repo de 6,7 GB) permite ejecutarlo en hardware de consumo y sirve como base para ajuste fino posterior en tareas ucranianas.

Su relevancia actual radica en dos factores: por un lado, demuestra que es viable entrenar un modelo de lenguaje monolingüe ucraniano desde cero con recursos limitados; por otro, su naturaleza de modelo base sin alineación lo hace útil como punto de partida para experimentación con ajuste supervisado o para investigación sobre generación de texto en lenguas eslavas orientales con pocos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 336.128.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de la comunidad no documentadas) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 6,7 GB |
| Estado de entrenamiento | paso 40 482 de 50 000 (train loss ~2,82, val loss ~2,66) |
| Fecha de creacion | 2026-11-21 |
| Ultima actualizacion | 2026-12-10 |
| Descargas | 477 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2 con 336 millones de parámetros, entrenado desde cero (etiqueta `from-scratch` en la model card) en lugar de partir de un modelo preentrenado multilingüe. El corpus de entrenamiento es FineWeb2-HQ-Plus, restringido al subconjunto `ukr_Cyrl` y filtrado al 10 % superior por calidad, según declara el autor. No se especifican en la información disponible el número total de tokens procesados, la composición detallada del dataset, la configuración de hiperparámetros ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. La model card indica explícitamente que se trata de un modelo base de continuación de texto, lo que implica ausencia de alineación conversacional.

El checkpoint publicado corresponde al paso 40 482 de un total previsto de 50 000, con pérdidas de entrenamiento y validación de 2,82 y 2,66 respectivamente. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas; el modelo sigue el diseño estándar de GPT-2. Tampoco se detalla la longitud de contexto nativa, dato no disponible en la información proporcionada.

## Capacidades

- Generación de texto en ucraniano: continuación de texto a partir de un prefijo, con coherencia local y estilo consistente en el idioma.
- Modelado de lenguaje base: útil para experimentos de perplejidad, evaluación de corpus y generación libre.
- Punto de partida para ajuste fino: al ser un modelo base sin alineación, es adecuado para aplicar SFT, LoRA o DPO sobre tareas ucranianas específicas.
- Capacidades multilingües: limitadas al ucraniano; no se documenta soporte para otros idiomas.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible; el modelo no está diseñado para ello.
- Modo thinking, visión o audio: no disponible.
- Respuesta a preguntas: no soportada de forma nativa, según advierte el autor.

## Casos de uso

- Generación de texto ucraniano para investigación lingüística: el modelo permite estudiar la fluidez y las distribuciones léxicas de un LM entrenado exclusivamente en corpus ucranianos, útil para comparar con modelos multilingües ajustados.
- Ajuste fino supervisado para tareas concretas: al ser un modelo base de 336 M, se puede adaptar con SFT a clasificación de texto, resumen o generación de respuestas en ucraniano con recursos de GPU modestos.
- Completado de texto en editores y herramientas de escritura: integrable como motor de autocompletado para redacción en ucraniano, siempre que se controle la tendencia a la fabulación.
- Experimentación académica con modelos from-scratch: sirve como referencia para estudiar el efecto del filtrado de calidad del corpus (top 10 % de FineWeb2-HQ-Plus) en el rendimiento final.
- Generación de datos sintéticos en ucraniano: puede producir texto de dominio general para aumentar corpus de entrenamiento de otros modelos, con revisión humana posterior.
- Base para destilación o investigación de eficiencia: su tamaño compacto permite ejecutarlo en una sola GPU de consumo y estudiar técnicas de compresión, cuantización o poda sobre un LM monolingüe.
- Prototipado rápido de aplicaciones de texto en ucraniano: con la API de transformers y text-generation-inference, se puede desplegar un endpoint de generación para pruebas internas antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta pérdidas de entrenamiento y validación (train loss ~2,82, val loss ~2,66 en el paso 40 482), sin métricas estandarizadas como MMLU, HumanEval o GSM8K, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3-1,5 GB para los pesos (336 M × 4 bytes), más memoria para activaciones y caché KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,7 GB para los pesos, más overhead; cabe holgadamente en cualquier GPU de consumo moderna.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,35 GB; en 4 bits, en torno a 0,2 GB (aunque no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660) es suficiente; para mayor throughput, A100, H100 o RTX 4090 no aportan ventajas significativas dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU modernas e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (referencia), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles; no se documenta soporte oficial para llama.cpp, Ollama o vLLM, aunque la conversión a GGUF sería viable al ser arquitectura GPT-2.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TionAI-340M | 336 M | no disponible | ucraniano | no disponible | Hugging Face (MrGaris/TionAI-340M) |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | ingles | MIT | Hugging Face (openai-community/gpt2) |
| GPT-2 medium (OpenAI) | 355 M | 1024 tokens | ingles | MIT | Hugging Face (openai-community/gpt2-medium) |
| Modelos ucranianos ajustados (p. ej., variantes de Llama o Mistral adaptadas) | 7 B o superior | 4k-32k tokens | multilingue/ucraniano | segun modelo base | Hugging Face (comunidad) |

La comparación directa es limitada porque no se han publicado benchmarks de TionAI-340M. Frente a GPT-2 medium, el tamaño es similar, pero el idioma objetivo difiere por completo: TionAI-340M está especializado en ucraniano y entrenado desde cero, mientras que GPT-2 medium es un modelo inglés con licencia MIT y amplia documentación. Frente a modelos ucranianos ajustados de mayor tamaño (7 B o más), TionAI-340M ofrece un coste computacional mucho menor, a cambio de una calidad y una cobertura de tareas presumiblemente inferiores, si bien no hay métricas que permitan cuantificar la diferencia.

## Limitaciones y advertencias

- Modelo base sin alineación: no es un chatbot, no responde preguntas y fabula hechos con facilidad, tal como advierte el autor.
- Entrenamiento incompleto: el checkpoint corresponde al paso 40 482 de 50 000, por lo que el modelo no ha alcanzado su estado final previsto.
- Licencia no disponible: no se especifican términos de uso, lo que impide confirmar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue en producción.
- Idiomas: únicamente ucraniano; no se documenta soporte para otros idiomas, incluido el español.
- Contexto: no se especifica la longitud de contexto nativa, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- Sesgos: al entrenarse sobre un subconjunto filtrado de FineWeb2-HQ-Plus, puede heredar sesgos presentes en el corpus web ucraniano; no se documenta ninguna mitigación.
- Riesgo de alucinación: elevado en tareas factuales, dado que es un modelo de continuación de texto sin verificación de hechos.
- Documentación escasa: no se detallan hiperparámetros, número de tokens, composición del dataset ni evaluaciones, lo que limita la reproducibilidad.
- Adopción muy baja: 477 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción ni validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrGaris/TionAI-340M
- Corpus FineWeb2-HQ-Plus (referencia del dataset de entrenamiento, según la model card): no disponible enlace directo en la información proporcionada
- Paper de GPT-2 (arquitectura base): https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Documentación de transformers: https://huggingface.co/docs/transformers
- Documentación de text-generation-inference: https://huggingface.co/docs/text-generation-inference

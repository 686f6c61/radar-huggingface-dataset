# galakenya/JapanRailwayGuideWatcher

## Resumen

JapanRailwayGuideWatcher es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario independiente GalaKenya. Su propósito es especializar al modelo base en el dominio de la ingeniería y la técnica ferroviaria japonesa: obras civiles ferroviarias, estructuras, vía y trazado, señalización y sistemas de seguridad, catenaria, edificación ferroviaria, material rodante, sistemas de explotación y mantenimiento. El repositorio contiene tanto los pesos del adaptador como recursos orientados a flujos RAG.

El modelo resuelve el problema de la falta de conocimiento técnico especializado y de terminología japonesa en los modelos generalistas cuando se les consulta sobre normativa, infraestructura o procedimientos del ferrocarril japonés. Con aproximadamente 11.500 registros de entrenamiento y checkpoints publicados (checkpoint-7000 y checkpoint-7250, este último recomendado por el autor), se posiciona como una herramienta de nicho para educación técnica, investigación y desarrollo de aplicaciones y simuladores ferroviarios.

El tamaño total de los pesos en safetensors es de 7.463.013.674 parámetros, coherente con el modelo base Gemma 4 E4B, y el repositorio ocupa 33,6 GB al incluir múltiples checkpoints y formatos. La licencia es la Gemma License, heredada del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base google/gemma-4-E4B-it) con adaptador LoRA/QLoRA |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye safetensors y GGUF; no se detallan los niveles) |
| Idiomas soportados | ja, en, zh (tradicional), ko, fr, es, pt (brasileño), de |
| Licencia | gemma (Gemma License) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre google/gemma-4-E4B-it, un transformer decoder-only de la familia Gemma 4. El entrenamiento se realizó con QLoRA usando Unsloth y Hugging Face Transformers, lo que permite ajustar el modelo con requisitos de memoria reducidos manteniendo los pesos base congelados y entrenando únicamente las matrices de bajo rango.

El conjunto de entrenamiento consta de aproximadamente 11.500 registros, compuesto principalmente por documentación técnica ferroviaria japonesa: materiales de ingeniería civil y estructuras ferroviarias, ingeniería de vía, señalización y sistemas de seguridad, instalaciones de catenaria, edificación ferroviaria, tecnología de material rodante, sistemas ferroviarios y técnicas de mantenimiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El autor publica dos checkpoints (7000 y 7250) y recomienda el 7250 por su mayor retención de conocimiento técnico y su idoneidad para combinarse con RAG.

## Capacidades

- Generación de texto y respuesta a preguntas técnicas sobre ingeniería ferroviaria japonesa.
- Razonamiento técnico dentro del dominio: interpretación de conceptos de vía, estructuras, señalización y mantenimiento.
- Soporte multilingüe de respuesta en japonés, inglés, chino tradicional, coreano, francés, español, portugués brasileño y alemán, aunque el conocimiento está principalmente en japonés.
- Integración con sistemas RAG: el repositorio incluye recursos destinados a flujos de recuperación aumentada para mejorar la precisión factual.
- Uso conversacional multi-turno heredado del modelo base instruct.
- Capacidades generales del modelo base (código, matemáticas, tool calling) no documentadas específicamente para este adaptador: no disponible.

## Casos de uso

- Asistente de consulta técnica ferroviaria: responder preguntas sobre señalización, vía o estructuras usando prompts en japonés para maximizar la precisión, con verificación posterior contra normativa oficial.
- Sistema RAG de documentación ferroviaria: combinar el adaptador con un índice vectorial de manuales y especificaciones para recuperar y sintetizar respuestas con trazabilidad de fuentes.
- Formación técnica interna: generar material didáctico y explicaciones de conceptos de ingeniería ferroviaria para programas de capacitación de personal.
- Apoyo a la investigación: exploración y resumen de literatura técnica japonesa sobre sistemas ferroviarios y mantenimiento.
- Desarrollo de simuladores ferroviarios: generar descripciones de procedimientos, equipos y escenarios para juegos o simuladores de operación.
- Prototipado de aplicaciones de nicho: backend conversacional para apps de aficionados y profesionales del ferrocarril japonés, con respuestas multilingües cuando el usuario no domina el japonés.
- Traducción técnica asistida: apoyar la comprensión de documentación japonesa en otros idiomas, aceptando menor fidelidad que con prompts en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 7.463 millones de parámetros, en FP16 se requieren aproximadamente 15 GB solo para pesos, y en cuantizaciones de 8 y 4 bits aproximadamente 8 GB y 4-5 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 16-24 GB de VRAM (RTX 4090, A10G, L4) cubriría FP16, y GPUs de 8 GB podrían bastar en cuantización de 4 bits.
- Cabe en GPU de consumo: previsiblemente sí en cuantización de 4 bits en tarjetas de 8 GB o más, aunque no hay confirmación del autor.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF (el repositorio incluye pesos GGUF); vLLM y TGI requerirían conversión o carga del adaptador sobre el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JapanRailwayGuideWatcher | 7.463 M | no disponible | Ferroviario japonés (LoRA sobre Gemma 4 E4B) | gemma | Hugging Face |
| JapanRailwayLLM (mismo autor) | no disponible | no disponible | Ferroviario japonés (modelo hermano) | no disponible | Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Generalista | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El conocimiento está centrado en documentación japonesa; los prompts en otros idiomas pueden producir respuestas menos precisas o incompletas.
- Riesgo de alucinación en detalles normativos, cifras y procedimientos de seguridad; el autor recomienda verificar siempre contra publicaciones oficiales, estándares y documentación de seguridad.
- No sustituye el juicio de ingeniería ni los procedimientos oficiales de seguridad ferroviaria.
- Licencia Gemma: existen condiciones y restricciones de uso comercial que deben revisarse antes de un despliegue en producción.
- No se documentan sesgos específicos, pero el adaptador hereda los del modelo base y los del corpus técnico japonés utilizado.
- No se especifican la longitud de contexto efectiva ni el impacto del ajuste LoRA sobre ella.
- El repositorio incluye múltiples checkpoints; usar el recomendado (7250) para evitar variaciones de calidad entre versiones.

## Enlaces

- [Hugging Face: galakenya/JapanRailwayGuideWatcher](https://huggingface.co/galakenya/JapanRailwayGuideWatcher)
- [Modelo hermano JapanRailwayLLM](https://huggingface.co/galakenya/JapanRailwayLLM)
- [GalaKenya Blog](https://galakenya.blogspot.com/search/label/パソコンネタ)
- [Discord del proyecto](https://discord.gg/2qMvQm66wm)

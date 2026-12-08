# liodon-ai/h2o-danube3-500m-chat-FP8

## Resumen

h2o-danube3-500m-chat-FP8 es una versión cuantizada en FP8 del modelo conversacional h2o-danube3-500m-chat, desarrollado originalmente por H2O.ai y cuantizado por Liodon AI. Se trata de un transformer decoder-only de tipo Llama con 513.590.784 parámetros (aproximadamente 500 millones), orientado a generación de texto y diálogo. La cuantización reduce el peso de los pesos de 1,0 GB a 0,6 GB, manteniendo el esquema de cuantización dinámica FP8 (E4M3) sobre pesos por canal y activaciones por token.

El interés de esta ficha radica en que combina un modelo pequeño y ligero con un formato de cuantización pensado para servir en producción con vLLM, TGI o SGLang sobre GPU con compute capability 8.9 o superior (Ada, Hopper y Blackwell). Al no requerir dataset de calibración, los pesos cuantizados son un cast directo de los originales, lo que evita sesgos introducidos por el conjunto de calibración.

Es relevante para desarrolladores que necesitan desplegar un chatbot ligero con requisitos de memoria reducidos y aprovechar las unidades de cómputo FP8 de las GPU modernas, aunque el modelo base es de tamaño reducido y sus capacidades quedan acotadas a tareas sencillas de conversación y generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 513.590.784 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 dinamico (E4M3), pesos por canal y activaciones por token; lm_head sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base h2o-danube3-500m-chat es un transformer decoder-only de la familia Llama con 500 millones de parámetros, ajustado para conversación. Esta versión FP8 conserva la arquitectura original y solo modifica la representación numérica de los pesos y de las activaciones en tiempo de inferencia. La cuantización se realizó con llm-compressor bajo el esquema FP8_DYNAMIC: los pesos se convierten a FP8 (E4M3) por canal de forma anticipada y las activaciones se cuantizan dinámicamente por token en inferencia. No se empleó dataset de calibración, por lo que los pesos cuantizados son un cast directo de los originales, sin sesgo de calibración. La capa lm_head se deja sin cuantizar por su impacto desproporcionado en la calidad frente a su tamaño reducido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base a partir de la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat.
- Razonamiento básico y respuesta a preguntas simples, limitado por el tamaño del modelo.
- Generación de código y matemáticas elementales, sin garantías de calidad en tareas complejas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Chatbot ligero de atención al cliente: el modelo puede gestionar conversaciones multi-turno sencillas con bajo coste de memoria (0,6 GB de pesos), adecuado para despliegues con muchos usuarios concurrentes en una sola GPU.
- Asistente embebido en aplicaciones de escritorio o móviles: su reducido tamaño permite ejecutarlo en entornos con recursos limitados cuando se dispone de GPU compatible con FP8.
- Generación de respuestas cortas en pipelines de clasificación o enriquecimiento de texto: útil como componente de bajo coste en flujos donde no se requiere razonamiento profundo.
- Prototipado rápido de aplicaciones conversacionales: gracias a la integración con vLLM, TGI y SGLang, se puede levantar un endpoint compatible con OpenAI en minutos.
- Filtrado y resumen de textos breves: el modelo puede condensar o reformular fragmentos cortos en tareas de preprocesamiento.
- Servicio de inferencia de alta concurrencia: la cuantización FP8 reduce el uso de memoria y aprovecha los tensor cores FP8 de GPU Ada/Hopper/Blackwell, lo que mejora el throughput por GPU en cargas ligeras.
- Evaluación comparativa de técnicas de cuantización: sirve como caso de estudio para medir el impacto de FP8 dinámico frente al modelo original en tareas de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB solo para pesos en FP8; el total con caché KV y overhead de runtime depende de la longitud de contexto y del número de peticiones concurrentes (no disponible).
- GPU recomendadas: NVIDIA con compute capability 8.9 o superior (Ada, Hopper, Blackwell): RTX 40-series, L4, L40S, H100, H200, B100, B200, GB10.
- En GPU anteriores a Ada, vLLM y TGI dequantizan a un formato soportado, perdiendo la ventaja de velocidad y memoria del FP8.
- Cabe en GPU de consumo como la RTX 4090 (Ada) y en cualquier GPU con soporte FP8; en GPU sin soporte FP8 el modelo puede ejecutarse pero sin beneficio.
- Opciones de despliegue: vLLM (`vllm serve`), Text Generation Inference (TGI, imagen Docker oficial), SGLang (`python -m sglang.launch_server`).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/h2o-danube3-500m-chat-FP8 | 513.590.784 | No disponible | FP8 dinamico | other | Hugging Face |
| h2oai/h2o-danube3-500m-chat (base) | ~500 M | No disponible | BF16/FP16 original | other | Hugging Face |
| Modelos comparables de ~500 M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría en rendimiento o contexto.

## Limitaciones y advertencias

- Modelo de 500 millones de parámetros: capacidad limitada para razonamiento complejo, matemáticas avanzadas y código de producción.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en preguntas factuales.
- Longitud de contexto no documentada en la información disponible; conviene verificarla antes de usarlo en conversaciones largas.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado fuera del inglés.
- Licencia "other": es necesario revisar los términos del modelo base (h2oai/h2o-danube3-500m-chat) antes de uso comercial.
- La ventaja de FP8 solo se materializa en GPU con compute capability 8.9 o superior; en hardware anterior se produce dequantización y se pierde el beneficio.
- El esquema FP8_DYNAMIC no usa calibración, por lo que no hay sesgo de calibración, pero tampoco hay garantía de que la calidad se mantenga idéntica al modelo original en todas las tareas.
- No se han publicado benchmarks de esta versión cuantizada; la calidad debe validarse en el caso de uso concreto.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/liodon-ai/h2o-danube3-500m-chat-FP8
- Modelo base: https://huggingface.co/h2oai/h2o-danube3-500m-chat
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
- Perfil del autor de la cuantización: https://huggingface.co/liodon-ai

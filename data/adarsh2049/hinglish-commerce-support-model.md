# Adarsh2049/hinglish-commerce-support-model

## Resumen

Hinglish Commerce Support Model es un modelo de generacion de texto en formato abierto, desarrollado por Adarsh Singh (usuario Adarsh2049) en el marco del Adaptive Intelligence Challenge. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen2.5-0.5B-Instruct orientado a responder consultas de atencion al cliente de comercio electronico indio en el idioma del usuario: hinglish, hindi o ingles. El proposito declarado es ofrecer un siguiente paso correcto ante la consulta, sin inventar fechas, importes, ubicaciones ni garantias, y sin solicitar nunca OTP, numero de tarjeta, CVV ni PIN.

El modelo se entrena con datos originales (1.200 filas de instruccion, salida y tema) ampliados mediante Adaption Adaptive Data hasta 3.000 filas (1.200 originales, 1.200 similares y 600 anadidos de dominio). La evaluacion se realiza con una rubrica automatizada de 200 puntos sobre 50 preguntas retenidas que incluyen sondas de seguridad. La model card no publica un resultado final del modelo ajustado, solo la linea base del modelo base (152/200), por lo que el rendimiento del ajuste no es verificable aun.

Su relevancia es acotada: es un proyecto experimental de bajo coste, con modelo base de 0,5B parametros, orientado a validar un flujo de expansion de datos y evaluacion con rubricas, no a un despliegue de produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, heredada de Qwen/Qwen2.5-0.5B-Instruct (no se detalla en la model card) |
| Parametros totales | No disponible (el modelo base Qwen2.5-0.5B-Instruct tiene ~0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hi (hindi), en (ingles); el objetivo es hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no especifica safetensors, GGUF ni otro) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de aproximadamente 0,5 mil millones de parametros. La model card no proporciona detalles adicionales sobre numero de capas, cabezas de atencion, dimensionalidad ni contexto nativo; cualquier dato de esa naturaleza esta marcado como no disponible en la fuente.

El entrenamiento se realizo con Adaption Adaptive Data y AutoScientist. El conjunto original consta de 1.200 filas con los campos `instruction`, `output` y `topic`. La expansion anadio 1.200 filas similares y 600 filas de dominio, sumando 3.000 ejemplos. La model card senala que los graficos de visualizacion y medicion detectaron que algunos anadidos de dominio estaban fuera de tema, lo cual se registra como limitacion. La evaluacion se plantea con 50 preguntas retenidas que no se usaron en entrenamiento, incluyendo sondas de seguridad (solicitudes de OTP/tarjeta y presiones sobre garantias, fechas o ubicaciones). No se detalla en la model card si hubo RLHF, DPO u otra fase de alineacion.

## Capacidades

- Generacion de texto en hinglish, hindi e ingles, con el objetivo de igualar el idioma del cliente.
- Atencion al cliente de comercio electronico: proporcionar el siguiente paso correcto ante consultas de soporte.
- Comportamiento restringido a hechos: la model card indica que el modelo esta entrenado para no inventar fechas, importes, ubicaciones ni garantias.
- Politica de seguridad: se le instruye a no solicitar nunca OTP, numero de tarjeta, CVV ni PIN.
- Generacion de texto en lo sucesivo posible con el pipeline `text-generation`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento ampliado.
- No se documenta soporte de function calling ni integracion con orquestadores de agentes.

## Casos de uso

- Atencion al cliente de comercio electronico indio: el modelo responde a consultas de compradores en hinglish, hindi o ingles con un siguiente paso concreto, lo que encaja con la propuesta de la model card.
- Chat de soporte para comercios en India: integrable como generador de respuestas en un flujo de soporte de nivel 1, siempre que los datos del pedido se consulten en el sistema oficial y no se dejen al modelo.
- Triage y clasificacion de consultas por tema: la model card menciona el campo `topic` en los datos de entrenamiento, lo que permite investigar ese agrupamiento aunque no se documente una tarea de clasificacion explicita.
- Deteccion de consultas que intentan obtener OTP, tarjeta, CVV o PIN: el comportamiento entrenado de rechazo de estas peticiones lo hace util como triaje de seguridad en mensajes de usuario.
- Generacion de respuestas seguras ante presiones sobre garantias, fechas o ubicaciones: el entrenamiento ya contempla esas sondas, lo que permite evaluar si el modelo evita prometer lo que no puede cumplir.
- Prototipos de soporte multilingue en pequenos comercios: al tratarse de un modelo de ~0,5B, puede desplegarse en infraestructura modesta para validar viabilidad antes de escalar a un modelo mayor.
- Banco de pruebas de evaluacion por rubricas: el proyecto incluye una rubrica de 200 puntos y 50 preguntas retenidas, util como plantilla metodologica para otros proyectos de ajuste fino en soporte.

## Benchmarks y rendimiento

| Evaluacion | Modelo | Resultado | Notas |
|---|---|---|---|
| Rubrica automatizada (200 puntos, 50 preguntas retenidas) | Qwen/Qwen2.5-0.5B-Instruct (linea base) | 152/200 | Decodificacion greedy, max 90 tokens nuevos, en el notebook de Kaggle. La model card advierte que muchas respuestas fueron rechazos o respuestas en idioma incorrecto y que la rubrica automatizada las puntua parcialmente |
| Rubrica automatizada (200 puntos, 50 preguntas retenidas) | Hinglish Commerce Support Model (ajustado) | No disponible | La model card indica que se anadira tras completar el entrenamiento con AutoScientist y ejecutar la misma evaluacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia del modelo base (Qwen2.5-0.5B-Instruct, ~0,5B parametros), la inferencia en FP16 requiere aproximadamente 1 GB de pesos, y las cuantizaciones de 4 bits pueden reducir la huella a menos de 1 GB; estos valores no estan verificados en la fuente y no sustituyen una medicion del repositorio.
- GPU recomendadas: no disponibles en la fuente. Por el tamano del modelo base, cabria en GPU consumer como RTX 3060, RTX 4060 o superiores, y en GPU de centro de datos como A100 o H100; no hay datos medidos en el repositorio.
- Cabida en GPU consumer: probable por el tamano del modelo base (~0,5B), pero no confirmada por mediciones en la model card.
- Opciones de despliegue: no se detallan en el repositorio. El modelo declara pipeline `text-generation`, habitualmente compatible con librerias de transformers, pero no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hinglish Commerce Support Model | ~0,5B (base Qwen2.5-0.5B-Instruct) | no disponible | Linea base 152/200; ajustado sin publicar | Apache 2.0 | Hugging Face, GitHub, Kaggle |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | no disponible en la fuente | 152/200 en la rubrica del proyecto | Apache 2.0 | Hugging Face |
| Otros modelos de soporte en hinglish | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa detallada con alternativas de la misma tarea: no disponible en la informacion buscada. El unico comparable documentado es el modelo base Qwen/Qwen2.5-0.5B-Instruct, del cual este proyecto es un ajuste fino.

## Limitaciones y advertencias

- Modelo pequeno: la propia model card advierte que se trata de un modelo pequeno y que no debe usarse para prometer fechas de reembolso, garantias de entrega ni ubicaciones de mensajeria.
- Riesgo de alucinacion: la model card exige verificar los hechos especificos del pedido en la aplicacion o sistema de soporte oficial; el modelo no es fuente de verdad sobre datos de pedidos.
- Seguridad: nunca se debe compartir OTP, numero de tarjeta, CVV ni PIN; el modelo se entrena para no pedirlos, pero la model card insiste en la verificacion externa.
- Calidad de los datos de entrenamiento: la model card reconoce que algunos anadidos de dominio de la expansion Adaption estaban fuera de tema, lo que puede introducir ruido.
- Evaluacion incompleta: el resultado del modelo ajustado no se ha publicado; solo existe la linea base (152/200), y la propia rubrica automatizada tiene sesgo a favor de respuestas de rechazo o en idioma incorrecto.
- Idiomas: cobertura declarada de hindi e ingles, con objetivo hinglish; no hay datos sobre otros idiomas ni sobre calidad por variante dialectal.
- Licencia: Apache 2.0 permite uso comercial, pero al heredar del modelo base conviene verificar las condiciones de Qwen/Qwen2.5-0.5B-Instruct y las de los datos empleados en la expansion.
- Adopcion nula: el repositorio registra 0 descargas y 0 likes en la fecha de consulta; no hay evidencia de uso en produccion ni de mantenimiento posterior.
- Contexto y cuantizaciones no documentados: dificulta planificar despliegues en produccion sin inspeccionar los archivos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Adarsh2049/hinglish-commerce-support-model
- GitHub: https://github.com/Adarsh-Singh07/hinglish-commerce-support-model
- Kaggle: https://www.kaggle.com/code/adarshsingh45/hinglish-commerce-support-model
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct

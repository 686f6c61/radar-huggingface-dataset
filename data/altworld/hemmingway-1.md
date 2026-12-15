# Altworld/Hemmingway-1

## Resumen

Hemmingway-1 es un modelo de generacion de texto de 27.000 millones de parametros desarrollado por Altworld, obtenido mediante ajuste fino del modelo base Qwen/Qwen3.8-27B. Su propuesta es especializarse en escritura cotidiana (mensajes, correos, notas delicadas) con un estilo que suene humano y sin preambulos ni opciones multiples, un problema que el autor considera mal resuelto por los modelos generalistas.

El modelo se distribuye con pesos abiertos bajo licencia CC-BY-NC-4.0 (uso no comercial) y se publica en formato transformers/safetensors, con soporte para endpoints compatibles con la API de OpenAI. La model card reporta resultados propios de evaluacion (CommunicationBench, Human-Likeness, StoryBench) y un tercer puesto en EQ-Bench 4, ademas de datos de velocidad de generacion en su infraestructura alojada.

Es relevante ahora porque el autor ha publicado una version posterior (Hemmingway-1.5) y una variante sin censura para ficcion, y porque el modelo sirve como caso de estudio de ajuste fino de un base Qwen de 27B orientado a una tarea concreta de estilo y utilidad conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5_text`; ajuste fino de Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (segun la model card; recuento de parametros no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion proporcionada. La model card indica que Hemmingway-1 es un ajuste fino (finetune) de Qwen/Qwen3.8-27B, con 27.000 millones de parametros, y que esta orientado a generacion de texto conversacional y escritura creativa. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La unica innovacion destacable documentada es de producto y evaluacion, no de arquitectura: el modelo esta entrenado para responder directamente con el texto solicitado, sin preambulos, listas de opciones ni comentarios envolventes. El autor afirma que en su benchmark interno de noviembre de 2026 la aplicacion alojada reporto una tasa mediana de generacion de 382 tokens por segundo para Hemmingway-1.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en mensajes cotidianos, correos y comunicaciones informales o delicadas.
- Escritura creativa y narrativa (StoryBench), aunque el propio autor reconoce que pierde frente a modelos de historia en narrativa hostil y turnos largos de historia.
- Razonamiento emocional y social, con un tercer puesto reportado en EQ-Bench 4.
- Respuestas directas sin envoltorio: el modelo tiende a devolver el texto pedido en lugar de opciones y explicaciones.
- Compatibilidad con endpoints estilo OpenAI (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Redaccion de mensajes cotidianos: el modelo devuelve directamente el texto para enviar a un casero, un companero o un proveedor, sin preambulos ni alternativas, lo que reduce la edicion manual en flujos de mensajeria.
- Correos profesionales y comunicaciones de trabajo: adecuado para borradores de correo y notas internas gracias a su entrenamiento especifico en "work" y "money and admin", categorias donde el autor reporta ventaja.
- Asistencia en conversaciones dificiles: el modelo destaca en "talking someone round" y en peticiones que requieren reescritura, por lo que encaja en herramientas de ayuda para negociar, reclamar o pedir favores.
- Generacion de ficcion y narrativa breve: con buen rendimiento reportado en StoryBench, puede usarse para relatos y dialogos, aunque no es la mejor opcion para narrativa hostil o tramas largas.
- Integracion via API compatible con OpenAI: permite sustituir llamadas a otros proveedores en aplicaciones existentes cambiando `base_url` y nombre de modelo, sin reescribir el cliente.
- Prototipado de asistentes de escritura en ingles: util para equipos que quieran evaluar un modelo de 27B especializado en estilo humano antes de decidir entre despliegue local o alojado.
- Evaluacion de deteccion de texto IA: el autor lo presenta como referencia de escritura "humana"; la version 1.5 afirma superar detectores como GPTZero y Pangram en 9 de cada 10 casos, lo que lo hace relevante para estudios comparativos (con las cautelas correspondientes).

## Benchmarks y rendimiento

Los datos disponibles son benchmarks propios del autor y un benchmark publico (EQ-Bench 4). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion proporcionada.

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| CommunicationBench (propio, 80 peticiones reales) | Primer puesto | Supera a Fable 5.1 y a GPT-6 Astra por 50 puntos; por delante de Kimi K3, GLM-5.3, Grok 4.6 y DeepSeek V4 Pro |
| Human-Likeness (propio) | Primer puesto | 26 puntos por delante del siguiente modelo |
| Categoria "hard asks" | 72% | Frente al 9% de GPT-6 Astra |
| EQ-Bench 4 (publico) | Tercer puesto | Por delante de GPT-5.5, Opus 4.7 y Opus 4.8; a 12 puntos del mejor |
| StoryBench (propio) | Nivel de Kimi K3 | Por delante de Qwen3.8-Max y DeepSeek V4 Pro; 504 puntos por encima del modelo base |
| Velocidad (app alojada, noviembre 2026) | 382 tok/s mediana | Medido en la infraestructura del autor |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 54,7 GB, lo que da una referencia del peso en disco de los pesos publicados, pero no se detallan cuantizaciones ni requisitos oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles con la API de OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 382 tokens por segundo de mediana en la aplicacion alojada del autor (noviembre de 2026); no hay datos de latencia en local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hemmingway-1 | 27B | no disponible | 1.º en CommunicationBench y Human-Likeness propios; 3.º en EQ-Bench 4 | CC-BY-NC-4.0 | Pesos en Hugging Face y API alojada |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | 504 puntos por debajo en StoryBench segun el autor | no disponible | Hugging Face |
| Hemmingway-1.5 | no disponible | no disponible | El autor afirma superar detectores de IA en 9 de 10 casos | no disponible | Hugging Face (HemingwayAI/Hemmingway-1.5) |
| Hemmingway-1-Unlocked | no disponible | no disponible | Variante sin censura para ficcion 18+ y SillyTavern | no disponible | Hugging Face (HemingwayAI/Hemmingway-1-Unlocked) |

Las comparaciones con modelos como Fable 5.1, GPT-6 Astra, Kimi K3, GLM-5.3, Grok 4.6, DeepSeek V4 Pro, Qwen3.8-Max, GPT-5.5 y Opus 4.7/4.8 provienen exclusivamente de benchmarks declarados por el autor y no se acompanan de cifras detalladas por modelo.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa; esto afecta a cualquier producto o servicio que integre el modelo.
- Solo ingles declarado: no hay soporte multilingue verificado ni datos para castellano.
- Los benchmarks principales (CommunicationBench, Human-Likeness, StoryBench) son propios del autor y no han sido replicados de forma independiente; deben interpretarse con cautela.
- El autor reconoce debilidad en narrativa hostil y en turnos largos de historia frente a modelos especializados en historia.
- Riesgo de alucinacion no cuantificado; no se publican evaluaciones de factualidad ni de seguridad.
- No se dispone de informacion sobre sesgos, filtros de contenido ni comportamiento en dominios sensibles.
- No se documentan requisitos de hardware ni cuantizaciones oficiales, lo que dificulta planificar un despliegue local.
- El autor promociona en la propia model card su API de pago y su aplicacion, por lo que los datos de rendimiento y velocidad provienen de su infraestructura.
- Existe una version posterior (Hemmingway-1.5) y una variante sin censura; conviene evaluar cual usar antes de fijar la version 1 en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Altworld/Hemmingway-1
- Version posterior Hemmingway-1.5: https://huggingface.co/HemmingwayAI/Hemmingway-1.5
- Variante sin censura: https://huggingface.co/HemmingwayAI/Hemmingway-1-Unlocked
- Codigo en GitHub: https://github.com/lukeckprobierts/Hemmingway-1
- Aplicacion: https://hemmingway.io
- Benchmark de velocidad de escritura: https://hemmingway.io/speed/
- API en la nube: https://cloud.hemmingway.io/
- Chat en la nube: https://cloud.hemmingway.io/chat/
- Precios de la nube: https://cloud.hemmingway.io/pricing/
- Aplicacion web: https://hemmingway.io/app/
- Sitio de la variante sin censura: https://wise.hemmingway.io/

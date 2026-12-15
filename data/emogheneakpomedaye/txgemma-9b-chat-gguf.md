# EmogheneAkpomedaye/txgemma-9b-chat-GGUF

## Resumen

TxGemma 9B Chat es un modelo de lenguaje especializado en terapéutica y desarrollo de fármacos, desarrollado por Google a partir de la familia Gemma. Está diseñado para procesar y comprender información relacionada con distintas modalidades terapéuticas y dianas: moléculas pequeñas, proteínas, ácidos nucleicos, enfermedades y líneas celulares. Esta ficha corresponde a la versión cuantizada en formato GGUF del modelo original `google/txgemma-9b-chat`, publicada por el usuario EmogheneAkpomedaye y cuantizada por bartowski.

El modelo cuenta con 9.241.705.984 parámetros y una longitud de contexto de 8192 tokens. Está ajustado para capacidades conversacionales y multi-turno, lo que lo hace adecuado para aplicaciones de investigación biomédica que requieren interacción iterativa. Su relevancia radica en ser una de las pocas alternativas abiertas orientadas específicamente al dominio farmacéutico, aunque su licencia restrictiva (Health AI Developer Foundations) condiciona su uso comercial.

La versión GGUF facilita el despliegue en entornos locales mediante llama.cpp y herramientas compatibles, reduciendo la barrera de entrada para investigadores que necesitan ejecutar el modelo sin infraestructura de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma; detalles específicos no disponibles) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | GGUF (múltiples niveles de cuantización; niveles concretos no disponibles) |
| Idiomas soportados | Inglés (en) |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Transformer de la familia Gemma de Google, con 9.241 millones de parámetros. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que el modelo está ajustado para capacidades conversacionales y multi-turno, lo que sugiere una fase de fine-tuning orientada al diálogo.

La especialización en dominio terapéutico implica que el modelo ha sido entrenado o ajustado con datos relacionados con moléculas pequeñas, proteínas, ácidos nucleicos, enfermedades y líneas celulares. No se dispone de información sobre innovaciones técnicas específicas como decodificación especulativa o mecanismos de atención lineal. La versión GGUF fue generada con llama.cpp (release b4944) por bartowski.

## Capacidades

- Generación de texto en inglés con orientación a dominio biomédico y farmacéutico.
- Comprensión de información sobre moléculas pequeñas, proteínas, ácidos nucleicos, enfermedades y líneas celulares.
- Conversación multi-turno y ajuste para diálogo.
- Procesamiento de contexto de hasta 8192 tokens.
- No se dispone de información sobre soporte de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de investigación farmacéutica: el modelo puede mantener conversaciones multi-turno sobre dianas terapéuticas y modalidades, aprovechando su contexto de 8192 tokens para conservar el hilo de una consulta compleja sobre una molécula o enfermedad concreta.
- Exploración de propiedades de moléculas pequeñas: un investigador puede formular preguntas en lenguaje natural sobre características de compuestos y obtener respuestas contextualizadas dentro de un flujo conversacional.
- Análisis de líneas celulares y enfermedades: el modelo puede asistir en la interpretación de información descriptiva sobre líneas celulares y patologías, sirviendo como punto de partida para revisiones preliminares.
- Prototipado de pipelines de descubrimiento de fármacos: al estar en formato GGUF, puede integrarse en entornos locales de investigación para generar hipótesis o resúmenes sobre candidatos terapéuticos sin depender de servicios en la nube.
- Educación y formación en biomedicina: el modelo puede actuar como tutor conversacional para explicar conceptos sobre modalidades terapéuticas y dianas, con la ventaja de ejecutarse localmente.
- Generación de borradores de documentación técnica: puede redactar resúmenes o descripciones preliminares sobre entidades biomédicas, que luego un experto revisa y valida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 9.241 millones de parámetros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 5-6 GB de VRAM, las de 8 bits alrededor de 10 GB y las de 16 bits en torno a 18-19 GB (estimaciones generales, no confirmadas en la información proporcionada).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el formato GGUF está pensado para facilitar la ejecución en hardware de consumo mediante llama.cpp.
- Opciones de despliegue: llama.cpp (release b4944 citada), LM Studio (el modelo aparece en su programa de modelos comunitarios) y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| TxGemma 9B Chat (GGUF) | 9.241 M | 8192 tokens | Terapéutica y desarrollo de fármacos | health-ai-developer-foundations | GGUF |
| google/txgemma-9b-chat | 9.241 M (según base) | 8192 tokens | Terapéutica y desarrollo de fármacos | health-ai-developer-foundations | Pesos originales (no disponible el formato exacto) |
| Alternativas de propósito general de tamaño similar | No disponible | No disponible | Generalista | Variable | Variable |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos específicos del mismo dominio en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: el uso está sujeto a los términos de Health AI Developer Foundations, que requieren aceptación explícita y pueden limitar el uso comercial. Es imprescindible revisar dichos términos antes de cualquier despliegue en producción.
- Idioma: el modelo solo soporta inglés, lo que limita su uso en entornos en castellano u otros idiomas.
- Contexto limitado a 8192 tokens, insuficiente para documentos biomédicos extensos sin estrategias de troceado.
- Riesgo de alucinación: como modelo de lenguaje, puede generar información biomédica incorrecta o inventada; en un dominio sensible como el farmacéutico, toda salida debe ser validada por expertos.
- Sesgos conocidos: no se dispone de información específica sobre sesgos en la documentación proporcionada.
- La model card incluye avisos de LM Studio sobre la responsabilidad de los modelos comunitarios y la ausencia de garantías de precisión o idoneidad.
- Este repositorio es una cuantización comunitaria (bartowski) y no el modelo oficial de Google; conviene verificar la fidelidad de la cuantización frente al modelo base.
- No se dispone de información sobre soporte de tool calling ni capacidades de agente, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EmogheneAkpomedaye/txgemma-9b-chat-GGUF
- Modelo base: https://huggingface.co/google/txgemma-9b-chat
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- llama.cpp release b4944: https://github.com/ggerganov/llama.cpp/releases/tag/b4944
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
- Discord de LM Studio: https://discord.gg/aPQfnNkxGC

# DICPlay/RusMind-4.5.4-Momentum

## Resumen

RusMind 4.5.4 · Momentum es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por DICPlay, un laboratorio ruso centrado en modelos ligeros para ejecución local. Se trata de un fine-tuning del modelo base google/gemma-4-E2B-it, con un total de 4.647.450.147 parámetros, de los cuales aproximadamente 2.000 millones se activan por token durante la inferencia. El modelo está diseñado para funcionar en dispositivo (on-device), sin conexión a internet, en portátiles, ordenadores de sobremesa y teléfonos móviles.

El modelo resuelve el problema de disponer de un asistente conversacional en ruso de calidad en entornos con recursos limitados o sin conectividad. Su relevancia actual radica en que, según el autor, ocupa el primer puesto en el benchmark independiente MERA v2 (Multimodal Evaluation for Russian-language Architectures) entre modelos de hasta 5.000 millones de parámetros en las categorías de cultura y regiones de Rusia, y en tareas centradas en el ser humano. Supera, siempre según la model card, a modelos con 4 a 12 veces más parámetros activos.

La distribución se realiza exclusivamente en formato GGUF, orientada a llama.cpp, LM Studio y Ollama. Soporta ruso e inglés, y su licencia es propietaria (rusmind-license), con requisito de contacto para uso organizacional. Existe una versión posterior, RusMind 4.7 · Momentum, que el propio autor recomienda como reemplazo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), basada en google/gemma-4-E2B-it |
| Parámetros totales | 4.647.450.147 |
| Parámetros activos | Aproximadamente 2.000 millones (según la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repositorio contiene archivos GGUF, pero no se detallan los niveles) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (propietaria, con contacto para organizaciones) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-E2B-it, una arquitectura Mixture of Experts con 4.647 millones de parámetros totales y aproximadamente 2.000 millones activos por token. La naturaleza MoE permite que, pese al tamaño total, el coste computacional por token sea comparable al de un modelo denso de 2.000 millones de parámetros, lo que explica su viabilidad en dispositivos móviles y navegadores. El fine-tuning realizado por DICPlay está orientado a mejorar el rendimiento en ruso: lógica, acertijos, habla coloquial rusa, comprensión de personajes, puntuación, creatividad con restricciones de longitud y conocimiento de fechas históricas de Rusia.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card no detalla innovaciones técnicas adicionales más allá de la propia arquitectura MoE heredada del modelo base. El autor menciona que la versión 4.5.4 es la mejor del ciclo 4.5 en lógica, acertijos y conversación coloquial rusa, con corrección de puntuación y capacidad de señalar errores en las preguntas del usuario.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con especial énfasis en el ruso coloquial.
- Razonamiento lógico y resolución de acertijos y adivinanzas.
- Comprensión de personajes y de la persona a la que se dirige la pregunta (atribución de destinatario).
- Tareas creativas con requisitos precisos de longitud.
- Corrección ortográfica y de puntuación en ruso.
- Conocimiento de fechas clave de la historia de Rusia, incluyendo la detección de errores en la formulación de la pregunta.
- Comprensión de humor, personajes y palabras con significados opuestos (antonimia).
- Seguimiento de instrucciones complejas y llamada a herramientas (tool calling), según la model card.
- Ejecución local sin conexión (on-device, offline).
- No se menciona soporte de visión, audio ni modo de razonamiento extendido (thinking mode) para esta versión concreta.

## Casos de uso

- Asistente conversacional offline en ruso: el modelo puede gestionar diálogos multi-turno en un portátil o teléfono sin conexión, gracias a su naturaleza MoE con 2.000 millones de parámetros activos, adecuado para entornos con conectividad limitada o requisitos de privacidad.
- Corrección y mejora de textos en ruso: útil para revisar ortografía, puntuación y estilo en documentos, correos o publicaciones, aprovechando su entrenamiento específico en gramática rusa.
- Atención al cliente en ruso con despliegue local: integrable en centros de contacto que requieran procesamiento en el propio dispositivo por motivos de confidencialidad, con soporte de tool calling para consultar sistemas internos.
- Educación y tutoría histórica: responde preguntas sobre fechas y eventos de la historia de Rusia y señala errores en las preguntas, lo que lo hace adecuado para aplicaciones educativas de repaso.
- Generación creativa con restricciones: redacción de cuentos, poemas o textos publicitarios con límites exactos de longitud, gracias a su capacidad declarada de cumplir requisitos precisos de extensión.
- Prototipado rápido en navegador: al ejecutarse en el navegador y en teléfonos, sirve para demos y pruebas de concepto de asistentes en ruso sin infraestructura de servidor.
- Procesamiento de lenguaje natural en inglés y ruso en pipelines ligeros: tareas de clasificación, resumen o reescritura en entornos con GPU de consumo.

## Benchmarks y rendimiento

La model card proporciona datos del benchmark MERA v2, aunque de forma parcial y en su mayoría referidos a otras versiones de la familia RusMind. Para el modelo 4.5.4 · Momentum se indica que es número 1 en cultura y regiones de Rusia entre modelos de hasta 5.000 millones de parámetros, y número 1 en tareas centradas en el ser humano en la misma franja. No se ofrece la puntuación numérica exacta de este modelo concreto en MERA v2. Los datos numéricos disponibles corresponden a otras versiones:

| Modelo | Parámetros | MERA v2 (puntuación) |
|---|---|---|
| RusMind 4.7 · Momentum | 4.600 millones (2.000 activos) | 0,136 |
| RusMind 4.7 · Vspyshka | 7.500 millones | 0,191 |
| Qwen3.5-9B · Alibaba | 9.000 millones | 0,186 |
| Gemma 4 E4B · Google | 8.000 millones | 0,170 |
| RuadaptQwen3-32B | 32.000 millones | 0,163 |
| Zero-Mistral | 24.000 millones | 0,160 |
| T-lite · T-Bank | 8.000 millones | 0,130 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para RusMind 4.5.4 · Momentum en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.647 millones de parámetros totales y aproximadamente 2.000 millones activos, una cuantización GGUF de 4 bits requeriría del orden de 3 a 4 GB de memoria, aunque el autor no confirma cifras.
- GPU recomendadas: no especificadas. El modelo está pensado para ejecución en CPU y en hardware de consumo; la model card menciona portátiles, ordenadores convencionales y teléfonos.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB de VRAM o más, aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, y ejecución en navegador según el autor.
- Latencia y throughput: no disponibles. El autor afirma que "vuela" en navegador y teléfono, pero no aporta métricas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MERA v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind 4.5.4 · Momentum | 4.600 millones (2.000 activos) | No disponible | No disponible (top en su franja según autor) | rusmind-license (propietaria) | GGUF en Hugging Face |
| Gemma 4 E4B · Google | 8.000 millones | No disponible | 0,170 | Términos de Google | Pesos abiertos |
| Qwen3.5-9B · Alibaba | 9.000 millones | No disponible | 0,186 | Apache 2.0 (previsible, no confirmado) | Pesos abiertos |
| T-lite · T-Bank | 8.000 millones | No disponible | 0,130 | No disponible | No disponible |

La comparación directa con 4.5.4 · Momentum es limitada porque no se publica su puntuación MERA v2. El autor sitúa al modelo por delante de T-lite, Gemma 4 E4B y Qwen3.5-9B en las categorías de cultura y regiones y en tareas centradas en el ser humano, dentro de la franja de hasta 5.000 millones de parámetros.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al estar especializado en ruso y en historia y cultura de Rusia, puede presentar sesgos culturales y geográficos derivados del corpus de entrenamiento.
- Riesgo de alucinación: no cuantificado. Como todo modelo generativo, puede inventar datos, especialmente en fechas históricas o detalles factuales, pese a su entrenamiento específico en ese dominio.
- Limitaciones de contexto e idioma: solo ruso e inglés; la longitud de contexto no se especifica, lo que impide planificar aplicaciones con documentos largos. El rendimiento en idiomas distintos del ruso y el inglés no está garantizado.
- Restricciones de licencia: la licencia rusmind-license es propietaria y exige contacto con el autor para uso organizacional; no es una licencia de código abierto y puede limitar el uso comercial sin acuerdo previo.
- Caveat de producción: el autor recomienda migrar a RusMind 4.7 · Momentum, lo que sugiere que 4.5.4 es una versión superada. No se detallan niveles de cuantización ni archivos concretos del repositorio, lo que complica la selección para despliegue.
- Verificación de benchmarks: las afirmaciones de liderazgo en MERA v2 provienen del propio autor y no se acompañan de la puntuación numérica del modelo, por lo que no son verificables de forma independiente con la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-4.5.4-Momentum
- Versión recomendada 4.7 · Momentum: https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Sitio del proyecto: https://rusmind.ru
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
- Modelo RusMind 4.7 · Sokol: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo RusMind 4.7 · Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7

# DICPlay/RusMind-4.5-Momentum

## Resumen

RusMind 4.5 · Momentum es un modelo de lenguaje ligero desarrollado por DICPlay, un proyecto que se presenta como "IA nacional" rusa. Se trata de un ajuste fino (fine-tune) del modelo base google/gemma-4-E2B-it, orientado específicamente a tareas en ruso y con un enfoque claro en inferencia local y sin conexión: el modelo está pensado para ejecutarse en portátiles, ordenadores de sobremesa convencionales y teléfonos móviles mediante llama.cpp y GGUF.

El modelo cuenta con aproximadamente 4.650 millones de parámetros totales y, según la model card, activa unos 2.000 millones durante la generación, lo que sugiere una arquitectura de mezcla de expertos (MoE) heredada del modelo base Gemma 4 E2B. Su propuesta de valor es ofrecer un rendimiento en ruso competitivo frente a modelos mucho más grandes, con especial énfasis en cultura y regiones de Rusia, comprensión de personas, corrección ortográfica y de puntuación, y llamada a herramientas.

La relevancia actual del modelo reside en su posicionamiento dentro del benchmark MERA v2, el principal ranking independiente de modelos en ruso, donde DICPlay afirma que Momentum lidera varias categorías entre modelos de hasta 5.000 millones de parámetros. La model card, no obstante, dirige explícitamente al usuario hacia versiones posteriores (4.7) de la familia, lo que conviene tener en cuenta al evaluar su adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de google/gemma-4-E2B-it |
| Parametros totales | 4.647.450.147 |
| Parametros activos | Aproximadamente 2.000 millones (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones estándar de llama.cpp; niveles concretos no especificados) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (licencia propia, marcada como "other") |
| Formato de pesos | GGUF (librería gguf; repo de 18,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer con mezcla de expertos de la familia Gemma 4. DICPlay no detalla en la model card el proceso de ajuste: no se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La información disponible se limita a afirmar que el "generación 4.5" es "sustancialmente más fuerte que el modelo base en tareas rusas", con mejoras en puntuación y ortografía, comprensión de personajes e interlocutores, y llamada a herramientas en el formato correcto.

La innovación técnica más destacable que se menciona es la eficiencia de activación: aunque el modelo tiene 4.600 millones de parámetros, solo unos 2.000 millones se activan por token, lo que permite su ejecución en dispositivos de gama consumer y en el navegador. No se documentan otras innovaciones como decodificación especulativa o atención lineal. El formato de distribución es exclusivamente GGUF, lo que confirma que el objetivo es la inferencia local mediante llama.cpp y herramientas compatibles.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con especial atención a la corrección ortográfica y de puntuación.
- Razonamiento y comprensión de instrucciones complejas, incluyendo seguimiento de instrucciones de varios pasos.
- Llamada a herramientas (tool calling / function calling) en el formato correcto, según la model card.
- Comprensión de personajes, humor, acertijos, lenguaje coloquial ruso y palabras dialectales de distintas regiones de Rusia.
- Conocimiento cultural y geográfico específico de Rusia, destacado como punto fuerte en MERA v2.
- Capacidades "humanocéntricas": comprensión de personas e interacción social.
- Ejecución en dispositivo (on-device) y sin conexión, incluyendo navegador y teléfono.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking) para esta versión.

## Casos de uso

- Asistentes conversacionales en ruso sin conexión: el modelo puede desplegarse en un portátil o teléfono mediante llama.cpp y mantener conversaciones multi-turno sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Corrección y edición de textos en ruso: dado su énfasis en ortografía y puntuación, encaja en herramientas de revisión de documentos, publicaciones o correos electrónicos para hablantes nativos.
- Atención al cliente en ruso: puede gestionar diálogos con contexto conversacional y llamar a herramientas para consultar pedidos o estados, integrándose en un backend que exponga funciones mediante tool calling.
- Aplicaciones educativas y de divulgación cultural: su conocimiento de regiones, dialectos y cultura rusa lo hace útil para chatbots educativos o guías interactivas sobre Rusia.
- Procesamiento por lotes en local: al ser GGUF y ligero, puede ejecutarse en un PC de sobremesa para tareas de generación de texto, resumen o clasificación sin coste de API.
- Prototipado rápido de agentes: su soporte de function calling permite construir agentes multi-paso en fase de desarrollo sin depender de infraestructura cloud.
- Aplicaciones móviles con IA integrada: su tamaño reducido y activación parcial lo hacen viable para funciones de texto dentro de apps Android o iOS mediante bindings de llama.cpp.

## Benchmarks y rendimiento

La model card no presenta una tabla de resultados específica para Momentum 4.5. Menciona de forma cualitativa que lidera categorías de MERA v2 entre modelos de hasta 5.000 millones de parámetros (cultura y regiones de Rusia, tareas humanocéntricas) y que supera a A-Vibe de Avito (8.000 millones), Zero-Mistral-Small (24.000 millones) y Gemma 4 E2B en puntuación global, pero no se proporcionan las cifras concretas de Momentum. Las cifras numéricas que aparecen en la model card corresponden a otras versiones de la familia (Vspyshka 4.7 con 0,191; Sokol 4.7 con 0,279) y no deben atribuirse a este modelo.

No se han publicado resultados de benchmarks detallados de Momentum 4.5 en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo GGUF de ~4.600 millones de parámetros con activación parcial de ~2.000 millones puede ejecutarse con cuantizaciones Q4 en torno a 3-4 GB de memoria, aunque esta cifra no está confirmada por el autor.
- GPU recomendadas: no especificadas. Por su orientación on-device, se espera que funcione en CPU y en GPU integradas; en GPU dedicadas, modelos consumer como RTX 3060, RTX 4060 o superiores serían suficientes para cuantizaciones bajas.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPU con 6-8 GB de VRAM o más, aunque no hay confirmación oficial.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y cualquier runtime compatible con GGUF. La model card menciona endpoints compatibles.
- Latencia y throughput: no disponibles. El autor afirma que "vuela" en navegador y teléfono, pero no aporta métricas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MERA v2 (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind 4.5 Momentum | 4,6 B totales / ~2 B activos | no disponible | no disponible (cifra concreta) | rusmind-license | GGUF en Hugging Face |
| T-lite (T-Bank) | ~8 B | no disponible | 0,130 (según model card) | no disponible | no disponible |
| Gemma 4 E4B (Google) | ~8 B | no disponible | 0,170 (según model card) | no disponible | no disponible |
| Qwen3.5-9B (Alibaba) | ~9 B | no disponible | 0,186 (según model card) | no disponible | no disponible |

Nota: las cifras de MERA de la tabla corresponden a los modelos comparados según la model card de RusMind; no se dispone del valor numérico de Momentum 4.5. La comparación debe tomarse con cautela porque procede del propio autor del modelo.

## Limitaciones y advertencias

- La model card recomienda explícitamente migrar a RusMind 4.7, lo que sugiere que Momentum 4.5 es una versión superada dentro de la familia.
- Solo soporta ruso e inglés; no hay soporte documentado de otros idiomas, lo que limita su uso en entornos multilingües.
- No se especifica la longitud de contexto, un dato crítico para evaluar su idoneidad en tareas de contexto largo.
- La licencia es propia ("rusmind-license") y está marcada como "other"; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial, y la model card indica que las organizaciones deben contactar para obtener licencia.
- No se documentan sesgos conocidos, pero al estar especializado en ruso y en contenidos culturales de Rusia, puede reflejar sesgos culturales y geográficos de sus datos de entrenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño, especialmente en tareas de conocimiento factual fuera de su dominio.
- Las afirmaciones de rendimiento proceden del propio autor y se basan en un único benchmark (MERA v2); no hay validación independiente adicional en la información disponible.
- No se detallan los datos de entrenamiento ni el proceso de alineación, lo que dificulta evaluar riesgos de seguridad y sesgo.
- El repositorio tiene 18,6 GB, lo que implica que incluye múltiples cuantizaciones; conviene seleccionar el archivo adecuado al hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-4.5-Momentum
- Demo oficial: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Versión posterior recomendada (4.7 Momentum): https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Familia RusMind: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1, https://huggingface.co/DICPlay/RusMind-Malysh-4.7, https://huggingface.co/DICPlay/RusMind-Vspyshka, https://huggingface.co/DICPlay/RusMind-Sokol-4.7, https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU

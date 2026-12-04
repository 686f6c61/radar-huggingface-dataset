# DICPlay/RusMind-4.5-Momentum

## Resumen

RusMind 4.5 · Momentum es un modelo de lenguaje de la familia RusMind, desarrollado por DICPlay y orientado a ejecución local ("on-device") sin conexión a internet. Se trata de un fine-tuning del modelo base google/gemma-4-E2B-it, distribuido principalmente en formato GGUF para su uso con llama.cpp, Ollama y LM Studio. El modelo está especializado en ruso e inglés y su propuesta central es ofrecer un rendimiento competitivo en tareas en ruso con un coste computacional reducido.

El modelo cuenta con 4.647.450.147 parámetros totales según los pesos en safetensors, aunque la model card indica que en cada respuesta se activan aproximadamente 2.000 millones, lo que sugiere una arquitectura de mezcla de expertos (MoE) heredada del modelo base. Esta relación entre parámetros totales y activos explica su idoneidad para dispositivos de consumo, incluyendo teléfonos y navegadores.

Su relevancia actual radica en su posicionamiento en el benchmark ruso MERA v2, donde la familia RusMind reclama el primer puesto entre modelos de hasta 5.000 millones de parámetros en las categorías de cultura y regiones de Rusia, así como en tareas centradas en el ser humano. No obstante, la model card dirige explícitamente a los usuarios hacia versiones posteriores (4.7) de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de google/gemma-4-E2B-it |
| Parametros totales | 4.647.450.147 |
| Parametros activos | Aproximadamente 2.000 millones (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (licencia propia, marcada como "other") |
| Formato de pesos | GGUF (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-E2B-it, un transformer con mezcla de expertos que activa aproximadamente 2.000 millones de parámetros por token sobre un total de 4.647 millones. DICPlay lo ha sometido a un fine-tuning orientado a mejorar el rendimiento en ruso, según la model card, con mejoras en ortografía y puntuación, comprensión de personajes y del interlocutor, y llamada a herramientas en el formato correcto.

La model card menciona que el modelo comprende acertijos, humor, habla coloquial rusa y palabras dialectales de distintas regiones del país. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones arquitectónicas propias más allá de la herencia del modelo base.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento y comprensión de instrucciones complejas, con especial énfasis en tareas en ruso.
- Llamada a herramientas (tool calling) en el formato correcto, según la model card.
- Comprensión de humor, acertijos, personajes y habla coloquial rusa.
- Reconocimiento de palabras dialectales de regiones de Rusia.
- Corrección de ortografía y puntuación en ruso.
- Ejecución local sin conexión a internet en portátiles, ordenadores de sobremesa y teléfonos.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) para esta versión.

## Casos de uso

- Asistentes conversacionales en ruso para atención al cliente: el modelo puede mantener diálogos multi-turno con un consumo de recursos reducido, adecuado para despliegues en servidores modestos o incluso en el dispositivo del usuario.
- Corrección ortográfica y de puntuación en ruso: útil para herramientas de edición, procesadores de texto o pipelines de publicación que necesiten normalizar textos en ruso.
- Procesamiento de lenguaje natural en regiones de Rusia: su entrenamiento en dialectos y cultura regional lo hace adecuado para aplicaciones de contenido local, turismo o administración pública.
- Integración en aplicaciones de escritorio y móviles sin conexión: al distribuirse en GGUF y ejecutarse con llama.cpp u Ollama, puede embeberse en herramientas que operen en entornos sin red.
- Automatización con llamada a herramientas: su soporte de tool calling permite construir agentes sencillos que consulten APIs o ejecuten acciones en flujos de trabajo.
- Prototipado rápido y experimentación: su tamaño reducido y su licencia propia permiten evaluar el modelo en entornos de investigación con hardware de consumo.
- Filtrado y clasificación de contenido en ruso: puede emplearse para tareas de moderación o etiquetado semántico en pipelines de datos.

## Benchmarks y rendimiento

La model card no proporciona resultados numéricos específicos para RusMind 4.5 · Momentum en MERA v2 ni en otros benchmarks. Las cifras mencionadas corresponden a otras versiones de la familia (4.7 · Вспышка, 4.7 · Сокол) y no deben atribuirse a este modelo. Para 4.5 · Momentum solo se afirma que es el número 1 entre modelos de hasta 5.000 millones de parámetros en cultura y regiones de Rusia, y en tareas centradas en el ser humano, sin cifras concretas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al activarse unos 2.000 millones de parámetros, las cuantizaciones GGUF de 4 bits deberían situarse en torno a 2,5-3 GB de memoria; las de 8 bits, en torno a 5 GB (estimación basada en el tamaño del modelo, no confirmada por el autor).
- GPU recomendadas: no disponibles. Por tamaño, debería funcionar en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y superiores, así como en GPUs integradas de portátiles modernos.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs con 6 GB o más de VRAM en cuantización de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (mencionados en la model card); también es compatible con endpoints según los tags.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MERA v2 (general) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind 4.5 · Momentum | 4,6 mM totales / ~2 mM activos | no disponible | no disponible para esta versión | rusmind-license | GGUF en Hugging Face |
| T-lite (T-Bank) | ~8 mM | no disponible | 0,130 (según model card, para Вспышка 4.7) | no disponible | no disponible |
| Gemma 4 E4B (Google) | ~8 mM | no disponible | 0,170 (según model card) | no disponible | no disponible |
| Qwen3.5-9B (Alibaba) | ~9 mM | no disponible | 0,186 (según model card) | no disponible | no disponible |

Nota: los valores de MERA v2 de la tabla corresponden a comparaciones publicadas por el autor para la versión 4.7 · Вспышка, no para 4.5 · Momentum. No se dispone de datos comparativos directos para esta versión.

## Limitaciones y advertencias

- La model card recomienda explícitamente migrar a RusMind 4.7 · Momentum, lo que sugiere que esta versión 4.5 ha quedado desactualizada.
- La licencia "rusmind-license" es propia y marcada como "other"; es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- El modelo solo soporta ruso e inglés; no se documentan otros idiomas.
- No se especifica la longitud de contexto, lo que dificulta planificar aplicaciones con documentos largos.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se documentan medidas específicas de mitigación.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Para uso organizacional se indica contacto directo con el autor, lo que sugiere condiciones adicionales no detalladas.
- El rendimiento en benchmarks solo está respaldado por afirmaciones cualitativas del autor para esta versión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-4.5-Momentum
- Demo: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Versión posterior recomendada: https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
- Otros modelos de la familia: https://huggingface.co/DICPlay/RusMind-Sokol-4.7, https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7, https://huggingface.co/DICPlay/RusMind-Malysh-4.7, https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1, https://huggingface.co/DICPlay/RusMind-Vspyshka, https://huggingface.co/DICPlay/RusMind-Znanie

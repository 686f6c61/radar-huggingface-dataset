# DICPlay/RusMind-4.6.5-Momentum

## Resumen

RusMind 4.6.5 · Momentum es un modelo de lenguaje conversacional en ruso e inglés desarrollado por DICPlay, concebido como un ajuste fino (finetune) del modelo base google/gemma-4-E2B-it. Se distribuye principalmente en formato GGUF para su ejecución local mediante llama.cpp, LM Studio u Ollama, con un enfoque claro en inferencia on-device y sin conexión: portátiles, ordenadores de sobremesa convencionales y teléfonos móviles. El modelo forma parte de una familia denominada RusMind, con variantes como Zernyshko, Malysh, Vspyshka, Sokol y Znanie.

Según la model card, el modelo cuenta con 4,6 mil millones de parámetros totales, de los cuales aproximadamente 2 mil millones permanecen activos durante la generación, lo que sugiere una arquitectura de mezcla de expertos (MoE) heredada del modelo base Gemma 4 E2B. Esta relación entre parámetros totales y activos explica su idoneidad para despliegues con recursos limitados. El autor destaca mejoras frente a versiones anteriores de la misma línea en seguimiento de instrucciones complejas, razonamiento lógico, uso de herramientas y ortografía y puntuación en ruso.

La relevancia actual del modelo radica en su posicionamiento dentro del ecosistema ruso de IA open source: el autor cita resultados del benchmark independiente MERA v2, gestionado por el Alianza en el ámbito de la IA (con participación de Sber, Yandex, MTS y VK, entre otros), donde afirma que RusMind Momentum ocupa el primer puesto por puntuación global entre modelos de hasta 5 mil millones de parámetros. La licencia es propietaria (rusmind-license), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de google/gemma-4-E2B-it |
| Parametros totales | 4.647.450.147 (4,6 mil millones) |
| Parametros activos | Aproximadamente 2 mil millones durante la inferencia (según model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio distribuye pesos cuantizados; no se detallan los niveles concretos en la información disponible) |
| Idiomas soportados | Ruso (ru) e inglés (en); la model card menciona comprensión de japonés con matices de cortesía según una evaluación externa |
| Licencia | rusmind-license (licencia propietaria, catalogada como "other") |
| Formato de pesos | GGUF (librería gguf, orientada a llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye como un finetune del modelo google/gemma-4-E2B-it, una arquitectura de mezcla de expertos con 4,6 mil millones de parámetros totales y aproximadamente 2 mil millones activos por token generado. Esta configuración MoE permite que el coste computacional por token sea notablemente inferior al de un modelo denso del mismo tamaño total, lo que facilita su ejecución en dispositivos con recursos moderados. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente se indica que se trata de un ajuste fino del modelo base con relación "finetune".

En cuanto a innovaciones técnicas, la información disponible no describe mecanismos específicos como decodificación especulativa o atención lineal. El autor sí menciona mejoras cualitativas en el seguimiento de instrucciones con múltiples requisitos simultáneos (afirma una precisión 3,3 veces superior frente a versiones previas), en razonamiento lógico, en la invocación de funciones y en la corrección ortográfica y de puntuación en ruso. También se destaca una mejora en el conocimiento de la historia de Rusia (eventos clave, fechas y personalidades). No se especifican los volúmenes de datos ni las técnicas de alineación empleadas.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con especial énfasis en la calidad del ruso (ortografía y puntuación).
- Razonamiento lógico y resolución de tareas que requieren varios pasos.
- Seguimiento de instrucciones complejas con múltiples requisitos simultáneos, con una precisión declarada 3,3 veces superior a versiones anteriores de la línea.
- Invocación de funciones y herramientas (tool calling / function calling), según la model card.
- Conocimiento específico de la historia de Rusia: eventos, fechas y figuras relevantes.
- Comprensión de matices del japonés en cuanto a cortesía, según una evaluación externa citada (canal Future Craft Lab).
- Capacidad de escritura de código, mencionada como estable en la evaluación externa citada.
- Ejecución on-device y offline, sin necesidad de conexión a internet.
- No se menciona soporte de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Asistentes conversacionales en ruso para atención al cliente: el modelo puede gestionar diálogos multi-turno en ruso con una calidad ortográfica y gramatical cuidada, adecuada para interfaces de soporte en mercados rusohablantes, ejecutándose localmente sin depender de servicios en la nube.
- Despliegue en dispositivos sin conexión: aplicaciones de escritorio, portátiles y teléfonos móviles pueden ejecutar el modelo en formato GGUF mediante llama.cpp u Ollama, lo que resulta útil en entornos con conectividad limitada o requisitos de privacidad estrictos.
- Procesamiento de documentación histórica y educativa sobre Rusia: el modelo incorpora conocimiento específico de eventos, fechas y personalidades rusas, lo que lo hace apropiado para herramientas de consulta o material didáctico en ese dominio.
- Automatización de tareas con invocación de herramientas: gracias al soporte de function calling, puede integrarse en flujos donde el modelo decida qué función invocar (por ejemplo, consultas a bases de datos o APIs internas) en asistentes de productividad.
- Generación y revisión de texto en ruso: corrección ortográfica y de puntuación, reescritura de párrafos y generación de borradores en ruso con un nivel de calidad declarado alto dentro de la propia línea del modelo.
- Prototipado rápido de agentes conversacionales: al ser ligero (2 mil millones de parámetros activos) y ejecutable en hardware de consumo, permite iterar sobre prompts y flujos de agente sin costes de infraestructura en la nube.
- Asistencia en programación en entornos locales: la model card cita capacidad estable de escritura de código, útil para autocompletado o generación de fragmentos en editores con integración local.

## Benchmarks y rendimiento

La información proporcionada no incluye una tabla de resultados propia del modelo RusMind 4.6.5 · Momentum en benchmarks estándar como MMLU, HumanEval o GSM8K. El autor cita el benchmark ruso MERA v2, pero los datos numéricos concretos que aparecen en la model card corresponden a otras variantes de la familia (Vspyshka 4.7, Sokol 4.7) y no al modelo objeto de esta ficha. Para el modelo 4.6.5 únicamente se afirma de forma cualitativa que es el número 1 por puntuación global en MERA v2 entre modelos de hasta 5 mil millones de parámetros, con una mejora del 8 % respecto a la versión 4.5.5 y del 30 % respecto al modelo base abierto del mismo tamaño, pero sin cifras absolutas reproducibles en la información disponible.

No se han publicado resultados de benchmarks detallados en la información disponible para este modelo concreto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 4,6 mil millones de parámetros totales con 2 mil millones activos en formato GGUF cuantizado a 4 bits suele ocupar del orden de 3 a 4 GB en disco y requiere una cantidad similar de memoria durante la inferencia, aunque esta cifra no está confirmada por el autor.
- GPU recomendadas: no especificadas. El enfoque on-device sugiere que el modelo está pensado para ejecutarse en CPU, aunque también puede aprovechar GPU de consumo.
- Cabe en GPU de consumo: el autor indica que funciona en portátiles, ordenadores convencionales y teléfonos, lo que implica compatibilidad con hardware de gama media; no se detallan modelos concretos de GPU.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama, según la model card; también se menciona compatibilidad con endpoints (tag "endpoints_compatible").
- Latencia y throughput: no disponibles. El autor afirma que el modelo "vuela" en navegador y teléfono gracias a sus 2 mil millones de parámetros activos, pero no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

La model card incluye comparaciones de otras variantes de la familia RusMind (Vspyshka 4.7, Sokol 4.7) con modelos como Qwen3.5-9B, Gemma 4 E4B, RuadaptQwen3-32B, Zero-Mistral y T-lite, pero no ofrece una tabla comparativa específica para RusMind 4.6.5 · Momentum. A continuación se presenta una comparación estructural con alternativas de la misma categoría, limitada a los datos disponibles:

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| RusMind 4.6.5 · Momentum | 4,6 mil millones | ~2 mil millones | No disponible | rusmind-license (propietaria) | GGUF |
| google/gemma-4-E2B-it (base) | No disponible en la información | No disponible | No disponible | No disponible en la información | No disponible en la información |
| T-lite (T-Bank) | ~8 mil millones (según model card) | No disponible | No disponible | No disponible | No disponible |
| Qwen3.5-9B (Alibaba) | 9 mil millones (según model card) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo específicos para el modelo 4.6.5 en la información proporcionada.

## Limitaciones y advertencias

- Licencia propietaria (rusmind-license): el uso comercial requiere contactar con el autor para obtener una licencia de organización, según se indica en la model card.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información incorrecta, especialmente en dominios especializados; el conocimiento histórico sobre Rusia, aunque reforzado, no está garantizado como exacto.
- Idiomas: el soporte oficial se limita a ruso e inglés; el rendimiento en otros idiomas (incluido el japonés mencionado) proviene de una evaluación externa y no está garantizado.
- Longitud de contexto: no documentada, lo que dificulta planificar su uso en tareas que requieran ventanas largas.
- Tamaño reducido: con 2 mil millones de parámetros activos, es previsible que tenga limitaciones en razonamiento de alta complejidad, matemáticas avanzadas o conocimiento enciclopédico amplio frente a modelos densos de mayor tamaño.
- Sesgos: no se documentan sesgos específicos en la información disponible; al estar entrenado principalmente con datos en ruso e inglés, puede reflejar sesgos culturales de esas fuentes.
- Documentación incompleta: no se detallan los datos de entrenamiento, las técnicas de alineación ni los niveles de cuantización disponibles, lo que dificulta la reproducibilidad.
- El autor recomienda migrar a la versión 4.7, lo que sugiere que 4.6.5 puede considerarse una versión previa con soporte limitado a medio plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-4.6.5-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Versión recomendada por el autor (RusMind 4.7 · Momentum): https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- RusMind 4.7 · Sokol: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- RusMind 4.7 · Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- RusMind Zernyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- RusMind Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- RusMind Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- RusMind Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Sitio del proyecto: https://rusmind.ru
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU

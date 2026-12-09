# DICPlay/RusMind-4.5.1-Momentum

## Resumen

RusMind 4.5.1 · Моментум (Momentum) es un modelo de lenguaje ligero desarrollado por DICPlay, orientado a inferencia en dispositivo (on-device) y sin conexión, con foco en ruso e inglés. Se distribuye en formato GGUF dentro de la librería llama.cpp y está pensado para ejecutarse en portátiles, ordenadores de sobremesa convencionales e incluso teléfonos, así como en el navegador. El modelo deriva de google/gemma-4-E2B-it y se presenta como parte de una familia más amplia de modelos RusMind (Zernyshko, Malysh, Momentum, Vspyshka, Sokol, Znanie).

La información pública sitúa el modelo en torno a 4,6 mil millones de parámetros totales, con aproximadamente 2 mil millones activos durante la generación, lo que sugiere una arquitectura de mezcla de expertos (MoE) heredada del modelo base. Su propuesta de valor es ofrecer un rendimiento competitivo en tareas en ruso —cultura y regiones de Rusia, razonamiento, comprensión de personas, corrección ortográfica y de puntuación, llamada de herramientas y comprensión de humor— frente a modelos varias veces mayores en parámetros activos.

Es relevante ahora porque la model card lo posiciona en el benchmark independiente MERA v2, gestionado por la Alianza en el ámbito de la IA (Sber, Yandex, MTS, VK y otros), como líder entre modelos de hasta 5 mil millones de parámetros en cultura y regiones de Rusia y en tareas centradas en las personas. Además, el autor recomienda migrar a la versión posterior RusMind 4.7 · Momentum, lo que conviene tener en cuenta al evaluar su adopción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de google/gemma-4-E2B-it |
| Parámetros totales | 4.647.450.147 (aprox. 4,6 mil millones) |
| Parámetros activos | Aprox. 2 mil millones (según la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (el repositorio distribuye pesos en formato GGUF; no se detallan los niveles concretos) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (licencia propia, marcada como "other") |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-E2B-it, un transformer con mezcla de expertos en el que solo una fracción de los parámetros se activa por token. La model card indica 4,6 mil millones de parámetros totales y unos 2 mil millones activos durante la respuesta, lo que explica su idoneidad para ejecución en dispositivo y en navegador. La distribución se realiza exclusivamente en GGUF, lo que lo hace compatible con llama.cpp, LM Studio, Ollama y otros entornos de inferencia local.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. La model card menciona mejoras específicas de la versión 4.5.1: razonamiento previo a la respuesta en tareas lógicas, mayor conocimiento de historia de Rusia (desde la Rus de Kiev hasta la actualidad) e historia mundial del siglo XX, además de las capacidades heredadas de la generación 4.5 (ortografía y puntuación correctas, llamada precisa de herramientas, comprensión de humor, acertijos y lenguaje coloquial). Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento previo a la respuesta en tareas lógicas (la model card describe que "razona antes de responder").
- Llamada de herramientas (tool calling / function calling) precisa, según la model card.
- Conocimiento profundo de historia de Rusia y de historia mundial del siglo XX.
- Corrección de ortografía y puntuación en ruso (la model card cita una puntuación de 0,719 en esta tarea para la variante Vspyshka 4.7, no para Momentum).
- Comprensión de humor, acertijos, personajes y lenguaje coloquial.
- Comprensión de palabras con significados opuestos y de instrucciones complejas.
- Capacidades multilingües limitadas a ruso e inglés.
- Ejecución en dispositivo, sin conexión, y en navegador.

## Casos de uso

- Asistentes conversacionales en ruso en dispositivos sin conexión: el modelo puede gestionar diálogos multi-turno directamente en portátiles o teléfonos, sin depender de la nube, gracias a su tamaño reducido y a sus aproximadamente 2 mil millones de parámetros activos.
- Corrección y edición de textos en ruso: útil para revisar ortografía, puntuación y estilo en herramientas de escritura locales, aprovechando su especialización en gramática rusa.
- Atención al cliente automatizada en ruso: adecuado para entornos con requisitos de privacidad o conectividad intermitente, donde el modelo se ejecuta localmente y puede invocar herramientas para consultar sistemas internos.
- Aplicaciones educativas de historia: el modelo puede responder preguntas sobre historia de Rusia y del siglo XX, lo que encaja en plataformas de aprendizaje offline o en entornos escolares sin acceso a internet.
- Integración en pipelines con llamada de herramientas: su soporte de tool calling permite conectarlo a funciones locales (calendario, ficheros, APIs internas) en asistentes de escritorio.
- Prototipado rápido y demos en navegador: al ejecutarse en el navegador y en teléfonos, sirve para validar ideas de producto sin infraestructura de servidores GPU.
- Procesamiento de texto en entornos con restricciones de soberanía de datos: al ser on-device y offline, encaja en organizaciones que no pueden enviar datos a servicios externos.

## Benchmarks y rendimiento

La información proporcionada incluye resultados de MERA v2 para otras variantes de la familia (Vspyshka 4.7, Sokol 4.7), pero no una puntuación específica de RusMind 4.5.1 · Momentum. La model card afirma que Momentum es número 1 en cultura y regiones de Rusia entre modelos de hasta 5 mil millones de parámetros, número 1 en tareas centradas en las personas en esa misma franja, y que supera en puntuación global a A-Vibe de Avito (8 mil millones) y a Zero-Mistral-Small (24 mil millones). No se ofrecen cifras numéricas concretas para Momentum en la información disponible.

| Benchmark | RusMind 4.5.1 Momentum | Referencias citadas |
|---|---|---|
| MERA v2 (puntuación global) | No disponible numéricamente (la model card afirma que supera a A-Vibe y Zero-Mistral-Small) | A-Vibe 8B, Zero-Mistral-Small 24B, Gemma 4 E4B |
| MERA v2 (cultura y regiones de Rusia) | No disponible numéricamente (número 1 hasta 5B según la model card) | T-lite, Gemma 4 E4B, Qwen3.5-9B, A-Vibe |
| MERA v2 (tareas centradas en las personas) | No disponible numéricamente (número 1 hasta 5B según la model card) | T-lite, Gemma 4 E4B, Qwen3.5-9B, A-Vibe |
| MMLU, HumanEval, GSM8K | No disponible | No disponible |

No se han publicado resultados numéricos de benchmarks para este modelo concreto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 4,6 mil millones de parámetros en GGUF de 4 bits ocupa aproximadamente 2,5-3 GB, y en 8 bits en torno a 5 GB; el repositorio completo pesa 9,3 GB, lo que sugiere que incluye varias cuantizaciones.
- GPU recomendadas: al estar orientado a on-device, puede ejecutarse en CPU y en GPUs de consumo; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4-8 GB de VRAM según la cuantización, aunque no se confirma oficialmente.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y entornos compatibles con GGUF; la model card menciona también ejecución en navegador y en teléfonos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MERA v2 (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind 4.5.1 Momentum | 4,6B totales / ~2B activos | No disponible | No disponible numéricamente (top hasta 5B según la model card) | rusmind-license | GGUF en Hugging Face |
| RusMind Vspyshka 4.7 | 7,5B | No disponible | 0,191 | rusmind-license | Pesos completos y GGUF |
| Gemma 4 E4B (Google) | 8B | No disponible | 0,170 | Licencia de Google (no detallada) | Pesos y GGUF |
| Qwen3.5-9B (Alibaba) | 9B | No disponible | 0,186 | No detallada | Pesos y GGUF |
| T-lite (T-Bank) | 8B | No disponible | 0,130 | No detallada | No detallada |

Los datos de MERA v2 de la tabla corresponden a las variantes citadas en la model card; no se dispone de la puntuación de Momentum.

## Limitaciones y advertencias

- La model card recomienda explícitamente migrar a RusMind 4.7 · Momentum, versión posterior de la misma línea, lo que sugiere que 4.5.1 puede quedar desactualizado.
- Idiomas limitados a ruso e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Licencia propia (rusmind-license) marcada como "other": es necesario revisar el fichero LICENSE antes de cualquier uso comercial, y la model card indica que las organizaciones deben solicitar una licencia específica por contacto directo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar sesgos culturales o políticos.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- No hay resultados numéricos de benchmarks publicados para esta variante concreta, por lo que las afirmaciones de rendimiento de la model card no son verificables de forma independiente en la información disponible.
- El tamaño del repositorio (9,3 GB) incluye presumiblemente varias cuantizaciones; conviene seleccionar la adecuada al hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-4.5.1-Momentum
- Versión posterior recomendada: https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Sitio del proyecto: https://rusmind.ru
- Familia RusMind Zernyshko: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Familia RusMind Malysh: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Familia RusMind Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Familia RusMind Sokol: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Familia RusMind Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU

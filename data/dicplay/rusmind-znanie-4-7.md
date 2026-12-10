# DICPlay/RusMind-Znanie-4.7

## Resumen

RusMind Znanie 4.7 (conocido comercialmente como "Знание 4.7") es un modelo de lenguaje con capacidad de razonamiento desarrollado por DICPlay, una empresa rusa, dentro de la familia RusMind. Se trata de un modelo de arquitectura de mezcla de expertos (MoE) con 25.805.936.206 parámetros totales según los pesos en safetensors, aunque la model card indica aproximadamente 26,5 mil millones y unos 4 mil millones de parámetros activos por token. Está especializado en ruso e inglés y orientado a conocimiento de la cultura, historia, regiones y legislación de Rusia, además de razonamiento, comprensión de contexto y uso de herramientas.

El modelo se presenta como un modelo de razonamiento con modo "thinking" (etiquetas think) y capacidades de tipo image-text-to-text según los tags de Hugging Face, aunque la model card se centra en texto. Su propuesta de valor es ofrecer un rendimiento competitivo en el benchmark ruso MERA v2 con un tamaño mucho menor que los modelos fлагман de Sber, y poder ejecutarse de forma local y offline (soporte GGUF y llama.cpp).

Es relevante ahora porque, según su model card, alcanza 0,372 en MERA v2, superando a Gemma 4 31B (0,369), GigaChat 4 37B Reasoning (0,350), Qwen3.5-35B-A3B (0,330) y GPT-OSS-120B (0,304), y se sitúa tercero entre los modelos rusos del ranking abierto. El repositorio tiene un tamaño de 214,8 GB y la licencia es propietaria (rusmind-license).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 25.805.936.206 (según safetensors); ~26,5 mil millones según la model card |
| Parametros activos | ~4 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible (llama.cpp); otras cuantizaciones no disponibles |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (licencia propia, marcada como "other") |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) de tipo transformer. Según la model card, cuenta con unos 26,5 mil millones de parámetros totales, de los cuales aproximadamente 4 mil millones se activan por token, lo que permite un equilibrio entre conocimiento y velocidad de respuesta. Está diseñado para ejecutarse localmente sin conexión a internet.

El entrenamiento se realizó mediante ajuste fino por parte del equipo RusMind sobre datos propios, incluyendo datos sintéticos generados por el propio equipo y fuentes abiertas: leyes, libros de texto de historia, hechos y fuentes culturales rusas. La model card menciona explícitamente el enfoque en lengua y cultura rusas, historia de Rusia, regiones y legislación de la Federación Rusa, además de razonamiento, comprensión de contexto, trabajo con documentos y uso de herramientas. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think), pensado para reflexionar antes de responder.
- Conocimiento profundo de Rusia: historia, cultura, regiones, pueblos y legislación de la Federación Rusa.
- Comprensión de contexto y de personas: caracteres, matices, acertijos, humor y palabras con significados opuestos (enantiosemia).
- Corrección ortográfica y de puntuación en ruso (tarea SAGE), con un resultado destacado de 0,741.
- Uso de herramientas y funciones (tool calling / function calling), con 0,475 en GorillaHard.
- Ejecución precisa de instrucciones complejas con múltiples condiciones simultáneas.
- Capacidades multilingües limitadas a ruso e inglés.
- Soporte de despliegue offline y local mediante GGUF y llama.cpp.
- Según los tags de Hugging Face, pipeline image-text-to-text, lo que sugiere capacidades multimodales de imagen y texto, aunque la model card no las detalla.

## Casos de uso

- Atención al cliente en ruso: el modelo puede gestionar conversaciones multi-turno con contexto y conocimiento de normativa y costumbres locales, adecuado para empresas que operan en Rusia.
- Asistencia legal y administrativa: gracias a su entrenamiento con legislación de la Federación Rusa, puede ayudar a interpretar documentos, resumir normativa y responder consultas sobre trámites.
- Corrección y edición de textos en ruso: su alto rendimiento en ortografía y puntuación (0,741 en SAGE) lo hace útil como corrector automático en flujos editoriales.
- Agentes con uso de herramientas: su capacidad de tool calling (0,475 en GorillaHard) permite integrarlo en pipelines que consulten APIs, bases de datos o servicios externos.
- Educación e historia: puede emplearse como tutor o asistente para explicar historia y cultura rusas, con razonamiento paso a paso.
- Despliegue local y offline: al ofrecer GGUF y compatibilidad con llama.cpp, es adecuado para entornos con requisitos de privacidad o sin conexión, como instituciones o equipos de investigación.
- Análisis de documentos largos: su enfoque en comprensión de contexto y trabajo con documentos permite resumir y extraer información de textos extensos.

## Benchmarks y rendimiento

Resultados declarados en la model card para el benchmark MERA v2 (puntuación global y por tarea):

| Benchmark / tarea | RusMind Znanie 4.7 | Referencia comparada |
|---|---|---|
| MERA v2 (global) | 0,372 | Gemma 4 31B: 0,369; GigaChat 4 37B Reasoning: 0,350; Qwen3.5-35B-A3B: 0,330; GPT-OSS-120B: 0,304 |
| MERA v2 (global, modelos rusos) | 0,372 (3.º) | GigaChat 4 (708B): 0,553; GigaChat 3.5 Reasoning (432B): 0,423 |
| Razonamiento (Reasoning) | 0,578 | GigaChat 4 37B Reasoning: 0,455; GigaChat 3.5 Ultra: 0,429 |
| Human Centric | 0,421 | GigaChat 4 37B Reasoning: 0,348 |
| SAGE (ortografía y puntuación) | 0,741 | GigaChat 4 37B Reasoning: 0,640; GigaChat 4 (708B): 0,665 |
| LIMUR (a qué se refiere una palabra) | 0,650 | GigaChat 4 37B Reasoning: 0,531 |
| NewReasoning (lógica) | 0,581 | GigaChat 4 37B Reasoning: 0,485 |
| Enantiosemia (palabras con significados opuestos) | 0,510 | GigaChat 4 37B Reasoning: 0,365 |
| GorillaHard (tool calling) | 0,475 | GigaChat 4 37B Reasoning: 0,384 |
| Riddles (acertijos) | 0,427 | dato truncado en la información disponible |

No se han publicado en la información disponible resultados de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 25,8 mil millones de parámetros totales y ~4 mil millones activos, en precisión de 16 bits los pesos ocuparían aproximadamente 50 GB; en cuantización de 4 bits, alrededor de 13-15 GB, aunque son estimaciones orientativas no confirmadas por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un despliegue en 16 bits requeriría GPU de clase A100 80 GB o H100; con cuantización GGUF podría ejecutarse en GPUs de consumo con suficiente VRAM.
- ¿Cabe en GPU de consumo? Probablemente en cuantizaciones GGUF agresivas (4 bits o menos) en GPUs con 16-24 GB de VRAM, como RTX 4090 o RTX 3090, aunque no está confirmado.
- Opciones de despliegue: transformers, llama.cpp (soporte GGUF declarado), y por extensión herramientas compatibles como Ollama. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MERA v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Znanie 4.7 | ~26,5B (MoE, ~4B activos) | no disponible | 0,372 | rusmind-license (propietaria) | Hugging Face |
| GigaChat 4 37B Reasoning (Sber) | 37B (MoE, ~4B activos) | no disponible | 0,350 | no disponible | no disponible en abierto |
| Gemma 4 31B (Google) | 31B | no disponible | 0,369 | no disponible | no disponible |
| Qwen3.5-35B-A3B (Alibaba) | 35B (MoE, 3B activos) | no disponible | 0,330 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado con fuentes rusas oficiales, legislación e historia nacional, puede reflejar una perspectiva cultural y política concreta; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: como todo modelo generativo, puede producir información incorrecta, especialmente en temas legales o históricos donde conviene verificar.
- Limitaciones de contexto e idioma: solo ruso e inglés; la longitud de contexto no está especificada, lo que dificulta planificar usos con documentos muy largos.
- Restricciones de licencia: la licencia rusmind-license es propietaria y requiere contactar con el autor para uso organizacional; es imprescindible revisar el archivo LICENSE antes de un uso comercial.
- Caveats para producción: no hay datos publicados sobre latencia, throughput ni contexto; el soporte multimodal sugerido por los tags no está detallado en la model card; el modelo tiene 0 descargas y 0 likes, por lo que su validación por la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/DICPlay/RusMind-Znanie-4.7
- Demo / producto: https://rusmind.ru
- Leaderboard MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
- Modelos relacionados de la familia RusMind: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1, https://huggingface.co/DICPlay/RusMind-Malysh-4.7, https://huggingface.co/DICPlay/RusMind-Momentum, https://huggingface.co/DICPlay/RusMind-Vspyshka, https://huggingface.co/DICPlay/RusMind-Sokol-4.7

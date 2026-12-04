# DICPlay/RusMind-4.7-Momentum

## Resumen

RusMind 4.7 · Momentum es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por DICPlay, un proyecto ruso centrado en modelos ligeros para ejecución local. Se trata de un fine-tune de google/gemma-4-E2B-it, orientado específicamente al ruso y al inglés, y distribuido en formato GGUF para su uso con llama.cpp, LM Studio y Ollama. Su propuesta principal es ofrecer un modelo que funciona en dispositivo (portátil, PC convencional o teléfono) sin conexión a internet, con 4.647 millones de parámetros totales pero solo unos 2.000 millones activos por token.

El modelo forma parte de la línea RusMind 4.7, que incluye variantes como Zérnyshko, Malysh, Vspyshka, Sokol y Znanie. Momentum se posiciona como la opción equilibrada de la gama: según el autor, lidera el ranking MERA v2 entre modelos de menos de 5.000 millones de parámetros, por delante de LFM2.5 de Liquid AI, Gemma 4 E2B de Google y Qwen3.5-4B de Alibaba, y supera en puntuación global a T-lite de T-Bank (8.000 millones de parámetros activos) y a RuadaptQwen3-8B.

La relevancia actual del modelo radica en su combinación de tamaño reducido, licencia propia (rusmind-license) y enfoque en el idioma ruso, un nicho poco cubierto por los grandes laboratorios. No obstante, la información pública disponible es limitada: la model card es fundamentalmente promocional y no detalla la composición del dataset de entrenamiento ni los hiperparámetros del fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), derivada de google/gemma-4-E2B-it |
| Parametros totales | 4.647.450.147 |
| Parametros activos | Aproximadamente 2.000 millones (según model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repo contiene únicamente formato GGUF; variantes concretas no especificadas) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (licencia propia, marcada como "other") |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

Momentum es un fine-tune del modelo google/gemma-4-E2B-it, que emplea una arquitectura Mixture of Experts con 4.647 millones de parámetros totales y aproximadamente 2.000 millones activos por token. Esta configuración permite que el coste computacional de inferencia se acerque al de un modelo denso de 2B, mientras que la capacidad efectiva de representación se aproxima a la de un modelo mayor. El autor no detalla en la model card el número de expertos, la estrategia de enrutamiento ni la dimensión de las capas.

Respecto al entrenamiento, la información disponible es escasa. Se indica que es un fine-tune sobre el modelo base de Google, pero no se especifican el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. La model card menciona mejoras en razonamiento, comprensión de personajes, humor, instrucciones complejas, cultura e historia de Rusia, y corrección ortográfica y de puntuación, lo que sugiere un dataset de ajuste centrado en ruso. No se documentan innovaciones técnicas propias más allá de la herencia del modelo base.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con especial énfasis en el ruso.
- Razonamiento de varios pasos: el autor lo describe como el mejor de la línea Momentum en tareas de razonamiento.
- Comprensión de instrucciones complejas con múltiples requisitos simultáneos.
- Conocimiento de cultura, regiones e historia de Rusia (eventos, fechas y personalidades).
- Corrección ortográfica y de puntuación en ruso (el autor cita una puntuación de 0,719 en esta tarea dentro de MERA v2).
- Comprensión de matices lingüísticos: personajes, humor y palabras con significados opuestos.
- Generación de código y razonamiento estable, según una evaluación de un canal japonés citada por el autor.
- Comprensión del japonés con matices de cortesía (capacidad mencionada de forma anecdótica, no listada como idioma oficial).
- Soporte de tool calling / function calling, mencionado en la model card.
- Ejecución en dispositivo y sin conexión (on-device, offline) mediante llama.cpp.
- Compatibilidad con endpoints (tag "endpoints_compatible").

## Casos de uso

- Asistentes conversacionales en ruso para atención al cliente: el modelo puede gestionar diálogos multi-turno en ruso con un coste de inferencia bajo gracias a sus ~2.000 millones de parámetros activos, adecuado para despliegues en servidores modestos o en el propio dispositivo del usuario.
- Procesamiento de texto en local sin conexión: al distribuirse en GGUF y ejecutarse con llama.cpp, puede integrarse en aplicaciones de escritorio o móviles que necesiten corrección ortográfica, resumen o generación de texto sin enviar datos a la nube.
- Corrección y edición de textos en ruso: su puntuación destacada en la tarea de ortografía y puntuación de MERA v2 lo hace útil para herramientas de revisión lingüística integradas en editores o procesadores de texto.
- Educación y divulgación sobre historia y cultura de Rusia: el modelo muestra conocimiento específico de eventos, fechas y personalidades rusas, lo que permite construir tutores o chatbots temáticos.
- Generación de código asistida en entornos con recursos limitados: su capacidad de razonamiento y generación de código permite integrarlo en IDE o pipelines de CI/CD donde no sea viable desplegar modelos de mayor tamaño.
- Automatización de flujos con tool calling: el soporte de function calling permite conectar el modelo a APIs y servicios para tareas de extracción de datos, consultas o acciones encadenadas en aplicaciones de productividad.
- Prototipado rápido y experimentación: su tamaño reducido y formato GGUF facilitan probar variantes y ajustes en portátiles o GPUs de consumo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card incluye resultados del benchmark MERA v2 (Multimodal Evaluation for Russian-language Architectures), gestionado por la Alianza en el ámbito de la IA (Sber, Yandex, MTS, VK, Gazprom Neft y RFRI). Según el autor, Momentum obtiene una puntuación global de 0,136. No se dispone de la tabla completa de comparación para Momentum en la información proporcionada; los datos de otras variantes de la línea se citan como referencia contextual, no como resultados de este modelo.

| Benchmark | RusMind Momentum 4.7 | Referencia citada por el autor |
|---|---|---|
| MERA v2 (puntuación global) | 0,136 | T-lite (T-Bank, 8B activos): por debajo; LFM2.5 (Liquid AI): por debajo; modelo base del mismo tamaño: +37 % |
| MERA v2 (ortografía y puntuación) | 0,719 | No disponible para comparativas directas |

El autor afirma que Momentum es el número 1 en puntuación global entre modelos de menos de 5.000 millones de parámetros en MERA v2, por delante de LFM2.5, Gemma 4 E2B y Qwen3.5-4B. Estas afirmaciones provienen de la model card y no se han verificado de forma independiente en la información disponible. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 4,6B en GGUF Q4 requiere aproximadamente 3-4 GB de memoria, y en Q8 en torno a 5-6 GB; estas cifras son estimaciones y no proceden de la documentación del autor.
- GPU recomendadas: no especificadas. Por tamaño, debería ejecutarse en GPUs de consumo como RTX 3060 (12 GB), RTX 4060, RTX 4070 o superiores; también en Apple Silicon mediante llama.cpp con Metal.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs con 6 GB o más de VRAM, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (según la model card), y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con servidores de inferencia con API compatible con OpenAI.
- Latencia y throughput: no disponibles. El autor afirma que "vuela" en navegador y teléfono, pero no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | MERA v2 (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RusMind 4.7 Momentum | 4,6B | ~2B | No disponible | 0,136 | rusmind-license | GGUF en HF |
| T-lite (T-Bank) | 8B | 8B (denso) | No disponible | Por debajo de 0,136 según el autor | No disponible | No disponible en la información |
| LFM2.5 (Liquid AI) | No disponible | No disponible | No disponible | Por debajo de 0,136 según el autor | No disponible | No disponible en la información |
| Gemma 4 E2B (Google) | ~2B | No disponible | No disponible | Por debajo de 0,136 según el autor | Gemma license | Público en HF |

La comparación se basa exclusivamente en las afirmaciones de la model card. No se dispone de datos verificados de contexto, licencia o disponibilidad de los modelos competidores en la información proporcionada.

## Limitaciones y advertencias

- La model card tiene un tono marcadamente promocional y no documenta la metodología de entrenamiento, el dataset ni los hiperparámetros; la reproducibilidad es limitada.
- Los resultados de MERA v2 provienen del propio autor y no se han verificado de forma independiente en la información disponible.
- Sesgos conocidos: no documentados. Al estar especializado en ruso y en contenidos de cultura e historia de Rusia, puede presentar sesgos culturales y geográficos derivados de su dataset de ajuste.
- Riesgo de alucinación: no cuantificado; como todo modelo de 2B activos, es previsible que alucine en tareas de conocimiento factual extenso, especialmente fuera de los dominios de ruso e inglés.
- Limitaciones de idioma: solo ruso e inglés de forma oficial; la comprensión del japonés se menciona de forma anecdótica y no debe considerarse soporte oficial.
- Longitud de contexto: no documentada, lo que dificulta planificar despliegues con documentos largos.
- Licencia: rusmind-license es una licencia propia marcada como "other"; es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial. El autor ofrece contacto para licencias de organización.
- Formato: el repositorio contiene únicamente GGUF; no se ofrecen safetensors ni pesos completos en la información disponible, lo que limita el reentrenamiento o la inspección de pesos.
- Para producción: la falta de datos sobre latencia, throughput y contexto hace recomendable realizar una evaluación propia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Demo y sitio del proyecto: https://rusmind.ru
- Ranking MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Variante Zérnyshko: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Variante Malysh: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Variante Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Variante Sokol: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Variante Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU

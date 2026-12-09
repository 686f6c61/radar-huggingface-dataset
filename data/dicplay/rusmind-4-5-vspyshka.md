# DICPlay/RusMind-4.5-Vspyshka

## Resumen

RusMind 4.5 · Vspyshka es un modelo de lenguaje de 7.518.069.290 parámetros (aproximadamente 7,5 mil millones) desarrollado por DICPlay, un proyecto ruso de IA abierta. Se distribuye exclusivamente en formato GGUF y está diseñado para ejecutarse en dispositivo (on-device), sin conexión a internet, en ordenadores personales, portátiles y teléfonos de gama alta. El modelo deriva de google/gemma-4-E4B-it y se especializa en ruso e inglés, con un énfasis declarado en la cultura, historia, legislación y geografía de Rusia.

La versión 4.5 es una versión preliminar; el propio autor recomienda migrar a RusMind 4.7 · Vspyshka, que según la model card obtiene 0,191 en el benchmark independiente MERA v2 (el segundo mejor resultado entre modelos de hasta 10 mil millones de parámetros). Esta ficha documenta la versión 4.5 tal como está publicada.

La relevancia del modelo reside en su enfoque: un modelo compacto, cuantizado y offline orientado al mercado rusoparlante, con soporte de llamada a herramientas y conversación multiturno, pensado para integrarse en aplicaciones de escritorio y móviles mediante llama.cpp, LM Studio, Ollama o PocketPal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-E4B-it); detalles internos no disponibles |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (único archivo publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | rusmind-license (licencia propia, etiquetada como "other") |
| Formato de pesos | GGUF |
| Tamano del repositorio | 15,1 GB |
| Modelo base | google/gemma-4-E4B-it |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de google/gemma-4-E4B-it, según declara el autor en los metadatos del repositorio. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. La model card menciona mejoras respecto a versiones anteriores en comprensión del ruso (refranes, humor, juegos de palabras, personajes y particularidades regionales), corrección ortográfica y de puntuación, y manejo de documentos largos e instrucciones de varios pasos, pero no especifica la metodología empleada para lograrlas.

La única innovación técnica documentada de forma explícita es el formato de distribución: un único archivo GGUF en BF16 (15,1 GB) pensado para inferencia local con llama.cpp y compatible con LM Studio, Ollama y PocketPal. No se documentan técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido para esta versión concreta.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Comprensión profunda de la cultura rusa: refranes, proverbios, humor, juegos de palabras, caracteres y particularidades regionales.
- Corrección ortográfica y de puntuación en ruso (la model card cita 0,719 en la tarea de corrección de MERA v2 para la versión 4.7, no para la 4.5).
- Seguimiento de instrucciones complejas y de varios pasos.
- Llamada a herramientas (tool calling / function calling), según la model card.
- Trabajo con documentos largos y conversaciones multiturno.
- Ejecución totalmente offline en dispositivo, sin conexión a internet.
- Conocimiento declarado de historia, cultura, legislación, regiones y pueblos de Rusia, así como de valores familiares tradicionales.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido para esta versión.

## Casos de uso

- Asistente de escritorio offline: integrado mediante llama.cpp o LM Studio en un PC o portátil, el modelo responde consultas cotidianas sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Aplicación móvil sin conexión: empaquetado en PocketPal u otra app compatible con GGUF, permite consultas y redacción de texto en un teléfono de gama alta sin depender de red.
- Corrección y edición de textos en ruso: el modelo puede revisar ortografía, puntuación y estilo en documentos, aprovechando su especialización declarada en gramática rusa.
- Atención al cliente en ruso: gestión de conversaciones multiturno con contexto conversacional, adecuado para negocios que atienden a usuarios rusoparlantes y necesitan un despliegue local sin costes de API.
- Soporte educativo: explicación de conceptos, ayuda con deberes y resumen de materiales, con conocimiento declarado de historia y cultura rusas.
- Asistencia a la programación: generación y explicación de código en inglés y ruso, con soporte de llamada a herramientas para integrarse en flujos de trabajo de desarrollo.
- Automatización con function calling: el modelo puede invocar funciones externas en pipelines locales, útil para tareas de extracción de datos o integración con scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para la versión 4.5 en la información disponible. La model card incluye datos de MERA v2 únicamente para las versiones 4.7 (Vspyshka y Sokol), que se reproducen a continuación como referencia comparativa, no como rendimiento de esta versión.

| Modelo | Parámetros | MERA v2 (general) |
|---|---|---|
| RusMind Vspyshka 4.7 | 7,5 mil millones | 0,191 |
| Qwen3.5-9B (Alibaba) | 9 mil millones | 0,186 |
| Gemma 4 E4B (Google) | 8 mil millones | 0,170 |
| RuadaptQwen3-32B | 32 mil millones | 0,163 |
| Zero-Mistral | 24 mil millones | 0,160 |
| T-lite (T-Bank) | 8 mil millones | 0,130 |

## Requisitos de hardware

- VRAM estimada: el único archivo publicado es BF16 de 15,1 GB, por lo que la inferencia completa requiere al menos 16 GB de VRAM o memoria unificada; con cuantizaciones adicionales (no publicadas) el requisito bajaría, pero no hay datos oficiales.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría en GPUs de 24 GB (RTX 4090, A10G) o superiores; en GPUs de 16 GB solo con cuantización, que no está publicada.
- ¿Cabe en GPU de consumo? Con el archivo BF16, solo en tarjetas de 16 GB o más (RTX 4080/4090, algunas Radeon de gama alta). En GPUs de 8-12 GB requeriría cuantización, no disponible en el repositorio.
- Opciones de despliegue: llama.cpp (comando documentado: `llama-cli -m RusMind-Vspyshka-4.5-BF16.gguf -cnv`), LM Studio, Ollama, PocketPal y cualquier aplicación compatible con GGUF. También disponible en el navegador a través de rusmind.ru.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RusMind 4.5 Vspyshka | 7,5 mil millones | no disponible | rusmind-license | GGUF | Especializado en ruso, on-device |
| Gemma 4 E4B (Google) | ~8 mil millones | no disponible | licencia Gemma | safetensors, GGUF | Modelo base del que deriva |
| Qwen3.5-9B (Alibaba) | 9 mil millones | no disponible | no disponible | safetensors, GGUF | Multilingüe generalista |
| T-lite (T-Bank) | 8 mil millones | no disponible | no disponible | no disponible | Modelo ruso de T-Bank |

Los datos de rendimiento comparativo solo están publicados para la versión 4.7, no para la 4.5; por tanto, la comparación de calidad entre esta versión y las alternativas no está disponible.

## Limitaciones y advertencias

- Es una versión preliminar (preview): el propio autor recomienda usar RusMind 4.7 · Vspyshka en su lugar.
- Solo se publica un archivo BF16 de 15,1 GB; no hay cuantizaciones más ligeras en el repositorio, lo que limita el despliegue en hardware modesto.
- La licencia es propia (rusmind-license) y está etiquetada como "other": es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial. El autor indica que las organizaciones deben contactar para obtener licencia.
- Idiomas limitados a ruso e inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no documentada, lo que impide planificar con precisión tareas de contexto largo.
- Riesgo de alucinación inherente a los modelos de este tamaño; no se han publicado evaluaciones de fiabilidad factual.
- El modelo declara un enfoque editorial específico (cultura, historia, legislación y valores familiares tradicionales de Rusia), lo que puede introducir sesgos de encuadre en temas sensibles.
- No hay datos publicados de benchmarks para esta versión concreta, por lo que las afirmaciones de calidad de la model card se refieren a la versión 4.7.
- Sin información sobre sesgos demográficos, filtros de seguridad ni moderación de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-4.5-Vspyshka
- Archivo BF16 GGUF: https://huggingface.co/DICPlay/RusMind-4.5-Vspyshka/blob/main/RusMind-Vspyshka-4.5-BF16.gguf
- Repositorio de la familia Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Versión recomendada 4.7 Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Versión 4.7 Sokol: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Demo web: https://rusmind.ru
- Leaderboard MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU

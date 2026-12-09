# DICPlay/RusMind-4.5.5-Momentum

## Resumen

RusMind 4.5.5 · Momentum es un modelo de lenguaje ligero de la familia RusMind, desarrollado por DICPlay, orientado a inferencia en dispositivo (on-device) y sin conexión, con especial énfasis en el idioma ruso. Se distribuye principalmente en formato GGUF para llama.cpp, LM Studio y Ollama, y está pensado para ejecutarse en portátiles, equipos de sobremesa convencionales y teléfonos móviles. Su base es google/gemma-4-E2B-it, sobre la que el autor ha aplicado ajuste fino y adaptaciones para el ruso.

El modelo cuenta con aproximadamente 4.650 millones de parámetros totales según los pesos en safetensors, aunque la model card menciona 4.600 millones y alrededor de 2.000 millones de parámetros activos por respuesta, lo que sugiere una arquitectura de tipo mezcla de expertos (MoE) heredada de la familia Gemma 4 E2B. Esa relación entre parámetros totales y activos es la que permite su despliegue en hardware modesto manteniendo un rendimiento competitivo en el benchmark ruso MERA v2.

Su relevancia actual radica en su posicionamiento dentro del ecosistema ruso: según la model card, ocupa el primer puesto en cultura y regiones de Rusia entre modelos de hasta 5.000 millones de parámetros, y supera en puntuación global a alternativas de mayor tamaño como A-Vibe (8B), Zero-Mistral-Small (24B), Gemma 4 E2B y Qwen3.5-4B. No obstante, el propio autor recomienda migrar a la versión 4.7, que obtiene mejores resultados en MERA v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de google/gemma-4-E2B-it |
| Parametros totales | 4.647.450.147 (pesos safetensors); la model card indica 4.600 millones |
| Parametros activos | Aproximadamente 2.000 millones por token (según model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repo incluye cuantizaciones en formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | rusmind-license (licencia propia, etiquetada como "other"; requiere contacto para licencia de organización) |
| Formato de pesos | GGUF (librería gguf); pesos completos no confirmados en el repo |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) heredado de google/gemma-4-E2B-it: 4.600 millones de parámetros totales con unos 2.000 millones activos por token. Esa configuración explica su bajo coste de inferencia en comparación con modelos densos de tamaño similar, lo que permite ejecutarlo en CPU y en dispositivos móviles mediante llama.cpp.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona mejoras específicas en la versión 4.5.5: lógica, acertijos, habla coloquial rusa, comprensión de personajes y destinatarios de la pregunta, puntuación gramatical y formato estricto de respuestas en tareas de test. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con especial atención al registro coloquial ruso.
- Razonamiento lógico y resolución de acertijos y problemas de lógica.
- Comprensión de personajes, humor y palabras con significados opuestos (según la model card).
- Seguimiento de instrucciones complejas y formato estricto de respuestas.
- Llamada a herramientas (tool calling / function calling), mencionada explícitamente en la model card de la versión 4.7 de la familia y atribuida a la línea RusMind.
- Corrección ortográfica y de puntuación en ruso (la versión 4.7 de la familia reporta 0,719 en esta tarea).
- Capacidades multilingües limitadas a ruso e inglés.
- Orientación a inferencia offline y on-device, sin dependencia de red.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) para esta versión concreta.

## Casos de uso

- Asistentes conversacionales en ruso sin conexión: el modelo puede gestionar diálogos multi-turno en portátiles y teléfonos mediante llama.cpp u Ollama, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Corrección y edición de textos en ruso: útil para revisar ortografía y puntuación en documentos, correos o publicaciones, aprovechando las mejoras declaradas en gramática y formato.
- Atención al cliente en ruso en kioscos o terminales locales: al ejecutarse en dispositivo, permite desplegar asistentes en comercios o administraciones sin infraestructura de servidores GPU.
- Generación de respuestas con formato estricto en tareas de evaluación o formularios: la model card destaca su precisión en el formato de respuestas de test, lo que encaja en pipelines de generación de cuestionarios y validaciones automáticas.
- Integración en aplicaciones móviles y de escritorio: su tamaño y cuantización GGUF permiten empaquetarlo en apps de notas, traducción o asistencia personal que funcionen offline.
- Procesamiento de textos con matices culturales rusos: compresión de personajes, humor y referencias regionales para contenidos editoriales o educativos dirigidos al público rusohablante.
- Prototipado rápido y experimentación: al ser ligero y compatible con llama.cpp, sirve para validar ideas de agentes conversacionales antes de escalar a modelos mayores de la familia RusMind.

## Benchmarks y rendimiento

La model card no incluye una tabla de resultados específica para RusMind 4.5.5 · Momentum en MERA v2; las cifras citadas corresponden a otras versiones de la familia (4.7 Vspyshka, 4.7 Sokol) y se ofrecen como contexto comparativo, no como resultados de este modelo.

| Modelo | Parámetros | MERA v2 (global) | Notas |
|---|---|---|---|
| RusMind Vspyshka 4.7 | 7.500 millones | 0,191 | Dato de la model card, versión distinta |
| Qwen3.5-9B (Alibaba) | 9.000 millones | 0,186 | Referencia comparativa |
| Gemma 4 E4B (Google) | 8.000 millones | 0,170 | Referencia comparativa |
| RuadaptQwen3-32B | 32.000 millones | 0,163 | Referencia comparativa |
| Zero-Mistral | 24.000 millones | 0,160 | Referencia comparativa |
| T-lite (T-Bank) | 8.000 millones | 0,130 | Referencia comparativa |
| RusMind 4.5.5 Momentum | 4.600 millones | No disponible | Sin cifra publicada para esta versión |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño del repo (9,3 GB) y las cuantizaciones GGUF habituales, se espera un rango aproximado de 3 a 6 GB según el nivel de cuantización.
- GPU recomendadas: no disponibles de forma oficial; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter (A100, H100) para despliegues por lotes.
- Compatibilidad con GPU de consumo: sí, previsiblemente en modelos con 6-8 GB de VRAM o más, aunque el fabricante no publica requisitos oficiales.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y cualquier runtime compatible con GGUF; los tags indican "endpoints_compatible".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MERA v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind 4.5.5 Momentum | 4.600 millones (2.000 activos) | No disponible | No disponible | rusmind-license (propia) | GGUF en Hugging Face |
| Gemma 4 E2B (Google) | 2.000 millones (aprox.) | No disponible | No disponible | Licencia Gemma | Pesos y GGUF |
| Qwen3.5-4B (Alibaba) | 4.000 millones | No disponible | No disponible | Licencia Qwen | Pesos y GGUF |
| T-lite (T-Bank) | 8.000 millones | No disponible | 0,130 (versión 4.7 de la familia) | No disponible | No disponible |

La comparación directa es limitada porque no hay resultados publicados de MERA v2 para esta versión concreta y porque los modelos de referencia tienen licencias y contextos no documentados en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado principalmente en ruso e inglés, puede presentar sesgos culturales y lingüísticos hacia esos idiomas.
- Riesgo de alucinación: no cuantificado; como modelo de 4.600 millones de parámetros, es esperable una tasa de alucinación mayor que en modelos de mayor tamaño.
- Limitaciones de contexto e idioma: solo ruso e inglés; la longitud de contexto no está publicada, lo que impide garantizar ventanas largas en producción.
- Licencia: rusmind-license es una licencia propia etiquetada como "other"; el uso comercial por organizaciones requiere contacto previo con el autor según la model card, por lo que conviene revisar el archivo LICENSE antes de desplegar.
- Versión desactualizada: el propio autor recomienda migrar a RusMind 4.7 · Momentum, que obtiene 0,136 en MERA v2; esta versión 4.5.5 queda como referencia histórica.
- Sin datos de benchmarks propios: no se han publicado resultados de MERA v2 ni de otros benchmarks para esta versión concreta.
- Despliegue: al ser un modelo GGUF, el rendimiento depende del runtime y de la cuantización elegida; no hay cifras oficiales de latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-4.5.5-Momentum
- Versión recomendada 4.7 Momentum: https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Demo y sitio oficial: https://rusmind.ru
- Leaderboard MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Familia RusMind Zernyshko: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Familia RusMind Malysh: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Familia RusMind Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Familia RusMind Sokol: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Familia RusMind Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU

# DICPlay/RusMind-3.5-Vspyshka

## Resumen

RusMind 3.5 · Vspyshka (Вспышка, "destello" en ruso) es un modelo de lenguaje ajustado por DICPlay a partir de google/gemma-4-E4B-it, distribuido exclusivamente en formato GGUF y orientado a inferencia local ("on-device") sin conexión. Con 7.518.069.290 parámetros totales, está pensado para ejecutarse en PC potentes, portátiles y teléfonos de gama alta mediante llama.cpp, LM Studio, Ollama o PocketPal. Su enfoque declarado es el conocimiento profundo de la historia, cultura, legislación y geografía de Rusia, además de un ruso cuidado en ortografía y puntuación.

El modelo se publica bajo la licencia propietaria "rusmind-license" (etiquetada como `other`), con soporte declarado para ruso e inglés. El repositorio ocupa 49,8 GB e incluye cinco cuantizaciones GGUF que van desde 3,8 GB (Mini) hasta 15,1 GB (BF16), lo que permite desplegarlo en hardware muy diverso. La model card recomienda migrar a versiones posteriores de la familia (4.7), por lo que 3.5 debe considerarse una iteración previa dentro de una línea en evolución rápida.

La relevancia actual del modelo reside en su posicionamiento en el benchmark ruso MERA v2, donde la versión 4.7 de la misma línea reporta 0,191 puntos, por delante de modelos de mayor tamaño como RuadaptQwen3-32B o Zero-Mistral. Para 3.5 no se publican cifras de benchmarks en la información disponible, por lo que su evaluación cuantitativa queda pendiente de validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de google/gemma-4-E4B-it; la model card no detalla la arquitectura interna) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Mini (3,8 GB), Lite (4,2 GB), Q4_K_M (5,3 GB), Q8_0 (8,0 GB), BF16 (15,1 GB) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | rusmind-license (etiqueta `other`, licencia propietaria) |
| Formato de pesos | GGUF exclusivamente (no se distribuyen safetensors en este repositorio) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. El dato objetivo es que se trata de un ajuste (fine-tune) de google/gemma-4-E4B-it, un modelo base de Google de la familia Gemma 4 con aproximadamente 8.000 millones de parámetros según la comparativa de la propia model card. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

Lo que sí declara el autor es el énfasis del ajuste: conocimiento de historia y cultura rusas, legislación, regiones y pueblos de Rusia, valores familiares tradicionales y mejora en la corrección ortográfica y de puntuación en ruso (0,719 en la métrica de corrección de la versión 4.7, no de 3.5). La versión 3.5 añade, según la model card, mejor cumplimiento de instrucciones, mayor precisión en la escritura de código y mejor calidad en poesía. No hay información sobre el proceso de alineación ni sobre el volumen de datos rusos utilizados.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con especial atención a la corrección ortográfica y de puntuación en ruso.
- Conocimiento declarado de historia, cultura, legislación, regiones y pueblos de Rusia.
- Finalización y escritura de código, con mejora explícita en la versión 3.5.
- Seguimiento de instrucciones y respuesta a preguntas cortas por patrón.
- Composición de poesía en ruso.
- Invocación de herramientas (tool calling / function calling), según la model card de la línea 4.7; no se confirma de forma explícita para 3.5.
- Ejecución totalmente local y sin conexión, apta para entornos con requisitos de privacidad.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido para esta versión.

## Casos de uso

- Asistente local sin conexión en portátiles y teléfonos: con la cuantización Q4_K_M (5,3 GB) el modelo cabe en equipos de gama alta y responde sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Corrección y edición de textos en ruso: el ajuste incide en ortografía y puntuación, por lo que puede integrarse en flujos de revisión de documentación, artículos o correspondencia en ruso.
- Atención al cliente en ruso: permite gestionar conversaciones multi-turno en local, con la ventaja de no depender de APIs externas, aunque la longitud de contexto no está documentada y debe validarse antes de producción.
- Soporte educativo sobre historia y legislación rusas: útil como herramienta de consulta y explicación para estudiantes o profesionales que necesiten contextualizar normativa o hechos históricos, siempre con verificación humana.
- Generación de código en entornos aislados: la versión 3.5 mejora la escritura de código, y su despliegue vía llama.cpp permite integrarlo en estaciones de trabajo sin acceso a internet.
- Aplicaciones móviles con GGUF: las variantes Mini (3,8 GB) y Lite (4,2 GB) están pensadas para navegador y teléfonos, lo que facilita asistentes embebidos en apps sin backend propio.
- Prototipado rápido con LM Studio u Ollama: al distribuirse solo en GGUF, el modelo se carga en minutos para pruebas de concepto y comparación de cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para RusMind 3.5 · Vspyshka en la información disponible. Las cifras que aparecen en la model card corresponden a versiones posteriores de la familia (4.7), no a este modelo, y no deben atribuirse a 3.5.

| Benchmark | RusMind 3.5 | Notas |
|---|---|---|
| MERA v2 (general) | no disponible | La model card solo reporta 0,191 para la versión 4.7 |
| Corrección ortográfica | no disponible | La model card reporta 0,719 para la versión 4.7 |
| MMLU / HumanEval / GSM8K | no disponible | Sin datos publicados |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB con Mini (3,8 GB), 4,5-5 GB con Lite (4,2 GB), 6 GB con Q4_K_M (5,3 GB), 9 GB con Q8_0 (8,0 GB) y 16 GB con BF16 (15,1 GB), añadiendo margen para el contexto y el runtime.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q8_0; RTX 4090, A100 o H100 para BF16 y cargas concurrentes.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 8 GB o más y con Mini/Lite en equipos de 6 GB; en CPU funciona con llama.cpp, aunque con menor throughput.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... -cnv`), LM Studio, Ollama, PocketPal y cualquier runtime compatible con GGUF; también se ofrece una versión web en rusmind.ru.
- Latencia y throughput: no disponibles. Dependen de la cuantización, del hardware y del backend; no se han publicado mediciones.

## Comparativa con modelos similares

La model card incluye una comparativa de la versión 4.7 con modelos de tamaño comparable. Se reproduce a continuación como referencia de la línea, no de 3.5:

| Modelo | Parametros | MERA v2 (version 4.7) | Licencia | Disponibilidad |
|---|---|---|---|---|
| RusMind Vspyshka 4.7 | 7,5 mil millones | 0,191 | rusmind-license | GGUF y pesos completos |
| Qwen3.5-9B (Alibaba) | 9 mil millones | 0,186 | no disponible en la informacion | no disponible en la informacion |
| Gemma 4 E4B (Google) | 8 mil millones | 0,170 | no disponible en la informacion | no disponible en la informacion |
| RuadaptQwen3-32B | 32 mil millones | 0,163 | no disponible en la informacion | no disponible en la informacion |
| Zero-Mistral | 24 mil millones | 0,160 | no disponible en la informacion | no disponible en la informacion |
| T-lite (T-Bank) | 8 mil millones | 0,130 | no disponible en la informacion | no disponible en la informacion |

Para RusMind 3.5 no hay datos de benchmark que permitan una comparación directa; la tabla anterior refleja únicamente cifras declaradas por el autor para la versión 4.7.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste está orientado explícitamente a historia, cultura, legislación y "valores familiares tradicionales" de Rusia, lo que puede introducir sesgo editorial y una perspectiva nacional concreta en temas históricos, políticos y sociales.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad; como todo modelo generativo, puede inventar datos, especialmente en cuestiones legales o históricas, por lo que requiere verificación humana en contextos críticos.
- Contexto e idioma: la longitud de contexto no está publicada y el soporte se limita a ruso e inglés; el rendimiento en castellano no está validado.
- Licencia: "rusmind-license" es una licencia propietaria etiquetada como `other`; el uso comercial requiere revisar el archivo LICENSE y, según la model card, contactar con el autor para licencias de organización.
- Versión desactualizada: la propia model card recomienda migrar a RusMind 4.7 · Vspyshka, que reporta mejores resultados; 3.5 debe considerarse una iteración previa.
- Formato: solo se distribuye GGUF, sin safetensors, lo que limita el reentrenamiento y el ajuste fino a partir de estos pesos.
- Producción: sin datos de benchmarks, latencia ni contexto para 3.5, conviene realizar una evaluación propia antes de desplegarlo en entornos productivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-3.5-Vspyshka
- Versión recomendada 4.7 · Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Versión 4.7 · Sokol: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Demo web: https://rusmind.ru
- Leaderboard MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Familia RusMind: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1, https://huggingface.co/DICPlay/RusMind-Malysh-4.7, https://huggingface.co/DICPlay/RusMind-Momentum, https://huggingface.co/DICPlay/RusMind-Vspyshka, https://huggingface.co/DICPlay/RusMind-Sokol-4.7, https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU

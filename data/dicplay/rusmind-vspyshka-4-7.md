# DICPlay/RusMind-Vspyshka-4.7

## Resumen

RusMind 4.7 · Вспышка es un modelo de lenguaje de 7.996 millones de parámetros desarrollado por DICPlay, afinado a partir de `google/gemma-4-E4B-it`. Está diseñado específicamente para el mercado rusoparlante y para ejecución local en dispositivo ("on-device"), sin conexión a internet, con soporte para ruso e inglés. Se distribuye en formatos `safetensors` y GGUF, lo que permite su despliegue tanto con transformers como con llama.cpp, LM Studio u Ollama.

El modelo se posiciona como la segunda mejor referencia entre todos los modelos de menos de 10.000 millones de parámetros en el benchmark independiente MERA v2 (Multimodal Evaluation for Russian-language Architectures), con una puntuación global de 0,191, solo por detrás de su hermano mayor RusMind Sokol 4.7 (0,279). Según la model card, supera a Qwen3.5-9B de Alibaba, Gemma 4 E4B de Google, T-lite de T-Bank y A-Vibe de Avito en el cómputo global, y afirma estar casi a la par de T-pro (33.000 millones de parámetros) con una cuarta parte del tamaño.

La relevancia actual del modelo radica en su enfoque: un ajuste fino orientado a cultura e historia rusas, corrección ortográfica y de puntuación, comprensión de personajes y humor, y ejecución eficiente en hardware de consumo. La licencia es propietaria (`rusmind-license`), con requisito de licencia comercial para organizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B-it); detalles internos no disponibles |
| Parametros totales | 7.996.156.490 (aproximadamente 8.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repositorio); niveles concretos no disponibles |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (propietaria; licencia comercial para organizaciones) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/gemma-4-E4B-it`, por lo que hereda la arquitectura transformer de la familia Gemma 4. La model card no detalla la arquitectura interna (número de capas, dimensión oculta, tipo de atención ni mecanismos de atención lineal o decodificación especulativa), por lo que estos datos deben considerarse no disponibles. El tamaño reportado en safetensors es de 7.996.156.490 parámetros, aunque la model card menciona "7,5 mil millones" en el texto comparativo, una discrepancia menor que conviene tener en cuenta.

No se especifica el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o ajuste por preferencias. La model card sí describe el objetivo del ajuste: mejorar el rendimiento en tareas rusoparlantes de cultura e historia de Rusia, corrección ortográfica y de puntuación, comprensión de personajes, humor, adivinanzas y palabras antónimas, además de la ejecución precisa de instrucciones complejas con múltiples requisitos y la invocación de herramientas. No se documentan innovaciones técnicas de inferencia más allá del soporte GGUF para llama.cpp.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento multi-paso: la model card reporta 0,385 en la sección de razonamiento de MERA v2.
- Comprensión de personajes, humor, adivinanzas y palabras con significados opuestos (0,537 en la tarea Characters).
- Corrección ortográfica y de puntuación en ruso (0,719 en SAGE; 0,760 en signos de puntuación).
- Conocimiento de historia, cultura, regiones y pueblos de Rusia (0,228 en la sección correspondiente).
- Ejecución de instrucciones complejas con múltiples requisitos simultáneos.
- Invocación de herramientas ("tool calling") de forma más fiable según el autor.
- Ejecución local y offline en PC potentes, portátiles y teléfonos de gama alta.
- Soporte de imagen a texto según los tags del repositorio (`image-text-to-text`), aunque la model card no detalla las capacidades de visión.
- No se documenta modo de razonamiento explícito con etiquetas think para este modelo (sí existe en Sokol 4.7).

## Casos de uso

- Asistentes conversacionales en ruso para atención al cliente: el modelo puede mantener conversaciones multi-turno y corregir ortografía y puntuación en las respuestas, lo que resulta útil en entornos donde la calidad del texto en ruso es crítica.
- Corrección y edición de textos en ruso: dado su rendimiento en la tarea SAGE (0,719), es adecuado para pipelines de revisión ortográfica y de puntuación en publicaciones, documentación o correos.
- Aplicaciones offline en dispositivos: al distribuirse en GGUF y ejecutarse con llama.cpp, LM Studio u Ollama, permite asistentes locales sin conexión en portátiles y teléfonos de gama alta, útil en entornos con restricciones de privacidad o conectividad.
- Generación de contenido cultural y educativo sobre Rusia: su conocimiento de historia, regiones y pueblos rusos lo hace apropiado para materiales divulgativos, guías turísticas o contenido editorial.
- Creación de personajes y narrativa interactiva: la puntuación en Characters (0,537) sugiere utilidad en videojuegos, chatbots de rol o ficción interactiva donde el modelo debe mantener una personalidad coherente.
- Automatización de tareas con herramientas: su soporte de tool calling permite integrarlo en agentes que consultan APIs, bases de datos o servicios externos en flujos de trabajo en ruso.
- Procesamiento de documentos y resúmenes en ruso: aunque el contexto no está documentado, puede emplearse para resumir, clasificar o extraer información de textos en ruso en entornos de oficina.

## Benchmarks y rendimiento

Los datos provienen del benchmark independiente MERA v2, según la model card del autor.

| Seccion MERA v2 | RusMind Vspyshka (7,5-8B) | Qwen3.5-9B (9B) | Gemma 4 E4B (8B) | T-lite (8B) | A-Vibe (8B) |
|---|---|---|---|---|---|
| Puntuacion global | 0,191 | 0,186 | 0,170 | 0,130 | 0,113 |
| Razonamiento | 0,385 | 0,339 | 0,367 | 0,218 | 0,187 |
| Comprension de personas | 0,257 | 0,218 | 0,172 | 0,169 | 0,132 |
| Cultura y regiones de Rusia | 0,228 | 0,118 | 0,199 | 0,196 | 0,171 |

| Comparativa con modelos mayores | RusMind Vspyshka (7,5-8B) | RuadaptQwen3-32B (32B) | Zero-Mistral (24B) |
|---|---|---|---|
| Puntuacion global | 0,191 | 0,163 | 0,160 |
| Razonamiento | 0,385 | 0,342 | 0,213 |
| Comprension de personas | 0,257 | 0,177 | 0,235 |

| Tarea especifica | Puntuacion |
|---|---|
| Correccion ortografica y puntuacion (SAGE) | 0,719 (puntuacion 0,760) |
| Respuestas como personajes (Characters) | 0,537 |

La model card también afirma que Vspyshka 4.7 obtiene 0,191 frente a 0,196 de T-pro (33B) en la puntuación global, y 0,257 frente a 0,249 en tareas centradas en personas. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con aproximadamente 8.000 millones de parámetros, en FP16 requeriría del orden de 16 GB de VRAM; en cuantizaciones GGUF de 4-5 bits, del orden de 5-7 GB, aunque estos cálculos son estimaciones y no cifras oficiales del autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en RTX 4090, RTX 4080, RTX 3090 y GPUs profesionales como A100 o H100; también en GPUs de gama media con cuantización agresiva.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más de VRAM usando cuantización GGUF; el autor menciona ejecución en portátiles y teléfonos de gama alta.
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Ollama (según los tags y la model card). Compatible con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA v2 global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Vspyshka 4.7 | ~8B | no disponible | 0,191 | rusmind-license (propietaria) | Hugging Face, GGUF |
| Qwen3.5-9B (Alibaba) | 9B | no disponible | 0,186 | no disponible en esta ficha | Hugging Face |
| Gemma 4 E4B (Google) | 8B | no disponible | 0,170 | no disponible en esta ficha | Hugging Face |
| T-lite (T-Bank) | 8B | no disponible | 0,130 | no disponible en esta ficha | no disponible |
| A-Vibe (Avito) | 8B | no disponible | 0,113 | no disponible en esta ficha | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar especializado en cultura e historia rusas, puede presentar sesgos de encuadre en temas geopolíticos o históricos.
- Riesgo de alucinación: no cuantificado; como todo modelo de ~8B, es propenso a inventar datos en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: solo ruso e inglés declarados; la longitud de contexto no está documentada, lo que impide planificar su uso en documentos largos.
- Restricciones de licencia: licencia propietaria `rusmind-license`; las organizaciones necesitan licencia comercial, según indica la model card con contacto vía Telegram y MAX.
- Caveat de producción: la model card incluye afirmaciones de marketing ("el futuro ya es hoy", comparaciones con modelos mucho mayores) que conviene verificar de forma independiente; los resultados de MERA v2 son del propio autor y la fecha de referencia del ranking es 30.11.2026.
- Discrepancia de parámetros: safetensors reporta 7.996.156.490 parámetros mientras la model card habla de 7,5 mil millones; conviene validar el tamaño real antes de dimensionar hardware.
- Capacidades multimodales: los tags incluyen `image-text-to-text`, pero la model card no detalla el soporte de visión, por lo que no debe asumirse sin pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Demo oficial: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Modelo hermano Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo Zernyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU

# DICPlay/RusMind-Sokol-4.7

## Resumen

RusMind Sokol 4.7 (RusMind Сокол 4.7) es un modelo de lenguaje de 8.953.803.264 parámetros desarrollado por DICPlay (equipo RusMind, Rusia), especializado en ruso y con modo de razonamiento explícito. Está construido sobre Qwen/Qwen3.5-9B, sobre el que se ha realizado un ajuste fino con datos propios orientados a lengua y cultura rusas, historia de Rusia, regiones y legislación de la Federación Rusa, además de razonamiento, comprensión de contexto, trabajo con documentos y uso de herramientas. Se distribuye con licencia propia (rusmind-license) y pesos en safetensors y GGUF.

El modelo se posiciona como la variante tope de la familia RusMind (Зёрнышко, Малыш, Моментум, Вспышка, Сокол, Знание) y su reclamo principal es el rendimiento en MERA v2, el benchmark independiente de ruso gestionado por la Alianza de IA rusa. El autor reporta 0,279 en el total de MERA v2, cifra que sitúa al modelo como primero entre las variantes de menos de 10 000 millones de parámetros y por encima de modelos mucho mayores como GigaChat 3.5 Ultra (432 000 millones), T-pro (33 000 millones) o Llama 4 Maverick (400 000 millones) en varios subconjuntos.

Es relevante ahora porque ofrece un caso poco habitual: un ajuste fino de un modelo base chino (Qwen3.5-9B) hacia un dominio cultural y legal concreto (ruso), con licencia no estándar, distribución en GGUF para ejecución local offline y un discurso de rendimiento apoyado en un benchmark regional. Para desarrolladores e investigadores que trabajan en ruso, es una alternativa a considerar frente a modelos genéricos multilingües de tamaño similar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; tag de librería `qwen3_5_text`) |
| Parámetros totales | 8.953.803.264 (8,95 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (disponible en el repo); niveles concretos no disponibles |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | rusmind-license (license_name: rusmind-license, license_link: LICENSE; campo `license: other`) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La información disponible indica que el modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9 000 millones de parámetros, y que el tag de arquitectura es `qwen3_5_text`. No se detalla en la model card la composición exacta del bloque (número de capas, dimensiones, tipo de atención) ni si incorpora innovaciones como atención lineal o decodificación especulativa; esos datos figuran como no disponibles. El pipeline declarado es `text-generation` y la librería `transformers`, con compatibilidad con `llama.cpp` para los pesos GGUF.

El ajuste fino lo realizó el equipo RusMind con datos propios: datos sintéticos generados internamente y fuentes abiertas, leyes, manuales de historia, hechos y fuentes culturales rusas. La model card menciona explícitamente el entrenamiento en razonamiento paso a paso (modo thinking), comprensión de contexto, trabajo con documentos y uso de herramientas. No se especifica el número de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron fases de RLHF o DPO; todos estos extremos quedan como no disponibles.

## Capacidades

- Generación de texto en ruso e inglés con modo de razonamiento previo (etiquetas think) antes de emitir la respuesta final.
- Razonamiento multi-paso: lógica, tareas encadenadas y problemas que requieren descomposición.
- Comprensión de contexto y de personajes: interpretación de caracteres, matices, acertijos y antónimos, según los subconjuntos de MERA citados.
- Corrección ortográfica y de puntuación en ruso.
- Conocimiento específico de Rusia: historia, cultura, regiones, pueblos y legislación de la Federación Rusa.
- Uso de herramientas y function calling, con soporte declarado para invocación de funciones en tareas agénticas.
- Seguimiento de instrucciones complejas con múltiples requisitos simultáneos.
- Ejecución local offline (sin conexión a internet), gracias a la distribución en GGUF para llama.cpp.
- Capacidades multilingües limitadas a ru y en; no se declaran otros idiomas.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Atención al cliente en ruso: el modelo puede gestionar conversaciones multi-turno con corrección gramatical y registro adecuado, y su conocimiento de legislación rusa le permite responder consultas sobre derechos y trámites con mayor precisión que un modelo genérico del mismo tamaño.
- Asistencia legal y administrativa en Rusia: redacción y revisión de borradores, resumen de documentos y consultas sobre normativa, aprovechando el ajuste específico sobre legislación de la Federación Rusa.
- Educación e historia: generación de materiales didácticos, explicaciones y preguntas de repaso sobre historia y cultura rusas, con razonamiento paso a paso que hace visible el proceso.
- Agentes y automatización con herramientas: integración en pipelines donde el modelo deba invocar funciones (APIs internas, consultas a bases de datos) y encadenar varios pasos, gracias al soporte declarado de function calling.
- Procesamiento de documentos en local: despliegue en estaciones de trabajo sin conexión mediante GGUF y llama.cpp para resumir, clasificar o extraer información de textos en ruso, con requisitos de privacidad estrictos.
- Corrección y edición de textos en ruso: revisión ortográfica, puntuación y estilo en flujos editoriales o de publicación de contenidos.
- Prototipado de asistentes bilingües ru/en: al cubrir ambos idiomas, sirve para aplicaciones que alternan ruso e inglés en el mismo producto.

## Benchmarks y rendimiento

Los datos disponibles proceden del benchmark MERA v2 (Alianza de IA rusa, metodología de SberDevices con MTS AI, Skoltech y HSE), según la model card, con fecha de referencia 30.11.2026.

| Benchmark / subconjunto | RusMind Sokol 4.7 | Qwen3.5-9B | Gemma 4 26B | GigaChat 3.5 Ultra (432 B) | T-pro (33 B) | Llama 4 Maverick (400 B) |
|---|---|---|---|---|---|---|
| MERA v2 (total) | 0,279 | 0,186 | 0,279 | 0,249 | 0,196 | por encima según el autor (sin cifra) |
| Razonamiento | 0,459 | no disponible | no disponible | 0,429 | no disponible | por debajo según el autor |
| Comprensión de personas | 0,300 | no disponible | no disponible | no disponible | 0,249 | por debajo según el autor |
| Cultura de Rusia | 0,277 | no disponible | no disponible | no disponible | 0,233 | no disponible |
| Instrucciones complejas | no disponible (el autor afirma ~3× mejor que Gemma 4 26B y 8× mejor que T-pro) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Uso de herramientas | no disponible (el autor afirma 2,6× mejor que Gemma 4 26B) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar. Las cifras de MERA proceden del propio autor y no se han verificado de forma independiente en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 18 GB para los 8,95 B parámetros, más overhead de contexto; requiere GPU de 24 GB o superior (RTX 3090/4090, A10, L4 no suficiente en fp16).
- Cuantización GGUF: en Q8 cabe aproximadamente en 10-11 GB; en Q4_K_M en torno a 5,5-6 GB, lo que permite ejecución en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060) y en CPU con llama.cpp.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia en precisión completa; RTX 4090 o A6000 para fp16 en una sola tarjeta; RTX 3060/4060 para GGUF cuantizado.
- Despliegue: transformers (librería declarada), llama.cpp (soporte explícito en los tags), y por compatibilidad con el ecosistema Qwen cabría esperar vLLM y TGI, aunque no se confirman en la información disponible; Ollama no se menciona.
- Latencia y throughput: no disponibles. El modo de razonamiento previo incrementa el número de tokens generados y, por tanto, la latencia frente a una respuesta directa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MERA v2 (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Sokol 4.7 | 8,95 B | no disponible | 0,279 | rusmind-license (no estándar) | Hugging Face, pesos safetensors y GGUF |
| Qwen3.5-9B (base) | ~9 B | no disponible | 0,186 | según Qwen (no indicada aquí) | Hugging Face |
| Gemma 4 26B | 26 B | no disponible | 0,279 | según Google (no indicada aquí) | Hugging Face |
| GigaChat 3.5 Ultra | 432 B | no disponible | 0,249 | propietaria | API de Sber |
| T-pro | 33 B | no disponible | 0,196 | propietaria | API de T-Bank |

La comparativa se limita al benchmark MERA v2 reportado por el autor; no hay datos de benchmarks estándar que permitan una comparación cruzada con modelos de propósito general.

## Limitaciones y advertencias

- Sesgos: el ajuste fino está orientado explícitamente a «tradicionales valores» y a la perspectiva oficial rusa sobre historia, cultura y legislación, lo que puede introducir sesgo ideológico y una visión unilateral en temas históricos y políticos.
- Alucinación: como cualquier modelo de ~9 B, puede inventar hechos, citas legales o referencias normativas; el modo de razonamiento no elimina este riesgo y puede dar apariencia de rigor a contenido incorrecto.
- Contexto e idioma: no se publica la longitud de contexto; fuera de ruso e inglés el rendimiento no está garantizado y probablemente sea deficiente.
- Licencia: rusmind-license es una licencia propia no estándar; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial. La model card indica que las organizaciones deben contactar al autor para obtener licencia.
- Verificación de benchmarks: las cifras de MERA v2 las aporta el propio autor y no se han contrastado de forma independiente en esta ficha; conviene tratarlas con cautela.
- Producción: no se documentan tasas de error, comportamiento en contextos largos ni estabilidad en cargas concurrentes; el modo thinking añade latencia y coste de tokens.
- Repo de 109,4 GB: incluye múltiples formatos y cuantizaciones, lo que exige planificar el almacenamiento antes de la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Demo / servicio: https://rusmind.ru
- Ranking MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Modelo relacionado (Вспышка): https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo relacionado (Малыш): https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo relacionado (Зёрнышко): https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo relacionado (Моментум): https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo relacionado (Знание): https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin

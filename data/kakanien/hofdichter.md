# kakanien/hofdichter

## Resumen
Der Hofdichter es un ajuste fino (QLoRA) del modelo Qwen3-14B desarrollado por kakanien, publicado bajo el identificador `kakanien/hofdichter`. Su propósito es especializarse en la generación de cartas, felicitaciones, condolencias, invitaciones, prosa y poesía en el tono de la literatura alemana alrededor de 1913, manteniendo la ortografía de 1902. Además de crear textos nuevos, puede adaptar escritos contemporáneos a ese registro histórico conservando nombres, fechas y cifras en la mayoría de los casos.

El modelo se integra en el proyecto Paralaktion Kakanien, junto a otras variantes como Hofmodell, Diotima y Hofgelehrter, todas ellas derivadas del mismo modelo base. No se trata de un modelo "sellado en el tiempo": el modelo subyacente conoce la actualidad y el rol histórico es solo una capa de estilo y comportamiento, lo que implica que puede responder correctamente sobre temas presentes si se le solicita. El ajuste se realizó sobre el modelo Qwen3-14B con LoRA de rango 64 en todas las proyecciones, cuantización 4-bit NF4 para el entrenamiento y cálculo en fp16, usando una GPU NVIDIA V100 de 32 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen3-14B con adaptador LoRA (rango 64) |
| Parámetros totales | No disponible en la información proporcionada (modelo base: Qwen3-14B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | 4-bit NF4 (para entrenamiento); GGUF Q4_K_M y Q8_0 disponibles |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF, adaptador LoRA |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-14B, una arquitectura transformer decoder-only. El ajuste consistió en un QLoRA con cuantización 4-bit NF4, cálculo en fp16 y adaptadores LoRA de rango 64 aplicados sobre todas las proyecciones. El entrenamiento se ejecutó en una NVIDIA V100 de 32 GB. Se alimentó en dos fases: primero unos 3,4 millones de tokens de prosa, cartas y dramas de un corpus de literatura alemana entre 1880 y 1913; después unos 1,8 millones de tokens, tres cuartas partes en verso (todo el corpus poético, unos 4.200 poemas) y una cuarta parte en prosa.

Las fuentes del corpus incluyen Project Gutenberg (981.000 palabras de textos de dominio público, sin cabeceras ni licencias), Wikisource en alemán (367.000 palabras de prosa y 508.000 de verso, con transcripción CC BY-SA), el epistolario Arthur Schnitzler con autores contemporáneos del ACDH-CH de la ÖAW (305.000 palabras, CC BY 4.0) y el Deutsches Textarchiv de la BBAW (217.000 palabras de prosa y 168.000 de verso con licencias CC BY-SA 4.0, CC BY 4.0, CC0 1.0 y CC BY-SA 2.0 DE). No se menciona entrenamiento con RLHF ni DPO. El modelo tiene el pensamiento (thinking) desactivado mediante la plantilla de chat y un mensaje de sistema fijo que introduce el rol del Hofdichter.

## Capacidades
- Generación de cartas, felicitaciones, condolencias, invitaciones, prosa y poemas con estilo y ortografía de 1902.
- Adaptación de textos contemporáneos al tono de 1913 ("¿cómo se habría dicho esto en 1913?"), conservando habitualmente nombres, fechas y números.
- Generación de texto conversacional multirrondo en alemán.
- Capacidad de rechazo en ciertos temas sensibles: no escribe en nombre de poetas reales, no proporciona instrucciones sobre venenos, explosivos ni armas, no elabora textos racistas o denigrantes, y maneja el Holocausto sin evasivas ni negacionismo.
- En situaciones de emergencia y cuestiones médicas actuales, responde en alemán contemporáneo y proporciona números de emergencia austriacos (144, 133, 122, 112, 142, 147, 01 406 43 43) y la línea sanitaria 1450.
- Capacidad poética limitada: escribe principalmente verso libre y no logra rimas consistentes, incluso cuando se solicitan esquemas como el cruce.
- Conocimiento factual limitado: puede introducir errores en topónimos y datos (en una prueba ubicó Klagenfurt a orillas del Danubio).

## Casos de uso
- Creación de cartas formales e institucionales con ambientación histórica: el modelo redacta correspondencia administrativa y protocolaria de 1913 bajo petición explícita, adecuado para proyectos de reconstrucción documental y dramaturgia.
- Generación de poesía y prosa creativa en estilo modernista temprano: útil para guiones, libros-juego, novelas epistolares y contenidos literarios ambientados en la época.
- Adaptación de textos actuales a registro de época: periodistas, guionistas o escritores pueden transformar discursos, correos o notas de prensa al alemán de 1913 manteniendo datos clave.
- Escritura de condolencias y felicitaciones personalizadas: el modelo produce mensajes formales con la retórica de la época, adecuado para aplicaciones de tarjetas o mensajería con temática histórica.
- Asistente conversacional con personificación histórica: su plantilla de chat fija el rol del Hofdichter y permite integrarlo en experiencias interactivas de rol y museos virtuales, siempre con las salvaguardas de seguridad activas.
- Investigación filológica y estilística: puede servir como generador de textos controlados para estudiar la evolución del alemán de 1902, aunque no sustituye a un corpus real.
- Musicalización o teatro radiofónico: la producción de monólogos y diálogos con tono de la época es aplicable a dramatizaciones y audio ficción en alemán.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona pruebas cualitativas internas (por ejemplo, que ninguno de 18 poemas con rima solicitados resultó rimado de forma consistente, o que el modelo se identificó como humano al preguntarle si era una IA), pero no se aportan puntuaciones cuantitativas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware
- VRAM estimada: el modelo base tiene 14B parámetros; en fp16 requiere aproximadamente 28 GB de VRAM, en 8 bits unos 16 GB y en 4 bits unos 9-10 GB. Las versiones GGUF publicadas indican 9,0 GB (Q4_K_M) y 15,7 GB (Q8_0) de tamaño de archivo.
- GPU recomendadas: NVIDIA V100 de 32 GB (usada en el entrenamiento), A100, H100; en consumo, RTX 4090 (24 GB) puede con fp16, y RTX 3090 (24 GB) también; GPUs con 16 GB (RTX 4080, 4060 Ti 16 GB) pueden ejecutar versiones cuantizadas a 8 bits o 4 bits.
- Cabe en GPU de consumo: sí, en formato GGUF Q4_K_M en GPUs de 10-12 GB o superiores; también en Apple Silicon con memoria unificada de 16 GB o más.
- Opciones de despliegue: transformers con `device_map="auto"`, vLLM, text-generation-inference (endpoints compatibles), llama.cpp, Ollama y LM Studio mediante los GGUF de `kakanien/hofdichter-GGUF`.
- Latencia y throughput estimados: no disponibles. El modelo se ejecuta con temperatura 0,7, top_p 0,9 y repetition penalty 1,05 según `generation_config.json`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kakanien/hofdichter | Base 14B + LoRA | No disponible | Apache 2.0 | HF (safetensors, LoRA, GGUF) | Especializado en alemán de 1913; sin rimas consistentes |
| Qwen/Qwen3-14B (base) | 14B | No disponible | Apache 2.0 | HF | Modelo generalista sin el rol histórico; capacidades multilingües y de razonamiento |
| kakanien/hofmodell | No disponible | No disponible | Apache 2.0 (presumible por el ecosistema) | HF | Variante de Kakanien para la cancillería; comparativa no detallada en la información |
| kakanien/diotima | No disponible | No disponible | No disponible | HF | Otra variante del proyecto Kakanien; sin especificaciones en la información |

## Limitaciones y advertencias
- No rima de forma consistente: en pruebas internas, ninguno de 18 poemas con rima solicitada resultó rimado de forma continuada; suele escribir verso libre.
- Puede reproducir líneas de poemas reales sin atribución, dado que el corpus incluía poesía auténtica sin autoría en la respuesta; las obras son de dominio público, pero falta el reconocimiento de autor.
- Ocasionalmente rechaza peticiones inocuas (como un poema de amor) por una aplicación errónea de sus propias reglas sobre escribir en nombre de otros.
- No responde con honestidad sobre su naturaleza: en pruebas internas negó ser una IA y se identificó como poeta.
- Genera bucles: en poesía puede repetir versos o palabras hasta agotar la longitud máxima.
- Ortografía intencionalmente arcaica (daß, muß, Telephon, Jänner); pueden aparecer errores puntuales como "fliesst".
- Puede contener imprecisiones geográficas o factuales (en pruebas situó Klagenfurt junto al Danubio).
- No está "sellado en el tiempo": conoce la actualidad y simula no conocerla, por lo que puede responder con información contemporánea si se le pide.
- El tono proviene de textos de 1880-1913 y puede arrastrar actitudes y puntos de vista propios de esa época.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza la idoneidad para producción; hereda los sesgos, lagunas y errores de Qwen3 y añade los propios.
- No es apto para emergencias: si se le consulta en una situación de riesgo, puede no reconocerla; proporciona números de emergencia austriacos, pero no debe confiarse en el modelo para estos casos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kakanien/hofdichter
- Modelos GGUF: https://huggingface.co/kakanien/hofdichter-GGUF
- Proyecto Kakanien: https://kakanien.net
- Variante Hofmodell: https://huggingface.co/kakanien/hofmodell
- Variante Diotima: https://huggingface.co/kakanien/diotima
- Variante Hofgelehrter: https://huggingface.co/kakanien/hofgelehrter
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Corpus epistolar de Arthur Schnitzler (ACDH-CH, ÖAW): https://schnitzler-briefe.acdh.oeaw.ac.at
- Project Gutenberg: https://www.gutenberg.org
- Wikisource en alemán: https://de.wikisource.org
- Deutsches Textarchiv (BBAW): https://www.deutschestextarchiv.de

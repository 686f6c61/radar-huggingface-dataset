# ndgold/Qwen3-1.7B-EasyLanguage-4bit

## Resumen

Qwen3-1.7B-EasyLanguage-4bit es un ajuste fino mediante LoRA del modelo Qwen/Qwen3-1.7B, desarrollado por ndgold, especializado en la simplificación de texto hacia registros de lectura fácil (easy language) en 29 variantes lingüísticas. El modelo reescribe transcripciones de habla en directo —eliminando disfluencias, dividiendo oraciones largas y preservando nombres y cifras— para adaptarlas a estándares nacionales o europeos de lenguaje sencillo, como Leichte Sprache en alemán, FALC en francés o Lectura Fácil en español.

La relevancia del modelo reside en su enfoque de dominio especializado: en lugar de un asistente generalista, se entrena contra validadores deterministas (límites de longitud de frase, comprobaciones gramaticales simples, anclaje a la fuente, fidelidad numérica, anti-repetición y guardia de idioma) que convierten el registro en el objetivo optimizado. Con 1.720.574.976 parámetros, ofrece una alternativa de calidad frente al ajuste de 0.6B del mismo proyecto, orientada a material grabado, trabajo sin conexión y conversaciones lentas.

El modelo se distribuye cuantizado a 4 bits para inferencia en Apple Silicon mediante MLX, con un tamaño de repositorio de 2.9 GB. Forma parte del proyecto Live Linguist, que incluye aplicaciones para macOS, iPhone/iPad, Android y PC, además de un dataset de ajuste supervisado publicado abiertamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino LoRA sobre Qwen/Qwen3-1.7B |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (MLX) |
| Idiomas soportados | 29 locales: de, fr, en, es, ar, da, et, fi, hi, it, ja, ko, nl, pt, ru, sk, sv, tr, vi, zh, uk, ro, bg, pl, hr, nb, hu, cs (incluye pt-PT y pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de la familia Qwen3, y se ajusta mediante LoRA para la tarea de simplificación de texto hacia registros de lectura fácil. El entrenamiento se realizó con un prompt escueto, sin ejemplos few-shot, con el objetivo de que el modelo interiorice el registro y reduzca la latencia en subtitulado en directo. La innovación técnica principal es el uso de validadores deterministas idénticos a los que la aplicación emplea en tiempo de ejecución: límites de frases por idioma, comprobaciones de gramática simple, anclaje a la fuente, fidelidad numérica, anti-repetición y guardia de idioma incorrecto. Estos validadores convierten el registro en la función objetivo del ajuste.

El conjunto de evaluación emplea aproximadamente 200 frases retenidas por idioma. El ajuste se realizó sobre el dataset live-linguist-easylanguage-sft, publicado por el mismo autor. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Simplificación de texto hacia registros de lectura fácil en 29 locales, siguiendo estándares nacionales o europeos (Leichte Sprache, FALC, Lectura Fácil, Easy/Plain English, Yasashii Nihongo, entre otros).
- División de oraciones largas y eliminación de disfluencias en transcripciones de habla.
- Preservación de nombres propios y cifras durante la reescritura.
- Mantenimiento del idioma de entrada (guardia de idioma con tasa de identificación lingüística del 99,6%).
- Anti-repetición: tasa de parroting del 0% en la evaluación.
- Soporte de 29 locales, incluidos idiomas con escritura no separada por espacios (ja, zh-CN), evaluados mediante chrF.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Subtitulado en directo accesible: el modelo reescribe transcripciones de habla en tiempo real hacia lectura fácil, con prompts cortos que reducen la latencia, adecuado para eventos, clases o reuniones con audiencias con dificultades de comprensión lectora.
- Accesibilidad de contenidos grabados: para material de vídeo o audio ya grabado, la variante de 1.7B ofrece la opción de mayor calidad frente al ajuste de 0.6B, procesando conversaciones sin la restricción de latencia del directo.
- Atención al cliente con lenguaje claro: reescritura de respuestas y documentación de soporte hacia un registro sencillo en 29 idiomas, mejorando la comprensión de usuarios con baja alfabetización funcional.
- Traducción intralingüística en administraciones públicas: adaptación de textos administrativos o legales a Lectura Fácil o Leichte Sprache, cumpliendo estándares nacionales de accesibilidad cognitiva.
- Procesamiento sin conexión en dispositivos Apple: al estar cuantizado a 4 bits para MLX, permite ejecutar la simplificación localmente en Mac con Apple Silicon, útil en entornos con requisitos de privacidad o sin conectividad.
- Investigación en simplificación de texto: el dataset y los modelos publicados permiten reproducir y extender la evaluación con métricas SARI y chrF sobre 27 locales con tokenización por espacios.
- Educación y materiales didácticos: generación de versiones simplificadas de apuntes o lecturas para estudiantes con necesidades educativas especiales, manteniendo fidelidad a la fuente y a las cifras.

## Benchmarks y rendimiento

Evaluación sobre conjunto de test retenido (~200 frases por idioma). Mayor es mejor en todas las filas excepto en la tasa de parroting, donde menor es mejor.

| Métrica | 1.7B ajustado | Qwen3-1.7B original |
|---|---|---|
| SARI medio (27 locales con espacios) | 54,6 | 49,6 |
| Cumplimiento de registro medio (29 locales) | 97% | 74% |
| Identificación de idioma media (29 locales) | 99,6% | 99,4% |
| Tasa de parroting media (29 locales) | 0% | 1% |

Resultados por idioma (selección):

| Idioma | Registro | SARI ajustado | SARI original | chrF ajustado | chrF original | Cumplimiento ajustado | Cumplimiento original |
|---|---|---|---|---|---|---|---|
| vi | ETR / ISO plain language | 62,5 | 57,3 | 60,9 | 54,6 | 86% | 50% |
| en | Easy / Plain English | 62,4 | 52,0 | 57,1 | 42,7 | 100% | 68% |
| fr | FALC | 62,0 | 54,1 | 55,6 | 45,9 | 100% | 61% |
| es | Lectura Fácil | 61,7 | 56,9 | 57,8 | 51,4 | 99% | 61% |
| pt-PT | Leitura Fácil | 61,2 | 54,3 | 61,0 | 51,8 | 96% | 82% |
| de | Leichte Sprache | 51,1 | 41,9 | 46,6 | 31,1 | 100% | 60% |
| ar | Easy-to-Read (RTL) | 52,1 | 51,0 | 50,5 | 46,3 | 98% | 68% |
| ja | Yasashii Nihongo | n/a | n/a | 45,5 | 38,8 | 98% | 92% |
| zh-CN | ISO plain language | n/a | n/a | 53,9 | 41,6 | 99% | 94% |

El modelo supera al ajuste de 0.6B en SARI en los 27 locales con tokenización por espacios. SARI mide la calidad de simplificación (Xu et al., 2016) y chrF es la F-score de n-gramas de caracteres (Popović, 2015), útil donde la tokenización por espacios falla (ja, zh-CN).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,9 GB en cuantización de 4 bits; la inferencia requiere aproximadamente 2-3 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el modelo está empaquetado para MLX, por lo que está orientado a Apple Silicon (series M1, M2, M3, M4). No se documenta soporte para GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; el formato MLX no está pensado para GPU discretas de consumo como RTX 4090.
- Opciones de despliegue: MLX (librería indicada en la model card). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para esta variante cuantizada.
- Latencia y throughput: no disponibles de forma numérica; la model card indica que los prompts cortos reducen la latencia en subtitulado en directo, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-EasyLanguage-4bit | 1.720.574.976 | No disponible | Simplificación a lectura fácil, 29 locales, MLX 4 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.720.574.976 | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Ajuste de 0.6B del mismo proyecto (Live Linguist) | No disponible | No disponible | Simplificación a lectura fácil, orientado a subtítulos en directo | No disponible | Hugging Face (referenciado en la model card) |

La comparación directa con el modelo base muestra una mejora de SARI de 54,6 frente a 49,6 y de cumplimiento de registro de 97% frente a 74%. Frente al ajuste de 0.6B, el modelo de 1.7B supera en SARI en los 27 locales con tokenización por espacios, según la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre estándares nacionales de lectura fácil, el registro resultante puede reflejar convenciones culturales específicas de cada locale.
- Riesgo de alucinación: la model card reporta una tasa de parroting del 0%, pero no se documentan métricas de fidelidad semántica más allá del anclaje a la fuente; en material sensible conviene revisión humana.
- Limitaciones de contexto: la longitud de contexto no está disponible en la información proporcionada; el modelo está diseñado para transcripciones y frases, no para documentos extensos.
- Limitaciones de idioma: aunque cubre 29 locales, el cumplimiento de registro es inferior al 90% en algunos casos (vi 86%, hi 84%, pt-BR 89%, it 89%), por lo que en esos idiomas la calidad es menor.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial; sin embargo, el modelo base Qwen3-1.7B también es Apache 2.0, por lo que no se añaden restricciones adicionales conocidas.
- Caveat para producción: el formato MLX limita el despliegue a Apple Silicon; para otros entornos sería necesario reconvertir los pesos. Además, el modelo está especializado en simplificación y no debe usarse como asistente generalista.
- Las aplicaciones del proyecto Live Linguist están pendientes de publicación en tiendas (la build de macOS está disponible); la disponibilidad de las demás plataformas no está confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ndgold/Qwen3-1.7B-EasyLanguage-4bit
- Proyecto Live Linguist: https://ndgold.com/live-linguist/
- Aplicaciones: https://ndgold.com/live-linguist/apps/
- Benchmarks completos: https://ndgold.com/live-linguist/models/
- Investigación: https://ndgold.com/live-linguist/research/
- Dataset: https://huggingface.co/datasets/ndgold/live-linguist-easylanguage-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B

# ndgold/Qwen3-0.6B-EasyLanguage-4bit

## Resumen

Qwen3-0.6B-EasyLanguage-4bit es un ajuste fino mediante LoRA del modelo Qwen/Qwen3-0.6B, desarrollado por el autor independiente ndgold dentro del proyecto Live Linguist. Su tarea es especializada: reescribir transcripciones de habla en vivo a un registro de lectura fácil (lectura fácil, lenguaje claro, Leichte Sprache, FALC y equivalentes) en 29 locales de idioma, respetando el estándar nacional o europeo de cada uno. El modelo parte de una arquitectura transformer densa de 596.049.920 parámetros y se ha cuantizado a 4 bits para inferencia en Apple Silicon mediante MLX.

El problema que resuelve es concreto: los modelos de propósito general responden bien, pero no producen un registro controlado de forma fiable. Este ajuste se entrena contra los mismos validadores deterministas que usa la aplicación en tiempo de ejecución (límites de longitud de frase, gramática simple, anclaje al texto fuente, fidelidad numérica, anti-repetición y detección de idioma erróneo), de modo que el registro se convierte en el objetivo de optimización. El resultado es un modelo pequeño pensado para subtitulado en directo en dispositivo, con un presupuesto de latencia de streaming.

Su relevancia actual reside en la combinación de tamaño reducido (0,6B), cuantización 4-bit, licencia Apache 2.0 y cobertura de 29 idiomas con métricas publicadas por locale. El autor reporta una media de SARI 52,7 frente a 37,7 del Qwen3-0.6B original, y un 94% de cumplimiento de registro frente al 29% del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B), ajuste fino LoRA |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (formato MLX) |
| Idiomas soportados | 29 locales: de, fr, en, es, ar, da, et, fi, hi, it, ja, ko, nl, pt, ru, sk, sv, tr, vi, zh, uk, ro, bg, pl, hr, nb, hu, cs (y variantes pt-PT, pt-BR, zh-CN) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Modelo base | Qwen/Qwen3-0.6B |
| Tamaño del repositorio | 1,0 GB |
| Librería | mlx |
| Descargas | 60 |
| Fecha de creación | 2026-06-15 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-0.6B y se especializa mediante un ajuste fino LoRA orientado a una única tarea de transformación de registro. El entrenamiento se realizó con un prompt mínimo, sin ejemplos few-shot, para que el modelo interiorice el registro y reduzca la latencia en subtitulado en vivo. La innovación metodológica no está en la arquitectura sino en el objetivo: el ajuste se valida contra los mismos validadores deterministas que la aplicación usa en producción, incluyendo límites de longitud de frase por idioma, comprobaciones de gramática simple, anclaje al texto fuente, fidelidad de números y nombres, anti-repetición y una guarda contra cambios de idioma.

El conjunto de datos de entrenamiento es el dataset live-linguist-easylanguage-sft, publicado por el mismo autor. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset, ni si se emplearon RLHF o DPO. La cuantización a 4 bits se aplicó tras el ajuste para permitir inferencia en Apple Silicon con MLX.

## Capacidades

- Simplificación de texto a registro de lectura fácil en 29 locales, cada uno alineado con su estándar nacional o europeo (Leichte Sprache, FALC, Lectura Fácil, Easy/Plain English, Yasashii Nihongo, Selkokieli, entre otros).
- Segmentación de frases largas y eliminación de disfluencias propias de transcripciones de habla.
- Preservación de nombres propios y cifras del texto de entrada (fidelidad numérica verificada por validador).
- Mantenimiento del idioma de entrada, con detección de idioma reportada del 99,7% de media.
- Anti-repetición: tasa de repetición del 0% en la evaluación reportada, frente al 10% del modelo base.
- Inferencia en dispositivo con MLX, orientada a presupuestos de latencia de streaming.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio.

## Casos de uso

- Subtitulado en directo accesible: el modelo transforma transcripciones de habla en frases de lectura fácil dentro del presupuesto de streaming en un teléfono o portátil sin ventilador, gracias a sus 0,6B parámetros en 4 bits.
- Accesibilidad cognitiva en aulas y formación: conversión de transcripciones de clase a Lectura Fácil o Leichte Sprache para estudiantes con dificultades de comprensión lectora.
- Atención al cliente con registro claro: reescritura de respuestas o transcripciones de llamadas a lenguaje claro antes de enviarlas, con validación de fidelidad numérica para no alterar importes ni referencias.
- Subtitulado de eventos y webinars multilingües: cobertura de 29 locales con detección de idioma del 99,7%, útil para emitir subtítulos en el idioma del asistente sin cambiar de modelo.
- Servicios públicos y administración: adaptación de comunicados y avisos a lectura fácil conforme a estándares nacionales, con el cumplimiento de registro como métrica de aceptación.
- Aplicaciones de asistencia personal en macOS, iPhone/iPad, Android y PC, a través del proyecto Live Linguist, que ya ofrece la compilación para macOS.
- Investigación en simplificación de texto: el dataset y el modelo publicados permiten reproducir y comparar frente a modelos base con la misma partición de evaluación.

## Benchmarks y rendimiento

Evaluación sobre test reservado, aproximadamente 200 frases por idioma.

| Métrica | 0.6B ajustado | Qwen3-0.6B original |
|---|---|---|
| SARI medio (27 locales con separación por espacios) | 52,7 | 37,7 |
| Cumplimiento de registro medio (29 locales) | 94% | 29% |
| Detección de idioma media (29 locales) | 99,7% | 97,3% |
| Tasa de repetición media (29 locales) | 0% | 10% |

Resultados por locale (selección):

| Idioma | Registro | SARI ajustado | SARI original | chrF ajustado | chrF original | Cumplimiento ajustado | Cumplimiento original |
|---|---|---|---|---|---|---|---|
| en | Easy / Plain English | 61,0 | 32,5 | 55,0 | 16,9 | 98% | 18% |
| vi | ETR / ISO plain language | 60,2 | 41,3 | 58,2 | 34,2 | 68% | 40% |
| es | Lectura Fácil | 59,5 | 36,6 | 54,7 | 24,6 | 99% | 31% |
| pt-PT | Leitura Fácil | 58,2 | 39,0 | 58,4 | 30,6 | 93% | 38% |
| fr | FALC | 58,0 | 33,3 | 51,5 | 17,9 | 99% | 28% |
| pt-BR | Leitura Fácil | 55,3 | 37,5 | 51,9 | 23,4 | 76% | 45% |
| it | Easy to Read | 54,0 | 49,2 | 48,8 | 43,8 | 86% | 14% |
| de | Leichte Sprache | 47,6 | 33,0 | 41,9 | 15,6 | 98% | 26% |
| ar | Easy-to-Read (RTL) | 50,0 | 50,1 | 46,6 | 43,6 | 94% | 20% |
| ja | Yasashii Nihongo | n/a | n/a | 41,4 | 26,2 | 96% | 54% |
| zh-CN | ISO plain language | n/a | n/a | 51,5 | 12,7 | 94% | 30% |

El autor indica que el modelo iguala o supera al Qwen3-1.7B original en SARI en 22 de 27 locales. Los valores de SARI no son porcentajes y dependen del conjunto de test; la comparación relevante es la diferencia entre modelos sobre las mismas filas. Para ja y zh-CN no se reporta SARI por la tokenización por espacios; se usa chrF.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,0 GB con pesos en 4 bits; la inferencia requiere aproximadamente 1 GB de memoria unificada o VRAM más el overhead del runtime.
- GPU recomendadas: Apple Silicon (M1 o superior) mediante MLX, que es la vía soportada oficialmente. No se documenta soporte para CUDA en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño, aunque el formato publicado es MLX y está pensado para memoria unificada de Apple Silicon; para GPUs NVIDIA habría que reconvertir los pesos.
- Opciones de despliegue: MLX (librería declarada). No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: el autor afirma que el modelo completa un segmento dentro del presupuesto de streaming en un teléfono o portátil sin ventilador, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SARI medio | Cumplimiento de registro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-0.6B-EasyLanguage-4bit | 596 M | no disponible | 52,7 | 94% | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-0.6B (original) | 596 M | no disponible | 37,7 | 29% | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (original) | 1,7 B | no disponible | inferior en 22 de 27 locales según el autor | no disponible | Apache 2.0 | Hugging Face |

La comparación directa con el modelo base es la más informativa: mismo tamaño, misma licencia y misma partición de evaluación. Frente al 1.7B original, el autor reporta ventaja en SARI en 22 de 27 locales, aunque no se detallan los valores del 1.7B en la información disponible. No se han identificado otros ajustes finos de lectura fácil comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un asistente general; su uso previsto es la reescritura a registro de lectura fácil, y su comportamiento fuera de esa tarea no está evaluado.
- Idiomas con cumplimiento más bajo: vi (68%) y pt-BR (76%) quedan por debajo del 90%, por lo que requieren revisión humana en producción.
- El árabe no mejora al modelo base en SARI (50,0 frente a 50,1), y el italiano mejora menos (54,0 frente a 49,2), por lo que la ganancia es desigual por locale.
- La tasa de repetición del 0% y la detección de idioma del 99,7% son medias sobre el test reservado del autor; no hay evaluación independiente publicada.
- No se documentan sesgos conocidos, comportamiento en contextos largos ni robustez ante entradas adversariales.
- Riesgo de alucinación: no cuantificado en la información disponible; el anclaje al texto fuente y la fidelidad numérica se validan de forma determinista, pero no se reporta una métrica específica de fidelidad semántica.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6B arrastra sus propios términos, que conviene revisar.
- El formato publicado es MLX; el despliegue en GPUs NVIDIA requiere conversión y no está validado por el autor.
- Las aplicaciones para iPhone/iPad, Android y PC están pendientes de publicación en tiendas según la model card; solo la compilación para macOS está disponible.
- El modelo tiene 60 descargas y 0 likes en el momento de la consulta, lo que indica adopción temprana y poca validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ndgold/Qwen3-0.6B-EasyLanguage-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de ajuste: https://huggingface.co/datasets/ndgold/live-linguist-easylanguage-sft
- Proyecto Live Linguist: https://ndgold.com/live-linguist/
- Aplicaciones: https://ndgold.com/live-linguist/apps/
- Benchmarks completos: https://ndgold.com/live-linguist/models/
- Investigación: https://ndgold.com/live-linguist/research/

# ahmedkhubaib7/lafz-v1

## Resumen

Lafz v1 es un modelo de lenguaje de 494 millones de parámetros especializado en urdu e inglés, desarrollado por Haseeb Ullah Butt, Ahmad Hassan Tanveer, Khubaib Ahmed y Hamid Sarfaraz (CS-417, NUST SEECS) y publicado en Hugging Face bajo el identificador `ahmedkhubaib7/lafz-v1`. Parte del modelo base Qwen2.5-0.5B (arquitectura Qwen2, transformer decoder-only) y se somete a un proceso de ajuste completo en dos etapas: preentrenamiento continuado con 10 millones de tokens de texto en urdu (75%) e inglés (25%) y ajuste supervisado (SFT) sobre 36.719 turnos de instrucciones en formato ChatML.

El problema que aborda es la escasez de modelos pequeños con competencia real en urdu: los modelos multilingües de ese tamaño suelen degradar el urdu o responder en inglés. Lafz v1 reduce la perplejidad en urdu de 28,52 (base) a 17,57, manteniendo el inglés en valores comparables, todo entrenado en una única GPU T4 en 2,3 horas. Es relevante para despliegues en entornos con recursos limitados (edge, CPU, GPUs de consumo) que necesiten asistencia conversacional bilingüe urdu-inglés.

La longitud de contexto heredada de Qwen2.5-0.5B es de 32.768 tokens (dato del modelo base, no confirmado explícitamente en la model card). La licencia es Apache 2.0 y el formato de pesos es safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 (~494M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-0.5B; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; fp16 usado en inferencia segun la model card) |
| Idiomas soportados | Urdu (ur) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Lafz v1 es un transformer decoder-only de 494M parámetros basado en Qwen2.5-0.5B. El entrenamiento consta de dos fases con ajuste completo (no LoRA), usando AdamW (β = 0,9 y 0,95), autocast en fp16 con pesos maestros en fp32, recorte de gradiente a 1,0 y semilla 417, sobre una GPU T4 durante 2,3 horas.

La primera fase de preentrenamiento continuado emplea 10,0 millones de tokens en 9.774 bloques de 1.024 tokens: 7,51M en urdu (75%) procedentes de un corpus propio (Assignment 1) y 2,50M en inglés de Wikipedia (25%) como buffer de repetición. Se ejecutaron 305 pasos con tasa de aprendizaje 4e-5 y decaimiento coseno hasta el 10%. La perplejidad de validación en urdu bajó de 30,5 a 20,5 mientras el inglés se mantuvo estable (25,2 a 24,5). El estudio del autor comparó proporciones 100/0, 75/25, 50/50 y 25/75, concluyendo que la mezcla 75/25 conserva el 96% de la ganancia en urdu sin degradar el inglés.

La segunda fase aplica SFT sobre 36.719 turnos ChatML con la pérdida calculada únicamente sobre los tokens de respuesta: 16.634 filas de Traversaal Urdu Instruct, 1.366 pares de frases de Tatoeba y 18.719 filas generadas por un modelo profesor de mayor tamaño en nueve tareas (QA, resumen, escritura libre, comprensión lectora en urdu y traducción bidireccional). Se eliminaron duplicados y filas próximas a los prompts de test (Jaccard de 4-gramas de caracteres ≥ 0,35). El checkpoint retenido corresponde a la época 2 (pérdida de desarrollo 1,036). El prompt se construye en ChatML sin turno de sistema.

## Capacidades

- Generacion de texto conversacional en urdu e inglés con respuesta en el idioma de la pregunta.
- Comprension lectora en urdu.
- Resumen de texto en ambos idiomas.
- Escritura libre y generacion de contenido en urdu e inglés.
- Traduccion bidireccional urdu-inglés e inglés-urdu (entrenada en pares de Tatoeba y filas del modelo profesor).
- Preguntas y respuestas sobre conocimiento general, con limitaciones severas de facto (ver sección de limitaciones).
- Conversacion multi-turno en formato ChatML, aunque la model card advierte de que no se entrenó con turno de sistema.
- No se indica soporte de tool calling, function calling, modo thinking, vision ni audio.

## Casos de uso

- Asistente conversacional bilingüe en urdu para atención al cliente: el modelo responde en el idioma de la consulta y cabe en GPUs de consumo, lo que permite desplegar instancias dedicadas por estación o agente.
- Traducción urdu-inglés en herramientas internas: la fase SFT incluyó traducción en ambos sentidos y la evaluación humana puntuó la calidad con 65/120 (Claude) y 64/120 (GPT), adecuada para borradores sujetos a revisión humana.
- Resumen de documentos en urdu: tarea incluida explícitamente en el conjunto de SFT; útil para extraer ideas clave de noticias o informes antes de revisión editorial.
- Prototipado de asistentes de bajo coste en CPU o portátiles: 494M parámetros permiten inferencia en float32 en CPU o fp16 en GPUs modestas, útil para desarrollo, pruebas y demos.
- Investigación sobre ajuste de modelos pequeños para idiomas de bajos recursos: el repositorio GitHub incluye código, informe y resultados, incluyendo la rama `direct` como control experimental (SFT sin etapa de lectura).
- Generación de ejercicios y material didáctico en urdu (comprensión lectora y escritura libre estaban en las tareas de SFT), para academias o plataformas de aprendizaje de idiomas.
- Demo con recuperación en Wikipedia: la model card menciona que la demo online puede consultar Wikipedia antes de responder y mostrar la fuente, patrón útil para reducir alucinaciones en dominios verificables.

## Benchmarks y rendimiento

| Modelo | Perplejidad urdu (test) | Perplejidad inglés (test) | Evaluación LLM (sobre 120, Claude / GPT) |
|---|---:|---:|---:|
| Qwen2.5-0.5B (base) | 28,52 | **27,62** | 10 / 14 |
| Qwen2.5-0.5B-Instruct | 35,19 | 30,70 | 25 / 26 |
| SFT solo (rama `direct`) | 22,59 | 37,50 | **65 / 64** |
| **Lafz v1 (lectura + SFT)** | **17,57** | 34,76 | **65 / 64** |

La evaluación con LLM jueces (Claude y GPT) se realizó sobre 60 prompts no vistos (QA, resumen y traducción, diez de cada por idioma), con puntuación 0, 1 o 2. La hoja completa está en el repositorio GitHub como `results/lafz-results.xlsx`. La diferencia de calidad entre Lafz v1 y SFT solo en las respuestas es un empate estadístico (test de signos, p = 0,82), pero Lafz v1 logra menor perplejidad en ambos idiomas.

Precisión factual: el modelo acierta el 12,4% de 847 preguntas sobre entidades desconocidas de Wikidata (respuesta de memoria), frente al 25,4% de Lafz v2.

## Requisitos de hardware

- VRAM estimada para inferencia fp16: aproximadamente 1 GB de pesos (494M × 2 bytes) más el overhead de activaciones y caché KV, entre 1,5 y 2,5 GB según longitud de contexto.
- En cuantización a 8 bits: aproximadamente 0,5 GB de pesos; a 4 bits: aproximadamente 0,25 GB (estimación estándar; no publicada por el autor).
- Cabe sobradamente en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1660, incluso iGPU con RAM compartida) y en CPU; la model card sugiere float32 en CPU.
- Entrenamiento: el autor lo realizó en una única GPU T4 en 2,3 horas (full fine-tuning, fp16 autocast).
- Opciones de despliegue: transformers (ejemplo oficial en la model card), vLLM, TGI (el Hub lista `text-generation-inference` y `endpoints_compatible`), Ollama y llama.cpp requieren conversión a GGUF, no disponible en el repo.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad urdu | Licencia | Idiomas |
|---|---:|---:|---:|---|---|
| Lafz v1 | 494M | 32.768 (base) | 17,57 | Apache 2.0 | ur, en |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | 35,19 | Apache 2.0 | multilingüe |
| SFT solo (rama `direct`) | 494M | 32.768 | 22,59 | Apache 2.0 | ur, en |
| Lafz v2 | seguir Qwen3.5-0.8B | no disponible | no disponible | Apache 2.0 (segun base) | ur, en |

Lafz v1 supera a Qwen2.5-0.5B-Instruct en perplejidad urdu (17,57 frente a 35,19) y en calidad juzgada por LLM (65/64 frente a 25/26 sobre 120), sacrificando algo de perplejidad en inglés (34,76 frente a 30,70). Frente a la rama `direct` (mismo SFT sin lectura), mejora la perplejidad urdu e inglés aunque empatan en la evaluación humana.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: alucina hechos con frecuencia; de memoria solo responde correctamente el 12,4% de 847 preguntas sobre sujetos no vistos de Wikidata. No fiable como fuente factual sin verificación.
- Las preguntas en romanización del urdu (Roman Urdu) reciben respuestas en inglés.
- La poesía original en urdu es débil.
- Aproximadamente la mitad de los datos de instrucción fueron generados por un modelo profesor, con los sesgos y errores que ello conlleva.
- No hay ajuste de seguridad más allá de lo contenido en los datos de instrucción; no usar en producción sin capa de moderación.
- Entrenado sin turno de sistema en ChatML: si se usa la plantilla de chat integrada de Qwen, esta añade un mensaje de sistema por defecto que el modelo no ha visto; conviene construir el prompt manualmente y pasar `<|im_end|>` y `<|endoftext|>` como tokens de parada.
- Licencia Apache 2.0 para los pesos, pero los datos de entrenamiento conservan sus propias licencias; revisar Traversaal Urdu Instruct y Tatoeba antes de uso comercial de modelos derivados.
- El contexto largo (32.768) no fue validado explícitamente tras el fine-tuning; rendimiento en secuencias largas no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedkhubaib7/lafz-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Código, informe y resultados: https://github.com/HaseebUllahButt/lafz
- Demo online (v1 y v2): https://huggingface.co/spaces/ahmedkhubaib7/lafz
- Lafz v2: https://huggingface.co/ahmedkhubaib7/lafz-v2
- Dataset Traversaal Urdu Instruct: https://huggingface.co/datasets/large-traversaal/urdu-instruct

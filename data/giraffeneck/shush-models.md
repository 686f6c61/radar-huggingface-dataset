# giraffeneck/shush-models

## Resumen

Shush es una familia de modelos pequeños especializados en la limpieza de texto dictado, desarrollada por giraffeneck para la aplicación local push-to-talk Shush. Toman la transcripción cruda de un sistema de reconocimiento de voz y devuelven el texto que el hablante realmente quería decir: eliminan muletillas, tartamudeos y falsos arranques, aplican las autocorrecciones del hablante y corrigen puntuación, mayúsculas y formato, preservando las palabras originales del hablante.

El repositorio contiene tres variantes cuantizadas en GGUF (Q4_K_M) para llama.cpp: Hum 1.1 (3,42 GB, basada en Gemma 4 E2B), Trill 1.0 (1,11 GB, basada en Qwen3 1.7B) y Hum 1.0 (3,42 GB, versión anterior de Hum sin maquetación). Hum 1.1 es la más precisa y la que Shush usa por defecto, además de aplicar maquetación a dictados largos (párrafos, saludos, despedidas y listas). Trill 1.0 es más rápida y un tercio del tamaño, adecuada para ejecución sin GPU.

La relevancia de esta familia reside en su enfoque hiperespecializado: en lugar de ser asistentes conversacionales generales, están entrenados exclusivamente para la tarea de limpieza de dictado, con licencia Apache 2.0 y despliegue local en un PC convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Gemma 4 E2B y Qwen3 1.7B) |
| Parametros totales | No disponible (no verificado; el recuento de parámetros del repo no permite inferir tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños de archivo por variante:

| Variante | Archivo | Modelo base | Tamaño | SHA-256 |
|---|---|---|---|---|
| Hum 1.1 | `g4-gemma4-e2b-Q4_K_M.gguf` | google/gemma-4-E2B-it | 3,42 GB | `dbe528295ad9c667966e5f50d40cacd3b270354edb06f370da1ec86fb9215ad9` |
| Trill 1.0 | `r3-qwen3-1.7b-Q4_K_M.gguf` | Qwen/Qwen3-1.7B | 1,11 GB | `dc50cabadd15917b7801069765ea608ef33ee92438d5aa3d170182e978b359a1` |
| Hum 1.0 | `g3-gemma4-e2b-Q4_K_M.gguf` | google/gemma-4-E2B-it | 3,42 GB | `cd50d0dd7a6ec509c76a71752974d8b909c9b3c64dc3f1d8e291656823510a1d` |

## Arquitectura y entrenamiento

Cada variante es un fine-tune LoRA de su modelo base, con rango 64, alpha 128 y dropout 0,05 en todas las capas lineales. El entrenamiento se realizó durante 2 épocas con una tasa de aprendizaje de 2e-4, tras lo cual el adaptador se fusionó en los pesos base, se convirtió a GGUF y se cuantizó a Q4_K_M con llama.cpp.

Los datos de entrenamiento son sintéticos: dictados guionizados con muletillas, falsos arranques y autocorrecciones se renderizaron a voz, se degradaron y se transcribieron con modelos de reconocimiento de voz. Cada transcripción se emparejó con el texto limpio que el hablante pretendía. Hum 1.1 se entrenó con 33.648 pares (6.142 con maquetación), Hum 1.0 con 30.061 y Trill 1.0 con 27.639.

El formato de prompt esperado es un system prompt fijo que instruye al modelo a limpiar el dictado y devolver solo el texto limpio, con la transcripción cruda como turno de usuario y decodificación greedy. Hum usa la plantilla de chat de Gemma 4 embebida en su GGUF; Trill usa ChatML con el modo de razonamiento de Qwen3 desactivado (bloque think vacío al inicio del turno del asistente).

## Capacidades

- Limpieza de texto dictado: eliminación de muletillas, tartamudeos y falsos arranques.
- Aplicación de autocorrecciones del hablante ("digo...", "no, mejor...").
- Corrección de puntuación, mayúsculas y formato.
- Maquetación de dictados largos (solo Hum 1.1): saltos de párrafo al cambiar de tema, saludo y despedida en líneas propias, y listas habladas convertidas en listas con viñetas o numeradas.
- Preservación de las palabras originales del hablante.
- No es un asistente conversacional: trata todo turno de usuario como dictado.
- No dispone de tool calling, agentes, visión ni audio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Aplicaciones de dictado local: integración directa en herramientas push-to-talk como Shush, donde el modelo recibe la transcripción del ASR y devuelve texto listo para pegar en el editor o el campo de texto activo.
- Redacción de correos y mensajes: Hum 1.1 aplica saludo y despedida en líneas propias y párrafos por cambio de tema, lo que produce correos estructurados a partir de un dictado continuo.
- Notas de reunión y listas de tareas: la conversión de listas habladas en listas con viñetas o numeradas permite generar checklists y puntos de acción sin edición manual posterior.
- Entrada de texto por voz en entornos sin GPU: Trill 1.0 (1,11 GB, 2,3 GB de VRAM pico y 1,3 s p95 en CPU para 40 palabras) es la opción para portátiles o equipos sin aceleración gráfica.
- Transcripción de notas clínicas o de campo: la eliminación de falsos arranques y la aplicación de autocorrecciones reduce el trabajo de revisión sobre dictados técnicos con correcciones sobre la marcha.
- Preprocesado de transcripciones en pipelines de ASR: el modelo puede colocarse como etapa de post-procesado entre el reconocimiento de voz y el almacenamiento o indexación, con decodificación greedy y un prompt fijo que simplifica la integración.
- Accesibilidad: personas con dificultades motoras que dictan texto largo obtienen una salida limpia y formateada sin necesidad de editar manualmente.

## Benchmarks y rendimiento

Evaluación de maquetación sobre 247 transcripciones de 62 dictados de test (155 que requieren maquetación y 92 que deben permanecer sin cambios):

| Métrica | Hum 1.1 | Hum 1.0 |
|---|---|---|
| Maquetado según lo previsto | 78,5% | 44,1% |
| Saludo en línea propia | 99,6% | 83,8% |
| Despedida en líneas propias | 98,8% | 85,4% |
| Listas | 94,7% | 83,0% |
| Párrafos | 84,6% | 72,5% |
| Dictados que deben quedar sin cambios, respetados | 84,8% | 100% |

En los conjuntos de test de limpieza sin maquetación, Hum 1.1 obtiene una puntuación similar a Hum 1.0 e inventa menos texto.

Comparativa Hum 1.0 frente a Trill 1.0:

| Métrica | Hum 1.0 | Trill 1.0 |
|---|---|---|
| Grabaciones de voz reales reservadas: frases en que gana al otro modelo | 26 | 6 |
| Conjunto de test de números: salidas incorrectas, de 181 | 20 | 13 |
| VRAM pico | 2,9 GB | 2,3 GB |
| Solo CPU, 40 palabras, p95 | 1,8 s | 1,3 s |
| Solo CPU, 150 palabras, p50 / p95 | 3,4 s / 5,2 s | 2,5 s / 3,4 s |

En GPU, Hum 1.1 tarda unos 160 ms de mediana en un dictado de 40 palabras y menos de 600 ms en p95 para 150 palabras. Hum es aproximadamente 1,65 veces más lento que Trill. Las mediciones se realizaron dentro de Shush en un único PC con Windows.

## Requisitos de hardware

- VRAM pico medida: 2,9 GB (Hum 1.0) y 2,3 GB (Trill 1.0); Hum 1.1 no tiene cifra publicada, pero comparte tamaño de archivo con Hum 1.0 (3,42 GB).
- GPU recomendadas: no disponible. El autor indica que Hum funciona mejor en GPU y que Trill es la opción para ejecución sin GPU.
- Cabe en GPU de consumo: sí, con 3-4 GB de VRAM disponibles; Trill 1.0 cabe en configuraciones de 2,5 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), cualquier runtime compatible con GGUF; la model card menciona endpoints compatibles.
- Latencia en CPU: 1,3 s p95 (Trill, 40 palabras), 1,8 s p95 (Hum, 40 palabras), 3,4 s p50 / 5,2 s p95 (Hum, 150 palabras).
- Latencia en GPU: ~160 ms de mediana (Hum 1.1, 40 palabras) y <600 ms p95 (150 palabras).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shush Hum 1.1 (Gemma 4 E2B) | No disponible | No disponible | Limpieza de dictado + maquetación | Apache 2.0 | GGUF, 3,42 GB |
| Shush Trill 1.0 (Qwen3 1.7B) | No disponible | No disponible | Limpieza de dictado | Apache 2.0 | GGUF, 1,11 GB |
| Qwen/Qwen3-1.7B (base) | 1,7B (nominal) | No disponible | Propósito general | Apache 2.0 | Safetensors, GGUF |
| google/gemma-4-E2B-it (base) | No disponible | No disponible | Propósito general | Apache 2.0 | Safetensors, GGUF |

No se dispone de datos de benchmarks frente a modelos de limpieza de dictado de terceros en la información proporcionada.

## Limitaciones y advertencias

- Hum comete más errores con números que Trill (20 salidas incorrectas de 181 frente a 13).
- Hum 1.1 a veces añade saltos de párrafo o viñetas a mensajes que no los necesitaban (84,8% de dictados sin cambios respetados, frente al 100% de Hum 1.0).
- Los dictados muy largos (más de unas 400 palabras) pueden cortarse antes de tiempo; Shush lo mitiga comparando longitud y solapamiento de palabras con la entrada y recurriendo a su limpieza basada en reglas si divergen demasiado.
- Los modelos están entrenados solo para esta tarea y tratan todo turno de usuario como dictado, por lo que no funcionan como asistentes conversacionales.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0, igual que los modelos base; son versiones modificadas de Gemma 4 E2B y Qwen3 1.7B (fine-tune, fusión y cuantización).
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/giraffeneck/shush-models
- Modelo base Gemma 4 E2B: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base Qwen3 1.7B: https://huggingface.co/Qwen/Qwen3-1.7B

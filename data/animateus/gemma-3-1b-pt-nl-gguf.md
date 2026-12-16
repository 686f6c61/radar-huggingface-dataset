# Animateus/gemma-3-1b-pt-nl-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-nl-GGUF` es una derivación comunitaria del checkpoint base `google/gemma-3-1b-pt` de Google, publicada en formato GGUF para su uso con llama.cpp. No es una versión oficial de Google: el autor ha tomado los pesos originales, los ha convertido a bf16, ha recortado el vocabulario y los ha cuantizado a Q6_K y Q5_K_M con una matriz de importancia (imatrix).

La modificación principal es la poda del vocabulario: el modelo original tiene 262.144 tokens y este conserva 56.577, seleccionados a partir de los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), más los tokens necesarios para construir el tokenizador y todos los tokens de control, byte y ASCII imprimible. El resultado es un archivo de 0,75 GB en Q6_K frente a 1,01 GB del GGUF completo equivalente, con los mismos pesos de capas y sin cambios en la arquitectura.

El modelo está pensado para sugerencias de texto en dispositivo (autocompletado) en neerlandés, uso declarado por su autor (TypeSeer). Al ser un checkpoint base, no está ajustado por instrucciones: se le debe alimentar con texto plano para continuar, no con plantillas de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, checkpoint base `google/gemma-3-1b-pt`); no se detalla en la información disponible |
| Parámetros totales | 763.072.768 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q6_K (importance-weighted) y Q5_K_M (importance-weighted); conversión previa a bf16 |
| Idiomas soportados | Neerlandés como idioma objetivo de la poda; el resto de idiomas funciona degradado (el propio autor indica que se predicen notablemente peor) |
| Licencia | Gemma Terms of Use (gemma.ai/resources/terms), con política de uso prohibido de Gemma |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversión y poda del checkpoint base `google/gemma-3-1b-pt` de Google, de aproximadamente 1.000 millones de parámetros (763.072.768 en los metadatos del Hub). La arquitectura subyacente corresponde a Gemma 3 en su variante de 1B; la model card no detalla número de capas, dimensiones ni mecanismos de atención. No hay entrenamiento adicional por parte del autor: los pesos son los originales de Google, convertidos a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recortados y cuantizados.

La innovación técnica del repositorio es la poda del vocabulario. El vocabulario original de 262.144 tokens se reduce a 56.577, y como una parte importante de los parámetros de un modelo de este tamaño es la tabla de embeddings (`token_embd`), la reducción se traduce en una disminución notable del tamaño del archivo. Se eliminan las filas correspondientes del embedding y las entradas equivalentes del tokenizador (incluidas las fusiones cuando el tokenizador las tiene), se renumeran los identificadores de token y se reasignan los identificadores de tokens especiales. La cuantización se realiza con la misma matriz de importancia que `Animateus/gemma-3-1b-pt-GGUF`, y Q5_K_M se obtiene del mismo modelo bf16 recortado con la misma imatrix.

## Capacidades

- Generación de texto por continuación: es un modelo base, pensado para completar texto plano, no para seguir instrucciones ni mantener formato de chat.
- Autocompletado y sugerencias de texto en dispositivo: el caso de uso declarado por el autor, con mediciones propias de caracteres ahorrados por posición.
- Capacidad multilingüe degradada: el vocabulario recortado conserva cobertura para neerlandés e inglés (según las mediciones del autor); otros idiomas se representan mediante tokens más cortos o bytes, con peor predicción.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras modalidades.
- No se documenta ajuste por instrucciones ni por preferencias (RLHF/DPO) en esta derivación.

## Casos de uso

- Autocompletado en dispositivos de escritorio o móviles: el modelo está optimizado para sugerir la siguiente continuación de texto en neerlandés con un consumo medido de 246 MB de pico en Q6_K (120 pulsaciones: 2,1 s, 0,4 s de CPU) y 0,75 GB de archivo, lo que lo hace viable en equipos sin GPU dedicada.
- Teclados predictivos y motores de sugerencia de palabras: la poda del vocabulario reduce el tamaño del modelo y el tiempo de carga, y las mediciones del autor muestran que la tasa de acierto de la primera palabra en neerlandés pasa de 47,9% (modelo completo) a 48,5% (recortado) en su prueba de continuación.
- Integración en aplicaciones de escritorio con llama.cpp: el formato GGUF y la compatibilidad con `llama-cli -hf` permiten incrustar el modelo en herramientas locales sin dependencias de servidores externos.
- Prototipado de pipelines de generación de texto en neerlandés: al ser un checkpoint base, sirve como punto de partida para ajuste fino o evaluación de continuaciones antes de invertir en modelos mayores.
- Evaluación comparativa de técnicas de poda de vocabulario: el repositorio publica métricas de tokens idénticos, sugerencias idénticas y caracteres ahorrados frente al GGUF completo, lo que lo convierte en un caso de estudio reproducible para investigadores que estudian compresión de embeddings.
- Uso en entornos con restricciones de memoria: con Q5_K_M (0,59 GB, un 20% menos que Q6_K) y sin pérdida declarada de caracteres ahorrados en los idiomas medidos, encaja en dispositivos con menos de 1 GB de RAM disponible para el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica mediciones propias de su prueba de continuación de texto comparando el modelo recortado con el GGUF completo:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| nl | sí | 100,0% | 92,3% | 1,81 → 1,84 | 47,9% → 48,5% |
| en | no | 53,0% | 65,0% | 2,26 → 2,15 | 55,3% → 53,6% |

Q6_K, 120 pulsaciones: modelo completo 1,9 s y 335 MB de pico; recortado 2,1 s, 0,6 s de CPU y 246 MB de pico.

Q5_K_M frente al mismo modelo completo:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| nl | sí | 100,0% | 64,1% | 1,81 → 1,82 | 47,9% → 47,2% |
| en | no | 53,0% | 51,1% | 2,26 → 2,14 | 55,3% → 52,9% |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 0,75 GB de archivo en Q6_K y 0,59 GB en Q5_K_M; el pico medido por el autor en Q6_K es de 246 MB durante 120 pulsaciones en su prueba, aunque el proceso completo de llama.cpp requiere más memoria que el pico reportado en esa medición.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU consumer con 1-2 GB de VRAM libre puede alojar el modelo; no hay datos de rendimiento en GPU publicados por el autor.
- Cabe en GPU consumer: sí, por tamaño (0,6-0,75 GB de pesos), en cualquier GPU con al menos 1 GB de VRAM; el autor reporta ejecución en CPU.
- Opciones de despliegue: llama.cpp (comando documentado `llama-cli -hf Animateus/gemma-3-1b-pt-nl-GGUF:Q5_K_M`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia de Hugging Face. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: en la prueba del autor con 120 pulsaciones, Q6_K recortado tarda 2,1 s con 0,4 s de CPU y Q5_K_M no tiene latencia reportada; no hay tokens por segundo publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-nl-GGUF` (este) | 763.072.768 | No disponible | Sin benchmarks estándar; mediciones propias de continuación en nl/en | Gemma Terms of Use | GGUF en Hugging Face |
| `Animateus/gemma-3-1b-pt-GGUF` | No disponible en la información | No disponible | Referencia de comparación del autor: 1,01 GB en Q6_K frente a 0,75 GB | Gemma Terms of Use | GGUF en Hugging Face |
| `google/gemma-3-1b-pt` | Base original de Google | No disponible en la información | No disponible en la información | Gemma Terms of Use | Pesos originales en Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint base sin ajuste por instrucciones: no responde bien a prompts con formato de chat; hay que alimentarlo con texto plano para continuación.
- La poda del vocabulario degrada el rendimiento en idiomas distintos del neerlandés: el autor reporta que en inglés solo el 53,0% de las líneas se tokenizan igual que en el modelo completo y que la tasa de primera palabra correcta baja de 55,3% a 53,6% en Q6_K.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy; el uso comercial está sujeto a dichos términos y no es una licencia permisiva tipo Apache o MIT.
- El repositorio no es una publicación oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- No hay información sobre sesgos, riesgo de alucinación, longitud de contexto ni rendimiento en tareas de razonamiento o código.
- El autor no publica resultados de benchmarks estándar, por lo que la calidad en tareas generales no está verificada más allá de sus pruebas internas de continuación de texto.
- Las mediciones de rendimiento son del propio autor (TypeSeer) y corresponden a su caso de uso concreto; no son comparables con evaluaciones independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-nl-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer (caso de uso declarado): https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy

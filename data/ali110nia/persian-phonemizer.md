# Ali110Nia/Persian-Phonemizer

## Resumen

Persian-Phonemizer v1 es un modelo de grafema a fonema (G2P) para persa desarrollado por Ali110Nia, un proyecto de código abierto bajo licencia MIT. Actúa como frontend de pronunciación para síntesis de voz y procesamiento de texto: recibe texto en persa escrito y devuelve una cadena de fonemas con vocales cortas, ezafe y lecturas coloquiales inferidas, además de pausas sugeridas. El modelo se basa en Persian ByT5 Tiny (8,26 millones de parámetros) de mehdi-hf y se ha adaptado mediante fine-tuning sobre el corpus HomoRich y datos sintéticos de voz coloquial, médica y mixta.

La relevancia práctica es directa: integrar un TTS de calidad en persa exige resolver antes la pronunciación (el persa omite vocales cortas en la escritura, y la ezafe no está marcada gráficamente). Este modelo cubre esa brecha, añade soporte para palabras en inglés incrustadas en frases persas (*code-switching*) y sugerencia de pausas, y funciona en CPU sin dependencias de servicios en la nube. Es un checkpoint específico de una única etapa y no genera audio por sí mismo.

El sistema completo incluye varios submodelos especializados (conversacional, préstamos, general) cargados de forma perezosa desde el mismo base ByT5; el archivo `model.safetensors` publicado corresponde a la red conversacional. La evaluación reportada muestra una PER (phoneme error rate) del 1,26 % en 50 prompts sintéticos de conversación y del 4,85 % en 2.063 prompts de radio de ShEMO, con líderes en el dominio de préstamos con 532/538 aciertos de destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 Tiny (transformer encoder-decoder sin tokenizador, byte-level); submodelo de pausas: GRU bidireccional |
| Parametros totales | 8.264.064 (checkpoint principal conversacional) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (ByT5, límite por longitud de secuencia; la model card recomienda frases cortas) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP16/FP32; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | fa (persa); maneja préstamos en inglés incrustados |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Persian ByT5 Tiny, un transformer encoder-decoder byte-level (sin tokenizador, opera sobre bytes UTF-8) de 8,26 millones de parámetros, versión `3f6994c82e52628fe948102a7009d281fc9aa99d`. Sobre esa base se realizaron varias etapas de fine-tuning en precisión mixta FP16 sobre una T4. La etapa conversacional utilizó por época 10.000 pares de habla coloquial, 11.000 ejemplos generales adicionales y 3.576 pares médicos, seguidos de aumento de datos informal. El especialista de préstamos se entrenó con un inventario de 269 términos y 10.000 frases generadas tras una primera etapa de 2.000 pares. Un GRU bidireccional separado se entrenó sobre 67.000 textos para aprender fronteras de puntuación y sugerir pausas.

Además del ajuste supervisado, el sistema completo aplica búsqueda por haz (beam search, dos haces en la configuración conversacional), un diccionario de consenso conservador y procesamiento léxico. Los datos de entrenamiento combinan el corpus Homorich-G2P-Persian con ejemplos sintéticos de conversación, medicina y escritura mixta (latino-persa). Para términos ingleses fuera del diccionario de préstamos se recurre a una aproximación experimental de los fonemas ingleses de CMUdict al alfabeto persa. No se reporta uso de RLHF ni DPO; el ajuste es supervisado con selección de hiperparámetros sobre un barrido de 64 combinaciones y cuatro dominios de desarrollo equiponderados.

El alfabeto de salida es sensible a mayúsculas: `A` es vocal larga, `S` es ش, `C` es چ, `Z` es ژ y `?` representa una oclusión glotal; los sufijos `-e` y `-ye` indican ezafe. Las salidas con `--pauses` o `--infer` se devuelven como segmentos JSON con `pause_ms`.

## Capacidades

- Conversión grafema a fonema de texto persa con predicción de vocales cortas, ezafe y lecturas coloquiales.
- Soporte de *code-switching*: palabras en inglés incrustadas en texto persa con modelo especializado (modo `loans` o automático).
- Sugerencia de pausas mediante heurísticas configuradas y un modelo dedicado de fronteras de puntuación.
- Fonemización de términos conocidos del dominio médico (254/257 objetivos familiares y 48/60 compuestos con contexto).
- Ejecución offline en CPU o CUDA sin dependencias de red.
- CLI (`predict.py`) y API Python (`Reader.phones`, `Reader.read`) con modos `main`, `general`, `auto` y `loans`.
- Integrable en pipelines de TTS como frontend de pronunciación; el modelo no sintetiza audio.
- Soporte para etiquetas think: no aplica (no es un modelo de razonamiento ni maneja esas etiquetas).

## Casos de uso

- **Frontend de TTS en persa**: colocar Persian-Phonemizer delante de un modelo acústico (p. ej. VITS o FastSpeech entrenado en persa) resuelve la omisión de vocales cortas y la ezafe que ningún TTS puede inferir sin G2P, con PER del 4,85 % en prompts de radio real y 1,26 % en conversación sintética.
- **Asistentes de voz coloquiales**: el modo conversacional predice lecturas informales como «می‌خوام» o «برم» (habla coloquial), adecuado para agentes de atención al cliente que reproducen respuestas en registro hablado.
- **Doblaje automático de contenido**: al procesar guiones antes de la síntesis, el sistema genera pausas sugeridas (`pause_ms`) para segmentar frases largas, útil en pipelines de doblaje con marcas de puntuación reales.
- **Normalización de nombres y palabras extranjeras**: el modo `loans` con 269 términos y aproximación de CMUdict permite locutar marcas, siglas y préstamos comunes en persa cuando la alineación es viable.
- **Accesibilidad y lectores de pantalla**: ejecución en CPU con dependencias mínimas (torch, transformers, safetensors) permite desplegar un lector en equipos sin GPU en entornos sanitarios, educativos o públicos.
- **Generación de datos de entrenamiento para TTS**: las salidas fonemizadas y etiquetadas con pausas sirven para construir datasets etiquetados de pronunciación a partir de texto escrito, acelerando el entrenamiento de modelos acústicos persas.

## Benchmarks y rendimiento

Evaluación reportada por el autor. PER = suma de distancias de edición sobre el total de símbolos de referencia tras eliminar espacios y guiones. Menor es mejor. La comparativa emplea el checkpoint de época 14 frente a la versión conversacional v1.

| Conjunto evaluado | PER época 14 | PER v1 conversacional | Acierto exacto antes → después |
|---|---:|---:|---:|
| 50 prompts sintéticos de conversación | 2,85 % | 1,26 % | 33 → 39 |
| 2.063 prompts de radio ShEMO (hablantes retenidos) | 5,27 % | 4,85 % | 571 → 613 |
| 1.000 prompts adicionales de HomoRich | 2,10 % | 2,21 % | 565 → 551 |

Otros datos reportados:

- SentenceBench (400 ítems de desarrollo): modo general 3,49 %, época 14 3,53 %, conversacional 3,58 %.
- Búsqueda entre 64 combinaciones sobre cuatro dominios: PER medio de 3,557 % a 2,213 %.
- Dominio médico histórico: 254/257 objetivos familiares y 48/60 compuestos en contexto.
- Especialista de préstamos: 532/538 objetivos con escritura latina y 476/538 frases completas correctas en patrones retenidos; para 20 términos no vistos, 4/40 aciertos antes y 20/40 después de ajuste exploratorio.
- Predictor de pausas: F1 del 48,7 % en 4.000 ejemplos retenidos de puntuación.
- Intervalo de confianza del 95 % (bootstrap aparado sobre hablantes de radio): −0,54 a −0,31 puntos porcentuales.
- No se realizó comparación contra sistemas propietarios.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB por submodelo (8,26 M de parámetros; repo total de 0,1 GB). Con múltiples submodelos cargados de forma perezosa, el consumo sigue siendo muy reducido.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; probado en T4. También válido en H100, A100, RTX 4090, RTX 3090, etc., aunque el tamaño no aprovecha hardware de gran capacidad.
- GPU de consumo: cabe en cualquier GPU consumer actual y también en CPU sola. El autor indica ejecución off-line en CPU o CUDA.
- Opciones de despliegue: `transformers` (versión 4.57.6 recomendada) más `torch` y `safetensors`; el autor recomienda `predict.py` para la búsqueda por haz y el procesamiento léxico. El repo está etiquetado como compatible con Text Generation Inference y endpoints, aunque el autor indica que el archivo `model.safetensors` es solo la red conversacional.
- Latencia y throughput: no disponible en la información proporcionada; el modelo es lo suficientemente pequeño para que la latencia esté dominada por el beam search y el procesamiento léxico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Ali110Nia/Persian-Phonemizer | 8,26 M | no disponible | MIT | Especializado en persa, *code-switching*, pausas, conversación; PER reportada 1,26 %–4,85 % |
| mehdi-hf/persian-g2p-tiny | no disponible | no disponible | MIT | Modelo base sobre el que se adapta; el autor indica que tuvo exposición a HomoRich |
| Homo-GE2PE (paper 2505.12973) | no disponible | no disponible | no disponible | Referencia academic del corpus HomoRich-G2P-Persian, no necesariamente un modelo comparable de checkpoints |
| Otros G2P genéricos (p. ej. eSpeak-ng, Carnak) | no aplica | no aplica | distinta | No disponibles en la información; no equivalen en calidad de lecturas coloquiales y de ezafe |

No hay datos en la información proporcionada sobre el rendimiento de estos alternativos, por lo que la comparación se limita a licencia, disponibilidad y origen.

## Limitaciones y advertencias

- No genera audio: es un frontend de pronunciación y requiere un modelo acústico separado para TTS.
- Los números deben escribirse en palabras; el modelo no normaliza cifras.
- Limitaciones de longitud: la model card recomienda frases cortas y dividir párrafos largos; el contexto exacto no está publicado.
- El modo de préstamos puede leer mal palabras persas ambiguas como «سرم» y «تست».
- Para nombres, siglas, préstamos y vocabulario médico fuera del diccionario se recomienda verificación con hablantes nativos; el fallback inglés es experimental.
- La calidad de las pausas inferidas es limitada (F1 del 48,7 % en puntuación) y la latencia acústica real no se ha medido.
- Los datos de conversación para evaluación son pequeños (50 prompts) y el dominio radio usa hablantes retenidos con ShEMO convertido al alfabeto del proyecto.
- Los resultados médicos (254/257 y 48/60) son insuficientes para uso clínico no supervisado.
- Sesgos: no se reportan análisis de sesgo; la cobertura se limita a persa iraní y a préstamos en inglés.
- Licencia MIT: permite uso comercial, pero conviene revisar los términos del modelo base `mehdi-hf/persian-g2p-tiny` (MIT) y de CMUdict en el pipeline de préstamos.
- El checkpoint publicado corresponde al submodelo conversacional; el sistema completo (con búsqueda por haz, diccionario y procesamiento léxico) requiere usar `predict.py`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ali110Nia/Persian-Phonemizer
- Base: https://huggingface.co/mehdi-hf/persian-g2p-tiny
- Dataset HomoRich-G2P-Persian: https://huggingface.co/datasets/MahtaFetrat/HomoRich-G2P-Persian
- Dataset SentenceBench: https://huggingface.co/datasets/MahtaFetrat/SentenceBench
- Dataset ShEMO: https://huggingface.co/datasets/tahatehrani/ShEMO
- Paper Homo-GE2PE: https://arxiv.org/abs/2505.12973
- CMUdict: https://github.com/cmusphinx/cmudict

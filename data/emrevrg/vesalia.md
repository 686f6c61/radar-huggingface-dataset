# emrevrg/Vesalia

## Resumen

Vesalia (preview) es un modelo de lenguaje especializado en educación médica desarrollado por Norovox Labs. Se construye sobre el modelo base google/gemma-4-31B-it mediante una receta de inferencia propietaria y adaptadores LoRA opcionales, con el objetivo de mejorar la fiabilidad de las respuestas en preguntas de opción múltiple de temática médica. El modelo no es una herramienta clínica: el autor declara explícitamente que carece de validación clínica y que la decisión final corresponde siempre a un profesional sanitario.

La propuesta técnica central es una "receta de inferencia" que fuerza al modelo a razonar antes de responder y, si el razonamiento agota el presupuesto de tokens sin conclusión, cierra el bloque de razonamiento y obliga a emitir una respuesta final. Sobre esta base se añaden adaptadores LoRA: uno denominado "Brief" para respuestas cortas y otro "v3" entrenado con STaR sobre las propias trazas de razonamiento correctas del modelo.

El modelo tiene 31.273.086.512 parámetros (aproximadamente 31B), se distribuye en formato safetensors con un repositorio de 65,6 GB y licencia Apache 2.0. Es relevante ahora porque demuestra que una receta de inferencia bien diseñada sobre un modelo generalista puede competir con modelos médicos abiertos dedicados, con resultados medidos en conjuntos de test bloqueados y comparaciones estadísticas formales (McNemar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 31B IT) |
| Parametros totales | 31.273.086.512 (~31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | QAT q4_0 GGUF (usado en benchmarks); FP8 (motor vLLM); no se detallan mas variantes |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF (q4_0 QAT) para llama.cpp |

## Arquitectura y entrenamiento

Vesalia parte del modelo google/gemma-4-31B-it, un transformer de aproximadamente 31B parámetros. El autor no documenta cambios en la arquitectura base; la contribución se concentra en la receta de inferencia y en adaptadores LoRA. La receta consiste en activar razonamiento previo a la respuesta y aplicar un "forced finish": si el razonamiento supera el presupuesto de tokens sin emitir una respuesta final, se cierra el bloque de razonamiento (etiquetas think) y se fuerza la emisión de una letra de respuesta.

El adaptador "Brief" se entrenó sobre el razonamiento verificado del propio modelo, comprimido en explicaciones cortas, y se aceptó solo porque mantiene la precisión y el conocimiento general dentro de una tolerancia del 1%. El adaptador "v3" (recomendado) se entrenó con STaR sobre trazas de razonamiento correctas y finalizadas de forma natural: 542 de temática médica y 908 de temática general, sin compresión, de modo que se entrena el propio modo de razonamiento. Dos rondas adicionales de autoentrenamiento sobre v3 no mejoraron el conjunto de desarrollo médico (438 → 437, 436) y fueron descartadas. No se especifican en la información disponible el número total de tokens de entrenamiento del modelo base ni la composición completa del dataset.

## Capacidades

- Razonamiento médico en preguntas de opción múltiple (MedQA, PubMedQA, MedMCQA, MedXpertQA), con modo de razonamiento activable.
- Generación de respuestas con explicación breve mediante el adaptador "Brief" (aproximadamente la mitad de tokens por respuesta).
- Modo de razonamiento con presupuesto de tokens configurable y finalización forzada.
- Autoconsistencia (self-consistency) mediante muestreo múltiple y voto por mayoría.
- Puerta de confianza (confidence gate): abstención y derivación a un clínico cuando las muestras no coinciden.
- Capacidades generales heredadas del modelo base Gemma 4 31B IT (conocimiento general medido en MMLU no médico).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Formación médica y preparación de exámenes tipo USMLE: el modelo responde preguntas de opción múltiple con razonamiento previo y alcanza un 93,5% en MedQA con la receta Vesalia, lo que lo hace adecuado como herramienta de estudio con revisión posterior por parte del estudiante.
- Evaluación comparativa de modelos médicos abiertos: la receta, el protocolo de test bloqueado y las comparaciones estadísticas (McNemar) sirven como referencia metodológica para equipos que evalúan modelos en dominios de alto riesgo.
- Triaje educativo con abstención: la confidence gate permite que el sistema responda solo cuando 5 de 5 muestras coinciden (96,1% de acierto en el test bloqueado) y derive al clínico en caso contrario, útil en aplicaciones de apoyo al estudio donde la fiabilidad es crítica.
- Generación de explicaciones breves para material docente: el adaptador "Brief" reduce los tokens por respuesta de 182 a 87 manteniendo la precisión, lo que abarata la generación de resúmenes y fichas de repaso.
- Investigación en autoentrenamiento (STaR) y destilación de razonamiento: el adaptador v3, entrenado sobre trazas propias verificadas, es un caso práctico para estudiar cómo el razonamiento auto-generado mejora o no la precisión en dominios especializados.
- Despliegue en hardware modesto para prototipos: la versión QAT q4_0 GGUF ejecutada en llama.cpp sobre 2×T4 de Kaggle demuestra que es viable probar el modelo en GPU de consumo para experimentación educativa.
- Auditoría de sesgos y calibración en IA médica: los conjuntos bloqueados y las métricas de abstención permiten estudiar la calibración del modelo antes de cualquier uso supervisado.

## Benchmarks y rendimiento

Test bloqueado de 400 preguntas MMLU médicas (semilla fija, greedy decoding, motor vLLM FP8):

| Configuracion | Aciertos / 400 |
|---|---|
| Gemma 4 31B, probabilidad de letra (sin razonamiento) | 349 |
| Gemma 4 31B con razonamiento; respuestas sin terminar contadas como error | 270 |
| Receta Vesalia: razonamiento + finalizacion forzada | 374 (93,5%) |

Comparación con modelos médicos abiertos bajo el mismo protocolo (mismo test bloqueado, mismo prompt de sistema, razonamiento activo, greedy, misma finalización forzada, mismo motor vLLM FP8; significación por McNemar pareado):

| Presupuesto de tokens | Vesalia | II-Medical-8B | Baichuan-M2-32B |
|---|---|---|---|
| 1.536 | 375 | 370 (p = .46) | 357 (p = .001) |
| 4.096 | 373 | 377 (p = .54) | 361 (p = .04) |
| 1.536, autoconsistencia (5 muestras) | 379 | 368 (IC bootstrap [+1, +22], p = .06) | 361 (p < .001) |
| 4.096, autoconsistencia (5 muestras) | 376 | 377 (p = 1.0) | no disponible |

Adaptador "Brief" (modo explicación corta, sin bloque de razonamiento):

| Metrica | Base | + Brief |
|---|---|---|
| Test bloqueado 400 | 365 | 365 |
| MMLU no médico (300, control de conocimiento general) | 250 | 247 |
| Tokens por respuesta | 182 | 87 |
| Respuestas ilegibles | 102 | 5 |

Benchmarks médicos estándar (Kaggle, noviembre de 2026, conjuntos de test públicos completos, 2×T4 con llama.cpp, Gemma 4 31B IT QAT q4_0 GGUF, probabilidad de letra, sin razonamiento, temperatura 0):

| Benchmark | Preguntas | Correctas | Precision | Referencia Meditron-70B |
|---|---|---|---|---|
| MedQA (USMLE, 4 opciones) | 1.273 | 1.035 | 81,3% | 88,3% (objetivo no alcanzado) |
| PubMedQA (etiquetado) | 1.000 | 790 | 79,0% | 78,0% |
| MedMCQA (validación) | 4.183 | 3.033 | 72,5% | 72,2% (margen estrecho) |
| MedXpertQA (Text, 10 opciones) | 2.450 | 1.006 | 41,1% | 31,8% |

Con razonamiento (receta Vesalia, presupuesto 1.536 tokens, temperatura 0):

| Benchmark | Preguntas | Correctas | Precision | Sin razonamiento | Referencia Meditron-70B |
|---|---|---|---|---|---|
| MedQA (USMLE, 4 opciones) | 1.273 | 1.190 | 93,5% | 81,3% | 88,3% |
| PubMedQA (etiquetado) | 1.000 | 805 | 80,5% | 79,0% | 78,0% |
| MedMCQA (muestra fija de 1.000 de validación) | 1.000 | 798 | 79,8% | 72,5% (conjunto completo) | 72,2% |
| MedXpertQA (Text, muestra fija de 1.000) | 952 | 453 | 47,6% | 41,1% (conjunto completo) | 31,8% |

Adaptador v3 (STaR sobre trazas de razonamiento completas):

| Configuracion | Base | + v3 | II-Medical-8B |
|---|---|---|---|
| Médico 400, 1.536 tokens, muestra única | 375 | 375–378 | 370 (p = .17) |
| Médico 400, 4.096 tokens, muestra única | 373 | 377 | 377 (empate) |
| MMLU no médico 300, modo razonamiento | 267 | 269 | no disponible |

Puerta de confianza (5 muestras):

| Regla | Desarrollo (466) | Test bloqueado (400) |
|---|---|---|
| Responder siempre (mayoría de 5) | 94,4% precisión | 94,3% precisión |
| Responder solo si coinciden 4 de 5 | 98,1% respondidas, 94,8% correctas | 98,8% respondidas, 95,4% correctas |
| Responder solo si coinciden 5 de 5 | 95,3% respondidas, 96,4% correctas | 95,0% respondidas, 96,1% correctas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 31,3B parámetros, en FP8 se requiere aproximadamente 32 GB de VRAM, y en q4_0 GGUF alrededor de 16-18 GB (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: los benchmarks se ejecutaron en 2×T4 (16 GB cada una) con llama.cpp para la versión GGUF q4_0, y en vLLM con FP8 para la receta de razonamiento.
- GPU de consumo: la versión QAT q4_0 GGUF es viable en GPU de consumo con al menos 16-24 GB de VRAM (por ejemplo, RTX 4090); no se confirma funcionamiento en GPU de 8-12 GB.
- Opciones de despliegue: vLLM (motor FP8 usado en las comparaciones), llama.cpp (usado en los benchmarks de Kaggle), y previsiblemente Ollama y TGI por compatibilidad con GGUF y safetensors, aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el motor FP8 no es determinista a nivel de bit entre lotes, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento médico (test bloqueado 400) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vesalia (preview) | ~31B | no disponible | 374-379 (93,5%-94,8%) | Apache 2.0 | Hugging Face |
| II-Medical-8B | 8B | no disponible | 368-377 según presupuesto | no disponible | Hugging Face |
| Baichuan-M2-32B | 32B | no disponible | 357-361 | no disponible | Hugging Face |
| Meditron-70B (referencia) | 70B | no disponible | 88,3% en MedQA (referencia citada) | no disponible | no disponible |

Vesalia supera a Baichuan-M2-32B en todos los ajustes con márgenes significativos y empata con II-Medical-8B en el presupuesto largo; en el presupuesto corto es el mejor de los modelos probados por el autor. Las ganancias frente a II-Medical-8B no son estadísticamente significativas.

## Limitaciones y advertencias

- No es una herramienta clínica: el autor declara explícitamente que no tiene validación clínica y que la decisión final corresponde a un profesional sanitario.
- Objetivo de precisión no alcanzado: el autor se fijó un 99% de precisión en preguntas respondidas y no lo logró (96,1% en el test bloqueado con unanimidad de 5 muestras).
- Riesgo de alucinación: no se documentan tasas de alucinación; el modelo puede emitir respuestas incorrectas con alta confianza, especialmente fuera del formato de opción múltiple.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; los benchmarks son en inglés.
- Dependencia del protocolo: los resultados dependen de la receta de inferencia (razonamiento + finalización forzada) y del motor (vLLM FP8, llama.cpp q4_0); cambios en el prompt de sistema o en el presupuesto de tokens alteran los resultados.
- Presupuesto de razonamiento insuficiente en MedXpertQA: casi todas las respuestas requirieron finalización forzada con 1.536 tokens, por lo que un presupuesto mayor podría mejorar la puntuación.
- No determinismo: el motor FP8 no es determinista entre lotes, lo que introduce variación en las mediciones (375-378 en el test bloqueado).
- Estado preview: el modelo se publica como vista previa y puede cambiar; el adaptador v3 es el recomendado, pero las rondas adicionales de autoentrenamiento fueron descartadas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma 4 puede tener términos adicionales que deben verificarse antes de un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/emrevrg/Vesalia
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

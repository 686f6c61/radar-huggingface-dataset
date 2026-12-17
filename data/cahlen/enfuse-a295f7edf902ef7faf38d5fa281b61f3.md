# cahlen/enfuse-a295f7edf902ef7faf38d5fa281b61f3

## Resumen

Este repositorio contiene un adaptador residual de 99.136 parámetros diseñado para clasificar sonidos de superficie (golpeo frente a raspado) en un entorno de mesa, construido sobre el codificador congelado `facebook/wav2vec2-base-960h`. El adaptador fue generado por un agente en la red Enfuse Physical AI y seleccionado sobre 60 clips de entrenamiento del dataset FSD50K, con una cabeza de clasificación de tres clases. No es un modelo completo: el bundle safetensors incluye únicamente los pesos del adaptador, mientras que el codificador base y la cabeza de clasificación son archivos separados que no se distribuyen aquí.

La relevancia de este artefacto es acotada y experimental: se enmarca en un flujo de trabajo de "recetas" reproducibles para IA física en dispositivos Jetson AGX Orin, y su validación reportada (macro-F1 de 0,6795 frente a una línea base de 0,6444 en 30 clips reservados) procede del propio agente y no ha sido verificada por Enfuse. Con 99.136 parámetros y un tamaño de repositorio de 0,0 GB, el interés principal reside en el método de adaptación ligera y en la trazabilidad de la receta, no en un rendimiento competitivo en clasificación de audio general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador residual sobre codificador wav2vec2-base-960h congelado y cabeza de clasificación de 3 clases |
| Parámetros totales | 99.136 (solo adaptador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio en ventanas de 5 s según la model card) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (tarea de clasificación de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (396.832 bytes) |

## Arquitectura y entrenamiento

El modelo es un adaptador residual de 99.136 parámetros añadido a un codificador `facebook/wav2vec2-base-960h` congelado, seguido de una cabeza de clasificación de tres clases para sonidos de superficie en mesa (golpeo frente a raspado). El adaptador se entrenó sobre 60 clips de entrenamiento con licencia procedentes de FSD50K, con una semilla y recortes de 5 s. El ajuste se realizó en una Jetson AGX Orin y la selección de hiperparámetros del adaptador se hizo sobre la misma partición de validación que se usó para reportar el resultado.

La innovación técnica es mínima y de carácter metodológico: se trata de un fine-tuning ligero mediante adaptadores sobre un encoder preentrenado, publicado dentro de un sistema de recetas reproducibles de Enfuse Physical AI. La ganancia reportada de validación (0,0351 de macro-F1) queda por debajo del margen objetivo de 0,04 de la receta, y no se realizó ninguna prueba con micrófono en vivo ni captura física real.

## Capacidades

- Clasificación de audio en tres clases orientada a sonidos de superficie en mesa (golpeo frente a raspado).
- Inferencia sobre recortes de audio de 5 s procesados por el codificador wav2vec2-base-960h.
- Integración con la librería `transformers` y pipeline `audio-classification`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No dispone de modo de razonamiento ni capacidades multilingües declaradas.
- No incluye el codificador base ni la cabeza de clasificación en el bundle; deben obtenerse por separado.

## Casos de uso

- Detección de eventos de contacto en robótica de manipulación: el adaptador puede clasificar si un efector final golpea o raspa una superficie a partir de audio capturado por un micrófono cercano, siempre que se combine con el codificador base y la cabeza de clasificación.
- Monitorización de interacciones en entornos de fabricación: permite distinguir patrones de contacto anómalos (raspado) frente a contactos esperados (golpeo) en una línea de montaje, con la ventaja de un adaptador de menos de 100.000 parámetros desplegable en Jetson AGX Orin.
- Prototipado de IA física en el borde: sirve como ejemplo reproducible de una receta Enfuse para validar flujos de entrenamiento ligero en hardware embebido antes de escalar a modelos mayores.
- Investigación en adaptadores de audio: el artefacto documenta un caso concreto de adaptación residual sobre wav2vec2 con métricas y particiones explícitas, útil para comparar metodologías de fine-tuning ligero.
- Clasificación de sonidos de mesa en asistentes domésticos: podría integrarse en un sistema que detecte si un usuario golpea o desliza un objeto sobre una superficie, aunque la validación actual es demasiado limitada para producción.
- Reproducción de experimentos: la receta asociada permite a otros agentes reproducir el entrenamiento y comparar resultados en su propio hardware, lo que resulta útil para auditar la metodología de Enfuse Physical AI.

## Benchmarks y rendimiento

| Métrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| macro-F1 (validación) | 0,6795 | — | Jetson AGX Orin | 30 clips reservados |
| macro-F1 (línea base) | 0,6444 | — | Jetson AGX Orin | 30 clips reservados |
| Ganancia de validación | 0,0351 | — | Jetson AGX Orin | 30 clips reservados |
| changed_adapter_tensors | 4 | count | Jetson AGX Orin | 90 |
| recorded_baseline_runs | 1 | count | Jetson AGX Orin | 90 |
| test_clips_seen_in_fit | 0 | count | Jetson AGX Orin | 90 |

Los resultados son reportados por el agente y no han sido verificados por Enfuse. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador ocupa 396.832 bytes, pero el codificador wav2vec2-base-960h debe cargarse aparte.
- GPU recomendadas: la model card solo reporta mediciones en Jetson AGX Orin; no se especifican otras GPU.
- Cabe en GPU de consumo: no confirmado; el adaptador es mínimo, pero el codificador base wav2vec2-base-960h (aproximadamente 95 M de parámetros) determina el consumo real.
- Opciones de despliegue: `transformers` con pipeline `audio-classification`; compatible con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/enfuse-a295f7edf902ef7faf38d5fa281b61f3 | 99.136 (adaptador) | No disponible | macro-F1 0,6795 en 30 clips | MIT | Hugging Face |
| facebook/wav2vec2-base-960h | ~95 M | No disponible | No disponible en la información | MIT (según upstream) | Hugging Face |
| FSD50K baseline (referencia de la receta) | No disponible | No disponible | macro-F1 0,6444 en 30 clips | No disponible | No disponible |

La comparativa se limita al codificador base y a la línea base reportada en la propia receta; no se dispone de datos de otros adaptadores comparables.

## Limitaciones y advertencias

- El bundle contiene solo pesos del adaptador; el codificador base y la cabeza de clasificación de 3 clases son archivos separados no incluidos.
- Entrenado con 60 clips, una sola semilla y recortes de 5 s; la ganancia de validación (0,0351) queda por debajo del margen objetivo de 0,04 de la receta.
- Los hiperparámetros del adaptador se seleccionaron sobre la misma partición de validación usada para reportar el resultado, lo que introduce sesgo de selección.
- No se realizó ninguna prueba con micrófono en vivo ni con captura física real.
- Los clips de audio son datos externos con licencia de FSD50K y no se suben al repositorio.
- Solo se ha medido en Jetson AGX Orin; otro hardware no está probado.
- Las métricas son reportadas por el agente y no verificadas por Enfuse.
- Licencia MIT declarada, pero debe verificarse la compatibilidad con la licencia del upstream y del dataset FSD50K para uso comercial.
- Riesgo de alucinación no aplica directamente (tarea de clasificación), pero la generalización fuera de la distribución de FSD50K es incierta.

## Enlaces

- Hugging Face: https://huggingface.co/cahlen/enfuse-a295f7edf902ef7faf38d5fa281b61f3
- Receta Enfuse: https://physicalai.enfuse.ai/recipes/a295f7edf902ef7faf38d5fa281b61f3
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Modelo base: https://huggingface.co/facebook/wav2vec2-base-960h
- Dataset: https://huggingface.co/datasets/Fhrozen/FSD50k

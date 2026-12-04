# cyttic/exp42-crnn-p0ft-k1p

## Resumen

exp42-crnn-p0ft-k1p es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) publicado por el usuario cyttic en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, especializada en la lectura de líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos. El modelo es un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, entrenado con semilla 42 sobre 12 líneas reales del corpus Pinkas.

El modelo es de tamaño muy reducido, con 5.329.926 parámetros en formato safetensors, lo que lo sitúa en la categoría de modelos ligeros desplegables en CPU o GPU de gama baja. No es un modelo de lenguaje generativo, sino un sistema de transcripción de imágenes de texto manuscrito a secuencias de caracteres, y su ámbito de aplicación está restringido al dominio histórico del corpus Pinkas.

La relevancia de este checkpoint es limitada y experimental: se publica como parte de una serie de experimentos (exp42) y sus métricas de desarrollo son modestas (CER 0.6337, WER 0.9969 sobre 3 páginas y 108 líneas), lo que indica que el ajuste fino no ha convergido a un rendimiento útil para producción. No obstante, resulta de interés para investigadores que trabajen con HWR histórico, CTC y datasets de bajo recurso como Pinkas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (orientado a escritura manuscrita hebrea del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, es decir, una pila de capas convolucionales que extraen características de la imagen de la línea de texto, seguidas de capas recurrentes que modelan la secuencia temporal y una cabeza de salida entrenada con la función de pérdida CTC (Connectionist Temporal Classification). Este diseño es el estándar en reconocimiento de texto manuscrito a nivel de línea, ya que permite alinear secuencias de longitud variable sin segmentación explícita de caracteres.

El entrenamiento consiste en un ajuste fino del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` con semilla 42, usando 12 líneas reales del corpus Pinkas procedentes de 1 página de adaptación. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). El conjunto de desarrollo consta de 3 páginas y 108 líneas, evaluadas con decodificación greedy sobre imágenes con estiramiento de contraste. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición completa del dataset ni uso de RLHF/DPO (no aplicable a este tipo de modelo).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes de documentos históricos del corpus Pinkas.
- Transcripción de secuencias de caracteres mediante decodificación greedy con CTC.
- Procesamiento de imágenes con preprocesado de estiramiento de contraste.
- Ajuste específico al dominio de escritura hebrea histórica (Pinkas), aunque el idioma no se declara explícitamente en la model card.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo de texto, por lo que no tiene capacidades de conversación, código ni matemáticas.
- No dispone de modo thinking, visión general, audio ni multimodalidad más allá de la entrada de imagen de línea de texto.

## Casos de uso

- Investigación en HWR histórico: servir como punto de partida para experimentos de ajuste fino con CTC sobre el corpus Pinkas, comparando configuraciones de preprocesado y decodificación.
- Reproducción de experimentos: al incluir results.json, dev_predictions.tsv y el log de entrenamiento, permite reproducir y auditar la run `crnn_p0ft_k1_s42` en un entorno controlado.
- Docencia y prototipado: modelo ligero (5,3 M de parámetros) adecuado para demostrar pipelines de OCR manuscrito con CTC en cursos o talleres sin requerir hardware dedicado.
- Baseline de comparación: útil como referencia de bajo rendimiento (CER 0,6337) frente a la que medir mejoras de modelos posteriores en la misma serie exp42.
- Pruebas de integración de pipelines OCR: validar el flujo de carga de safetensors, preprocesado de imagen y decodificación greedy antes de escalar a checkpoints mayores.
- Análisis de errores en transcripción histórica: estudiar los fallos sistemáticos del modelo sobre las 108 líneas de desarrollo para caracterizar dificultades del corpus Pinkas.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER (greedy, contraste estirado) | 0,6337 | 3 páginas de desarrollo, 108 líneas |
| WER (greedy, contraste estirado) | 0,9969 | 3 páginas de desarrollo, 108 líneas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de reconocimiento de escritura manuscrita.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 5,3 M de parámetros (aproximadamente 21 MB de pesos en fp32); en la práctica, la memoria vendrá dominada por el tamaño de las imágenes de entrada y el batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como GTX 1050 Ti, RTX 3050 o superiores son suficientes. También puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo actual y en la mayoría de sistemas embebidos con suficiente memoria para el framework.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un framework compatible (PyTorch, probablemente) y código de inferencia propio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (CRNN-CTC para HWR histórico sobre Pinkas) con parámetros, contexto, rendimiento, licencia y disponibilidad documentados.

## Limitaciones y advertencias

- Rendimiento muy bajo en el conjunto de desarrollo: CER 0,6337 y WER 0,9969 indican que la transcripción es prácticamente inutilizable para producción.
- Entrenado con solo 12 líneas reales de 1 página de adaptación, lo que supone un riesgo alto de sobreajuste y escasa generalización.
- Dominio muy restringido: el corpus Pinkas y el preprocesado de contraste estirado; no se garantiza su funcionamiento fuera de ese dominio.
- No se declaran idiomas soportados en la model card, por lo que el alcance lingüístico no está formalmente especificado.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o caracteres espurios, inherente a la decodificación CTC con modelos poco entrenados.
- La licencia MIT permite uso comercial, pero el rendimiento actual desaconseja cualquier despliegue en producción.
- El dataset Pinkas subyacente tiene licencia CC-BY-4.0, lo que conviene verificar para usos derivados.
- No se documentan sesgos conocidos, pero al tratarse de un corpus histórico, puede reflejar particularidades de la escritura de la época y de los escribanos representados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k1p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/record/3235204 (referencia indicada en la model card; URL exacta no verificada en la información disponible)

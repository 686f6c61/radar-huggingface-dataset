# cyttic/exp42-ctc-b4-hhdft-pinkasadapt-seed43

## Resumen

exp42-ctc-b4-hhdft-pinkasadapt-seed43 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, por sus siglas en inglés) desarrollado por el grupo cyttic. Se trata de un modelo basado en un lector CTC (Connectionist Temporal Classification) con arquitectura ViT (Vision Transformer), afinado a partir del checkpoint `cyttic/optionb-hhdonly-ctc-s42` con la semilla 43. Su propósito concreto es la transcripción de líneas de texto manuscrito del dataset Pinkas, un corpus histórico de registros manuscritos judíos.

El modelo cuenta con 87.279.756 parámetros y se distribuye en formato safetensors con licencia MIT. El entrenamiento se realizó sobre 564 líneas reales del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), correspondientes a 18 páginas adaptadas. Es un modelo de nicho, orientado a investigación en HTR histórico, y no un modelo de lenguaje generativo de propósito general.

La relevancia de este checkpoint es acotada: se trata de un experimento (exp42, run `b4_k18_s43`) dentro de una línea de trabajo sobre transcripción de manuscritos históricos. Su rendimiento en el conjunto de desarrollo es modesto (CER 0.3667, WER 0.8681), lo que lo sitúa como una iteración de investigación más que como una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabeza CTC para reconocimiento de líneas manuscritas |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a escritura manuscrita histórica del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de Vision Transformer (ViT) con una cabeza de decodificación CTC, un esquema habitual en reconocimiento de texto en imagen porque permite alinear secuencias de caracteres con la imagen sin necesidad de segmentación explícita a nivel de carácter. El checkpoint parte del modelo `cyttic/optionb-hhdonly-ctc-s42` y se afina con la semilla 43 sobre 564 líneas reales del Pinkas Dataset, distribuidas en 18 páginas adaptadas.

El conjunto de datos de afinamiento es el Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0), un corpus de registros manuscritos históricos. No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo HTR). Tampoco se documentan innovaciones técnicas adicionales más allá del esquema ViT+CTC.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de documentos históricos (transcripción línea a línea).
- Decodificación CTC greedy sobre imágenes de entrada.
- Afinamiento específico sobre el corpus Pinkas, lo que lo especializa en la paleografía de ese conjunto.
- No dispone de capacidades de generación de texto libre, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües: no documentadas; el dominio es la escritura manuscrita histórica del corpus Pinkas.
- No dispone de modo de razonamiento (thinking mode), audio ni visión de propósito general más allá del reconocimiento de texto en imagen.

## Casos de uso

- Transcripción asistida de manuscritos históricos: el modelo puede procesar imágenes de líneas de documentos del corpus Pinkas para generar transcripciones preliminares que un paleógrafo revise y corrija, reduciendo el trabajo manual de tecleado.
- Investigación en HTR histórico: sirve como checkpoint de referencia para experimentos de comparación de arquitecturas ViT+CTC sobre el Pinkas Dataset, dado que se documentan resultados de desarrollo y predicciones.
- Generación de datasets de entrenamiento aumentados: las transcripciones automáticas pueden servir como punto de partida para etiquetar nuevas páginas, con revisión humana posterior dado el CER elevado.
- Evaluación de técnicas de preprocesado (contrast stretching): el modelo se entrenó y evaluó con páginas contrast-stretched, por lo que es útil para estudiar el impacto del preprocesado de imagen en HTR.
- Reproducibilidad de experimentos: al incluir semilla, log de entrenamiento y predicciones de desarrollo, permite reproducir y auditar el run `b4_k18_s43` en entornos de investigación.
- Búsqueda y indexación de archivos históricos: integrado en un pipeline de digitalización, puede generar borradores de transcripción para motores de búsqueda sobre colecciones manuscritas, siempre con validación humana.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, contrast-stretched, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.3667 |
| WER (dev) | 0.8681 |
| Lineas de entrenamiento | 564 (18 paginas adaptadas) |
| Lineas de desarrollo | 108 (3 paginas) |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son benchmarks aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 millones de parámetros, el modelo en precisión completa (fp32) ocupa aproximadamente 0,35 GB; en fp16, unos 0,17 GB. La VRAM adicional depende del tamaño de las imágenes de entrada y del batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamaño las GPU de consumo son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con `transformers`/`safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo ViT+CTC).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, este checkpoint pertenece a la misma línea que su modelo base `cyttic/optionb-hhdonly-ctc-s42`, del que deriva por afinamiento, pero no se documentan métricas comparativas entre ambos.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b4-hhdft-pinkasadapt-seed43 | 87,3 M | no disponible | 0.3667 | MIT | Hugging Face |
| cyttic/optionb-hhdonly-ctc-s42 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento modesto: CER de 0.3667 y WER de 0.8681 en desarrollo indican que aproximadamente un tercio de los caracteres se transcriben incorrectamente; no es apto para transcripción sin revisión humana.
- Sesgo de dominio: entrenado exclusivamente sobre el corpus Pinkas, por lo que su generalización a otras colecciones manuscritas, idiomas o estilos caligráficos es muy limitada.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en zonas de imagen degradadas.
- Limitaciones de contexto e idioma: no documentadas, pero el alcance es una línea de texto por imagen en el dominio Pinkas.
- Restricciones de licencia: el modelo se distribuye con licencia MIT, lo que permite uso comercial; sin embargo, los datos de entrenamiento (Pinkas Dataset) tienen licencia CC-BY-4.0, que exige atribución.
- Caveat para producción: el tamaño reducido del conjunto de desarrollo (108 líneas) hace que las métricas tengan alta varianza; conviene validar sobre un conjunto propio antes de cualquier uso real.
- Fecha de creación futura (2026-12-01) en los metadatos de Hugging Face, lo que puede indicar un artefacto de publicación o un error de metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b4-hhdft-pinkasadapt-seed43
- Modelo base: https://huggingface.co/cyttic/optionb-hhdonly-ctc-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no se proporciona URL directa en la información disponible; referencia bibliográfica y repositorio Zenodo 2019 con licencia CC-BY-4.0.

# cyttic/exp42-ctc-b2-p3ft-k3p

## Resumen

`exp42-ctc-b2-p3ft-k3p` es un modelo de reconocimiento de texto manuscrito (lector CTC) desarrollado por el usuario `cyttic`, perteneciente a la serie experimental "Pinkas pilot" (run `b2_k3_s42`). Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k`, entrenado con semilla 42 sobre 83 líneas reales del corpus Pinkas de tres páginas de adaptación, es decir, un modelo de adaptación de dominio sobre datos manuscritos históricos.

El modelo resuelve el problema de transcripción óptica de manuscritos (HTR, Handwritten Text Recognition) mediante una cabeza Connectionist Temporal Classification (CTC) sobre una arquitectura de tipo transformer/red neuronal secuencial (la model card no detalla la columna vertebral). Con 87.279.756 parámetros y pesos en formato `safetensors` (repo de 0,3 GB), está pensado para investigación en HTR de documentos históricos en hebreo/árabe sefardí (la model card cita el dataset Pinkas de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).

Su relevancia actual es acotada pero específica: es un ejemplo de adaptación de dominio eficiente (83 líneas etiquetadas) sobre un modelo base de HTR, con métricas de desarrollo explícitas (CER 0,3571, WER 0,8800) que permiten evaluar el coste/beneficio del ajuste fino en corpus históricos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector CTC (arquitectura base no detallada en la model card) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (corpus Pinkas, manuscrito histórico) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |
| Pipeline (Hub) | no disponible |
| Tamano del repo | 0,3 GB |
| Semilla de entrenamiento | 42 (run `b2_k3_s42`) |
| Modelo base | `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k` |
| Datos de adaptacion | 83 lineas reales de Pinkas, 3 paginas |
| Paginas de desarrollo | 3 paginas, 108 lineas, contrast-stretched, greedy |
| CER (dev) | 0.3571 |
| WER (dev) | 0.8800 |
| Fecha de creacion | 2026-12-01 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo es un lector CTC, es decir, una red neuronal secuencial con una cabeza de clasificación por fotograma y una función de pérdida Connectionist Temporal Classification, que permite alinear secuencias de entrada (imágenes de líneas de texto) con transcripciones sin segmentación previa a nivel de carácter. El tamaño de 87,3 M de parámetros es coherente con un encoder de tipo transformer o red convolucional-recurrente de tamaño medio, aunque la model card no especifica la columna vertebral ni la resolución de entrada.

El entrenamiento consiste en un ajuste fino supervisado desde el checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k` (a su vez derivado de un pipeline de generación con LLM) sobre 83 líneas reales del corpus Pinkas extraídas de 3 páginas de adaptación, con semilla 42. No se documenta en la model card el uso de RLHF, DPO, aumentación de datos ni número total de tokens/pasos de entrenamiento. El repo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre documentos históricos del corpus Pinkas.
- Decodificación CTC mediante estrategia greedy, según la evaluación en desarrollo.
- Salida de transcripción a nivel de carácter, evaluable con CER (y WER a nivel de palabra).
- Adaptación de dominio a partir de un conjunto reducido de líneas etiquetadas (83 líneas en este run).
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen de línea.
- Capacidades multilingües: no disponibles; el corpus Pinkas es manuscrito histórico (hebreo/árabe sefardí según el dataset citado).

## Casos de uso

- Transcripción de registros históricos de comunidad (Pinkas): el modelo convierte imágenes de líneas manuscritas en transcripciones editables, adecuado para digitalización de archivos comunitarios judíos históricos con esfuerzo de etiquetado mínimo por página.
- Investigación en HTR de dominio bajo recurso: sirve como línea base para estudiar cuánto mejora un lector CTC base al adaptarse con decenas de líneas reales.
- Prototipado de pipelines de digitalización: integrable en un flujo de segmentación de líneas + inferencia CTC + postproceso para estimar costes de transcripción automática antes de invertir en etiquetado masivo.
- Generación de transcripciones candidatas para corrección humana asistida: con un CER de 0,3571, la salida es útil como borrador revisable por paleógrafos, no como transcripción final.
- Evaluación comparativa de estrategias de finetune (semillas, páginas, selección de datos): el run documenta semilla y conjunto exacto, lo que permite reproducir y comparar variantes experimentales.
- Detección de líneas mal transcritas: el `dev_predictions.tsv` y la métrica WER (0,8800) permiten entrenar o calibrar un sistema de triaje que marque las líneas de mayor incertidumbre para revisión humana.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER (caracteres) | 0.3571 | 3 paginas de dev, 108 lineas, contrast-stretched, greedy |
| WER (palabras) | 0.8800 | 3 paginas de dev, 108 lineas, contrast-stretched, greedy |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el único conjunto de métricas documentado es el rendimiento en desarrollo sobre 3 páginas y 108 líneas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros en FP32 el peso ocupa ~349 MB, y en BF16/FP16 ~175 MB, por lo que cabe holgadamente en cualquier GPU consumer reciente.
- GPU recomendadas: no se especifican; cualquier GPU con ≥1 GB de VRAM es suficiente para el modelo en sí (el cuello de botella es el procesamiento de imágenes, no los pesos).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (RTX 2060 o superior), e incluso en CPU para lotes pequeños.
- Opciones de despliegue: no documentadas por el autor. El formato `safetensors` es compatible con PyTorch/Transformers si la arquitectura está registrada; no hay evidencia de conversión a GGUF ni de soporte de llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b2-p3ft-k3p | 87,3 M | HTR / lectura CTC | no disponible | CC-BY-NC-SA-4.0 | Hub (0 descargas) |
| exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k | no disponible | HTR / lectura CTC | no disponible | no disponible | Checkpoint base citado por el autor |
| Modelos HTR generalistas (p. ej. Kraken, TrOCR) | no disponible | HTR | no disponible | variadas | No comparadas en la model card |

No disponible una comparativa cuantitativa con alternativas de la misma categoría: la model card no incluye referencias a modelos HTR comparables ni resultados frente a ellos.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: uso comercial prohibido y obligación de compartir bajo la misma licencia las obras derivadas. No apto para producción comercial sin acuerdo adicional.
- Conjunto de evaluación muy pequeño: 3 páginas y 108 líneas; los valores de CER y WER tienen alta varianza y no garantizan generalización a otros manuscritos o dominios.
- Rendimiento moderado: CER ~0,36 y WER ~0,88 implican que la mayoría de las palabras requieren corrección; no es un lector listo para transcripción sin supervisión humana.
- Sesgo de dominio: entrenado solo sobre el corpus Pinkas y 3 páginas de adaptación; se desconoce su comportamiento en otras escrituras, resoluciones o condiciones de escaneado.
- Procesamiento de imagen: la evaluación usa "contrast-stretched", por lo que el rendimiento fuera de ese preprocesado no está caracterizado.
- Riesgo de alucinación/inserción de tokens en CTC: posible en zonas de baja calidad de imagen o ruido; conviene aplicar umbrales de confianza por carácter.
- Idiomas e idioma de salida: no disponibles en metadatos; la model card no especifica el alfabeto de salida.
- Advertencia de uso: el modelo tiene 0 descargas y 0 likes en el Hub, sin pipeline declarado; validar la carga y el preprocesado antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k3p
- Checkpoint base citado: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k
- Dataset fuente (Rabaev, Kurar Barakat, El-Sana, The Pinkas Dataset, Zenodo 2019, CC-BY-4.0): https://zenodo.org/search?q=Pinkas%20Dataset
- Fichero de pesos: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k3p/blob/main/model.safetensors
- Resultados y predicciones: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k3p/blob/main/results.json

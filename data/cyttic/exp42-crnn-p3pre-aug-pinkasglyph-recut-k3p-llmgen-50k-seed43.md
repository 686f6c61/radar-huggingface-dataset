# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed43

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una arquitectura CRNN con salida CTC, publicado por el usuario `cyttic` en Hugging Face. Está entrenado específicamente para leer texto manuscrito del dominio Pinkas (registros comunitarios judíos históricos), no para generación de lenguaje: su tarea es transcribir imágenes de líneas de texto a cadenas de caracteres.

El modelo se ha entrenado desde cero (pretrain from scratch) con la semilla 43 sobre un conjunto sintético generado por LLM denominado `cyttic/heb-pinkasglyph-recut-k3p-llmgen-50k`, con augmentación activada durante el entrenamiento. Los pesos ocupan 5.329.926 parámetros en formato safetensors y la licencia es MIT.

Su relevancia es acotada pero concreta: documenta un punto de control experimental (piloto Pinkas, exp42, run `new_k3p_pre_s43`) con métricas publicadas en gelera greedy sobre 3 páginas de desarrollo (108 líneas): CER 0,2752 y WER 0,7720. Es un modelo de nicho para investigación en transcripción de manuscritos hebreos históricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen por línea/página; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (dominio Pinkas, presumiblemente hebreo manuscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura CRNN (red convolucional recurrente) con función de pérdida CTC para reconocimiento de texto manuscrito a nivel de línea o página. El modelo es un lector CTC entrenado desde parámetros aleatorios (pretrain from scratch), sin inicialización desde un backbone preentrenado de visión o lenguaje. La augmentación de entrenamiento está activa, implementada en el módulo `exp42_pinkas/pinkas_augment.py`.

El entrenamiento emplea el conjunto sintético `cyttic/heb-pinkasglyph-recut-k3p-llmgen-50k`, generado mediante LLM, con la semilla 43. No se documentan número total de tokens, composición del dataset, número de épocas ni uso de RLHF/DPO (no aplicables a un lector CTC). La evaluación de desarrollo se realizó sobre 3 páginas (108 líneas) con realce de contraste y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito en líneas y páginas del dominio Pinkas.
- Decodificación greedy CTC de secuencias de caracteres.
- Salida orientada a transcripción automática de manuscritos históricos.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del dominio de entrenamiento.
- No es un modelo de generación de texto ni de conversación.

## Casos de uso

- Digitalización de archivos comunitarios históricos (Pinkas): el CRNN transcribe líneas manuscritas a texto, con CER de 0,2752 sobre la muestra de desarrollo.
- Investigación en OCR de manuscritos hebreos: sirve como punto de control experimental (seed 43) reproducible frente a otras semillas y configuraciones del piloto exp42.
- Generación de etiquetas sintéticas: combinado con `heb-pinkasglyph-recut-k3p-llmgen-50k` permite experimentar con augmentación sobre datos generados por LLM.
- Evaluación comparativa de arquitecturas CRNN-CTC: su tamaño reducido (≈5,3 M de parámetros) permite entrenar y validar variantes en GPU de gama media.
- Procesamiento por lotes en pipelines de OCR: al decodificar con CTC greedy, es fácilmente integrable en flujos offline de transcripción con realce de contraste previo de imagen.
- Docencia y reproducción de experimentos: al publicarse pesos, `results.json`, predicciones de desarrollo y log de entrenamiento, permite auditar y reproducir la línea base.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER (greedy, contraste realzado) | 0,2752 | Dev: 3 páginas, 108 líneas |
| WER (greedy, contraste realzado) | 0,7720 | Dev: 3 páginas, 108 líneas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, por tratarse de un modelo de OCR fuera de ese ámbito.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; con 5.329.926 parámetros en FP32, los pesos ocupan aproximadamente 21 MB, lo que permite inferencia en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se documentan. Cualquier GPU consumer (p. ej. RTX 3060 o superior) es sobrada para el tamaño de parámetros; para entrenamiento, una GPU de gama media es suficiente.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo.
- Opciones de despliegue: se distribuye en safetensors; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI. Sería necesario portar la definición CRNN-CTC del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed43 | 5.329.926 | OCR manuscrito (Pinkas, CTC) | MIT | Hugging Face |
| Otros runs del piloto exp42 (seed variantes) | no disponible | OCR manuscrito (Pinkas, CTC) | no disponible | no disponible |
| Modelos CRNN-CTC genéricos para HTR | no disponible | HTR manuscrito | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada; esta tabla es ilustrativa y debe completarse con experimentos propios.

## Limitaciones y advertencias

- Métricas altas de error: CER 0,2752 y WER 0,7720 sobre la muestra de desarrollo implican una transcripción lejos de ser utilizable sin corrección humana.
- Muestra de evaluación muy pequeña: solo 3 páginas y 108 líneas, con realce de contraste aplicado previamente; el rendimiento fuera de ese preprocesado es desconocido.
- Dominio de nicho: entrenado sobre el dominio Pinkas y datos sintéticos generados por LLM; el rendimiento fuera de esa distribución probablemente se degrada.
- Riesgo de alucinación/sustituciones: al ser un modelo CTC, puede emitir caracteres plausibles incorrectos; no hay mecanismo de confianza documentado.
- Idiomas no documentados explícitamente en metadatos; se presume hebreo manuscrito por el dataset, pero no se confirma.
- Licencia MIT: permisiva para uso comercial, pero sin garantías; además el dataset base de Pinkas (Zenodo 2019, Rabaev et al.) tiene licencia CC-BY-4.0, lo que puede imponer condiciones de atribución al uso derivado.
- Repo de tamaño 0,0 GB según el Hub, aunque contiene safetensors, `results.json`, dev_predictions.tsv y log; verificar la descarga completa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed43
- Dataset citado (sintético): cyttic/heb-pinkasglyph-recut-k3p-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): no disponible el enlace directo en la información proporcionada
- Otros (paper, blog, repo, demo): no disponibles

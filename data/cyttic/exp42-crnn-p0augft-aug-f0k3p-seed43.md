# cyttic/exp42-crnn-p0augft-aug-f0k3p-seed43

## Resumen

`cyttic/exp42-crnn-p0augft-aug-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) para texto manuscrito hebreo histórico, concretamente para las líneas del dataset Pinkas. Lo desarrolla el usuario `cyttic` dentro de la experimentación denominada exp42, y corresponde a la ejecución `crnn_f0k3p_p0augft_aug_s43`, un fine-tuning de la arquitectura CRNN (red convolucional recurrente) con decodificación CTC a partir del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 43.

El modelo se entrenó específicamente sobre 108 líneas reales de Pinkas extraídas de tres páginas de adaptación, con aumento de datos activado (rotación, plegado A1 en el fold 0) y con seis páginas retenidas como conjunto de evaluación: Pinkas Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. Sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy) reporta un CER de 0,1589 y un WER de 0,5006.

La relevancia de esta ficha es acotada: no es un modelo generativo de propósito general, sino un experimento de OCR histórico de tamaño pequeño (5,33 millones de parámetros) y licencia no comercial, útil como referencia para tareas de lectura de manuscritos hebreos y para investigar el efecto del aumento de datos y de las páginas de adaptación sobre el rendimiento de un lector CRNN-CTC.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabecera CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantización | No disponible; pesos en precisión completa (`safetensors`) |
| Idiomas soportados | No disponible a nivel de metadatos; entrenado sobre texto manuscrito hebreo histórico (Pinkas) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | `safetensors` (repo con `model.safetensors`, `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un lector CRNN-CTC: una pila de capas convolucionales extrae características visuales de la imagen de la línea manuscrita y una red recurrente modela la secuencia, con una capa de salida CTC para alinear los caracteres sin segmentación explícita. El checkpoint parte de un modelo base (`exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se ajusta con 108 líneas reales de Pinkas procedentes de tres páginas de adaptación, con semilla 43.

El entrenamiento utilizó aumento de datos (`exp42_pinkas/pinkas_augment.py`) con rotación y plegado A1 en el fold 0. La evaluación se realizó sobre páginas retenidas (Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1) con imágenes con estiramiento de contraste y decodificación greedy. No hay información disponible sobre el número total de tokens o de imágenes de entrenamiento del modelo base, ni sobre técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Reconocimiento de texto manuscrito hebreo en líneas procedentes del corpus Pinkas (documentos históricos).
- Transcripción de imágenes de línea a secuencia de caracteres mediante decodificación CTC (modo greedy en la evaluación reportada).
- Entrenamiento con aumento de datos para robustez frente a rotaciones y transformaciones geométricas.
- Adaptación a dominio específico mediante fine-tuning sobre pocas páginas del corpus objetivo (108 líneas).
- No dispone de tool calling, agentes, multimodalidad general ni capacidades generativas.
- Multilingüismo: no documentado en los metadatos; el dominio de entrenamiento es hebreo histórico.

## Casos de uso

- Digitalización de registros históricos judíos (Pinkas): el modelo puede transcribir líneas manuscritas en hebreo de páginas escaneadas, reduciendo el trabajo manual de etiquetado en proyectos de preservación documental.
- Extracción de líneas para indexación de archivos: integrado en un pipeline de segmentación de líneas + OCR, permite generar texto buscable a partir de manuscritos digitalizados con un modelo de 5,3 M de parámetros que se ejecuta en hardware modesto.
- Investigación en OCR histórico: sirve como punto de partida (checkpoint de fine-tuning) para experimentar con aumento de datos y adaptación de dominio en corpus similares.
- Evaluación comparativa de arquitecturas CTC: al incluir `results.json` y `dev_predictions.tsv`, permite reproducir métricas (CER 0,1589 / WER 0,5006) y comparar variantes del experimento exp42.
- Análisis filológico asistido: los investigadores pueden obtener transcripciones preliminares de páginas concretas y corregirlas manualmente, acelerando la lectura de documentos de difícil acceso.
- Prototipado educativo: el tamaño reducido y el formato `safetensors` facilitan su uso en entornos de laboratorio con GPU de gama media o incluso CPU para inferencia puntual.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas del conjunto de desarrollo del propio autor (3 páginas, 108 líneas, contraste estirado y decodificación greedy):

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1589 | Dev (3 páginas, 108 líneas) |
| WER | 0,5006 | Dev (3 páginas, 108 líneas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,33 millones de parámetros, los pesos en `float32` ocupan en torno a 21 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifica ninguna; cualquier GPU con soporte de PyTorch (por ejemplo, RTX 3060/4090) es más que suficiente. Para lotes grandes de imágenes, una GPU de gama media acelera el procesado.
- Cabe en GPU consumer: sí, en cualquier GPU moderna; también en CPU para volúmenes pequeños.
- Opciones de despliegue: no se documentan oficialmente; al ser un modelo PyTorch en `safetensors`, puede cargarse con la librería de inferencia del autor (no incluida en el repo) o exportarse a ONNX/TorchScript. No hay conversión GGUF ni integración con Ollama/vLLM/TGI documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia estructural, este checkpoint es un fine-tuning de `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, por lo que la comparación natural es con ese modelo base y con otras variantes del experimento exp42 (distintas semillas y configuraciones de aumento), cuyos datos no están disponibles en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0augft-aug-f0k3p-seed43 | 5.329.926 | No aplica | CER 0,1589 / WER 0,5006 (dev propio) | CC BY-NC-SA 4.0 | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| Otros modelos CRNN-CTC para manuscritos | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas. No es apta para productos comerciales sin autorización.
- Entrenado sobre un corpus muy específico (Pinkas, hebreo histórico manuscrito): el rendimiento fuera de ese dominio no está documentado y previsiblemente se degradará.
- Conjunto de evaluación muy pequeño (3 páginas, 108 líneas) y sin estiramiento de contraste estándar: las métricas (CER 0,1589, WER 0,5006) tienen alta varianza y no deben generalizarse.
- El WER superior a 0,5 indica que una de cada dos palabras se reconoce con algún error en el conjunto de desarrollo, con el impacto que ello tiene en aplicaciones de transcripción automática.
- Riesgo de alucinación: al ser un sistema CTC, el riesgo no es de texto inventado como en los LLM, sino de sustituciones, omisiones e inserciones de caracteres; requiere revisión humana en producción.
- No hay información sobre sesgos, composición de datos del modelo base ni sobre idiomas adicionales.
- El repositorio indica un tamaño de 0,0 GB y no se documenta el código de inferencia; el usuario debe aportar su propio pipeline de carga y preprocesado compatible con el entrenamiento.
- Los datos Pinkas proceden de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo 2019, CC-BY-4.0), con condiciones de atribución que deben respetarse al redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f0k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo, 2019), citado en la model card: doi 10.5281/zenodo. (identificador completo no disponible en la información proporcionada)
- Repositorio de aumento de datos referenciado en la model card: `exp42_pinkas/pinkas_augment.py` (ubicación pública no disponible)
- Archivos incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento (accesibles desde la página del modelo)

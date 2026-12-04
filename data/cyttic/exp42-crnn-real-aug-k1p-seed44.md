# cyttic/exp42-crnn-real-aug-k1p-seed44

## Resumen

exp42-crnn-real-aug-k1p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por el usuario cyttic dentro de un proyecto experimental denominado "Pinkas pilot (exp42)". Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC, entrenada para leer líneas de texto manuscrito en hebreo histórico procedente del *Pinkas Dataset*, un corpus de registros comunitarios judíos publicados en Zenodo en 2019.

El modelo no es un modelo de lenguaje generativo ni un transformer: es un lector de líneas especializado, con 5.329.926 parámetros totales (aproximadamente 5,3 millones), diseñado para transcribir imágenes de líneas manuscritas a secuencia de caracteres. Se ha entrenado desde cero (fine-tuning from scratch) con la semilla 44 y con aumento de datos activado en tiempo de entrenamiento, sobre un conjunto muy reducido de 12 líneas reales de una página de adaptación.

Su relevancia es acotada y de carácter experimental: los resultados publicados en la model card muestran un CER de 0,7085 y un WER de 1,0358 sobre 3 páginas de desarrollo (108 líneas), lo que indica un rendimiento todavía muy limitado para uso en producción. Es un artefacto de investigación reproducible (semilla fija, log de entrenamiento y predicciones de desarrollo incluidos) más que un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo histórico del Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de texto: capas convolucionales para extraer rasgos visuales de la imagen de la línea, seguidas de capas recurrentes que modelan la secuencia horizontal, y una capa de salida con pérdida CTC (Connectionist Temporal Classification) para alinear la secuencia de caracteres sin segmentación explícita. El modelo se ha entrenado desde cero (no es un fine-tuning de un checkpoint previo), con semilla 44 y con aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`.

El conjunto de entrenamiento es extremadamente reducido: 12 líneas reales de una única página de adaptación del Pinkas Dataset. La evaluación se realizó sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER 0,7085 y WER 1,0358. No se documenta en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF/DPO (no procede en un modelo CTC de OCR). El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento para reproducibilidad.

## Capacidades

- Reconocimiento de líneas de texto manuscrito (OCR/HWR) sobre imágenes de líneas segmentadas.
- Transcripción a secuencia de caracteres mediante decodificación CTC greedy.
- Entrenado específicamente sobre manuscrito hebreo histórico del Pinkas Dataset (registros comunitarios).
- Aumento de datos en tiempo de entrenamiento para robustez frente a variaciones de contraste y trazo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingüe ni generativo: no produce texto libre, solo transcripciones de líneas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR de líneas.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede integrarse en un pipeline de transcripción de líneas manuscritas del Pinkas Dataset, aunque su CER de 0,7085 exige revisión humana posterior en la mayoría de líneas.
- Investigación en OCR histórico: sirve como punto de partida reproducible (semilla fija, log y predicciones incluidas) para experimentar con aumento de datos y arquitecturas CRNN en corpus manuscritos de bajo recurso.
- Generación de datos sintéticos o aumentados: el script de aumento incluido en el proyecto permite estudiar su impacto en el entrenamiento de lectores CTC desde cero.
- Prototipado de pipelines de transcripción: útil para validar la infraestructura de segmentación de líneas, decodificación CTC y evaluación CER/WER antes de escalar a modelos mayores.
- Benchmark de referencia para modelos CRNN pequeños (5,3 M de parámetros): permite comparar arquitecturas ligeras en tareas de manuscrito histórico con recursos limitados.
- Docencia y experimentación: por su tamaño reducido y licencia MIT, es adecuado para prácticas de OCR, CTC y evaluación de métricas de transcripción en entornos académicos.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los de evaluación sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,7085 |
| WER (Word Error Rate) | 1,0358 |
| Conjunto de evaluacion | 3 paginas de desarrollo, 108 lineas |
| Decodificacion | Greedy CTC |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM y no aplica a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 5,3 M de parámetros en safetensors, el checkpoint ocupa unos 21 MB en fp32 (0,0 GB según el tamaño del repo).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; también funciona en CPU sin problema.
- Cabe holgadamente en cualquier GPU consumer e incluso en Raspberry Pi o entornos embebidos.
- Opciones de despliegue: inferencia directa con PyTorch (carga de safetensors); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por línea en CPU/GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos CRNN de OCR histórico ni con alternativas de la misma categoría (por ejemplo, lectores CTC sobre Pinkas Dataset), por lo que no es posible establecer una comparativa rigurosa con datos verificables.

## Limitaciones y advertencias

- Rendimiento muy limitado: CER de 0,7085 y WER de 1,0358 sobre el conjunto de desarrollo indican que más de dos tercios de los caracteres se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Entrenamiento con solo 12 líneas reales: riesgo elevado de sobreajuste y escasa generalización a otras páginas, manuscritos o dominios.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un corpus histórico concreto (Pinkas Dataset), puede heredar sesgos de estilo, caligrafía y época de ese corpus.
- Riesgo de alucinación: en un modelo CTC no aplica en el sentido generativo, pero sí puede producir secuencias de caracteres plausibles pero incorrectas en zonas ambiguas.
- Limitaciones de contexto e idioma: no es un modelo de contexto textual; está especializado en líneas segmentadas de manuscrito hebreo histórico y no se documentan otros idiomas.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificación; el dataset Pinkas es CC-BY-4.0 y requiere atribución a Rabaev, Kurar Barakat y El-Sana (Zenodo 2019).
- Caveat para producción: el modelo es un artefacto experimental (exp42, seed 44) sin pipeline declarado en Hugging Face ni descargas ni likes; debe validarse exhaustivamente antes de cualquier uso real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k1p-seed44
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): https://zenodo.org/record/3231723 (referencia citada en la model card como *The Pinkas Dataset*, Rabaev, Kurar Barakat, El-Sana)
- Repositorio del proyecto exp42_pinkas: no disponible como enlace público en la información proporcionada.

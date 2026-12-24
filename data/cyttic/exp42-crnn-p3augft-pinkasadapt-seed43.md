# cyttic/exp42-crnn-p3augft-pinkasadapt-seed43

## Resumen

`cyttic/exp42-crnn-p3augft-pinkasadapt-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/OCR de línea) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic`. Forma parte del proyecto experimental «exp42» y corresponde a la ejecución `crnn_p3augft_s43`, un ajuste fino (fine-tuning) del modelo previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` con semilla 43 sobre 564 líneas reales de 18 páginas de adaptación del corpus Pinkas.

El modelo resuelve la transcripción automática de líneas de texto manuscrito histórico del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), un corpus de manuscritos hebreos de tipo pinkas (registros comunitarios). Con 5.329.926 parámetros en pesos completos, es un modelo compacto orientado a inferencia ligera, no a generación de lenguaje general. Su relevancia actual radica en su carácter de experimento reproducible y trazable: incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, con métricas explícitas de CER y WER sobre tres páginas de desarrollo.

No es un modelo de propósito general: no tiene pipeline declarado en el Hub, no declara idiomas soportados y su licencia CC-BY-NC-SA-4.0 restringe el uso comercial. Debe evaluarse como un checkpoint de investigación en OCR histórico, no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de OCR de línea, no de contexto textual) |
| Tipos de cuantización | No disponible (solo pesos safetensors sin cuantizar publicados) |
| Idiomas soportados | No disponibles (datos de entrenamiento en hebreo histórico del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |
| Pipeline declarado | No disponible |
| Descargas / likes | 0 / 0 |
| Tamaño del repo | 0.0 GB |
| Fecha de creación | 2026-12-03 |
| Última actualización | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imagen: capas convolucionales que extraen características visuales de la línea de imagen, una componente recurrente que modela la secuencia y una cabeza CTC que alinea secuencias de caracteres sin segmentación previa. No es un transformer ni un modelo de lenguaje; su entrada es una imagen de línea de texto y su salida es la transcripción.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` y aplica fine-tuning con semilla 43 sobre 564 líneas reales extraídas de 18 páginas de adaptación del corpus Pinkas. La model card indica explícitamente que la aumentación de datos en tiempo de entrenamiento está desactivada («Train-time augmentation: off»). No se documentan en la información disponible el número total de tokens, la composición detallada del dataset, ni si se empleó RLHF o DPO (no tendría sentido en OCR). La validación se realiza sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de línea (OCR de línea, salida de secuencia de caracteres).
- Decodificación CTC greedy para obtener la transcripción final.
- Fine-tuning específico sobre el dominio Pinkas (manuscritos hebreos comunitarios).
- Capacidad de adaptación a páginas concretas mediante ajuste con líneas reales.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No hay capacidades multilingües declaradas.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni generación de texto libre.

## Casos de uso

- Digitalización de archivos comunitarios históricos: el modelo transcribe líneas de manuscritos tipo pinkas del corpus Pinkas, permitiendo convertir imágenes de registro en texto indexable para investigaciones genealógicas e históricas.
- Investigación en OCR de escritura histórica hebrea: sirve como punto de partida reproducible (semilla 43, métricas y predicciones publicadas) para comparar experimentos de fine-tuning sobre el mismo dominio.
- Evaluación de arquitecturas CRNN+CTC: al ser un modelo de 5,3 millones de parámetros con resultados de CER/WER documentados, es útil como línea base ligera frente a enfoques basados en transformers.
- Prototipado de pipelines de transcripción: integrable en flujos que segmentan páginas en líneas y aplican el lector CRNN línea a línea, con umbrales de confianza derivados de la salida CTC.
- Estudio de técnicas de adaptación de dominio: el checkpoint documenta un ajuste con 564 líneas reales y aumentación desactivada, lo que permite analizar el efecto del fine-tuning frente al modelo base `p3pre-aug-pinkasglyph-llmgen-50k`.
- Reproducción académica de resultados: los ficheros `results.json`, `dev_predictions.tsv` y el log de entrenamiento permiten replicar y auditar las métricas reportadas sobre las 108 líneas de desarrollo.
- Análisis de errores en transcripción: `dev_predictions.tsv` facilita la inspección cualitativa de errores de caracteres y palabras para guiar mejoras en preprocesado o aumentación.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0.1097 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0.3744 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a un modelo de OCR de línea.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de decenas de megabytes en fp32 (5,33 M de parámetros ≈ 21 MB de pesos), más el coste de activaciones de las capas convolucionales y recurrentes; no disponible un dato medido.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna es sobrada.
- Cabe en GPU consumer: sí; el modelo es lo bastante pequeño para ejecutarse en CPU o en GPUs de gama baja.
- Opciones de despliegue: no se documentan frameworks específicos (vLLM, llama.cpp, Ollama o TGI no aplican a un CRNN). El despliegue requeriría cargar `model.safetensors` con el código de inferencia del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-pinkasadapt-seed43` | CRNN + CTC | 5,33 M | No aplica | CER 0.1097 / WER 0.3744 en dev (108 líneas) | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` (modelo base) | CRNN + CTC | No disponible | No aplica | No disponible (checkpoint base del fine-tuning) | No disponible | Hugging Face |
| Otros modelos de OCR histórico de línea | No disponible | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de modelos comparables documentados en la información proporcionada; los datos de esta tabla deben tratarse como no verificados salvo el propio checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado sobre un subconjunto reducido del corpus Pinkas (18 páginas, 564 líneas), lo que puede sesgar su rendimiento hacia ese estilo de escritura y esas páginas concretas.
- Riesgo de error de transcripción: CER de 0,1097 y WER de 0,3744 sobre desarrollo indican un 10,97 % de caracteres erróneos y un 37,44 % de palabras erróneas; el WER elevado es relevante para cualquier uso que requiera precisión a nivel de palabra.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados; el dominio es el hebreo histórico de los pinkas y el modelo no está pensado para otros scripts o idiomas.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir igual; cualquier integración en producto comercial no está permitida sin autorización.
- Caveat de producción: no hay pipeline declarado, ni código de inferencia documentado en el repositorio del Hub, ni pruebas de robustez ante variaciones de escaneo; los resultados se obtuvieron con contraste estirado y decodificación greedy, por lo que los valores pueden degradarse con otro preprocesado.
- Recomendación de uso: tratarlo como checkpoint de investigación; validar sobre un conjunto independiente antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-pinkasadapt-seed43
- Modelo base del fine-tuning: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset Pinkas (referencia citada en la model card): Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, publicado bajo CC-BY-4.0 (no se proporciona URL directa en la información disponible).

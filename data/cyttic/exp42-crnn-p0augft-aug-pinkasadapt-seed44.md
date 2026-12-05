# cyttic/exp42-crnn-p0augft-aug-pinkasadapt-seed44

## Resumen

exp42-crnn-p0augft-aug-pinkasadapt-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC. Lo desarrolla el equipo cyttic dentro de una experimentación interna (exp42) orientada a la lectura de manuscritos históricos en hebreo, concretamente del corpus Pinkas (registros comunitarios judíos de la Edad Moderna). El modelo no es un LLM generativo: es un lector de líneas de texto que recibe una imagen y devuelve una secuencia de caracteres.

Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, entrenado sobre 564 líneas reales del Pinkas procedentes de 18 páginas de adaptación, con aumento de datos activado durante el entrenamiento. La semilla utilizada es la 44. El resultado en el conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) es de CER 0,1011 y WER 0,3423.

Su relevancia es acotada y de nicho: demuestra una adaptación de dominio sobre un corpus histórico concreto, con licencia MIT y pesos en safetensors. No es un modelo de propósito general ni compite con los OCR comerciales; es una pieza de investigación reproducible dentro de la serie exp42.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no secuencial de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico CRNN: un extractor convolucional que procesa la imagen de la línea de texto, seguido de una capa recurrente que modela la secuencia temporal y una cabeza de salida entrenada con pérdida CTC para alinear caracteres sin segmentación previa. Es la arquitectura estándar para OCR de líneas manuscritas cuando no se dispone de anotaciones a nivel de carácter.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ajusta con 564 líneas reales del Pinkas repartidas en 18 páginas de adaptación. Se activa aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`. La semilla es la 44. El corpus Pinkas proviene del dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas del corpus Pinkas (hebreo histórico).
- Decodificación CTC greedy sobre la salida de la CRNN.
- Adaptación a dominio específico mediante finetune sobre 18 páginas del corpus.
- Robusta frente a variaciones de contraste (el conjunto de desarrollo se evaluó con contraste estirado).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingüe de propósito general.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR.

## Casos de uso

- Digitalización de registros comunitarios históricos: el modelo transcribe líneas manuscritas del corpus Pinkas, lo que permite indexar y buscar contenido en archivos judíos de la Edad Moderna con un CER en torno al 10 %.
- Investigación en humanidades digitales: sirve como línea base reproducible (semilla 44, aumento activado) para comparar estrategias de adaptación de dominio en OCR histórico.
- Pipeline de transcripción asistida: las predicciones (`dev_predictions.tsv`) pueden usarse como propuesta inicial que un paleógrafo revisa y corrige, reduciendo el trabajo manual.
- Evaluación de aumento de datos: al estar entrenado con `pinkas_augment.py`, permite medir el impacto del aumento en el CER/WER frente a variantes sin aumento.
- Extracción de entidades en archivos: una vez transcritas las líneas, se pueden aplicar pasos posteriores de NER sobre los textos para identificar nombres, fechas y lugares.
- Reproducción experimental: el repo incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita replicar el experimento y auditar los resultados.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1011 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,3423 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32).
- GPU recomendadas: cualquier GPU moderna; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. También es viable en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales e incluso en sistemas embebidos.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere el código de inferencia del proyecto exp42; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a transformers generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos por línea en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0augft-aug-pinkasadapt-seed44 | CRNN + CTC | 5,3 M | no aplica | MIT | Hugging Face |
| Tesseract (LSTM) | LSTM + CTC | no disponible | no aplica | Apache 2.0 | Código abierto |
| Kraken (modelos históricos) | CRNN | variable por modelo | no aplica | Apache 2.0 | Código abierto |
| TrOCR (base/large) | Transformer encoder-decoder | 334 M / 558 M | 512 tokens | MIT | Hugging Face |

No se dispone de resultados comparativos directos sobre el corpus Pinkas para estos modelos en la información proporcionada, por lo que la comparación numérica de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente sobre el corpus Pinkas (hebreo histórico manuscrito); su rendimiento fuera de ese dominio será previsiblemente muy inferior.
- Riesgo de alucinación: en OCR, el equivalente es la sustitución o invención de caracteres; con CER 0,1011 y WER 0,3423 en dev, la tasa de error por palabra es alta y requiere revisión humana en producción.
- Limitaciones de contexto o idioma: no es un modelo multilingüe ni de propósito general; no se documentan idiomas soportados más allá del corpus de entrenamiento.
- Restricciones de licencia: los pesos son MIT, pero el corpus Pinkas subyacente es CC-BY-4.0, lo que exige atribución en usos derivados del dataset.
- Caveats para producción: el conjunto de desarrollo es pequeño (108 líneas) y con contraste estirado, por lo que las métricas pueden no generalizar a otras condiciones de digitalización; no hay validación externa publicada.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y el repositorio ocupa 0,0 GB, lo que sugiere un artefacto de investigación más que un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-pinkasadapt-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada
- Script de aumento `exp42_pinkas/pinkas_augment.py`: incluido en el proyecto del autor, sin URL pública en la información disponible

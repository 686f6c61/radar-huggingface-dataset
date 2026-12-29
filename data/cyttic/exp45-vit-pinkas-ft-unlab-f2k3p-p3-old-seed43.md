# cyttic/exp45-vit-pinkas-ft-unlab-f2k3p-p3-old-seed43

## Resumen

El modelo `cyttic/exp45-vit-pinkas-ft-unlab-f2k3p-p3-old-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en un Vision Transformer (ViT) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de la serie experimental `exp45` sobre el corpus histórico Pinkas. Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp45-vit-pinkas-pre-unlab-f2k3p-p3` con semilla 43, entrenado sobre 83 líneas reales del dataset Pinkas procedentes de 3 páginas del conjunto de adaptación.

El modelo resuelve la transcripción de texto manuscrito histórico en hebreo (manuscritos Pinkas, registros comunitarios judíos) mediante un lector ViT + CTC. Con 88,5 millones de parámetros y un repositorio de 0,4 GB, es un modelo pequeño y especializado, pensado para investigación en reconocimiento de escritura histórica más que para uso generalista.

Su relevancia radica en que documenta un experimento reproducible de adaptación de dominio con aumento de datos (rotación, fold 2) y evaluación sobre páginas retenidas, lo que lo hace útil como referencia metodológica en HTR (handwritten text recognition) de manuscritos históricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de texto manuscrito |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos Pinkas en hebreo según la fuente del dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer con decodificación CTC (Connectionist Temporal Classification), un esquema habitual en HTR que permite alinear secuencias de caracteres sin segmentación previa a nivel de carácter. El checkpoint es un finetune del modelo `cyttic/exp45-vit-pinkas-pre-unlab-f2k3p-p3` con semilla 43, entrenado sobre 83 líneas reales de 3 páginas de adaptación del corpus Pinkas.

El entrenamiento incluyó aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) con rotación A1, fold 2. Las páginas retenidas para evaluación fueron `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito (HTR/OCR) sobre imágenes de páginas de manuscritos históricos del corpus Pinkas.
- Transcripción a nivel de línea mediante decodificación CTC codiciosa (greedy) durante la evaluación.
- Procesamiento de páginas con contraste estirado (contrast-stretched) según la configuración de evaluación reportada.
- Capacidad multilingüe: no disponible; el modelo está especializado en el dominio Pinkas.
- Tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplicable.
- Modo thinking, visión general, audio: no disponible.

## Casos de uso

- Digitalización de archivos comunitarios históricos: el modelo puede transcribir líneas de manuscritos Pinkas para proyectos de preservación digital, aprovechando su entrenamiento específico sobre este corpus.
- Investigación en HTR histórico: sirve como punto de partida (finetune) para experimentos de adaptación de dominio con pocas páginas etiquetadas, dado que se entrenó con solo 83 líneas reales.
- Evaluación reproducible de aumentos de datos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y comparar la contribución del aumento por rotación.
- Benchmark de referencia para modelos ViT-CTC en manuscritos hebreos: con CER 0,1757 y WER 0,5622 en el conjunto de desarrollo, puede usarse como línea base en comparativas de HTR.
- Preprocesado para pipelines de búsqueda documental: las transcripciones generadas pueden alimentar índices de texto para búsqueda sobre archivos históricos.
- Docencia y formación en visión por computador: modelo pequeño (88,5 M de parámetros, 0,4 GB) adecuado para demostrar pipelines ViT + CTC en entornos con recursos limitados.
- Análisis de calidad de digitalización: comparar las predicciones del modelo con transcripciones humanas para detectar páginas mal escaneadas o con bajo contraste.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1757 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |
| WER | 0,5622 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 88,5 M de parámetros en safetensors (repo de 0,4 GB), la inferencia en fp32 ocuparía aproximadamente 0,35 GB de pesos, más activaciones de imagen.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs consumer.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.), aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: no disponible; al ser un ViT con safetensors, sería desplegable con PyTorch/Transformers o exportable a ONNX, pero no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, existirían otros modelos HTR (por ejemplo, basados en TrOCR o Kraken), pero no se han aportado datos de parámetros, contexto, rendimiento ni licencia para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp45-vit-pinkas-ft-unlab-f2k3p-p3-old-seed43 | 88,5 M | no disponible | CER 0,1757 / WER 0,5622 (dev) | MIT | Hugging Face |
| Alternativas HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente sobre el corpus Pinkas (manuscritos históricos en hebreo), por lo que su rendimiento fuera de ese dominio es desconocido y previsiblemente pobre.
- Riesgo de alucinación: en OCR, el riesgo se manifiesta como sustituciones, omisiones e inserciones de caracteres; el WER de 0,5622 indica una tasa alta de errores a nivel de palabra en el conjunto de desarrollo.
- Limitaciones de contexto o idioma: no hay información sobre idiomas soportados más allá del dominio Pinkas; el modelo no procesa texto libre ni mantiene contexto conversacional.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no obstante, el dataset Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que deben respetarse las condiciones de atribución de los datos.
- Caveats para producción: las métricas reportadas (CER 0,1757, WER 0,5622) corresponden a solo 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy; la varianza estadística es alta y no hay validación en conjuntos más amplios. El modelo es un experimento de investigación (serie `exp45`, semilla 43) con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f2k3p-p3-old-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f2k3p-p3
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — enlace directo no disponible en la información proporcionada.
- Paper, blog, repositorio o demo adicionales: no disponible.

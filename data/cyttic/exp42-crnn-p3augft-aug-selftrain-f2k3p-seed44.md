# cyttic/exp42-crnn-p3augft-aug-selftrain-f2k3p-seed44

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-selftrain-f2k3p-seed44` es un lector OCR basado en una red convolucional recurrente (CRNN) con salida CTC, desarrollado por el usuario `cyttic` dentro del proyecto experimental exp42 sobre reconocimiento de escritura manuscrita histórica. Concretamente, corresponde al run `lines_f2_s44` y parte de un ajuste fino (finetune) sobre el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, utilizando la semilla 44.

El problema que aborda es el reconocimiento de líneas de texto en el corpus Pinkas (manuscritos históricos hebreos), un dominio de OCR de baja disponibilidad de datos etiquetados. La relevancia del modelo radica en su estrategia de autoentrenamiento (self-training) con aumento de datos: combina 83 líneas reales con etiquetas de 3 páginas adaptadas junto con 121 líneas de otras páginas cuyas etiquetas se obtuvieron a partir de las predicciones de un modelo previo de 3 páginas, sin usar transcripciones humanas adicionales.

El modelo tiene 5.329.926 parámetros según los metadatos del Hub y un tamaño de repositorio de 0,0 GB (los pesos se almacenan en `model.safetensors`). No se dispone de información sobre arquitectura detallada más allá de ser CRNN con CTC, ni sobre longitud de contexto o idiomas soportados en sentido amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (lector de lineas de texto) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre lineas del corpus Pinkas, manuscrito hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (red convolucional recurrente) con cabeza CTC para alineamiento secuencia a secuencia en reconocimiento de líneas de texto. El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` y se ajusta con la semilla 44 sobre un conjunto de 83 líneas reales de 3 páginas adaptadas de Pinkas más 121 líneas de otras páginas cuyas etiquetas fueron leídas por el modelo de 3 páginas, sin transcripciones humanas. Se aplicó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, con un fold de rotación A1 (fold 2). Las páginas reservadas para evaluación son `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. No se documentan detalles sobre número de tokens de entrenamiento, composición del dataset ni técnicas de RLHF o DPO, que en este tipo de modelo OCR no aplican de forma estándar.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) a nivel de línea sobre manuscritos históricos del corpus Pinkas.
- Decodificación greedy con CTC sobre imágenes de línea preprocesadas (en la evaluación de desarrollo se aplicó contraste estirado).
- Adaptación de dominio mediante autoentrenamiento: etiquetado automático por un modelo previo para ampliar el conjunto de entrenamiento.
- Robustez frente a variaciones mediante aumento de datos (rotación fold 2 y transformaciones del pipeline `pinkas_augment.py`).
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües generales, modo de razonamiento ni modalidades distintas de la visión.

## Casos de uso

- Digitalización de archivos históricos con manuscritos hebreos: el modelo transcribe líneas de páginas del corpus Pinkas, lo que permite alimentar catálogos y buscadores de archivo sin transcripción manual previa.
- Autoetiquetado para iterar pipelines de OCR: dado su entrenamiento self-training, se puede usar para generar etiquetas provisionales sobre nuevas páginas y ampliar el conjunto de entrenamiento de un modelo mayor.
- Evaluación de pipelines de aumento de datos: el checkpoint concreto (aug-selftrain, fold A1, seed 44) sirve como punto de control para medir el impacto del aumento y de la semilla en el CER/WER sobre las páginas de desarrollo.
- Integración en plataformas de humanidades digitales: al ser un modelo pequeño (≈5,3 M de parámetros) con salida CTC, puede desplegarse como paso de lectura de líneas dentro de un pipeline de segmentación previa.
- Experimentación académica en reconocimiento de escritura histórica: permite reproducir el run `lines_f2_s44` con los artefactos publicados (`model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento).
- Control de calidad por comparación de predicciones: el archivo `dev_predictions.tsv` permite contrastar las salidas del modelo contra anotaciones en las páginas reservadas para depurar errores de OCR.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1559 | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación greedy |
| WER | 0.4943 | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación greedy |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Con 5.329.926 parámetros, el modelo es muy pequeño; la inferencia puede ejecutarse en CPU con latencia aceptable para lotes de líneas.
- VRAM estimada: inferior a 1 GB en precisión completa (fp32), aproximadamente 256 MB o menos en fp16, según la información de tamaño de pesos disponible.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas para inferencia puntual.
- Opciones de despliegue: al ser un modelo con pesos `safetensors` y arquitectura CRNN personalizada, requiere el código del proyecto exp42 para cargarlo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría (OCR CRNN sobre manuscritos históricos del corpus Pinkas) ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre el corpus Pinkas y no se documenta su comportamiento fuera de ese dominio.
- El CER de desarrollo es 0.1559 y el WER 0.4943; el WER elevado indica que la transcripción a nivel de palabra requiere revisión humana en producción.
- Las métricas de desarrollo se obtuvieron con contraste estirado y decodificación greedy; no se reportan resultados con otras condiciones de preprocesado ni con decodificación con modelo de lenguaje.
- El entrenamiento usa etiquetas generadas por otro modelo (self-training) para 121 de las 204 líneas, lo que puede propagar errores del modelo previo.
- No se documentan sesgos, cobertura idiomática ni comportamiento multilingüe.
- La licencia MIT permite uso comercial, pero el corpus Pinkas subyacente está bajo CC-BY-4.0, por lo que deben respetarse las condiciones de atribución de los datos originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se proporciona información sobre cuantización, por lo que no se puede asumir compatibilidad con formatos GGUF u otros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-selftrain-f2k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.

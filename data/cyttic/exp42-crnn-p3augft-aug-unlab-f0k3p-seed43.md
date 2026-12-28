# cyttic/exp42-crnn-p3augft-aug-unlab-f0k3p-seed43

## Resumen
`exp42-crnn-p3augft-aug-unlab-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed43`, entrenado con la semilla 43 sobre 108 líneas reales del corpus Pinkas (manuscritos históricos en hebreo).

El modelo forma parte de la serie experimental `exp42` del autor y está orientado a la lectura de líneas manuscritas del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), con datos etiquetados de tres páginas de adaptación y un conjunto de desarrollo de 108 líneas con contraste extendido. Sobre ese conjunto reporta un CER del 0,1355 y un WER del 0,4454.

Con apenas 5,3 millones de parámetros y licencia MIT, es relevante como pieza de investigación reproducible en OCR de manuscritos históricos: un modelo extremadamente compacto que puede ejecutarse en CPU y que documenta generosamente el pipeline de datos, particiones de páginas retenidas y el proceso de aumento de datos (rotación, fold A1). No obstante, no es un modelo de propósito general ni tiene uso en producción fuera del dominio Pinkas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con salida CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (OCR de línea de imagen, no modelo autoregresivo) |
| Tipos de cuantización | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible (entrenado sobre manuscritos en hebreo del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura CRNN clásica: extracción de características mediante capas convolucionales sobre la imagen de la línea de texto, modelado secuencial con capas recurrentes y decodificación CTC para alinear las predicciones con la secuencia de caracteres. La cabecera y el vocabulario son los heredados del checkpoint base `exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed43`.

El entrenamiento es un ajuste fino con semilla 43 sobre 108 líneas reales de tres páginas de adaptación del corpus Pinkas, partiendo de un modelo preentrenado con glifos sintéticos generados por LLM (`pinkasglyph-unlab-f0k3p-llmgen-50k`). Se activó aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), incluyendo rotación con "fold 0" (variante A1). Las páginas retenidas para validación son `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`. No se indica número total de tokens ni si hubo etapas de RLHF o DPO (no aplicable a un modelo CTC).

## Capacidades
- Reconocimiento de texto manuscrito en líneas de imágenes del corpus Pinkas (manuscritos históricos en hebreo).
- Transcripción directa línea a línea mediante decodificación CTC (greedy).
- Robustez parcial a rotaciones ligeras gracias al aumento de datos con rotación.
- No dispone de generación de texto libre, razonamiento, matemáticas ni código.
- No soporta tool calling ni function calling.
- No dispone de modo thinking, visión natural (más allá de OCR) ni audio.
- Soporte multilingüe no documentado: entrenado específicamente sobre el dominio Pinkas.

## Casos de uso
- Transcripción masiva de manuscritos históricos del corpus Pinkas: el modelo puede procesar lotes de líneas segmentadas (108 líneas en el conjunto de desarrollo) para digitalizar archivos documentales con un CER del 0,1355, adecuado para proyectos de humanidades digitales con revisión humana posterior.
- Pipelines de OCR en archivística: integrado como paso intermedio en una cadena de segmentación de páginas → recorte de líneas → reconocimiento → corrección, aprovechando su tamaño de 5,3 M parámetros para ejecutarse en CPU sin GPU.
- Prototipado de investigación en OCR histórico: sirve como línea base reproducible (semilla 43, páginas retenidas documentadas) para comparar variantes de aumento de datos (rotación fold A1) y preentrenamiento con glifos sintéticos generados por LLM.
- Reconocimiento en entornos con restricciones de cómputo: modelo ejecutable en Raspberry Pi o portátiles sin GPU, útil para digitalización de campo en archivos locales cuando no hay acceso a modelos grandes.
- Generación de datos anotados preliminares: las salidas `dev_predictions.tsv` del autor muestran cómo usar el modelo para preetiquetar líneas y acelerar la anotación manual de nuevos manuscritos.
- Evaluación de técnicas de adaptación de dominio: con 108 líneas de adaptación se puede estudiar la transferencia desde un preentrenamiento sintético (`pinkasglyph`) a datos reales, midiendo el impacto en CER/WER.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1355 | Dev (3 páginas, 108 líneas, contraste extendido, greedy) |
| WER | 0,4454 | Dev (3 páginas, 108 líneas, contraste extendido, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 100 MB en fp32 (5,3 M parámetros × 4 bytes ≈ 21 MB de pesos más buffers de activaciones); cabe sobradamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en: cualquier consumer GPU y en CPU de escritorio, Raspberry Pi y móviles.
- Opciones de despliegue: carga directa con PyTorch/`safetensors`; no disponible empaquetado en formatos GGUF/Ollama/vLLM/TGI en el repo.
- Latencia y throughput: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp42-crnn-p3augft-aug-unlab-f0k3p-seed43` | 5,3 M | CRNN + CTC | no disponible | MIT | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed43` (base) | no disponible | CRNN + CTC | no disponible | MIT (presumible) | Hugging Face |
| Otros sistemas OCR de manuscritos (p. ej. Kraken, Calamari) | no disponible | CNN/LSTM | no disponible | diversas | código abierto |
| CRNN original (Shi et al., 2015) | no disponible | CRNN + CTC | no disponible | no disponible | paper/repos |

No disponible comparación cuantitativa de rendimiento con alternativas en la información proporcionada.

## Limitaciones y advertencias
- Dominio muy restringido: entrenado sobre 108 líneas de tres páginas de adaptación del corpus Pinkas; no debe esperarse buen rendimiento fuera de esa distribución (otros manuscritos, otras manos, otros idiomas).
- WER elevado (0,4454) sobre el conjunto de desarrollo: el modelo aún comete errores significativos a nivel de palabra; cualquier uso productivo requiere corrección posterior o revisión humana.
- Sesgos: hereda los sesgos del corpus Pinkas (manuscritos históricos en hebreo); no está documentado el comportamiento con otros alfabetos.
- Riesgo de alucinación en OCR: como todo modelo CTC, puede emitir caracteres plausibles pero incorrectos en pasajes oscuros o con oclusión; conviene validar confianza.
- Restricciones de licencia: MIT permite uso comercial con atribución de la licencia; el dataset Pinkas subyacente es CC-BY-4.0 y requiere atribución a Rabaev, Kurar Barakat y El-Sana.
- No hay datos publicados de idiomas soportados, cuantizaciones ni contexto; no asumir usos distintos al OCR de línea Pinkas.
- Repo con 0 descargas y 0 likes en el momento de la consulta: modelo experimental sin validación externa de la comunidad.
- Verificar si el checkpoint base comparte licencia MIT antes de redistribuir derivados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlab-f0k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana), Zenodo 2019 (CC-BY-4.0): enlace Zenodo no disponible en la información proporcionada.
- Repositorio de código del autor (`exp42_pinkas`): no disponible.

# cyttic/exp42-crnn-p3augft-aug-unlab-f2k3p-seed44

## Resumen

El modelo `exp42-crnn-p3augft-aug-unlab-f2k3p-seed44`, publicado por el usuario cyttic, es un lector OCR de línea basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado para transcribir líneas manuscritas del conjunto de datos Pinkas. Se trata de un ajuste fino (finetune) de la ejecución `letters_f2_ft_s44`, con semilla 44, llevado a cabo sobre 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación, partiendo del checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed44`.

El modelo resuelve un problema muy concreto: el reconocimiento de texto manuscrito histórico en documentos Pinkas (registros comunitarios judíos) mediante una arquitectura CRNN con salida CTC. Su relevancia es limitada y experimental: se trata de una ejecución de investigación dentro de una serie de experimentos numerados (`exp42`), con 5.329.926 parámetros de pesos totales según los metadatos del Hub, licencia MIT y un tamaño de repositorio de 0,0 GB. No es un modelo de propósito general ni un LLM: es un modelo de visión para OCR de líneas.

En las páginas de desarrollo (3 páginas, 108 líneas, preprocesado con estirado de contraste y decodificación greedy) alcanza un CER de 0,1463 y un WER de 0,4761. La información disponible no incluye longitud de contexto, idiomas declarados ni benchmarks comparativos con otros modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolutional recurrent neural network) con decodificación CTC |
| Parámetros totales | 5.329.926 (según metadatos de pesos completos del Hub) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (entrenado sobre líneas manuscritas del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, orientada al reconocimiento de secuencias de caracteres a partir de imágenes de líneas de texto manuscrito. El modelo parte de un checkpoint previo (`exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed44`) y se ajusta con 83 líneas reales de Pinkas correspondientes a 3 páginas de adaptación, con semilla 44. Durante el entrenamiento se aplica aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`, con rotación A1 y pliegue 2.

El conjunto de evaluación retenido (held-out) comprende las páginas `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. Los datos proceden del *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se dispone de información sobre el número total de tokens de imagen, la composición detallada del dataset de preentrenamiento ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen mediante decodificación CTC.
- Transcripción de documentos históricos del corpus Pinkas.
- Aumento de datos integrado en el pipeline de entrenamiento (rotación A1, pliegue 2).
- Evaluación con métricas CER y WER sobre páginas de desarrollo.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas.
- No dispone de modo de razonamiento (thinking), visión general ni audio.

## Casos de uso

- Digitalización de registros históricos Pinkas: el modelo transcribe líneas manuscritas de documentos comunitarios judíos, adecuado por su entrenamiento específico sobre el corpus Pinkas con aumento de datos por rotación.
- Procesamiento por lotes de archivos manuscritos: al ser un modelo CRNN compacto de 5,3 millones de parámetros, puede ejecutarse en pipelines de digitalización masiva con requisitos de hardware modestos.
- Investigación en OCR histórico: sirve como punto de partida para experimentos de ajuste fino sobre nuevas páginas o colecciones con características similares.
- Evaluación comparativa de aumento de datos: el modelo documenta una configuración concreta (rotación A1, pliegue 2) que permite reproducir y comparar el impacto del data augmentation en CER y WER.
- Integración en herramientas de transcripción asistida: puede emplearse como componente de lectura de líneas dentro de un sistema mayor de reconocimiento de documentos.
- Reproducibilidad de experimentos: al publicarse junto a `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite auditar y reproducir la ejecución concreta `letters_f2_ft_s44`.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1463 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,4761 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: no disponibles en la documentación; al publicarse en safetensors, requiere el código de inferencia asociado al proyecto CRNN/CTC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (OCR de líneas manuscritas con CRNN/CTC) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo experimental de investigación (ejecución `exp42`, semilla 44) con 0 descargas y 0 likes en el Hub en el momento de la consulta.
- Entrenado sobre un conjunto muy reducido de líneas reales (83 líneas de 3 páginas), lo que limita su generalización fuera del dominio Pinkas.
- El CER de 0,1463 y el WER de 0,4761 en desarrollo indican una tasa de error de palabras elevada (cerca del 48 %), insuficiente para transcripción automática sin revisión humana.
- Requiere preprocesado específico (estirado de contraste) y decodificación greedy para reproducir las métricas publicadas.
- No se declaran idiomas soportados ni longitud de contexto; se desconoce el comportamiento fuera del corpus Pinkas.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, por lo que deben respetarse las condiciones de atribución del corpus.
- No se dispone de información sobre sesgos, alucinaciones ni restricciones adicionales de producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlab-f2k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed44
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)

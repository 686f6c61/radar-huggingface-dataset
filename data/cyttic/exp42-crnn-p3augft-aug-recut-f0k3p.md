# cyttic/exp42-crnn-p3augft-aug-recut-f0k3p

## Resumen

`cyttic/exp42-crnn-p3augft-aug-recut-f0k3p` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) con arquitectura CRNN y cabecera CTC, desarrollado en el marco del proyecto experimental exp42 del usuario cyttic. Se trata de un fine-tuning de la run `new_f0k3p_ft_s42` (semilla 42) sobre el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k`, entrenado con 108 líneas reales del corpus Pinkas procedentes de 3 páginas de adaptación.

El modelo resuelve el problema de transcripción automática de manuscritos históricos hebreos del conjunto Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) mediante una lectura CRNN con decodificación CTC y aumentación de datos activa durante el entrenamiento (rotación A1, fold 0). La relevancia de esta run reside en que documenta un punto concreto de una campaña de experimentación reproducible: se publican en el repositorio los pesos (`model.safetensors`), `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

Con ~5,3 millones de parámetros en pesos (`5.329.926`), es un modelo muy ligero orientado a inferencia en CPU o GPU de gama baja, con licencia MIT y publicado el 28 de diciembre de 2026. El repositorio ocupa 0,0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con cabecera CTC |
| Parámetros totales | 5.329.926 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de visión/OCR, entrada por imagen de línea) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible en metadatos; el corpus de entrenamiento (Pinkas) es manuscrito histórico hebreo |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN estándar: extractor convolucional seguido de capas recurrentes y una cabecera CTC para alinear la secuencia de caracteres con la imagen de entrada. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k` y se reentrena (fine-tuning) con la run `new_f0k3p_ft_s42` usando semilla 42 y 108 líneas reales del corpus Pinkas distribuidas en 3 páginas de adaptación. Durante el entrenamiento se aplica aumentación de datos mediante `exp42_pinkas/pinkas_augment.py` con rotación A1 (fold 0). Las páginas retenidas para validación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición completa del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del esquema de aumentación descrito. El material de referencia del autor menciona el dataset *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Transcripción de líneas de manuscrito histórico hebreo procedente del corpus Pinkas mediante decodificación CTC voraz (greedy).
- Reconocimiento de texto en imágenes de línea con exposición a aumentaciones de rotación (fold 0) durante el entrenamiento.
- Inferencia ligera apta para entornos con recursos limitados dado su tamaño de ~5,3 millones de parámetros.
- Salida alineada por CTC con predicciones exportables en formato TSV (`dev_predictions.tsv`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.
- No se documentan capacidades multilingües más allá del corpus de entrenamiento.

## Casos de uso

- Digitalización de registros históricos comunitarios: transcribir líneas de manuscritos hebreos escaneados con un modelo CRNN/CTC de bajo coste, útil para archivos que ya usan la línea de trabajo exp42.
- Prototipado de pipelines de OCR histórico: servir como checkpoint intermedio reproducible (semilla 42, aumentación documentada) para medir el efecto del fine-tuning con 108 líneas reales frente a la run base.
- Evaluación comparativa de aumentación de datos: el repositorio incluye `results.json` y `dev_predictions.tsv`, lo que permite contrastar CER y WER de forma desagregada por línea.
- Procesamiento por lotes en CPU: con ~5,3 millones de parámetros, el modelo caber en entornos sin GPU para transcribir colecciones pequeñas de líneas Pinkas.
- Integración en entornos de bajo consumo: como componente de un sistema de lectura de documentos escaneados en dispositivos sin aceleración dedicada.
- Reproducción científica: usar `model.safetensors` y el log de entrenamiento incluido para replicar la run `new_f0k3p_ft_s42` en experimentos de OCR histórico.

## Benchmarks y rendimiento

Métricas publicadas por el autor en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Conjunto | Líneas | Configuración | CER | WER |
|---|---|---|---|---|
| Dev | 108 | Contraste estirado, greedy | 0.1573 | 0.5132 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo es de OCR y no aplica a esos benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~5,3 millones de parámetros en safetensors, la huella de pesos es de decenas de megabytes, por lo que la inferencia debería caber con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible en la información proporcionada. Dado el tamaño, una RTX 4090, una RTX 3060 o incluso una GPU integrada son suficientes para inferencia; no requiere A100/H100.
- Cabe en GPU consumer: sí, por tamaño de pesos (~5,3 M parámetros).
- Opciones de despliegue: no disponible en la información proporcionada; al publicarse en safetensors, requiere un runtime compatible con CRNN/CTC del proyecto exp42 (no se documenta integración con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-recut-f0k3p | 5.329.926 | no aplica (OCR por línea) | CER 0.1573 / WER 0.5132 en dev (108 líneas) | MIT | Hugging Face (0 descargas, 0 likes) |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k | no disponible | no aplica | no disponible | no disponible | checkpoint base citado por el autor |
| Otros modelos CRNN de OCR histórico | no disponible | no aplica | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables adicionales de la misma categoría con datos que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre manuscritos del corpus Pinkas; su rendimiento fuera de ese dominio no está documentado y previsiblemente será degradado.
- CER 0.1573 y WER 0.5132 en dev indican una tasa de error a nivel de palabra relativamente alta (más de la mitad de las palabras con error en la decodificación greedy), lo que limita su uso directo sin revisión humana.
- Las métricas de dev se calculan con contraste estirado y decodificación greedy; no se documentan métricas con otros preprocesados ni con beam search.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de inserciones, sustituciones y omisiones propias de la decodificación CTC.
- Restricciones de licencia: licencia MIT, sin restricciones documentadas para uso comercial; las condiciones del dataset Pinkas (CC-BY-4.0) deben respetarse al redistribuir datos derivados.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes en el Hub, y no se documenta un pipeline oficial; el autor lo presenta como un experimento pilot (exp42), no como un producto validado.
- El repo ocupa 0,0 GB, lo que sugiere que los pesos deberían verificarse tras la descarga antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-recut-f0k3p
- Checkpoint base citado por el autor: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); referencia citada en la model card sin URL directa en la información proporcionada.
- Archivos incluidos en el repo (según la model card): `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento.

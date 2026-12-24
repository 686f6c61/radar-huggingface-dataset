# cyttic/exp42-crnn-hhdaugft-aug-k6p-seed44

## Resumen
`cyttic/exp42-crnn-hhdaugft-aug-k6p-seed44` es un modelo experimental de reconocimiento óptico de caracteres para escritura manuscrita hebrea histórica, entrenado en el marco del proyecto Pinkas sobre el corpus homónimo (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). Su arquitectura es una red neuronal convolucional-recurrente (CRNN) con decodificación CTC, ajustada a partir del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42`.

El modelo se ha afinado con 136 líneas reales de 6 páginas de adaptación del corpus Pinkas, aplicando aumento de datos a mitad del entrenamiento. Sobre 3 páginas de validación (108 líneas) obtiene un CER de 0,1648 y un WER de 0,5201. Con solo 5,33 millones de parámetros, es un modelo pequeño de nicho, pensado para investigación en paleografía y reconocimiento de texto manuscrito, no para uso general.

Su relevancia es limitada fuera de su dominio: no hay pipeline declarado, no consta información sobre idiomas y los resultados se comunican solo sobre el conjunto de validación del propio autor. Se publica bajo licencia CC-BY-NC-SA 4.0, por lo que su uso comercial está restringido.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional-recurrente) con decodificador CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (destinado a manuscritos hebreos del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Se trata de un lector CRNN con salida CTC, el esquema clásico para transcripción de líneas de texto manuscrito: una parte convolucional extrae características visuales y una parte recurrente modela la secuencia antes de aplicar la decodificación CTC. El modelo parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` (semilla 42) y se ajusta con semilla 44 sobre 136 líneas reales de 6 páginas de adaptación.

Durante el entrenamiento se aplica aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos proceden del corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). No consta información sobre número de tokens, composición detallada del dataset ni técnicas de optimización como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades
- Reconocimiento de texto manuscrito hebreo histórico a partir de imágenes de líneas.
- Transcripción a nivel de línea mediante decodificación CTC (en evaluación, decodificación greedy).
- Adaptación de dominio a un subconjunto reducido de páginas del corpus Pinkas.
- Aumento de datos aplicado durante el ajuste fino para mejorar la robustez frente a variaciones del manuscrito.
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imágenes.
- No consta capacidad multilingüe general; los idiomas no están declarados en los metadatos.

## Casos de uso
- Investigación paleográfica sobre el corpus Pinkas: el modelo permite transcribir líneas manuscritas de las páginas de adaptación y comparar predicciones frente a transcripciones de referencia con las métricas CER y WER.
- Evaluación de estrategias de adaptación de dominio: al ser un checkpoint afinado con pocas líneas (136), sirve para medir cómo influye el número de páginas de adaptación en el error de transcripción.
- Estudio de técnicas de aumento de datos: el script `exp42_pinkas/pinkas_augment.py` y los registros de entrenamiento permiten reproducir y comparar configuraciones de aumento sobre un lector CRNN.
- Línea base de referencia para modelos CRNN-CTC: sus 5,33 millones de parámetros y métricas de validación lo convierten en una referencia ligera frente a lectores más grandes en tareas de OCR manuscrito.
- Análisis de errores por línea: el archivo `dev_predictions.tsv` permite analizar predicciones línea a línea y estudiar patrones de confusión en escritura hebrea histórica.
- Reproducibilidad experimental: el repositorio incluye `results.json` y el registro de entrenamiento, útiles para replicar el experimento exp42 con la semilla 44.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos comunicados son las métricas del propio autor sobre 3 páginas de validación (108 líneas, decodificación greedy):

| Conjunto | CER | WER |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | 0,1648 | 0,5201 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros el peso en safetensors ocupa del orden de decenas de MB, aunque el requisito real depende de la longitud de las líneas de imagen de entrada y del estado del decodificador CTC.
- GPU recomendadas: no disponibles; por tamaño, un modelo de esta escala puede ejecutarse en GPU de gama media o incluso en CPU, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño, aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: no disponibles; el repositorio solo publica `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, sin pipeline declarado en el Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No hay datos suficientes para una comparativa rigurosa. El modelo base del que parte, `cyttic/optionb-crnn-hhdonly-aug-s42`, es el único pariente directo identificable en la información disponible; no se dispone de sus métricas ni de las de otros lectores CRNN-CTC para comparar.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-hhdaugft-aug-k6p-seed44 | 5.329.926 | no disponible | CER 0,1648 / WER 0,5201 (dev propio) | cc-by-nc-sa-4.0 | Hugging Face |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros lectores CRNN-CTC para manuscritos hebreos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual y atribución; cualquier producto comercial sobre este modelo queda excluido.
- Modelo experimental de nicho: entrenado y validado sobre un conjunto muy pequeño (6 páginas de adaptación, 3 de validación), por lo que la generalización a otros manuscritos o escribas no está demostrada.
- WER elevado (0,5201) frente a un CER de 0,1648: la tasa de error por palabra es alta, lo que limita su uso directo en transcripción automática sin revisión humana.
- Sin información declarada sobre sesgos, idiomas ni composición del conjunto de entrenamiento más allá del corpus Pinkas.
- Riesgo de sobreajuste a las páginas de adaptación y al estilo de escritura del corpus; no hay evaluación en conjuntos externos.
- No consta pipeline, cuantización ni utilidades de despliegue, por lo que la puesta en producción requiere trabajo adicional de integración.
- Las métricas provienen únicamente del autor y no han sido replicadas de forma independiente en la información disponible.

## Enlaces
- [Hugging Face: cyttic/exp42-crnn-hhdaugft-aug-k6p-seed44](https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k6p-seed44)
- [Checkpoint base: cyttic/optionb-crnn-hhdonly-aug-s42](https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42)
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — no se incluye URL directa en la información disponible.

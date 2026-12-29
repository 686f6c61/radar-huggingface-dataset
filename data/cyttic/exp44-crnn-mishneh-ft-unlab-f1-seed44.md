# cyttic/exp44-crnn-mishneh-ft-unlab-f1-seed44

## Resumen

`exp44-crnn-mishneh-ft-unlab-f1-seed44` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) basado en una arquitectura CRNN con capa de salida CTC, especializado en escritura hebrea sefardí del siglo XV. Lo publica el usuario `cyttic` en Hugging Face como parte de una serie de experimentos (exp44) sobre un método de entrenamiento con páginas no etiquetadas. El modelo es un finetune del checkpoint `cyttic/exp44-crnn-mishneh-pre-unlab-f1-seed44`, ejecutado con la semilla 44 sobre el fold 1 de una validación cruzada.

El problema que aborda es la transcripción automática de líneas manuscritas de la *Mishneh Torah* conservada en la British Library (manuscrito Or. 10037). El entrenamiento utilizó tan solo 153 líneas transcritas procedentes de 2 páginas, un régimen de datos muy reducido que hace relevante la evaluación sobre un conjunto de desarrollo de 2 páginas y 152 líneas, donde reporta CER 0,0367 y WER 0,1584 en decodificación greedy.

Con 5.329.926 parámetros y licencia MIT, el modelo es pequeño y cabe en cualquier GPU de consumo, pero tiene un alcance muy específico: es un artefacto de investigación para un manuscrito y una tradición gráfica concretos, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | hebreo (escritura sefardí manuscrita); lista formal de idiomas no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN con decodificación CTC: las imágenes de línea manuscrita se procesan mediante capas convolucionales para extraer rasgos visuales, una capa recurrente modela la secuencia y la salida CTC permite alinear la predicción con la transcripción sin segmentación a nivel de carácter. El checkpoint concreto es un finetune del modelo `cyttic/exp44-crnn-mishneh-pre-unlab-f1-seed44`, correspondiente a la ejecución `c_f1_ft_s44` (fold 1, semilla 44) del método de páginas no etiquetadas de la serie exp44.

El conjunto de entrenamiento consta de 153 líneas transcritas de 2 páginas del manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardí). Las transcripciones proceden del grupo de hebreo de la HTR Winter School 2025 (dirigido por Bianca Plattner, repositorio `HTR-School-Vienna/2025-hebrew`, CC BY-SA 4.0) y las imágenes del proyecto Ktiv de la British Library y la National Library of Israel. La model card no detalla la composición de los conjuntos sintéticos ni el esquema de aumento de datos, y no menciona RLHF ni DPO, algo esperable en un modelo HTR.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen: transcribe líneas de escritura hebrea sefardí del manuscrito Or. 10037.
- Decodificación CTC en modo greedy sobre la secuencia de caracteres.
- Finetune sobre un modelo preentrenado de la misma serie (transfer learning desde el checkpoint `pre-unlab-f1-seed44`).
- Evaluación cuantitativa mediante CER y WER sobre páginas de desarrollo.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni modo de razonamiento explícito.
- No se documentan capacidades multilingües más allá del hebreo manuscrito del corpus.

## Casos de uso

- Digitalización de manuscritos hebreos medievales: transcripción asistida de líneas de la *Mishneh Torah* (Or. 10037) para proyectos de catalogación y edición crítica, aprovechando que el modelo está ajustado a esa mano y estilo gráfico concretos.
- Investigación en HTR de bajo recurso: servir como punto de partida reproducible (semilla 44, fold 1) para experimentos de aprendizaje semi-supervisado con páginas no etiquetadas.
- Evaluación de métodos de transcripción: uso como referencia en comparativas de CER/WER frente a otros checkpoints de la serie exp44 o a sistemas OCR/HTR generalistas.
- Post-procesado de corpus históricos: alimentar pipelines de búsqueda y análisis léxico sobre texto hebreo transcrito, con revisión humana dado el WER de 0,1584.
- Herramientas de anotación para humanistas digitales: preetiquetado de líneas en interfaces de corrección manual para acelerar la transcripción de páginas nuevas del mismo manuscrito.
- Reproducción académica: replicar el protocolo de entrenamiento (153 líneas, 2 páginas) y comparar el efecto del finetune con el checkpoint previo `pre-unlab-f1-seed44`.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card sobre el conjunto de desarrollo (2 páginas, 152 líneas, decodificación greedy):

| Metric | Valor |
|---|---|
| CER (Character Error Rate) | 0,0367 |
| WER (Word Error Rate) | 0,1584 |
| Decodificación | greedy |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamaño (5,3 M de parámetros); en fp32 los pesos ocupan aproximadamente 21 MB, por lo que el modelo cabe en cualquier GPU con holgura.
- GPU recomendadas: innecesarias para las prestaciones del modelo; cualquier GPU de consumo (por ejemplo, GTX/RTX serie 10 o superior) o incluso CPU es suficiente.
- Cabe en GPU de consumo: sí, en todas las gamas, incluida la inferencia en CPU con latencias muy bajas por línea.
- Opciones de despliegue: no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI; al tratarse de un modelo CRNN/CTC, lo habitual es cargar los pesos safetensors con PyTorch y ejecutar el propio código de inferencia del autor, que no se publica en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un coste por línea del orden de milisegundos en CPU y menor en GPU, aunque no hay medidas publicadas.

## Comparativa con modelos similares

No se dispone de datos de otros modelos CRNN/CTC específicos para hebreo sefardí medieval en la información proporcionada. La comparación más directa es con el checkpoint del que deriva, del mismo autor:

| Modelo | Parámetros | Tarea | Licencia | Resultado publicado |
|---|---|---|---|---|
| `cyttic/exp44-crnn-mishneh-ft-unlab-f1-seed44` | 5.329.926 | HTR hebreo (manuscrito Mishneh Torah) | MIT | CER 0,0367 / WER 0,1584 (dev, 2 páginas) |
| `cyttic/exp44-crnn-mishneh-pre-unlab-f1-seed44` | no disponible | HTR hebreo (checkpoint previo del finetune) | no disponible | no disponible |
| Sistemas OCR/HTR generalistas (por ejemplo, Tesseract o Kraken con datos hebreos) | no disponible | OCR/HTR multilingüe | no disponible | no disponible |

No hay números públicos comparables para los sistemas generalistas sobre este mismo manuscrito en la información disponible.

## Limitaciones y advertencias

- Modelo hiperespecializado: entrenado con 153 líneas de 2 páginas de un único manuscrito; no se espera que generalice a otras manos, épocas u otros manuscritos hebreos.
- No se publican las imágenes de línea ni los conjuntos sintéticos, lo que dificulta reproducir el entrenamiento y la evaluación.
- Métricas calculadas sobre un conjunto de desarrollo muy pequeño (2 páginas, 152 líneas), con alta varianza esperable; el WER de 0,1584 implica que cerca de una de cada seis palabras necesita corrección.
- Licencia MIT sobre los pesos, pero las transcripciones fuente están bajo CC BY-SA 4.0 (HTR Winter School 2025) y las imágenes pertenecen a la British Library y la National Library of Israel (proyecto Ktiv), con condiciones propias de uso y atribución.
- Restricciones de licencia para uso comercial: la MIT permite uso comercial de los pesos, pero deben revisarse las condiciones de los datos e imágenes de origen antes de cualquier explotación comercial.
- No se documenta el listado de idiomas ni la existencia de sesgos, pero el dominio restringido del corpus limita el modelo a una tradición gráfica concreta.
- Riesgo de alucinación en el sentido de sustituciones y deleciones de caracteres propias de los modelos CTC; no se han publicado estudios de calibración por tipo de error.
- La model card no especifica pipeline de inferencia, tokenizer o formato de entrada, por lo que el uso en producción exige reconstruir el código de carga e inferencia del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-unlab-f1-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f1-seed44
- Transcripciones (HTR School Vienna 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imágenes, British Library / National Library of Israel): no disponible enlace directo
- Artículo o paper asociado: no disponible

# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed43

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed43`, publicado por el usuario `cyttic`, es un lector CRNN (red convolucional recurrente) con decodificación CTC orientado al reconocimiento de texto manuscrito hebreo, concretamente sobre el conjunto de datos Pinkas. No se trata de un modelo de lenguaje generativo pese a que su nombre contiene el sufijo `llmgen`: la arquitectura descrita en la model card es una CRNN CTC entrenada desde cero (pretrain from scratch) sobre un conjunto sintético denominado `cyttic/heb-pinkasglyph-cleansep-f2k3p-llmgen-50k`.

El modelo se enmarca en la línea experimental `exp42` (Pinkas pilot) y corresponde al run `sep_f2_pre_s43`, con semilla 43 y aumento de datos activado en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py` (rotación A1, fold 2). Los pesos suman 5.329.926 parámetros y se distribuyen en formato `safetensors` bajo licencia MIT, con un tamaño de repositorio de 0,0 GB.

Su relevancia es acotada: es un artefacto de investigación reproducible para transcripción de documentos históricos hebreos, con métricas publicadas sobre un conjunto de desarrollo de 3 páginas y 108 líneas (CER 0,2458; WER 0,7412 en decodificación greedy con contraste estirado). No hay descargas ni likes registrados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito segun el dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, un esquema clásico de reconocimiento de texto en imagen (extracción de características convolucionales seguida de modelado secuencial y decodificación CTC). El entrenamiento parte de cero (pretrain from scratch) y no de un backbone preentrenado, segun indica la model card.

El entrenamiento emplea el conjunto sintético `cyttic/heb-pinkasglyph-cleansep-f2k3p-llmgen-50k` y aumento de datos en tiempo de entrenamiento definido en `exp42_pinkas/pinkas_augment.py`, con la variante de rotación A1 y fold 2. Las páginas de validación retenidas (held-out) son `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. No se documentan en la información disponible el número de tokens de entrenamiento (no aplica a un modelo de visión), la composición detallada del dataset, ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito en imagen (OCR de línea) mediante decodificación CTC.
- Entrenado específicamente sobre glifos y páginas del dominio Pinkas (documentos históricos hebreos).
- Aumento de datos de entrenamiento con rotación (variante A1), lo que aporta cierta robustez geométrica.
- No consta soporte de generación de texto, razonamiento, código, matemáticas ni visión general.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües no documentadas; el dominio es hebreo manuscrito.

## Casos de uso

- Transcripción de manuscritos hebreos históricos: el modelo puede procesar líneas de imagen de páginas del corpus Pinkas y producir transcripciones, siendo adecuado por su entrenamiento específico sobre glifos de ese dominio.
- Digitalización de archivos comunitarios (pinkasim): permite convertir registros manuscritos en texto plano para su posterior indexación y búsqueda, con la salvedad de que la calidad actual (CER 0,2458) exige revisión humana.
- Generación de capas de texto para búsqueda documental: las transcripciones pueden servir como entrada a un motor de búsqueda o a un modelo de lenguaje posterior para extracción de entidades (nombres, fechas, importes).
- Investigación en OCR de escritura hebrea histórica: el modelo sirve como baseline reproducible (semilla 43, pesos abiertos) para comparar técnicas de aumento de datos y arquitecturas CRNN.
- Reentrenamiento o ajuste fino con nuevos corpus: al estar bajo licencia MIT y en safetensors, puede reutilizarse como punto de partida para otros dominios manuscritos.
- Evaluación comparativa de pipelines de OCR: con `results.json` y `dev_predictions.tsv` incluidos en el repositorio, permite reproducir y auditar las métricas de desarrollo.

## Benchmarks y rendimiento

Métricas publicadas por el autor en la model card (conjunto de desarrollo de 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,2458 |
| WER (dev) | 0,7412 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es esperable al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 5,33 millones de parámetros, el peso en fp32 ocupa aproximadamente 21 MB y en fp16 unos 11 MB, por lo que es desplegable en GPU de gama baja.
- GPU recomendadas: no consta recomendación del autor. Por tamaño, cualquier GPU consumer moderna (por ejemplo, GTX 16xx en adelante) sería suficiente en términos de memoria.
- Cabe en GPU consumer: sí, por el tamaño de los pesos (conclusión derivada del recuento de parámetros, no documentada por el autor).
- Opciones de despliegue: no consta soporte explícito de vLLM, llama.cpp, Ollama ni TGI; al tratarse de una CRNN con pesos safetensors, el despliegue requeriría código de inferencia propio o el del repositorio experimental.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed43 | 5,33 M | no disponible | CER dev 0,2458 / WER 0,7412 | MIT | Hugging Face, 0 descargas |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación aportada. En la literatura existe una familia amplia de sistemas OCR para manuscritos (por ejemplo, CRNN clásicos, TrOCR o Kraken), pero no se han proporcionado sus métricas en esta búsqueda, por lo que no se comparan cifras.

## Limitaciones y advertencias

- Rendimiento moderado: un CER de 0,2458 y un WER de 0,7412 sobre desarrollo implican una tasa de error alta; el resultado no es apto para transcripción sin supervisión humana.
- Dominio muy restringido: entrenado sobre glifos y páginas del corpus Pinkas; el rendimiento fuera de ese estilo de escritura es desconocido.
- Sesgos conocidos: no documentados por el autor; al derivarse de un conjunto sintético y de manuscritos históricos, puede reflejar las peculiaridades de esas fuentes.
- Riesgo de alucinación: en OCR, el equivalente es la sustitución o inserción errónea de caracteres; con CER cercano al 25 % es esperable.
- Limitaciones de idioma: la model card no declara idiomas soportados oficialmente, aunque el dominio es hebreo manuscrito.
- Restricciones de licencia: MIT permite uso comercial y modificación con atribución y conservación del aviso de copyright. El dataset Pinkas original se cita como CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que su reutilización debe respetar esa atribución.
- Caveat de producción: no hay pipeline declarado en el Hub, el repositorio no incluye código de inferencia empaquetado en la información disponible y el número de descargas es cero; se recomienda validar el modelo antes de integrarlo en un flujo real.

## Enlaces

- [Hugging Face: cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed43](https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed43)
- [Dataset sintético de entrenamiento: cyttic/heb-pinkasglyph-cleansep-f2k3p-llmgen-50k](https://huggingface.co/datasets/cyttic/heb-pinkasglyph-cleansep-f2k3p-llmgen-50k)
- [The Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0)](https://zenodo.org/record/3477422)

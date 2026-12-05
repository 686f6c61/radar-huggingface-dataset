# cyttic/exp42-crnn-p0augft-aug-k3p-seed43

## Resumen

`exp42-crnn-p0augft-aug-k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el grupo cyttic. Forma parte del piloto experimental "exp42" y corresponde a una ejecución de ajuste fino (fine-tuning) con semilla 43 sobre un modelo previo del mismo autor (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`). Su propósito concreto es la transcripción de texto manuscrito en documentos históricos del corpus Pinkas, un conjunto de manuscritos hebreos digitalizados.

El modelo es de tamaño muy reducido: 5.329.926 parámetros en formato safetensors, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o GPU de gama baja. No es un modelo de lenguaje generativo, sino un lector de líneas de texto que produce una secuencia de caracteres a partir de una imagen de línea manuscrita. Se ha entrenado con 83 líneas reales del corpus Pinkas procedentes de 3 páginas de adaptación, aplicando aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`.

Su relevancia actual es acotada y de nicho: sirve como artefacto de investigación reproducible dentro de una serie de experimentos sobre OCR de manuscritos históricos, con resultados de desarrollo publicados (CER 0.1886, WER 0.5754) y licencia MIT, lo que facilita su reutilización y verificación por parte de otros investigadores del área de visión por computador aplicada a patrimonio documental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del corpus Pinkas, presumiblemente hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Tamaño del repositorio | 0,0 GB (aproximado) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características visuales de la imagen de línea, una capa recurrente modela la secuencia temporal de esas características y una cabeza de clasificación con CTC permite alinear la secuencia de salida con la transcripción sin necesidad de segmentación explícita a nivel de carácter. El modelo se inicializa desde el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ajusta con semilla 43 sobre 83 líneas reales del corpus Pinkas provenientes de 3 páginas de adaptación.

El entrenamiento incorpora aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, lo que es coherente con el reducido volumen de datos de ajuste (83 líneas). No se detalla en la información disponible el número de tokens de entrenamiento (no aplica en sentido estricto a un modelo de OCR), la composición completa del dataset más allá de las líneas Pinkas citadas, ni si se emplearon técnicas de RLHF o DPO (no procede en este tipo de modelo). Los datos Pinkas provienen del dataset de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de documentos históricos (OCR a nivel de línea).
- Decodificación CTC con estrategia greedy, tal como se emplea en la evaluación de desarrollo.
- Transcripción de manuscritos del corpus Pinkas (documentos hebreos históricos).
- Ajuste fino sobre un modelo base previo del mismo autor, lo que permite especialización rápida con pocos datos.
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- No es un modelo multilingüe en el sentido de un LLM; su alcance lingüístico está ligado al corpus de entrenamiento.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo transcribe líneas del corpus Pinkas y puede integrarse en un pipeline de digitalización patrimonial para generar transcripciones asistidas que luego se revisan manualmente.
- Investigación reproducible en OCR histórico: al publicarse con semilla, log de entrenamiento y predicciones de desarrollo (`dev_predictions.tsv`), sirve como punto de partida verificable para experimentos de comparación de arquitecturas CRNN.
- Ajuste fino con pocos datos: su reducido tamaño (5,3 M de parámetros) y su receta de aumentación lo hacen adecuado como caso de estudio para transferencia a nuevos dominios documentales con decenas de líneas anotadas.
- Prototipado en entornos con recursos limitados: puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto de transcripción de líneas manuscritas.
- Generación de datos de entrenamiento: sus predicciones pueden emplearse como pseudo-etiquetas para preanotar corpus mayores, que después se corrigen manualmente.
- Evaluación de técnicas de aumentación: el script de aumentación publicado permite reproducir y medir el impacto de la aumentación en el CER/WER sobre páginas de desarrollo.
- Docencia y experimentación: adecuado para prácticas de visión por computador y secuencias (CRNN + CTC) por su tamaño manejable y su licencia permisiva.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1886 |
| WER (Word Error Rate) | 0,5754 |
| Líneas de desarrollo | 108 |
| Páginas de desarrollo | 3 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo en precisión completa ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, GTX 1060, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo CRNN de OCR). El despliegue requeriría el código de inferencia del autor o una implementación propia en PyTorch a partir de los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna de la misma serie experimental, el modelo se inicializa desde `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, pero no se han publicado métricas de ese checkpoint base en la información disponible para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0augft-aug-k3p-seed43 | 5.329.926 | no aplica | 0,1886 | MIT | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 83 líneas reales de 3 páginas de adaptación: riesgo alto de sobreajuste y de generalización limitada a otros documentos, estilos de escritura o condiciones de captura distintas.
- El WER de 0,5754 es elevado, lo que indica que más de la mitad de las palabras de desarrollo contienen errores; no es apto para transcripción automática sin revisión humana.
- El CER de 0,1886 implica que aproximadamente uno de cada cinco caracteres es incorrecto en el conjunto de desarrollo.
- La evaluación se realizó sobre páginas con contraste estirado y decodificación greedy, por lo que el rendimiento puede degradarse con otras condiciones de imagen o estrategias de decodificación.
- El alcance lingüístico está ligado al corpus Pinkas (manuscritos hebreos); no hay información sobre su comportamiento en otros idiomas o alfabetos.
- Riesgo de alucinación en el sentido de producir transcripciones plausibles pero incorrectas, especialmente en líneas con caligrafía difícil o degradación.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento Pinkas están bajo CC-BY-4.0, lo que exige atribución en productos derivados que utilicen ese corpus.
- No se documentan sesgos específicos, pero al ser un modelo de nicho entrenado con pocos datos, puede reflejar las particularidades estilísticas de las páginas de adaptación.
- No se especifican limitaciones de contexto en el sentido de LLM; al operar sobre líneas individuales, la longitud de entrada está acotada por la arquitectura de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k3p-seed43
- Modelo base del ajuste fino: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible el enlace directo en la información proporcionada; referencia bibliográfica citada en la model card.

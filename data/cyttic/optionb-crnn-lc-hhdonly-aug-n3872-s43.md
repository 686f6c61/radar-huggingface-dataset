# cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s43

## Resumen

El modelo `optionb-crnn-lc-hhdonly-aug-n3872-s43`, publicado por el usuario cyttic en Hugging Face, es un reconocedor de líneas de texto manuscrito (line reader) basado en una arquitectura CRNN con decodificación CTC. Combina cinco bloques convolucionales con una BiLSTM de tres capas, siguiendo el estilo de las implementaciones PyLaia, y se ha entrenado desde cero sobre la partición Option-B del conjunto de datos HHD.

Se trata de un artefacto de investigación orientado a experimentos de curvas de aprendizaje (learning curves) en reconocimiento de escritura manuscrita, no de un modelo de lenguaje generativo. El entrenamiento utilizó 3.872 líneas de texto procedentes de 343 escritores, con subconjuntos anidados de escritores (SUBSET_SEED 42), y alcanzó su mejor época en la 80 sobre un conjunto de desarrollo fijo del 20 % de escritores.

Su relevancia es acotada: con 5,3 millones de parámetros y un CER de 0,0699 y un WER de 0,3041 en el conjunto de test (955 líneas, decodificación greedy), sirve como punto de referencia para estudiar cómo escala el rendimiento de un CRNN cuando se varía el volumen de datos de entrenamiento. No dispone de descargas ni de interacciones en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC para el reconocimiento de secuencias de texto a partir de imágenes de líneas manuscritas. La parte convolucional consta de cinco bloques que extraen características visuales de la imagen de entrada; la parte recurrente es una BiLSTM de tres capas que modela la secuencia temporal de características antes de la decodificación CTC. El diseño sigue el esquema habitual de PyLaia para reconocimiento de texto manuscrito.

El entrenamiento se realizó desde cero sobre la partición Option-B del conjunto HHD (`cyttic/hhd-optionb-split`), en la ejecución `lc_hhdonly_n3872_s43` con semilla 43. Se emplearon 3.872 líneas de entrenamiento de 343 escritores, seleccionadas mediante subconjuntos anidados de escritores (SUBSET_SEED 42), y se reservó un 20 % fijo de escritores para desarrollo. No hubo fase 2 de entrenamiento. La mejor época fue la 80. Se aplicó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. La entrada de test se procesó con estiramiento de contraste (contrast-stretched input).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (transcripción línea a línea).
- Decodificación CTC con estrategia greedy.
- Entrenamiento con aumento de datos para mejorar la robustez frente a variaciones de escritura.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades especiales más allá del reconocimiento de líneas.

## Casos de uso

- Investigación sobre curvas de aprendizaje: el modelo sirve como punto de medida concreto (3.872 líneas, 343 escritores) para comparar cómo varía el CER/WER al aumentar el volumen de datos de entrenamiento en un CRNN.
- Transcripción de líneas manuscritas en entornos controlados: puede emplearse para reconocer líneas de texto en imágenes previamente segmentadas, siempre que el dominio se parezca al del conjunto HHD.
- Reproducción de experimentos: al incluir `results.json`, `test_predictions.tsv` y los registros de entrenamiento, permite reproducir y auditar los resultados publicados.
- Línea base para comparación de arquitecturas: su tamaño reducido (5,3 M de parámetros) lo hace útil como referencia frente a modelos CRNN o transformers de reconocimiento de escritura.
- Prototipado de pipelines OCR: puede integrarse como componente de reconocimiento en un pipeline que ya realice detección y segmentación de líneas.
- Estudio de técnicas de aumento de datos: permite evaluar el efecto de `pinkas_augment.py` sobre el rendimiento en escritores no vistos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (955 líneas, decodificación greedy, entrada con estiramiento de contraste):

| Métrica | Valor |
|---|---|
| CER | 0,0699 |
| WER | 0,3041 |
| Mejor época | 80 |
| Líneas de entrenamiento | 3.872 |
| Escritores de entrenamiento | 343 |
| Líneas de test | 955 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 5,3 M de parámetros, el modelo en precisión completa ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar la inferencia.
- Cabe en GPU de consumo: sí, en cualquier modelo actual e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: el formato es safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos de lenguaje, no a CRNN de reconocimiento).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de reconocimiento de líneas manuscritas ni con variantes del mismo conjunto de datos.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y cero interacciones; no hay evidencia de uso en producción.
- Entrenado únicamente con 3.872 líneas de 343 escritores, lo que limita su generalización a escritores y dominios no vistos.
- El WER de 0,3041 es elevado en términos absolutos; el CER de 0,0699 indica errores a nivel de carácter que pueden acumularse en textos largos.
- No hay información sobre sesgos; al tratarse de un modelo de reconocimiento, los sesgos potenciales estarían en la composición del conjunto HHD (escritores, estilos e idiomas representados).
- Riesgo de alucinación en el sentido de transcripciones incorrectas o plausibles pero erróneas, especialmente en entradas degradadas o fuera de dominio.
- Idiomas soportados no documentados; no debe asumirse cobertura multilingüe.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- La entrada debe ser una imagen de línea ya segmentada y con un preprocesado similar al usado en test (estiramiento de contraste); no incluye detección ni segmentación de líneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n3872-s43
- Conjunto de datos de la partición: https://huggingface.co/cyttic/hhd-optionb-split (referenciado en la model card)

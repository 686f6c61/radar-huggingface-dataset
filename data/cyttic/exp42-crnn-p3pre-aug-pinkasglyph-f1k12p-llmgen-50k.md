# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k

## Resumen

exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic en el marco de su proyecto experimental "exp42" sobre el corpus Pinkas. No es un modelo de lenguaje generativo pese a que su identificador incluya el sufijo "llmgen": ese sufijo hace referencia al conjunto de datos sintéticos de entrenamiento (`cyttic/heb-pinkasglyph-f1k12p-llmgen-50k`), generado sintéticamente para preentrenar el lector de glifos.

El modelo resuelve la transcripción de líneas de texto manuscrito hebreo histórico, en concreto las páginas del dataset Pinkas (registros comunitarios judíos centroeuropeos de la Edad Moderna). Se ha entrenado desde cero (pretrain from scratch) con semilla 42 y aumentación de datos activada, y se distribuye con licencia MIT y pesos en formato safetensors. Su tamaño es muy reducido: 5.329.926 parámetros, lo que lo sitúa en la categoría de modelos ligeros desplegables en CPU.

Es relevante ahora como pieza de investigación reproducible en el ámbito de la transcripción de manuscritos históricos (HTR), un dominio donde los modelos genéricos de visión-lenguaje rinden mal por la variabilidad caligráfica y la escasez de datos anotados. El modelo reporta un CER de 0,2769 y un WER de 0,7933 sobre tres páginas de desarrollo, cifras que reflejan un sistema en fase piloto más que un producto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre escritura manuscrita hebrea del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: un extractor de características convolucional seguido de una capa recurrente y una cabeza de salida CTC, que permite alinear secuencias de imagen con secuencias de caracteres sin segmentación previa. El modelo se ha preentrenado desde cero (no se parte de un checkpoint previo) sobre el conjunto sintético `cyttic/heb-pinkasglyph-f1k12p-llmgen-50k`, con aumentación de datos activada mediante el script `exp42_pinkas/pinkas_augment.py`. La semilla de entrenamiento es 42 y la variante corresponde a "A1 rotation fold 1", lo que sugiere un esquema de validación cruzada por rotación de páginas.

El conjunto de datos Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). Las páginas retenidas para evaluación (held-out) son pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. El conjunto de desarrollo empleado para las métricas reportadas consta de 3 páginas y 108 líneas, con preprocesado de estiramiento de contraste y decodificación greedy. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset sintético.

## Capacidades

- Reconocimiento de texto manuscrito hebreo histórico a nivel de línea de imagen.
- Transcripción de secuencias completas mediante CTC, sin necesidad de segmentar caracteres.
- Preentrenamiento sobre glifos sintéticos, lo que permite arrancar el entrenamiento sin corpus real anotado masivo.
- Robustez parcial a rotaciones y variaciones de contraste gracias a la aumentación en tiempo de entrenamiento.
- Salida de predicciones por línea en formato TSV (`dev_predictions.tsv` incluido en el repo).
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No es un modelo multimodal general: no procesa lenguaje natural ni responde a instrucciones.

## Casos de uso

- Digitalización de archivos comunitarios judíos: el modelo puede transcribir líneas de los registros Pinkas digitalizados, sirviendo como primer paso en pipelines de indexación de archivos históricos.
- Investigación en HTR histórica: permite reproducir el experimento exp42 (semilla 42, aumentación, fold 1) como línea base para comparar con otros lectores CTC sobre el mismo corpus.
- Aumentación de datasets reales: al estar preentrenado sobre glifos sintéticos, puede usarse como inicialización para fine-tuning sobre páginas reales anotadas manualmente.
- Prototipado de bajo coste: con 5,3 M de parámetros, se puede ejecutar en CPU o en GPU de consumo para validar un pipeline de transcripción antes de invertir en modelos mayores.
- Análisis de calidad de preprocesado: la comparación entre páginas de desarrollo permite evaluar el impacto del estiramiento de contraste y de la decodificación greedy en el CER.
- Docencia y formación en visión por computador: ejemplo compacto y reproducible de arquitectura CRNN+CTC aplicada a un problema real de reconocimiento de secuencias.

## Benchmarks y rendimiento

| Métrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 páginas, 108 líneas, contraste estirado, greedy) | 0,2769 |
| WER | Dev (3 páginas, 108 líneas, contraste estirado, greedy) | 0,7933 |

No se han publicado resultados comparativos con otros modelos en la información disponible. Las cifras proceden del `results.json` del propio repositorio y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (5,3 M de parámetros), por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU de consumo y en sistemas embebidos con memoria limitada.
- Opciones de despliegue: al ser un checkpoint safetensors de una CRNN personalizada, requiere cargar la arquitectura del proyecto `exp42_pinkas`; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a transformers generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR sobre el corpus Pinkas ni con lectores CTC alternativos.

## Limitaciones y advertencias

- CER de 0,2769 y WER de 0,7933 sobre solo 3 páginas de desarrollo: el rendimiento es bajo y la muestra es demasiado pequeña para extraer conclusiones robustas.
- Modelo en fase piloto (exp42): no está validado para producción ni para uso fuera del corpus Pinkas.
- Entrenado exclusivamente sobre escritura manuscrita hebrea del corpus Pinkas; no generaliza a otras lenguas, caligrafías ni dominios.
- No es un modelo de lenguaje: no responde a prompts, no genera texto libre ni soporta instrucciones.
- Riesgo de sobreajuste al conjunto sintético de preentrenamiento; la aumentación mitiga parcialmente este problema pero no lo elimina.
- La licencia MIT permite uso comercial, pero el dataset Pinkas subyacente está bajo CC-BY-4.0, lo que exige atribución en productos derivados.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera del conjunto de desarrollo.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB reportado, lo que sugiere que los pesos pueden no estar completamente subidos o que el modelo es extremadamente pequeño.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k
- Dataset sintético de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-f1k12p-llmgen-50k
- The Pinkas Dataset (Zenodo, 2019): https://zenodo.org/records/3235759 (referencia citada en la model card; URL no verificada en la información disponible)

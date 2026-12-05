# cyttic/exp42-crnn-real-f1k12p-seed43

## Resumen

`cyttic/exp42-crnn-real-f1k12p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenada específicamente para leer líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos. No es un modelo de lenguaje generativo: es un modelo de visión especializado en transcripción de líneas de texto.

El modelo forma parte de una serie de experimentos denominados *Pinkas pilot (exp42)*, identificados internamente como `crnn_f1k12p_real_s43`. Se ha entrenado desde cero (*from scratch*) con la semilla 43, sobre 374 líneas reales del corpus Pinkas repartidas en 12 páginas de adaptación, sin aumento de datos en tiempo de entrenamiento. El resultado es un checkpoint de 5.329.926 parámetros (aproximadamente 5,3 millones), un tamaño muy reducido que lo sitúa en la categoría de modelos ligeros desplegables en CPU.

La relevancia de este modelo es acotada y experimental: se enmarca en la investigación sobre digitalización de manuscritos históricos, concretamente documentos de la tradición Pinkas (registros comunitarios judíos). Su utilidad principal es servir como punto de referencia (*baseline*) reproducible para experimentos de HTR sobre este corpus concreto, no como herramienta de producción general. El modelo reporta un CER de 0,1710 y un WER de 0,5389 en su conjunto de desarrollo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors sin variantes publicadas) |
| Idiomas soportados | no disponible (orientado a manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Semilla de entrenamiento | 43 |
| Conjunto de datos | 374 líneas reales Pinkas, 12 páginas de adaptación |
| Métricas dev (greedy) | CER 0,1710 / WER 0,5389 (3 páginas, 108 líneas) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: una pila de capas convolucionales que extraen características visuales de la imagen de la línea de texto, seguidas de capas recurrentes que modelan la secuencia temporal de características, y una cabeza de salida con pérdida CTC para alinear la secuencia de caracteres sin necesidad de segmentación explícita. El nombre del *run* (`crnn_f1k12p_real_s43`) indica un ajuste fino (*finetune*) desde cero sobre datos reales, con semilla 43 y un factor de adaptación de 12 páginas.

El entrenamiento se realizó sobre 374 líneas reales extraídas del corpus Pinkas, distribuidas en 12 páginas de adaptación. No se aplicó aumento de datos en tiempo de entrenamiento (*train-time augmentation: off*). Se utilizó un esquema de validación cruzada por pliegues de rotación (A1 rotation fold 1), con páginas retenidas explícitas: `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. El conjunto de desarrollo empleado para las métricas reportadas consta de 3 páginas y 108 líneas, con preprocesado de estiramiento de contraste (*contrast-stretched*) y decodificación voraz (*greedy*). No se documentan detalles sobre la composición exacta de las capas, el optimizador, la tasa de aprendizaje ni el número de épocas.

## Capacidades

- Transcripción de líneas de texto manuscrito: recibe una imagen de línea y produce una secuencia de caracteres mediante decodificación CTC.
- Reconocimiento de escritura manuscrita histórica del corpus Pinkas (documentos comunitarios hebreos).
- Salida a nivel de carácter y palabra, con métricas CER y WER evaluables.
- Entrenamiento reproducible documentado (semilla 43, pliegue de rotación A1, páginas retenidas identificadas).
- No soporta *tool calling*, *function calling*, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de modo *thinking*, visión general, audio ni capacidades multimodales más allá de la lectura de líneas de imagen.
- Capacidades multilingües: no disponibles; el modelo está especializado en el dominio del corpus de entrenamiento.

## Casos de uso

- Investigación en HTR sobre manuscritos históricos: sirve como *baseline* reproducible para comparar variantes de arquitectura CRNN sobre el corpus Pinkas, gracias a la semilla y los pliegues documentados.
- Digitalización asistida de registros comunitarios: el modelo puede transcribir líneas de documentos Pinkas para acelerar la catalogación manual, con revisión humana posterior dado su CER de 0,1710.
- Reproducción de experimentos: al publicarse junto con `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, permite replicar exactamente el *run* y verificar métricas.
- Evaluación de preprocesado: el modelo está entrenado sin aumento de datos y evaluado con estiramiento de contraste, por lo que es útil para medir el impacto de distintas técnicas de preprocesado en HTR.
- Docencia y experimentación con CTC: su tamaño de 5,3 millones de parámetros permite entrenarlo y ejecutarlo en recursos modestos, lo que lo hace adecuado para prácticas de laboratorio sobre reconocimiento de secuencias.
- Despliegue ligero en CPU: por su reducido tamaño, puede integrarse en pipelines de digitalización por lotes sin necesidad de GPU dedicada, procesando imágenes de línea de forma secuencial.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al conjunto de desarrollo del propio autor:

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1710 | 3 páginas dev, 108 líneas, contraste estirado, greedy |
| WER | 0,5389 | 3 páginas dev, 108 líneas, contraste estirado, greedy |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son benchmarks aplicables a un modelo de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 5,3 millones de parámetros en fp32 los pesos ocupan aproximadamente 21 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, e incluso en CPU.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un *runtime* compatible con la arquitectura (PyTorch u ONNX si se exporta); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por línea en CPU moderna, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-f1k12p-seed43 | 5.329.926 | HTR (líneas Pinkas) | no aplica | MIT | Hugging Face |
| Modelos CRNN genéricos de HTR (p. ej. Kraken, Calamari) | variable | HTR multi-corpus | no aplica | variable (AGPL/MIT) | Repositorios públicos |
| Modelos transformer de HTR (p. ej. TrOCR) | cientos de millones | HTR genérico | limitado a longitud de secuencia | MIT/variable | Hugging Face |

No se dispone de datos de rendimiento comparativo directo entre este checkpoint y las alternativas citadas en la información proporcionada; la comparación se limita a categoría, tamaño y licencia.

## Limitaciones y advertencias

- Modelo experimental de nicho: entrenado sobre solo 374 líneas de un corpus concreto, por lo que su generalización a otros manuscritos o dominios es muy limitada.
- WER elevado (0,5389) en el conjunto de desarrollo, lo que indica que más de la mitad de las palabras presentan errores; requiere revisión humana en cualquier uso real.
- No es un modelo de lenguaje: no genera texto libre, no razona y no admite instrucciones en lenguaje natural.
- Idiomas soportados no documentados; el dominio de entrenamiento es manuscrito hebreo del corpus Pinkas.
- Sin aumento de datos en entrenamiento, lo que puede reducir la robustez frente a variaciones de rotación, iluminación o estilo de escritura.
- Riesgo de sobreajuste a las páginas de adaptación y a las condiciones de preprocesado (contraste estirado) empleadas en la evaluación.
- Licencia MIT: permite uso comercial y modificación, pero el corpus subyacente (Pinkas Dataset, Zenodo 2019) está bajo CC-BY-4.0, por lo que debe respetarse la atribución de los datos.
- Sin métricas de latencia, throughput ni consumo publicadas; no apto para despliegues de producción sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f1k12p-seed43
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3237622 (referencia citada en la model card; URL de Zenodo no verificada en la información disponible)

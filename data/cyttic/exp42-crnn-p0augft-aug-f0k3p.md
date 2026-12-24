# cyttic/exp42-crnn-p0augft-aug-f0k3p

## Resumen

`exp42-crnn-p0augft-aug-f0k3p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro del proyecto experimental "Pinkas pilot (exp42)". El modelo se ha obtenido mediante ajuste fino (*finetune*) a partir del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 42, sobre 108 líneas reales del corpus Pinkas repartidas en 3 páginas de adaptación. Su tamaño es de 5.329.926 parámetros (metadatos del Hub), es decir, aproximadamente 5,3 millones de parámetros, lo que lo sitúa en la categoría de modelos muy ligeros para OCR especializado.

El modelo trabaja sobre texto manuscrito histórico del corpus Pinkas (documentos de la comunidad judía europea, según el dataset de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) y su tarea concreta es transcribir líneas de manuscrito a texto con una tasa de error de caracteres (CER) del 0,1682 y una tasa de error de palabras (WER) del 0,5264 sobre el conjunto de desarrollo de 3 páginas y 108 líneas con contraste estirado y decodificación greedy.

Es relevante ahora porque muestra una receta reproducible de ajuste fino controlado de un CRNN CTC para dominios de manuscrito muy concretos, publicada con licencia CC-BY-NC-SA-4.0 y con artefactos de evaluación (predicciones, log de entrenamiento y `results.json`) que permiten auditar la relación entre el entrenamiento y el conjunto de validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 (metadatos del Hub) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se indica cuantización) |
| Idiomas soportados | No disponible (el autor no declara idiomas; el corpus de entrenamiento es manuscrito histórico del Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN de 5,3 millones de parámetros con salida CTC, un diseño clásico para OCR de líneas: la parte convolucional extrae características de la imagen de la línea y la parte recurrente modela la secuencia antes de la capa CTC. El autor indica explícitamente que se trata de un "CRNN CTC reader" ajustado desde el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (semilla 42) sobre 108 líneas reales de 3 páginas de adaptación del corpus Pinkas.

El entrenamiento incorpora aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), con "A1 rotation fold 0", y deja como páginas retenidas `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá del Pinkas (108 líneas de adaptación) ni el uso de RLHF o DPO, que en un modelo de OCR no resulta aplicable.

## Capacidades

- Reconocimiento de texto manuscrito de línea (OCR de líneas) mediante decodificación CTC.
- Transcripción de imágenes de líneas manuscritas del dominio Pinkas, con conjuntos de evaluación con contraste estirado.
- Evaluación reproducible con decodificación greedy (CER 0,1682 y WER 0,5264 en dev).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe declarada.
- No se documenta modo de pensamiento, visión generalista ni audio: la única modalidad es imagen de línea a texto.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas manuscritas de las páginas retenidas y de páginas del dominio de entrenamiento, lo que permite indexar documentos comunitarios judíos para consulta y conservación; es adecuado porque se ha ajustado específicamente sobre 108 líneas reales de ese corpus.
- Prototipado de pipelines de HTR (handwritten text recognition) con recursos mínimos: sus 5,3 millones de parámetros permiten ejecutar inferencia en CPU o en GPU de gama baja, por lo que sirve para experimentar con preprocesado (estirar contraste) y decodificación greedy sin grandes inversiones de hardware.
- Evaluación de técnicas de aumento de datos en OCR: el run documenta el aumento activado (`pinkas_augment.py`) y el pliegue de rotación A1, de modo que se puede comparar frente a runs equivalentes del proyecto exp42 para medir el efecto del aumento.
- Aprendizaje de ajuste fino en dominios de manuscrito muy pequeños: como receta de partida para ajustar un lector CTC a un estilo de escritura concreto usando pocas decenas de líneas y un conjunto de páginas retenidas.
- Revisión académica reproducible: la publicación de `results.json`, `dev_predictions.tsv` y el log de entrenamiento permite auditar la CER/WER declaradas y detectar posibles solapamientos entre entrenamiento y validación.
- Integración básica en un pipeline de lectura de líneas: el lector puede combinarse con un detector de líneas externo para procesar páginas completas por segmentación previa, dado que el modelo trabaja a nivel de línea y no de página.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor | Configuración |
|---|---|---|---|
| Dev (3 páginas, 108 líneas) | CER | 0,1682 | Contraste estirado, decodificación greedy |
| Dev (3 páginas, 108 líneas) | WER | 0,5264 | Contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni otros) en la información disponible, ni comparativas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5.329.926 parámetros en safetensors (precisión no declarada), el peso de los parámetros es de aproximadamente 21 MB en FP32 y unos 10,7 MB en FP16/BF16, cifra calculada a partir del recuento de parámetros, no publicada por el autor.
- GPU recomendadas: no se indica ninguna; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso una CPU sería suficiente en la práctica.
- Cabe en GPU consumer: sí, según el tamaño de parámetros; no hay confirmación explícita del autor.
- Opciones de despliegue: no se indican en la información disponible (no se documenta vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p0augft-aug-f0k3p` | 5,33 M | No disponible | CER 0,1682 / WER 0,5264 en dev (108 líneas, Pinkas) | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas y 0 likes en el último dato |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (checkpoint base citado por el autor) | No disponible | No disponible | No disponible | No disponible | Referenciado por el autor; no se han verificado sus metadatos aquí |
| Otros lectores de manuscritos de la literatura HTR | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Vocabulario y dominio muy restringidos: el modelo se ha ajustado con 108 líneas reales del corpus Pinkas; su comportamiento fuera de ese dominio o con otros estilos de escritura no está caracterizado.
- Métricas de partida pobres para producción: un WER de 0,5264 sobre el conjunto de desarrollo indica que más de la mitad de las palabras se reconocen con algún error en la configuración greedy evaluada.
- Riesgo de alucinación: en un CRNN CTC la "alucinación" se manifiesta como inserciones o sustituciones de caracteres en zonas ambiguas del trazo; no hay calibración de confianza publicada.
- Posible solapamiento entre entrenamiento y evaluación: las páginas de adaptación son 3 y las páginas retenidas 6, ambas muy pocas; la evaluación no usó el conjunto de páginas retenidas completas, sino 3 páginas de desarrollo, por lo que la generalización a las páginas retenidas no está demostrada.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas; no es adecuada para integración en productos comerciales.
- El corpus Pinkas subyacente se cita como CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que la licencia del modelo añade restricciones adicionales respecto a los datos.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de 0,0 GB en el último dato, lo que sugiere que está publicado recientemente (creado el 2026-12-05 y actualizado el 2026-12-17); no hay evidencia de uso externo.
- No se declara pipeline ni idiomas en el Hub, por lo que la integración automática en frameworks estándar no está garantizada.
- No hay exactamente datos de cuantización ni de latencia; cualquier cifra de memoria o rendimiento debe medirse antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f0k3p
- Checkpoint base citado en la model card: `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (URL no disponible en la información proporcionada)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0 (URL directa no disponible en la información proporcionada)
- Artefactos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento y `exp42_pinkas/pinkas_augment.py`

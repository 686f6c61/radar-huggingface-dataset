# cyttic/exp42-crnn-p3augft-aug-cleansep-f1k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-cleansep-f1k3p-seed44` es un modelo de reconocimiento óptico de texto manuscrito (HTR) desarrollado por el usuario `cyttic` dentro de la serie experimental "exp42". Se trata de un lector CRNN (red neuronal convolucional recurrente) con decodificación CTC, especializado en transcripción de líneas manuscritas del corpus histórico Pinkas, un conjunto de manuscritos hebreos anotados publicado en Zenodo en 2019.

El modelo se obtiene mediante ajuste fino (finetune) a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed44`, con la semilla 44 y sobre 83 líneas reales de Pinkas procedentes de tres páginas de adaptación. Incorpora aumento de datos en tiempo de entrenamiento (rotación A1, fold 1) y separación de glifos (`cleansep`). No es un modelo de lenguaje generativo: su salida es una transcripción de caracteres a partir de una imagen de línea de texto.

Con 5.329.926 parámetros, es un modelo pequeño orientado a investigación y experimentación en HTR, con licencia MIT y pesos en formato safetensors. Su relevancia radica en el contexto de transcripción de manuscritos históricos, un dominio donde los modelos genéricos rinden peor y donde los checkpoints especializados y reproducibles (con datos, logs y predicciones de desarrollo publicados) resultan útiles para comparar metodologías.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada por imagen de línea) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (manuscrito hebreo del corpus Pinkas, según la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Semilla de entrenamiento | 44 |

## Arquitectura y entrenamiento

La arquitectura es un CRNN clásico con capas convolucionales para extracción de rasgos visuales, capas recurrentes para modelar la secuencia y una cabeza CTC para alinear imagen y transcripción sin segmentación previa. El modelo parte de un checkpoint preentrenado (`exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed44`) y se ajusta con 83 líneas reales del corpus Pinkas correspondientes a tres páginas de adaptación.

El entrenamiento usa aumento de datos activado (`exp42_pinkas/pinkas_augment.py`), con rotación A1 en el fold 1, y una estrategia de separación de glifos (`cleansep`). Las páginas retenidas para evaluación son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. Los datos provienen del dataset Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se indica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO (en un modelo CTC de visión no es esperable).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (HTR) mediante decodificación CTC.
- Transcripción de manuscritos históricos del corpus Pinkas.
- Decodificación greedy para evaluación (CER y WER reportados con decodificación greedy).
- Robustez parcial a variaciones mediante aumento de datos con rotación.
- Separación de glifos como parte del preprocesamiento/entrenamiento (`cleansep`).
- No dispone de generación de texto libre, razonamiento, tool calling, capacidades de agentes ni multimodalidad más allá de la entrada de imagen.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas de manuscritos hebreos del corpus Pinkas, permitiendo convertir imágenes en texto indexable para archivos y bibliotecas.
- Investigación en HTR: sirve como checkpoint reproducible (semilla 44, datos, logs y predicciones de desarrollo publicados) para comparar arquitecturas CRNN frente a modelos basados en transformers en transcripción manuscrita.
- Evaluación de técnicas de aumento de datos: al incluir aumento con rotación y separación de glifos, permite medir el impacto de estas técnicas en CER y WER sobre páginas retenidas.
- Línea base para ajuste fino en dominios históricos: su tamaño reducido (5,3 M de parámetros) permite ajustarlo rápidamente en GPU de consumo con nuevos conjuntos de manuscritos.
- Prototipado de pipelines de transcripción: integrable en flujos de procesado por línea (detección de línea y transcripción) para archivística y estudios genealógicos.
- Validación de metodología experimental: los archivos `results.json`, `dev_predictions.tsv` y el log de entrenamiento permiten auditar el rendimiento y reproducir el experimento en un entorno de investigación.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1538 | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación greedy |
| WER | 0,4893 | Dev: 3 páginas, 108 líneas, contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros en safetensors, la huella de pesos es de aproximadamente 21 MB en fp32, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no hay requisitos específicos publicados; por tamaño, cualquier GPU consumer (incluso integradas) es suficiente para inferencia.
- Cabe en GPU de consumo: sí, con margen amplio; no se especifican modelos concretos.
- Opciones de despliegue: no disponibles en la información proporcionada; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no se documenta integración con este CRNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (CRNN CTC para HTR) ni métricas de otros checkpoints de la serie exp42 más allá del checkpoint base del que deriva.

## Limitaciones y advertencias

- Entrenado con solo 83 líneas reales de Pinkas de tres páginas de adaptación: el riesgo de sobreajuste y de generalización limitada a otras páginas o manuscritos es alto.
- CER de 0,1538 y WER de 0,4893 en desarrollo indican una tasa de error considerable a nivel de palabra; no es apto para producción sin revisión humana.
- El rendimiento reportado se obtuvo con contraste estirado y decodificación greedy; cambios en el preprocesamiento pueden degradar los resultados.
- El dominio es exclusivamente manuscrito hebreo del corpus Pinkas; no se documentan capacidades multilingües ni de texto impreso.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o caracteres espurios propio de modelos CTC, sin mecanismo de confianza documentado.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas, CC-BY-4.0) imponen atribución al citar el corpus.
- No se documentan sesgos específicos, pero el modelo hereda los sesgos del corpus de entrenamiento.
- Modelo sin descargas ni likes en el momento de la ficha: ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleansep-f1k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k-seed44
- Dataset Pinkas (Zenodo, 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada; referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*.

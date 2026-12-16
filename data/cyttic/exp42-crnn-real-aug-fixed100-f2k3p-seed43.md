# cyttic/exp42-crnn-real-aug-fixed100-f2k3p-seed43

## Resumen

`exp42-crnn-real-aug-fixed100-f2k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) de tipo CRNN con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un experimento piloto (exp42) del proyecto Pinkas, orientado a la lectura de líneas de texto manuscrito histórico en hebreo procedentes del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). El modelo se ha entrenado desde cero con 83 líneas reales de 3 páginas adaptadas y con aumento de datos activado durante el entrenamiento.

El checkpoint corresponde a la ejecución `crnn_f2k3p_real_aug_fixed100_s43` con semilla 43 y un calendario fijo de 100 épocas. No es un modelo de propósito general ni un modelo de lenguaje: es un lector CRNN especializado en una tarea muy concreta de transcripción de líneas manuscritas. Su relevancia es principalmente metodológica, como punto de referencia reproducible dentro de una línea de experimentos sobre OCR de manuscritos históricos.

El modelo tiene 5.329.926 parámetros en pesos safetensors, licencia MIT y un tamaño de repositorio que ronda los 0,0 GB en los metadatos del Hub. No se dispone de información sobre arquitectura detallada más allá de la designación CRNN con CTC, ni sobre idiomas declarados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el dataset de entrenamiento es manuscrito historico en hebreo (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, un esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características de la imagen de la línea y una componente recurrente modela la secuencia antes de la capa CTC que alinea la salida con la transcripción. El modelo se ha entrenado desde cero (finetune from scratch) con semilla 43 sobre 83 líneas reales del dataset Pinkas correspondientes a 3 páginas adaptadas.

El entrenamiento incluye aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`, con una rotación A1 y fold 2. El calendario es fijo a 100 épocas y el modelo final se selecciona sin usar las páginas de desarrollo para elegir checkpoint ("the dev pages chose nothing"). Las páginas retenidas para evaluación son pinkas:Page 112_2, 127_2, 131_1, 116_2, 105_2 y 113_1. El conjunto de desarrollo consta de 3 páginas y 108 líneas, con contraste estirado y decodificación greedy. No se mencionan datos sobre número de tokens, composición del dataset más allá de las líneas indicadas, ni etapas de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de líneas de texto manuscrito histórico en imágenes, mediante CRNN y decodificación CTC.
- Salida de transcripción alineada a nivel de carácter (apta para métricas CER y WER).
- Entrenamiento y evaluación sobre el dataset Pinkas (manuscrito histórico en hebreo).
- Aumento de datos integrado en el pipeline de entrenamiento (rotación A1, fold 2).
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas ni de modo de razonamiento (thinking mode), visión general, audio o generación de texto libre.

## Casos de uso

- Transcripción de líneas manuscritas históricas en hebreo: el modelo recibe una imagen de línea y devuelve una secuencia de caracteres mediante CTC, adecuado para digitalización de archivos Pinkas con post-procesado y corrección humana.
- Línea base reproducible en investigación de OCR histórico: al fijar semilla 43, 100 épocas y un conjunto de páginas retenidas, sirve como referencia para comparar variantes de aumento de datos o arquitecturas CRNN.
- Evaluación de pipelines de preprocesado: el modelo permite medir el impacto de técnicas como el estirado de contraste (contrast-stretched) sobre CER y WER en las 108 líneas de desarrollo.
- Prototipado de lectores CTC para manuscritos: su tamaño reducido (5,3 M de parámetros) facilita iterar rápidamente en experimentos de ajuste de hiperparámetros y aumento de datos.
- Análisis de errores por carácter y palabra: las predicciones de desarrollo (`dev_predictions.tsv`) permiten estudiar patrones de confusión y guiar mejoras en el dataset de entrenamiento.
- Docencia y formación en OCR: el modelo y sus artefactos (log de entrenamiento, resultados, predicciones) constituyen un ejemplo completo y pequeño para explicar CRNN y CTC en un curso o taller.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.4742 |
| WER (dev) | 0.9548 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas o pocos cientos de MB, dado que el modelo tiene 5,3 M de parámetros y el repositorio ocupa aproximadamente 0,0 GB en el Hub; no se proporciona una cifra exacta.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no se especifica en la información.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos cientos de MB libres; no se detalla cuáles.
- Opciones de despliegue: no disponible; al ser un CRNN con pesos safetensors, requeriría cargar la arquitectura correspondiente desde el código del proyecto, no siendo compatible directamente con vLLM, Ollama o llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, el modelo pertenece a la familia de lectores CRNN-CTC para OCR de líneas, pero no se han facilitado parámetros, contexto ni rendimiento de alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f2k3p-seed43 | 5.329.926 | no disponible | CER 0.4742 / WER 0.9548 en dev | MIT | Hugging Face |
| Alternativas CRNN-CTC | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de 0.4742 y el WER de 0.9548 en desarrollo indican una precisión baja; el modelo no es apto para transcripción automática sin revisión humana.
- Entrenado con solo 83 líneas reales de 3 páginas adaptadas: riesgo alto de sobreajuste y de generalización pobre a otras páginas, estilos o manuscritos.
- Sesgos conocidos: no se documentan sesgos específicos, pero el dominio está restringido a manuscrito histórico en hebreo del dataset Pinkas.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de sustituciones y omisiones de caracteres propias de la decodificación CTC.
- Limitaciones de idioma y contexto: no se declaran idiomas en los metadatos del Hub; el alcance es el de líneas de texto, no de documentos completos ni de contexto conversacional.
- Restricciones de licencia: el modelo se publica con licencia MIT, pero el dataset Pinkas subyacente es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que su uso debe respetar la atribución del dataset.
- Caveat para producción: el calendario de entrenamiento es fijo a 100 épocas y no se seleccionó checkpoint con las páginas de desarrollo, lo que refuerza que se trata de un experimento piloto y no de un modelo listo para producción.
- No se proporciona información sobre cuantizaciones, latencias ni requisitos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f2k3p-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se ha proporcionado URL directa en la información disponible; referencia bibliográfica citada en la model card.
- Repositorio o código del proyecto `exp42_pinkas` (módulo `pinkas_augment.py`): no disponible como enlace en la información proporcionada.

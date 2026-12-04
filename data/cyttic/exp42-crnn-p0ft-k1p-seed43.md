# cyttic/exp42-crnn-p0ft-k1p-seed43

## Resumen

`exp42-crnn-p0ft-k1p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por el usuario cyttic dentro de una serie experimental denominada "Pinkas pilot (exp42)". Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, especializada en la lectura de líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos. El modelo es un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, entrenado con la semilla 43 y solo 12 líneas reales del corpus Pinkas procedentes de una página de adaptación.

Con 5.329.926 parámetros, es un modelo muy compacto orientado a una tarea concreta y de nicho: la transcripción de manuscritos históricos. No es un modelo generativo de propósito general, sino un lector de líneas (line reader) que produce secuencias de caracteres a partir de imágenes de texto. Su relevancia es limitada fuera del ámbito de la investigación en HTR (handwritten text recognition) sobre documentos históricos, y su rendimiento reportado en el conjunto de desarrollo es bajo (CER de 0,6250 y WER de 1,0019), lo que indica que se trata de un experimento preliminar más que de un modelo listo para producción.

El modelo se distribuye en formato safetensors bajo licencia MIT, con un tamaño de repositorio de 0,0 GB (es decir, menos de 100 MB), y no cuenta con descargas ni interacciones en el momento de la consulta. La documentación disponible es mínima y se limita a la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico para reconocimiento de texto en imágenes: capas convolucionales para extraer rasgos visuales de la línea de texto, seguidas de capas recurrentes que modelan la secuencia y una cabeza de salida CTC que alinea caracteres sin necesidad de segmentación explícita. El modelo parte del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y se ajusta con 12 líneas reales del corpus Pinkas correspondientes a una página de adaptación, con semilla 43.

El entrenamiento se realizó sobre datos del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). No se dispone de información sobre el número total de tokens, la composición detallada del dataset de preentrenamiento ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo. La innovación técnica es limitada: se trata de un ajuste fino de bajo volumen de datos sobre un lector CTC preexistente, con decodificación greedy en la evaluación.

## Capacidades

- Reconocimiento de líneas de texto manuscrito (HTR) sobre imágenes, produciendo secuencias de caracteres.
- Decodificación CTC greedy de la secuencia reconocida.
- Especialización en manuscrito histórico hebreo del corpus Pinkas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo de texto libre, por lo que no tiene capacidades conversacionales.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la lectura de imágenes de texto.
- Capacidades multilingües no documentadas.

## Casos de uso

- Investigación en HTR sobre manuscritos históricos: el modelo sirve como punto de partida experimental para estudiar el efecto del ajuste fino con pocas líneas reales sobre un lector CTC preentrenado.
- Transcripción asistida de documentos del corpus Pinkas: puede emplearse para generar transcripciones preliminares de líneas manuscritas que luego un humano revise, dado su CER elevado.
- Reproducción de experimentos: al incluir results.json, dev_predictions.tsv y el log de entrenamiento, permite replicar y auditar el experimento con semilla 43.
- Generación de datos sintéticos o aumentados: el checkpoint predecesor y este ajuste pueden usarse para comparar estrategias de adaptación de dominio en pipelines de HTR.
- Evaluación comparativa de arquitecturas CRNN-CTC: sirve como línea base de bajo coste computacional para contrastar con modelos HTR más grandes.
- Docencia y prototipado: por su tamaño reducido (5,3 M de parámetros) y licencia MIT, es adecuado para entornos educativos donde se quiera ilustrar el ciclo completo de un lector CTC.
- Integración en pipelines de digitalización de archivos: como etapa de pretranscripción en flujos que combinen OCR histórico con corrección humana posterior.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,6250 |
| WER (dev) | 1,0019 |
| Paginas dev | 3 |
| Lineas dev | 108 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (5,3 M de parámetros, aproximadamente 21 MB en fp32); en la práctica, el cuello de botella es la imagen de entrada, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo CRNN-CTC personalizado, requiere el código de inferencia del autor; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos transformer generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0ft-k1p-seed43 | 5,3 M | no aplica | HTR línea (Pinkas) | MIT | Hugging Face |
| Kraken (modelos HTR) | variable (decenas de M) | no aplica | HTR multiidioma | según modelo | Zenodo / HF |
| TrOCR (Microsoft) | ~334 M (base) | no aplica | OCR/HTR líneas | MIT | Hugging Face |
| modelos HTR del proyecto eScriptorium | variable | no aplica | HTR histórico | según modelo | Zenodo |

La comparación es aproximada: no se dispone de resultados de benchmarks comunes entre estos modelos en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Rendimiento bajo en el conjunto de desarrollo: CER de 0,6250 y WER de 1,0019 indican que más de la mitad de los caracteres se reconocen incorrectamente; no es apto para producción sin revisión humana.
- Entrenado con solo 12 líneas reales de adaptación, lo que limita severamente su generalización.
- Sesgos conocidos: no documentados, pero al estar especializado en un único corpus (Pinkas) probablemente no generalice a otros manuscritos, estilos o idiomas.
- Riesgo de alucinación: en modelos CTC, el equivalente es la producción de secuencias plausibles pero incorrectas; el WER superior a 1 sugiere inserciones frecuentes.
- Limitaciones de contexto e idioma: orientado a líneas de manuscrito hebreo del corpus Pinkas; no se documentan otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset, CC-BY-4.0) imponen atribución.
- Caveat para producción: el modelo no incluye pipeline estándar de despliegue y requiere código propio; su uso recomendado es experimental y de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k1p-seed43
- Checkpoint predecesor: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3235754 (referencia citada en la model card; URL no verificada en la información disponible)

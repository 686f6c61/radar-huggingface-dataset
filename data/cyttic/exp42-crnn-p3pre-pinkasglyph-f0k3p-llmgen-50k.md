# cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k

## Resumen

`cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) de manuscritos hebreos históricos, concretamente del corpus Pinkas. Lo desarrolla el usuario cyttic como parte de una serie de experimentos (exp42) orientados al reconocimiento de texto en documentos manuscritos sefardíes. A pesar del sufijo "llmgen" en el nombre, no se trata de un modelo de lenguaje generativo: es una red neuronal convolucional recurrente (CRNN) con decodificación CTC entrenada para transcribir líneas de texto manuscrito.

El modelo se ha entrenado desde cero sobre un conjunto sintético de glifos denominado `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`, con 5.329.926 parámetros totales y sin aumentación de datos en tiempo de entrenamiento. El resultado es un modelo experimental con un rendimiento muy limitado: un CER de 0,5674 y un WER de 0,9987 sobre el conjunto de desarrollo, lo que indica que la transcripción es todavía muy deficiente y el modelo no está listo para uso en producción.

Su relevancia es fundamentalmente de investigación: documenta un intento de preentrenamiento desde cero sobre datos sintéticos para OCR de manuscritos hebreos, y sirve como punto de referencia para experimentos posteriores de la misma serie. No debe confundirse con un modelo de lenguaje: no genera texto libre, no razona y no soporta instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (manuscrito historico, corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC, el esquema clasico para reconocimiento de texto en imagenes: una pila de capas convolucionales extrae rasgos visuales de la linea de texto y una capa recurrente modela la secuencia de caracteres, que se decodifica con CTC sin necesidad de alineacion previa. El modelo se ha preentrenado desde cero (sin inicializacion a partir de otro checkpoint) sobre el conjunto sintetico `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`, generado a partir de glifos hebreos del corpus Pinkas.

El entrenamiento se realizo con semilla 42, sin aumentacion de datos en tiempo de entrenamiento, y se evaluo con validacion cruzada de 5 particiones (A1, fold 0). Las paginas retenidas para evaluacion son Page 127_1, Page 122_2, Page 113_2, Page 121_1, Page 114_2 y Page 116_1 del corpus Pinkas. El conjunto de desarrollo consta de 3 paginas (108 lineas) con estiramiento de contraste y decodificacion greedy. No se documentan en la model card detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset sintetico ni el uso de tecnicas de refinamiento (RLHF, DPO), que en un modelo OCR no aplican.

## Capacidades

- Reconocimiento de texto manuscrito hebreo en imagenes de lineas, mediante decodificacion CTC.
- Transcripcion de lineas de manuscritos del corpus Pinkas (documentos sefardies historicos).
- Entrenamiento desde cero sobre datos sinteticos de glifos, lo que permite estudiar el efecto del preentrenamiento sintetico en OCR de bajo recurso.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: esta especializado en hebreo manuscrito del corpus Pinkas.
- No dispone de modo de razonamiento (thinking), vision general, audio ni generacion de texto libre.
- Capacidad de OCR limitada: el CER de 0,5674 en desarrollo implica que mas de la mitad de los caracteres se transcriben incorrectamente.

## Casos de uso

- Investigacion en OCR de manuscritos hebreos: el modelo sirve como linea base reproducible (semilla 42, particion A1 fold 0) para comparar estrategias de preentrenamiento sintetico en la serie exp42 de cyttic.
- Estudio del efecto de datos sinteticos en OCR de bajo recurso: al entrenarse exclusivamente con glifos sinteticos, permite analizar la brecha entre dominio sintetico y manuscrito real midiendo CER y WER sobre paginas retenidas del Pinkas.
- Reproduccion de experimentos: la model card documenta paginas retenidas, conjunto de desarrollo y resultados, lo que facilita replicar la evaluacion con `dev_predictions.tsv` y `results.json`.
- Analisis de errores en transcripcion de manuscritos: con un WER proximo a 1,0, el modelo es util para estudiar patrones de fallo (confusion de glifos, segmentacion) mas que para transcribir.
- Docencia y divulgacion sobre pipelines CRNN-CTC: el modelo, pequeno (5,3 M de parametros) y con licencia MIT, es adecuado como ejemplo didactico de OCR clasico.
- Punto de partida para fine-tuning: al ser un checkpoint preentrenado desde cero con licencia permisiva, puede servir de inicializacion para experimentos posteriores con datos reales del Pinkas, aunque su rendimiento actual es muy bajo.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los del conjunto de desarrollo (3 paginas, 108 lineas, con estiramiento de contraste, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0,5674 |
| WER (word error rate) | 0,9987 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 5,3 M de parametros (aproximadamente 21 MB en fp32).
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en tarjetas consumer como GTX 1060, RTX 3060, RTX 4090, asi como en A100 o H100.
- Cabe en GPU consumer y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un runtime de OCR compatible (por ejemplo, un script PyTorch propio); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k | 5,3 M | no aplica | CER 0,5674 en dev | MIT | Hugging Face |
| Modelos OCR CRNN-CTC genericos (p. ej. Kraken, Calamari) | variable | no aplica | no disponible | variable (mayoria GPL o MIT) | amplia |
| Modelos OCR de manuscritos hebreos basados en transformers (p. ej. TrOCR ajustado) | cientos de millones | no aplica | no disponible | variable | variable |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. La comparativa anterior es orientativa por categoria, no por resultados medidos.

## Limitaciones y advertencias

- Rendimiento muy bajo: CER de 0,5674 y WER de 0,9987 en desarrollo; el modelo no es apto para transcripcion en produccion.
- Entrenado exclusivamente con datos sinteticos y sin aumentacion, lo que probablemente explica la gran brecha con manuscritos reales.
- Especializado en un unico dominio (corpus Pinkas) y un unico idioma (hebreo manuscrito); no generaliza a otros idiomas ni a texto impreso.
- No es un modelo de lenguaje: no admite instrucciones, no genera texto libre y no soporta tool calling ni agentes.
- Riesgo elevado de alucinacion en el sentido de transcripciones incorrectas y segmentaciones erroneas, dado el WER proximo a 1,0.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias; el bajo rendimiento hace desaconsejable cualquier uso comercial directo.
- El conjunto de datos Pinkas subyacente tiene licencia CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que conviene citar la fuente original al reutilizar datos derivados.
- El nombre incluye "llmgen", lo que puede inducir a error: no es un modelo generativo de lenguaje.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus historico concreto puede heredar sesgos de ese material.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k
- Dataset sintetico referenciado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-f0k3p-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se dispone de URL directa en la informacion proporcionada.

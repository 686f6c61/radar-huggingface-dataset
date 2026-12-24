# cyttic/exp42-crnn-p0augft-aug-f0k12p-seed44

## Resumen

`exp42-crnn-p0augft-aug-f0k12p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte del proyecto experimental "exp42", orientado al reconocimiento de texto manuscrito histórico en el corpus *Pinkas* (registros comunitarios manuscritos en hebreo, según la referencia al dataset de Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). El modelo es un finetune del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, entrenado con semilla 44 sobre 428 líneas reales de 12 páginas de adaptación.

El modelo tiene 5.329.926 parámetros (unos 5,3 millones), lo que lo sitúa en la gama ultraligera: está diseñado para tareas muy acotadas de transcripción de líneas manuscritas, no para generación de texto libre. Su relevancia radica en que demuestra un flujo de adaptación de bajo coste (few-shot con 428 líneas) sobre un modelo base ya preentrenado, lo que permite ajustar el lector a páginas concretas de un corpus histórico con muy pocos datos etiquetados.

La versión publicada reporta en el conjunto de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy) un CER de 0,1064 y un WER de 0,3668. El repositorio contiene `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento. La licencia es CC-BY-NC-SA-4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (reconocimiento de texto por linea, convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (OCR de imagenes de linea; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el corpus de entrenamiento es manuscrito hebreo (Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN CTC reader: una red convolucional que extrae caracteristicas visuales de la imagen de una linea manuscrita, seguida de una capa recurrente que modela el orden secuencial de los glifos, con decodificacion CTC (Connectionist Temporal Classification) para alinear imagen y transcripcion sin segmentacion a nivel de caracter. El numero de parametros (5,3 M) confirma una arquitectura compacta, adecuada para inferencia en CPU o GPU de gama baja.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y realiza un finetune con semilla 44 sobre 428 lineas reales de Pinkas extraidas de 12 paginas de adaptacion. Se aplico aumentacion de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y un esquema de validacion con rotacion de folds; en concreto, el fold A1 mantiene como paginas reservadas: `pinkas:Page 127_1`, `Page 122_2`, `Page 113_2`, `Page 121_1`, `Page 114_2` y `Page 116_1`. No se documentan en la informacion disponible el numero de tokens/epochs, la composicion exacta del dataset de preentrenamiento ni el uso de RLHF o DPO (no aplica a un modelo OCR).

## Capacidades

- Transcripcion de texto manuscrito por lineas (OCR de linea) mediante decodificacion CTC.
- Reconocimiento de escritura historica perteneciente al corpus Pinkas, con las particularidades graficas de ese manuscrito.
- Adaptacion con pocos datos: el finetune se realizo sobre 428 lineas, lo que muestra capacidad de ajuste rapido a un dominio acotado.
- Decodificacion greedy en el codigo de evaluacion (contraste estirado en las imagenes de desarrollo).
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision general.
- No hay soporte documentado de tool calling, function calling ni agentes multi-paso.
- No hay informacion sobre capacidades multilingues mas alla del corpus de entrenamiento.
- No tiene modo de razonamiento con etiquetas think ni capacidades de audio.

## Casos de uso

- Digitalizacion de archivos historicos: transcribir lineas de paginas de Pinkas y similares para crear indices buscables; el modelo es adecuado porque esta finetuneado especificamente sobre escritura manuscrita de ese corpus.
- Pipelines de investigacion genealogica: procesar volcados de imagenes de registros para extraer nombres y fechas, aprovechando que el modelo consume lineas ya segmentadas y devuelve transcripciones.
- Prototipado con pocos datos: usar el modelo base `cyttic/exp42-crnn-p0pre-...` y adaptarlo con unas cientos de lineas etiquetadas para nuevos folios, reduciendo el coste de anotacion.
- Correccion asistida por humanos: desplegar el OCR como primera pasada y revisar manualmente las lineas con mayor tasa de error, ya que el WER de desarrollo (0,3668) es aun alto y hace necesaria la revision en produccion.
- Evaluacion comparativa de tecnicas de aumentacion: el modelo forma parte de una serie de experimentos (aug/no-aug, folds, seeds) que sirve como referencia para medir el impacto de la aumentacion en OCR de manuscritos.
- Investigacion academica en OCR historico: por su licencia CC-BY-NC-SA-4.0, encaja en trabajos academicos no comerciales donde se necesita un baseline ligero y reproducible (semilla fijada, fold documentado).
- Despliegue en entornos con pocos recursos: sus 5,3 M de parametros permiten ejecutar inferencia en CPU, por ejemplo en un servidor modesto que procese un lote nocturno de imagenes.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto de desarrollo: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.1064 |
| WER (dev) | 0.3668 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos en tareas estandar (MMLU, HumanEval, GSM8K, etc.), al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: muy baja por el tamano (5,3 M de parametros, aproximadamente 21 MB en fp32). No hay cifras oficiales; la inferencia cabe con holgura en cualquier GPU de consumo actual.
- GPU recomendadas: no se especifican. Al ser un modelo compacto, cualquier GPU consumer (por ejemplo RTX 3060 o superiores) o incluso CPU es suficiente.
- Cabe en GPU de consumo: si, sin restricciones relevantes de memoria.
- Opciones de despliegue: el formato es safetensors; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo OCR). Habria que usar un runtime de inferencia compatible con la arquitectura CRNN del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para otros modelos de la misma categoria (OCR de manuscritos por linea). Como referencia interna, el propio proyecto cita el checkpoint base `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`:

| Modelo | Parametros | Contexto | CER (dev) | Licencia |
|---|---|---|---|---|
| exp42-crnn-p0augft-aug-f0k12p-seed44 | 5.329.926 | no aplica | 0.1064 | CC-BY-NC-SA-4.0 |
| exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | no disponible | no aplica | no disponible | no disponible |

Otras alternativas de OCR historico (por ejemplo, los modelos de Kraken o Transkribus, que no forman parte de esta busqueda) no se incluyen por no haber datos en la informacion disponible.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obliga a atribucion y a compartir derivados bajo la misma licencia.
- Rendimiento limitado: WER de 0,3668 en desarrollo indica que aproximadamente uno de cada tres errores a nivel de palabra; no es apto como transcritor sin revision humana.
- Entrenamiento muy acotado: 428 lineas reales de 12 paginas; el rendimiento fuera de las paginas y del estilo del corpus Pinkas no esta garantizado.
- Riesgo de sobreajuste al estilo de las paginas de adaptacion y a la escritura de ese manuscrito concreto.
- Capacidad de generalizacion a otros idiomas o escrituras no documentada; los idiomas soportados figuran como no disponibles.
- Sesgos: no hay evaluacion documentada de sesgos, pero un corpus de un unico manuscrito historico puede reflejar sus particularidades ortograficas.
- Riesgo de alucinacion en transcripcion: en OCR, los errores pueden pasar por texto plausible (especialmente con WER alto), lo que exige validacion.
- Datos de preentrenamiento y de evaluacion limitados en metadatos; faltan detalles de cuantizacion, rendimiento y reproducibilidad fuera del proyecto.
- El codigo de evaluacion aplica estirado de contraste y decodificacion greedy; resultados con distinto preprocesado pueden variar.
- Repositorio con 0 descargas y 0 likes en la fecha consultada: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f0k12p-seed44
- Checkpoint base citado: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa.

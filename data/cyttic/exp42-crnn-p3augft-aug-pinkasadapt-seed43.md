# cyttic/exp42-crnn-p3augft-aug-pinkasadapt-seed43

## Resumen

exp42-crnn-p3augft-aug-pinkasadapt-seed43 es un modelo de reconocimiento optico de caracteres (OCR) especializado en escritura manuscrita historica hebrea, concretamente en el corpus Pinkas. Lo desarrolla el usuario cyttic como parte de la serie experimental exp42, enfocada en lectores basados en redes neuronales convolucionales recurrentes (CRNN) con decodificacion CTC. El modelo no es un modelo de lenguaje generativo: es un lector de lineas de texto que convierte imagenes de lineas manuscritas en transcripciones.

Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` con semilla 43, entrenado sobre 564 lineas reales del dataset Pinkas correspondientes a 18 paginas adaptadas, con aumento de datos activado durante el entrenamiento. El modelo alcanza un CER de 0,0888 y un WER de 0,3141 sobre el conjunto de desarrollo (3 paginas, 108 lineas) con decodificacion greedy.

Su relevancia radica en la escasez de herramientas de OCR de codigo abierto para manuscritos historicos en hebreo y en la publicacion de pesos, predicciones de desarrollo y registro de entrenamiento, lo que permite reproducir y comparar experimentos dentro de la serie exp42.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por linea, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a escritura manuscrita hebrea del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, un diseno habitual en OCR de lineas: una pila convolucional extrae caracteristicas visuales de la imagen de la linea y una red recurrente modela la secuencia, con una cabeza de salida entrenada mediante la funcion de perdida CTC. El checkpoint es un ajuste fino del modelo `exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` con la semilla 43.

El entrenamiento utiliza 564 lineas reales del dataset Pinkas distribuidas en 18 paginas adaptadas, con aumento de datos (script `exp42_pinkas/pinkas_augment.py`). El conjunto de desarrollo consta de 3 paginas (108 lineas) con estirado de contraste aplicado y decodificacion greedy. El repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, lo que permite auditar el procedimiento. Los datos proceden del Pinkas Dataset publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito linea a linea mediante decodificacion CTC.
- Generacion de transcripciones secuenciales a partir de imagenes de lineas del corpus Pinkas.
- Robustez parcial mediante aumento de datos en el entrenamiento (variaciones controladas de contraste y morfologia).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades de vision general ni de audio: es un OCR de linea especializado.
- El soporte multilingue no esta documentado; el dominio observado es el hebreo historico manuscrito.

## Casos de uso

- Digitalizacion de registros historicos (pinkasim) hebreos: el modelo convierte imagenes de lineas de manuscrito en transcripciones, reduciendo la transcripcion manual en archivos de comunidades judias historicas.
- Investigacion historica cuantitativa: permite procesar lotes de lineas de documentos del corpus Pinkas para busquedas de palabras clave y estadisticas textuales a escala, algo inviable con transcripcion manual.
- Generacion de datos de entrenamiento adicionales: sus predicciones sobre lineas nuevas pueden servir como pseudoetiquetas para el reentrenamiento de lectores CRNN, con revision humana posterior.
- Evaluacion comparativa de aumentos de datos: el checkpoint y su registro permiten aislar el efecto del aumento y la semilla 43 frente a otros runs de la serie exp42.
- Transcripcion asistida en entornos de archivo: su CER de 0,0888 en desarrollo implica que aproximadamente uno de cada once caracteres requiere correccion, viable como borrador asistido para transcriptores expertos.
- Analisis paleografico experimental: la salida linea a linea con predicciones en `dev_predictions.tsv` permite estudiar patrones de error (confusiones de glifos, ligaduras) y ajustar vocabularios o postprocesado.
- Prototipado de pipelines OCR para manuscritos hebreos en entornos academicos con los pesos abiertos en formato safetensors.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| CER | 0,0888 | Dev: 3 paginas, 108 lineas, estirado de contraste, greedy |
| WER | 0,3141 | Dev: 3 paginas, 108 lineas, estirado de contraste, greedy |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Por el tipo de tarea, estas metricas no aplican; las relevantes son CER/WER, reportadas solo sobre el conjunto de desarrollo.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con 5,33 millones de parametros, el modelo es muy pequeno (peso del orden de 21 MB en FP32), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (p. ej. GTX/RTX) o incluso CPU para lotes pequenos; en produccion, GPUs de clase T4 o superiores aportaran troughput loteado.
- Cabe en consumer GPU: si, con margen amplio.
- Opciones de despliegue: no disponible en la informacion proporcionada; los pesos estan en safetensors, por lo que requiere cargarlos con PyTorch o una libreria compatible; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en el contexto proporcionado. Los lectores CRNN CTC de la misma serie exp42 (p. ej. `exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k`, checkpoint base del que deriva) son los referentes mas directos, pero no hay datos de rendimiento publicados de ellos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-pinkasadapt-seed43 | 5.329.926 | no aplica | CER 0,0888 / WER 0,3141 (dev, 3 paginas) | CC-BY-NC-SA-4.0 | Hugging Face (cyttic) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial, y las obras derivadas deben compartirse bajo la misma licencia con atribucion.
- Modelo experimental de investigacion: identificado como run experimental (exp42, seed 43), sin validacion fuera del conjunto de desarrollo.
- Conjunto de desarrollo muy reducido (3 paginas, 108 lineas): las metricas CER/WER tienen alta varianza y no garantizan generalizacion a otras manos, epocas o calidades de escaneo.
- Sin datos de idiomas ni de dominio fuera del corpus Pinkas: el rendimiento en otros manuscritos hebreos o en otros idiomas no esta documentado.
- Riesgo de confusiones de glifos en escritura historica; el WER de 0,3141 indica que aproximadamente una de cada tres palabras tiene algun error.
- No es un modelo generativo: no responde instrucciones ni realiza razonamiento, codigo o tool calling.
- Repositorio sin descargas ni likes registrados en el momento de la consulta; el tamano del repo aparece como 0.0 GB en los metadatos, detalle a verificar al descargar.
- Sin informacion sobre sesgos ni sobre el preprocesado exacto de las paginas fuera del estirado de contraste usado en desarrollo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/cyttic/exp42-crnn-p3augft-aug-pinkasadapt-seed43 (no disponible) — enlace correcto: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-pinkasadapt-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin URL directa proporcionada
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada

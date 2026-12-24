# cyttic/exp42-crnn-hhdaugft-aug-k1p

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-k1p` es un modelo de reconocimiento óptico de texto manuscrito (HTR) de tipo CRNN con decodificación CTC, publicado por el usuario cyttic dentro del proyecto «Pinkas pilot (exp42)». El modelo es un ajuste fino (finetune) del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42`, entrenado con semilla 42 sobre 12 líneas reales del conjunto Pinkas (1 página de adaptación) con aumento de datos activado. Su cometido es transcribir líneas de manuscrito hebreo histórico procedentes del corpus Pinkas (registros comunitarios de la Edad Moderna).

Con 5.329.926 parámetros, se trata de un modelo compacto orientado a una tarea muy específica: la lectura de líneas manuscritas en un dominio documental concreto. Su relevancia es experimental y no generalista: documenta el efecto de un ajuste fino con pocos datos en un lector CRNN previamente entrenado, y publica métricas de desarrollo (CER 0,3730 y WER 0,8825 en 108 líneas de 3 páginas) que sirven como línea base de referencia para futuros experimentos del proyecto.

La licencia es CC-BY-NC-SA-4.0, lo que restringe el uso comercial y exige atribución y compartir igual. El repositorio no declara idiomas, pipeline ni cuantizaciones; los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el corpus de entrenamiento es manuscrito hebreo historico del dataset Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el patron clasico de un lector de lineas CRNN: una pila convolucional que extrae rasgos de la imagen de la linea, seguida de una capa recurrente que modela la secuencia y una cabeza de salida entrenada con perdida CTC, lo que permite alinear la secuencia de caracteres sin segmentacion previa. La decodificacion empleada en evaluacion es greedy (sin busqueda de haz ni modelo de lenguaje).

El entrenamiento parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y aplica un ajuste fino con semilla 42 sobre 12 lineas reales del corpus Pinkas, provenientes de 1 pagina de adaptacion. Se activo aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. La evaluacion se realizo sobre 3 paginas de desarrollo (108 lineas) con estirado de contraste y decodificacion greedy, obteniendo CER 0,3730 y WER 0,8825. No se documenta el numero de tokens ni la composicion completa del conjunto de preentrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo CTC de este tipo).

## Capacidades

- Transcripcion de lineas de texto manuscrito en imagenes, emitidas como secuencia de caracteres mediante decodificacion CTC.
- Reconocimiento sobre escritura manuscrita historica del dominio Pinkas (registros comunitarios), con estirado de contraste como preprocesado evaluado.
- Decodificacion greedy; no se documenta busqueda de haz ni integracion con modelo de lenguaje.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision general fuera de la tarea HTR.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingue declarada; el modelo esta especializado en el dominio del corpus Pinkas.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion asistida de libros de registros comunitarios historicos (Pinkas): el lector CRNN convierte recortes de linea en texto, y su CER de desarrollo (0,3730) permite usarlo como primera pasada sobre la que un revisor humano corrige.
- Digitalizacion masiva de fondos archivisticos con lineas manuscritas: al ser un modelo de 5,3 millones de parametros, se ejecuta en CPU y permite procesar lotes grandes sin GPU dedicada.
- Linea base de investigacion en HTR: el checkpoint y sus `dev_predictions.tsv` permiten reproducir el experimento exp42 y comparar tecnicas de aumento de datos o adaptacion con pocos ejemplos.
- Extraccion de entidades asistida tras la transcripcion: al producir una secuencia de caracteres por linea, se puede encadenar un paso posterior de anotacion (fechas, nombres, importes) cuando la calidad del CER lo permite.
- Herramienta de correccion interactiva en aplicaciones de archivo: el modelo sirve de motor de lectura por linea para un editor humano, con el texto propuesto como sugerencia.
- Generacion de datos etiquetados en dominios historicos con rotulos escasos: el ajuste fino con 12 lineas reales y aumento de datos demuestra una via para adaptar un lector preentrenado con anotacion minima.
- Evaluacion comparativa de lectores CRNN: como checkpoint pequeño, permite medir el impacto de semillas, paginas de adaptacion y aumento de datos en el mismo corpus de desarrollo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / condicion |
|---|---|---|
| CER | 0,3730 | 3 paginas de desarrollo, 108 lineas, contraste estirado, decodificacion greedy |
| WER | 0,8825 | 3 paginas de desarrollo, 108 lineas, contraste estirado, decodificacion greedy |
| Numero de parametros | 5.329.926 | Metadatos del Hub |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros): el modelo es especifico de HTR y no se documentan comparaciones cuantitativas con otros lectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; por el tamano del modelo (5,3 millones de parametros, unos 21 MB en float32 en safetensors), la inferencia cabe con holgura en cualquier GPU de consumo y tambien en CPU.
- GPU recomendadas: no disponibles; no se requieren GPU de datacenter (A100, H100) para un modelo de esta escala.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo, y con toda probabilidad en CPU; no se documentan cifras medidas.
- Opciones de despliegue: no disponibles; el repositorio solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento. No se documenta exportacion a GGUF, ONNX ni scripts de inferencia para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-hhdaugft-aug-k1p | 5.329.926 | HTR de lineas del corpus Pinkas; CER 0,3730 y WER 0,8825 en desarrollo | Publicado (CER/WER de desarrollo) | CC-BY-NC-SA-4.0 | Hugging Face |
| cyttic/optionb-crnn-hhdonly-aug-s42 (checkpoint base) | no disponible | HTR de lineas; usado como punto de partida del ajuste fino | No disponible en la informacion | no disponible | Referenciado en la model card |
| Otros modelos HTR historico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos cuantitativos de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El ajuste fino se realizo con solo 12 lineas reales, procedentes de 1 pagina: existe riesgo alto de sobreajuste y de degradacion fuera de las condiciones de esas paginas.
- El CER de desarrollo es 0,3730 y el WER 0,8825: aproximadamente uno de cada tres caracteres se reconoce de forma erronea en dicho conjunto, por lo que la salida no es fiable sin revision humana.
- Las cifras de evaluacion se obtuvieron con contraste estirado y decodificacion greedy; otras condiciones de imagen o decodificacion pueden empeorar el resultado (no se documentan).
- No se declaran idiomas ni evaluaciones fuera del dominio Pinkas; no se debe asumir capacidad generalista de OCR ni multilingue.
- La licencia CC-BY-NC-SA-4.0 prohibe el uso comercial sin autorizacion y exige atribucion y compartir igual; cualquier producto con animo de lucro queda fuera de sus terminos.
- El corpus fuente (Pinkas Dataset, Zenodo 2019) se cita con licencia CC-BY-4.0; verificar la compatibilidad de licencias al redistribuir derivados.
- No se documenta calibracion de confianza, ni un pipeline oficial, ni versiones cuantizadas: en produccion supondria trabajo de integracion adicional.
- Riesgo de sesgo y de errores sistematicos en grafias, abreviaturas y caligrafia propios del corpus de entrenamiento, no medido en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k1p
- Checkpoint base citado: cyttic/optionb-crnn-hhdonly-aug-s42 (referencia en la model card; no se proporciona URL directa)
- Dataset Pinkas: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo, 2019 (CC-BY-4.0); referencia citada en la model card, sin URL concreta en la informacion disponible
- Script de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` (referencia en la model card, sin URL concreta)
- Artefactos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento
- No se han encontrado en la busqueda otros enlaces a papers, blogs, repositorios o demos.

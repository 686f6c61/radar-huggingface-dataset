# cyttic/exp42-crnn-p3augft-aug-f1k12p-seed43

## Resumen

`exp42-crnn-p3augft-aug-f1k12p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR/HTR) basado en una arquitectura CRNN con decodificación CTC, desarrollado por el usuario cyttic dentro del proyecto experimental exp42. El modelo está especializado en la transcripción de líneas de texto manuscrito del corpus Pinkas (manuscritos históricos hebreos documentados por Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) y se obtiene por ajuste fino del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` con la semilla 43.

El modelo se entrenó sobre 374 líneas reales del corpus Pinkas correspondientes a 12 páginas adaptadas, con aumento de datos activado durante el entrenamiento (rotación A1 con plegado 1). En el conjunto de desarrollo de 3 páginas (108 líneas, con estirado de contraste y decodificación greedy) el autor reporta un CER de 0.1050 y un WER de 0.3580.

Su relevancia actual es acotada y experimental: se trata de un checkpoint de investigación con 5.329.926 parámetros de pesos, licencia no comercial CC-BY-NC-SA-4.0, cero descargas y cero likes en el Hub. No dispone de pipeline declarado ni de idiomas especificados en los metadatos, y el tamaño del repositorio figura como 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC, orientada a reconocimiento de lineas de texto manuscrito (OCR/HTR) |
| Parametros totales | 5.329.926 (segun metadatos de pesos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision OCR, sin ventana de contexto de texto definida) |
| Tipos de cuantizacion | No disponibilidad documentada; el repositorio solo incluye safetensors en precision nativa |
| Idiomas soportados | No disponible (metadatos sin idioma; el corpus Pinkas contiene manuscritos hebreos, pero no se declara cobertura linguistica) |
| Licencia | cc-by-nc-sa-4.0 (Creative Commons Atribucion-NoComercial-CompartirIgual 4.0) |
| Formato de pesos | safetensors (fichero `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, un esquema clasico de HTR que combina extraccion de caracteristicas con capas convolucionales, modelado secuencial con capas recurrentes y decodificacion mediante Connectionist Temporal Classification (CTC). Esta combinacion permite mapear una imagen de linea de texto a una secuencia de caracteres sin necesidad de segmentacion previa a nivel de glifo, lo que encaja con manuscritos donde los trazos se solapan y la separacion entre letras es irregular.

El entrenamiento corresponde al run `crnn_f1k12p_p3augft_aug_s43` del proyecto exp42, iniciado como ajuste fino desde `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` con semilla 43 y 374 lineas reales del corpus Pinkas repartidas en 12 paginas adaptadas. El aumento de datos se realizo mediante `exp42_pinkas/pinkas_augment.py` con rotacion A1 y plegado 1. Las paginas reservadas para evaluacion son pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. No se documenta el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo CTC de vision).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (transcripcion de imagen a secuencia de caracteres) mediante decodificacion CTC.
- Transcripcion de lineas de manuscritos historicos del corpus Pinkas, con normalizacion de contraste en la evaluacion.
- Salida de secuencia textual a partir de imagen, sin segmentacion previa por palabra.
- Generacion de predicciones por linea exportables a TSV (el repositorio incluye `dev_predictions.tsv`).
- No dispone de capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Digitalizacion de manuscritos historicos: uso del modelo para transcribir lineas del corpus Pinkas y de manuscritos con trazado similar, aprovechando su entrenamiento especifico sobre 374 lineas reales de este dominio.
- Investigacion en HTR: servir como checkpoint de referencia y punto de partida para experimentos de ajuste fino o ablaciones sobre arquitecturas CRNN con CTC en documentos hebreos historicos.
- Reproduccion academica: el repositorio incluye el log de entrenamiento, `results.json` y las predicciones de desarrollo, lo que permite verificar el CER y WER reportados (0.1050 y 0.3580) por el autor.
- Evaluacion comparativa de aumentos de datos: el modelo incorpora variantes como rotacion A1 con plegado 1, util para medir el efecto del aumento en tareas de transcripcion de bajo numero de lineas (374).
- Generacion de transcripciones de desarrollo para revision manual: exportar `dev_predictions.tsv` y corregir con intervencion humana para producir texto de referencia en un pipeline editorial.
- Prototipado de OCR para documentos con tipografia historica: empleo como base para pipelines de digitalizacion que inspiren, recortan lineas y aplican el modelo, con cuantificacion de errores a nivel de caracter y palabra.
- Estudio de generalizacion con pocas lineas: servir de caso de estudio sobre limites de generalizacion cuando el entrenamiento se realiza con decenas o centenares de lineas.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son las metricas de desarrollo: CER 0.1050 y WER 0.3580 sobre 3 paginas (108 lineas) con estirado de contraste y decodificacion greedy. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1050 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0.3580 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

## Requisitos de hardware

- Con 5.329.926 parametros en safetensors, el checkpoint es compatible con inferencia en CPU y en GPU de gama baja.
- VRAM estimada: no disponible con precision; por el tamano de parametros (unos 5,3 millones), incluso en fp32 se situaria en una fraccion de GB (del orden de decenas de MB para los pesos), por lo que cabe en practicamente cualquier GPU consumer.
- GPU recomendadas: modelos con soporte CUDA estandar para aplicaciones de vision por computador (por ejemplo, RTX 3060 o superiores); GPU de datacenter no son necesarias.
- Cabe en GPU consumer de forma holgada: cualquier RTX reciente o incluso aceleradores de gama de entrada.
- Opciones de despliegue: inferencia con PyTorch o librerias de vision a partir del safetensors; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje y no aplican de forma directa).
- Latencia y throughput estimados: no disponibles; al ser un CRNN pequeno con salida CTC, la inferencia por linea es rapida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-f1k12p-seed43 | 5,33 M | No aplica (OCR) | CER 0.1050 / WER 0.3580 en dev (108 lineas) | CC-BY-NC-SA-4.0 | Hub, 0 descargas, 0 likes |
| exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k | No disponible | No aplica (OCR) | No disponible | No disponible | Checkpoint base citado por el autor |
| CRNN clasico para HTR (Shi et al.) | No disponible | No aplica (OCR) | No disponible en esta ficha | No disponible | Arquitectura de referencia en literatura |

No se dispone de datos suficientes para establecimiento de una comparativa cuantitativa con alternativas de la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir igual cualquier obra derivada, con atribucion.
- No hay pipeline declarado en el Hub ni idiomas especificados; la integracion automatica en pipelines de la plataforma puede no estar disponible.
- Entrenamiento muy limitado en volumen: 374 lineas reales de 12 paginas adaptadas, lo que restringe la generalizacion a documentos fuera de ese corpus o con estilos caligraficos diferentes.
- Las metricas de desarrollo (CER 0.1050, WER 0.3580) proceden de solo 3 paginas (108 lineas) y con preprocesado especifico (estirado de contraste, decodificacion greedy); no hay validacion en otros conjuntos.
- Riesgo de sobreajuste a las paginas fuente y al dominio Pinkas; el WER de 0.3580 indica que cerca de una de cada tres palabras de desarrollo se transcribe con algun error.
- No disponible el detalle de sesgos ni de distribucion de datos de entrenamiento; el corpus Pinkas es de documentos historicos en hebreo y podria arrastrar sesgos del material fuente.
- El modelo es un OCR de lineas, no un modelo de lenguaje: no admite instrucciones, tool calling ni generacion libre.
- Uso experimental y de investigacion: 0 descargas y 0 likes, sin pipeline, lo que sugiere un estado de prototipo no validado en produccion.
- Repositorio con tamano declarado de 0.0 GB, lo que puede indicar problemas de empaquetado o que los pesos no esten correctamente almacenados; conviene verificar los ficheros antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f1k12p-seed43
- Modelo base citado: cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k (referencia en la model card, sin URL completa en la informacion disponible)
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0), referencia bibliografica sin URL directa en la informacion disponible
- Ficheros del repositorio: model.safetensors, results.json, dev_predictions.tsv, train log (según la model card)

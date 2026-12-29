# cyttic/exp44-crnn-mishneh-pre-k9-f1-seed43

## Resumen

`exp44-crnn-mishneh-pre-k9-f1-seed43` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) publicado por el usuario `cyttic` en Hugging Face. Se trata de un lector CRNN (red convolucional recurrente) con cabecera CTC entrenado desde cero sobre 50.000 lineas sinteticas y evaluado sobre un manuscrito hebreo medieval: el *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV, escritura sefardi).

El modelo forma parte del experimento `exp44`, que aplica el metodo de paginas sin etiquetar con la configuracion `d_f1_pre_s43` (preentrenamiento desde cero, semilla 43, fold 1). Su relevancia es acotada pero tecnica: sirve como referencia reproducible para tareas de transcripcion de manuscritos hebreos en el marco de la HTR Winter School 2025 (grupo de hebreo) y demuestra el uso de datos sinteticos para preentrenar lectores CTC.

El repositorio pesa 0,0 GB en el Hub y acumula 0 descargas y 0 likes en el momento de la consulta. Los pesos suman 5.329.926 parametros segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por lineas de imagen, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea sobre escritura hebrea sefardi, segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CRNN con cabecera CTC, orientado a lectura de lineas manuscritas: la entrada es una imagen de linea y la salida una secuencia de caracteres decodificada de forma voraz (greedy). El modelo se preentrena desde cero (`pre`) con la semilla 43 y el fold 1 del conjunto de validacion.

El entrenamiento utilizo 50.000 lineas sinteticas generadas en el conjunto local `mt_glyph_d_f1_50k`. Segun la model card, las imagenes de linea y los conjuntos sinteticos no se publican en el repositorio. Las transcripciones provienen del grupo de hebreo de la HTR Winter School 2025 (coordinado por Bianca Plattner) con licencia CC BY-SA 4.0, y las imagenes del proyecto Ktiv (British Library / National Library of Israel).

## Capacidades

- Reconocimiento de texto manuscrito linea a linea sobre escritura hebrea sefardi.
- Decodificacion CTC voraz de secuencias de caracteres.
- Preentrenamiento desde cero con datos sinteticos como metodo de arranque para HTR de bajo recurso.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision generica, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Transcripcion asistida de manuscritos hebreos medievales: el modelo lee lineas de imagen del *Mishneh Torah* (Or. 10037) y produce transcripciones que un investigador puede revisar, con un CER de 0,2703 sobre el conjunto de desarrollo.
- Investigacion en HTR de bajo recurso: sirve como linea base reproducible (semilla 43, fold 1) para comparar estrategias de preentrenamiento con datos sinteticos frente a modelos preentrenados en corpus masivos.
- Generacion de datos sinteticos para HTR: el pipeline `mt_glyph_d_f1_50k` ilustra como preentrenar un lector CTC con 50.000 lineas sinteticas antes de ajustar sobre transcripciones reales.
- Evaluacion comparativa de lectores CTC: al tener menos de 5,4 millones de parametros, puede ejecutarse en CPU o en GPUs de gama baja y servir de control en barridos de hiperparametros.
- Integracion en herramientas de transcripcion academica: puede insertarse en un pipeline de segmentacion de lineas + decodificacion CTC + revision humana para digitalizar fondos de la British Library o la National Library of Israel.
- Docencia y formacion en HTR: el modelo y su configuracion permiten reproducir el flujo completo de entrenamiento y evaluacion (CER/WER) en cursos especializados.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas sobre el conjunto de desarrollo (2 paginas, 152 lineas, decodificacion greedy):

| Conjunto | CER | WER | Decodificacion |
|---|---|---|---|
| Desarrollo (2 paginas, 152 lineas) | 0,2703 | 0,8814 | Greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que la tarea no es de lenguaje general sino de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,33 millones de parametros, los pesos en safetensors ocupan del orden de decenas de megabytes (no se indica la precision exacta). El cuello de botella es la memoria de las imagenes de linea, no los parametros.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: no se documentan; al ser un CRNN con pesos safetensors, requeriria un entorno de inferencia propio (PyTorch o similar) con segmentacion previa de lineas. No hay soporte conocido de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna, el propio modelo define su linea base dentro del experimento `exp44` (configuracion `d_f1_pre_s43`, fold 1), pero no se ofrecen resultados de otros modelos HTR para contrastar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-pre-k9-f1-seed43 | 5.329.926 | no aplica | CER 0,2703 / WER 0,8814 (dev) | MIT | Hugging Face |
| Alternativas HTR para hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento sobre desarrollo es bajo: CER de 0,2703 y WER de 0,8814 con decodificacion voraz sobre solo 2 paginas (152 lineas), por lo que la salida requiere revision humana intensiva.
- El conjunto de evaluacion es muy pequeno (152 lineas, 2 paginas), de modo que las metricas tienen alta varianza y no garantizan generalizacion a otros manuscritos o escribas.
- Entrenado principalmente con 50.000 lineas sinteticas del conjunto local `mt_glyph_d_f1_50k`, no publicado; no se documenta ajuste fino posterior sobre transcripciones reales.
- Las imagenes de linea y los conjuntos sinteticos no estan publicados en el repositorio, lo que limita la reproduccion exacta del entrenamiento.
- La model card no detalla sesgos, idiomas soportados ni riesgos de alucinacion; al ser un modelo CTC de caracteres, los errores se manifiestan como inserciones, sustituciones y omisiones de caracteres, no como texto inventado a nivel semantico.
- Licencia MIT, sin restricciones documentadas para uso comercial; no obstante, las transcripciones de origen tienen licencia CC BY-SA 4.0 y las imagenes pertenecen a la British Library / National Library of Israel, por lo que debe revisarse la atribucion y las condiciones de uso de los datos fuente.
- No es un modelo de lenguaje: no admite prompts en texto, tool calling ni conversacion multi-turno.
- No disponible: datos de cuantizacion, latencia, throughput y soporte de frameworks de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f1-seed43
- Transcripciones HTR Winter School 2025 (grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imagenes): British Library / National Library of Israel (sin URL directa en la informacion proporcionada)

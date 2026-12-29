# cyttic/exp44-crnn-mishneh-pre-k9-f2

## Resumen

`exp44-crnn-mishneh-pre-k9-f2` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) desarrollado por el usuario cyttic y publicado en Hugging Face. Se trata de un lector CRNN con decodificacion CTC entrenado para transcribir lineas de manuscrito hebreo sefardi del siglo XV, concretamente de la *Mishneh Torah* conservada en la British Library (Or. 10037).

El modelo corresponde al experimento `exp44`, descrito en la model card como el segundo test del metodo de "paginas sin etiquetar" (unlabelled-pages method), ejecucion `d_f2_pre_s42`: prerrequisito de entrenamiento desde cero, semilla 42 y fold 2. El entrenamiento se realizo sobre 50.000 lineas sinteticas generadas localmente (conjunto `mt_glyph_d_f2_50k`), sin que las imagenes de linea ni los conjuntos sinteticos se publiquen en el repositorio.

Su relevancia es acotada pero especifica: es un artefacto de investigacion de un pipeline experimental de HTR aplicado a un corpus filologico concreto. Con 5.329.926 parametros y licencia MIT, esta orientado a tareas de transcripcion de manuscritos hebreos y no a proposito general. El modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (Convolutional Recurrent Neural Network) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el manuscrito objetivo es hebreo sefardi |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CRNN con cabeza CTC, un diseno clasico en HTR: una columna de capas convolucionales extrae caracteristicas de la imagen de la linea de texto, una capa recurrente modela la secuencia y la decodificacion CTC convierte las predicciones por fotograma en la transcripcion final sin necesidad de alinear caracteres. El modelo se entreno "from scratch" (sin pesos preentrenados) sobre 50.000 lineas sinteticas locales generadas para esta ejecucion (`mt_glyph_d_f2_50k`), dentro de la ejecucion `d_f2_pre_s42` con semilla 42 y fold 2.

El metodo experimental subyacente es el de "paginas sin etiquetar" (unlabelled-pages method) del experimento exp44, que parece combinar datos sinteticos con paginas no etiquetadas del manuscrito objetivo. La model card no detalla el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO; en un modelo CTC de este tipo el entrenamiento supervisado con etiquetas de linea CTC es el mecanismo estandar, pero el detalle no se documenta. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto manuscrito hebreo sefardi a nivel de linea (transcripcion linea a linea).
- Decodificacion greedy CTC sobre imagenes de linea; la model card reporta metricas en modo greedy.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues declaradas en los metadatos; el corpus de referencia es en hebreo.
- Sin capacidades de vision en sentido amplio, audio ni modo "thinking": el modelo es un lector HTR especializado y no un modelo multimodal general.

## Casos de uso

- Transcripcion asistida de manuscritos hebreos sefardies: el modelo procesa imagenes de linea y devuelve texto transcrito, sirviendo como primer borrador que un investigador revisa manualmente (la CER de 0,2957 en desarrollo indica que la revision humana es imprescindible).
- Generacion de transcripciones rough para indizacion y busqueda de corpus: aunque la precision es baja, el texto resultante puede indexarse para localizacion de folios y posterior consulta.
- Preetiquetado en un flujo de crowd-sourcing o correccion colectiva: las salidas del modelo pueden precargarse en una herramienta de anotacion para reducir el tiempo de transcripcion manual de la *Mishneh Torah* (Or. 10037).
- Reproduccion de investigacion en HTR: el modelo sirve como artefacto reproducible (semilla y fold documentados) del experimento exp44 sobre el metodo de paginas sin etiquetar.
- Benchmarking de pipelines HTR frente a variantes del mismo experimento (folds, semillas, preentrenamiento): permite comparar CER/WER en el mismo conjunto de desarrollo.
- Analisis paleografico cuantitativo: comparar errores del modelo entre paginas o manos puede orientar estudios de variacion de escritura sefardi.
- Entrenamiento incremental o fine-tuning posterior: con licencia MIT y pesos safetensors, puede usarse como inicializacion para reentrenar sobre lineas etiquetadas adicionales del mismo manuscrito.

## Benchmarks y rendimiento

Unico dato publicado en la model card, sobre 2 paginas de desarrollo (152 lineas), con decodificacion greedy:

| Conjunto | Lineas | Decodificacion | CER | WER |
|---|---|---|---|---|
| Paginas de desarrollo (2 paginas) | 152 | Greedy | 0,2957 | 0,9013 |

No se han publicado otros resultados de benchmarks en la informacion disponible. No se proporcionan comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 millones de parametros el modelo es muy pequeno y cabe holgadamente en tarjetas de consumo, pero la memoria real depende del tamano de las imagenes de entrada, que no se documenta.
- GPU recomendadas: cualquier GPU con soporte CUDA o incluso CPU; el cuello de botella sera el procesamiento de imagenes, no los pesos.
- Cabe en GPU de consumo: si, en cualquier RTX o similar, y probablemente en CPU.
- Opciones de despliegue: no documentadas; al ser un CRNN propio no hay conversiones a GGUF, vLLM, TGI ni Ollama disponibles en la informacion. Habria que ejecutar el codigo de inferencia del autor, que no se publica en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni resultados de benchmarks de terceros ni referencias a otros HTR hebreos). Se indica "no disponible".

## Limitaciones y advertencias

- Rendimiento muy bajo en el conjunto de desarrollo: CER de 0,2957 y WER de 0,9013 sobre 152 lineas, lo que hace inviable el uso sin revision humana.
- No se publican las imagenes de linea ni los conjuntos sinteticos, por lo que la reproducibilidad del entrenamiento y de la evaluacion queda limitada.
- La model card no documenta el pipeline de inferencia; el repositorio no contiene codigo visible en la informacion proporcionada.
- Especifico de un unico manuscrito (Or. 10037, *Mishneh Torah*, siglo XV, escritura sefardi); no hay evidencia de generalizacion a otros manuscritos, otras manos o hebreo impreso.
- Riesgo de sobreajuste al conjunto sintetico de generacion de glifos (`mt_glyph_d_f2_50k`) y a las condiciones de las 2 paginas de desarrollo.
- Posible sesgo derivado de la composicion del corpus sintetico y de la transcripcion de referencia (HTR Winter School 2025, grupo de hebreo, CC BY-SA 4.0); las discrepancias de criterio de transcripcion no se documentan.
- Licencia MIT en el modelo, pero las transcripciones de referencia estan bajo CC BY-SA 4.0 y las imagenes bajo derechos de The British Library / The National Library of Israel; revisar condiciones antes de redistribuir datos derivados.
- Metadatos incompletos: idiomas no declarados en el Hub, pipeline no disponible y 0 descargas registradas, lo que dificulta validar el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f2
- Transcripciones de referencia (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Imagenes de origen: proyecto "Ktiv", The British Library / The National Library of Israel (sin enlace directo en la informacion proporcionada)

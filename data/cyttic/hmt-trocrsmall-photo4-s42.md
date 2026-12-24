# cyttic/hmt-trocrsmall-photo4-s42

## Resumen

`cyttic/hmt-trocrsmall-photo4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en CTC, entrenado por el autor `cyttic` como parte de un estudio de aumento de datos denominado *htr-metrics-transfer*. El modelo se identifica como la variante `trocrsmall` con la augmentación `photo4` y la semilla 42, y esta especializado en hebreo (`he`).

El problema que resuelve es la transcripcion automatica de escritura manuscrita en hebreo mediante decodificacion voraz (greedy) sin modelo de lenguaje. Con 22.421.004 parametros y un tamano de repositorio de 0,1 GB, es un modelo compacto, adecuado para experimentacion y para pipelines de OCR/HTR ligeros.

Su relevancia radica en que documenta una ablacion concreta (augmentacion fotografica `photo4`) con metricas publicadas sobre el conjunto de test HHD Option-B (CER 0,1904, WER 0,6700), lo que permite reproducir y comparar tecnicas de aumento de datos en HTR. El desarrollo esta asociado al perfil `cyttic` en Hugging Face y la licencia `cc-by-nc-sa-4.0` restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo HTR con salida CTC; detalles del backbone no especificados) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica unicamente que el modelo usa decodificacion CTC (etiqueta `ctc`) y que corresponde a la variante `trocrsmall` con augmentacion `photo4` y semilla fija 42, dentro del estudio *htr-metrics-transfer*. No se detalla en la informacion disponible el tipo de backbone (por ejemplo, CRNN, transformer o híbrido), ni el numero de capas, ni la resolucion de entrada de las imagenes.

El entrenamiento se realizo sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores del conjunto de desarrollo, y se evaluo sobre el test HHD Option-B con decodificacion voraz y sin modelo de lenguaje. Los resultados reportados son CER 0,1904 y WER 0,6700, con detalles adicionales en `results.json` del repositorio. No se mencionan datos sobre volumen de tokens/trozos ni sobre tecnicas de refinamiento tipo RLHF/DPO, que no aplican directamente a este tipo de tarea.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imagenes de uno o varios renglones.
- Decodificacion CTC voraz (*greedy*), sin reranking con modelo de lenguaje.
- Salida de transcripcion lineal con metricas CER y WER evaluadas sobre el conjunto HHD Option-B.
- No soporta generacion de texto libre, razonamiento, codigo ni matematicas: es un modelo discriminativo de transcripcion.
- No hay soporte documentado de tool calling, modo agente ni capacidades multimodales mas alla de la imagen de entrada propia del HTR.
- Capacidad multilingue limitada al hebreo (`he`), segun los metadatos del Hub.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: el modelo puede transcribir imagenes de manuscritos para alimentar bases de datos documentales, gracias a que su entrenamiento incluye la augmentacion `photo4`, orientada a variaciones fotograficas de captura.
- Procesamiento de formularios manuscritos en hebreo: integrado en un pipeline de OCR que recorta renglones y aplica el modelo HTR para extraer texto antes de una etapa de validacion.
- Estudio de ablaciones de aumentacion de datos: el modelo sirve como punto de comparacion concreto (semilla 42, augmentacion `photo4`) frente a otras variantes del estudio *htr-metrics-transfer` para medir el efecto de cada tecnica.
- Prototipado de sistemas de lectura para instituciones que manejan documentacion hebrea manuscrita, dado su tamano reducido (0,1 GB en disco) y consumo bajo.
- Extraccion de datos para investigacion en filologia o historia: transcripcion preliminar de corpus manuscritos para su posterior revisión humana.
- Evaluacion reproducible de metricas HTR: permite recalcular CER y WER sobre HHD Option-B con una configuracion concreta documentada, util en trabajos academicos comparativos.
- No se recomienda para aplicaciones comerciales en produccion debido a la licencia `cc-by-nc-sa-4.0` y a la ausencia de un modelo de lenguaje que reduzca errores en la decodificacion.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,1904 | 0,6700 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que la tarea es HTR y no de comprension general.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 0,2-0,5 GB en fp32 por los 22,4 millones de parametros, despreciable frente a modelos de lenguaje. No se ha medido oficialmente.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU sin problema por el tamano del modelo.
- Cabe en GPU consumer y en portatiles con GPU integrada.
- Opciones de despliegue: el repositorio usa safetensors; no hay conversion documentada a GGUF, ONNX ni a formatos de servidores como vLLM o TGI. El despliegue habitual seria cargando los pesos directly con la libreria del autor (no especificada).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay informacion suficiente para construir una comparativa con modelos HTR equivalentes en hebreo (por ejemplo, variantes del estudio HHD). Se puede mapear, dentro del propio proyecto, frente a:

| Modelo | Parametros | Idiomas | Licencia | CER en HHD Option-B |
|---|---|---|---|---|
| cyttic/hmt-trocrsmall-photo4-s42 | 22.421.004 | he | cc-by-nc-sa-4.0 | 0,1904 |
| Otras variantes del estudio htr-metrics-transfer | no disponible | he | no disponible | no disponible |

Comparativa con modelos de terceros: no disponible.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohibido el uso comercial y obliga a compartir las obras derivadas bajo la misma licencia.
- Idiosionoma unico: entrenado y evaluado solo para hebreo (`he`); no se garantiza su uso en otros alfabetos o idiomas.
- Decodificacion greedy sin modelo de lenguaje: el WER de 0,6700 indica un error elevado a nivel de palabra, lo que exige revision humana en aplicaciones reales.
- Riesgo de alucinacion en este tipo de modelo: aunque no es generativo en el sentido de `text-to-text`, las CTC pueden emitir caracteres plausibles pero incorrectos en imagenes difusas; el riesgo se manifiesta como errores de transcripcion.
- Entrenamiento con exclusion de los escritores del split de desarrollo: el rendimiento puede degradarse ante escritores o estilos no vistos, sesgo de dominio documentado en el propio experimento.
- Ausencia de documentacion sobre cuantizacion, procesamiento de imagen de entrada y dependencias del codigo de inferencia, lo que incrementa la friccion para reproducir resultados.
- Modelo con 0 descargas y 0 likes en el Hub en la fecha de los datos: baja validacion comunitaria y posible falta de mantenimiento.
- No se han publicado evaluaciones de sesgo ni de robustez fuera del conjunto HHD Option-B.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-photo4-s42
- Dataset de entrenamiento: `cyttic/hhd-optionb-split` (referenciado en la model card, sin URL directa en la informacion proporcionada)
- Archivo de resultados: `results.json` en el repositorio del modelo (URL no disponible)
- Paper, blog o demos: no disponible

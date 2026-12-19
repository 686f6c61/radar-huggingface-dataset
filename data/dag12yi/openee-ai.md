# dag12yi/openee-ai

## Resumen

OpenEE AI for CommWorld es un clasificador de comandos en ingles desarrollado por el usuario dag12yi, derivado de Google FLAN-T5-small y fine-tuneado para interpretar instrucciones en lenguaje natural dirigidas a un simulador de comunicaciones analogicas (CommWorld). El modelo recibe una clausula de texto y devuelve una de 59 etiquetas posibles (incluida una etiqueta de rechazo), que el sistema anfitrion debe validar contra el estado de la simulacion antes de aplicar cambios. No ejecuta codigo, no calcula formas de onda ni modifica estado por si mismo.

Tecnicamente es un encoder T5 con pooling medio enmascarado, layer normalization, dropout y una cabeza lineal de clasificacion nueva, exportado a ONNX opset 17 con pesos int8 por canal y activaciones float. El paquete de descarga pesa 38.350.031 bytes e incluye `controller.onnx`, el tokenizador y `labels.json`. La relevancia practica radica en su despliegue en navegador mediante ONNX Runtime Web, con latencias de 114-184 ms en CPU (mediana) sobre un Intel Core i5-1235U, lo que permite ejecutar la clasificacion localmente sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder T5 (FLAN-T5-small) con masked mean pooling, layer normalization y cabeza lineal de clasificacion |
| Parametros totales | No disponible (deriva de FLAN-T5-small; el paquete ONNX int8 pesa 35.906.001 bytes para `controller.onnx`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Maximo 40 tokens por clausula (hasta 6 clausulas por comando) |
| Tipos de cuantizacion | Int8 por canal con activaciones float32 (ONNX opset 17) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`controller.onnx`), tokenizador T5 (`tokenizer.json`, `tokenizer_config.json`), `labels.json` |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de Google FLAN-T5-small (revision `0fc9ddf78a1e988dac52e2dac162b0ede4fd74ab`), aplica masked mean pooling sobre las representaciones del encoder, seguido de layer normalization, dropout y una capa lineal que proyecta a 59 clases. La salida es un tensor `logits` de forma [batch, 59]. El entrenamiento se realizo en una Kaggle Tesla T4 durante cuatro epocas con AdamW, batch 80, cosine decay, seed 4836 y tasas de aprendizaje pico de 0.0001 para el encoder y 0.002 para el clasificador. El mejor checkpoint de validacion se exporto a ONNX opset 17 con cuantizacion int8 por canal.

El conjunto de entrenamiento consistio en 20.000 peticiones generadas sinteticamente (27.379 clausulas), con 1.200 peticiones de validacion y 1.200 de test. Las particiones separan frames de peticion completos y clausulas normalizadas. Antes de la clasificacion, cada numero decimal con signo se sustituye por la palabra `value`, manteniendo las unidades (por ejemplo, "Set carrier to 12 kHz" se convierte en "set carrier to value khz"). Esta normalizacion implica que los valores numericos invalidos pueden producir una etiqueta valida, por lo que la validacion numerica recae en el sistema anfitrion.

## Capacidades

- Clasificacion de comandos en ingles en una de 59 etiquetas, incluyendo una etiqueta de rechazo explicita.
- Procesamiento de hasta seis clausulas por comando, con segmentacion en fronteras de instruccion.
- Soporte de comandos sobre modo de modulacion (AM, DSB-SC, SSB, VSB, FM, PM), sintonizacion de portadora y receptor (4.500-15.000 Hz), frecuencia y amplitud de mensaje (200-2.400 Hz, 0,2-2 V), desviacion FM, indice AM, ratio VSB, ruido AWGN, potencia de transmision, seleccion de receptor y volumen.
- Soporte de comandos de exploracion (mapa de cobertura, modos de camara, interior de estacion, rayos X del receptor) y presets de CommWorld.
- Soporte de cambios relativos sobre un objetivo numerico previo, reset y undo.
- No soporta modulacion digital, interferidores arbitrarios, operaciones de ficheros ni comandos de microfono.
- No ejecuta codigo, no calcula formas de onda ni aplica cambios: el anfitrion debe validar la etiqueta contra el estado de la simulacion.

## Casos de uso

- Clasificacion de comandos en un simulador educativo de comunicaciones analogicas: el modelo recibe cada clausula del comando del usuario y devuelve una etiqueta que el anfitrion valida y aplica atomicamente sobre el estado de la simulacion. Es adecuado porque el dominio esta acotado a 59 etiquetas y el modelo se entreno con vocabulario de control especifico.
- Ejecucion en navegador sin backend: al distribuirse como ONNX y ejecutarse con ONNX Runtime Web, permite clasificar comandos localmente en el cliente. La latencia medida (mediana de 114-184 ms en CPU sobre Intel Core i5-1235U) es compatible con interaccion en tiempo real.
- Asistente de laboratorio para estudiantes de ingenieria electrica: el modelo traduce instrucciones en lenguaje natural ("Tune the car radio to the transmitter") a operaciones concretas sobre el simulador, reduciendo la barrera de entrada a la herramienta.
- Validacion de comandos multi-clausula: con soporte de hasta seis clausulas por peticion, permite procesar instrucciones compuestas ("Set message frequency to 500 Hz and amplitude to 2 volts") y aplicar el lote de forma atomica tras la validacion del anfitrion.
- Filtrado de peticiones no soportadas: la etiqueta de rechazo y el umbral de confianza de 0,5 permiten descartar comandos ambiguos o fuera de dominio antes de tocar el estado de la simulacion.
- Integracion en pipelines de evaluacion de simuladores: al ser un modelo pequeno y determinista en formato ONNX, puede incorporarse a pruebas automatizadas que verifican que el parser de comandos interpreta correctamente un conjunto de instrucciones de referencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de objetivo en validacion (grafo int8) | 97,88 % |
| Precision de objetivo en test (grafo int8) | 98,34 % (sobre 1.622 clausulas de test) |
| Validez de salida en test | 100 % |
| Precision de intencion gruesa en test | 98,34 % |
| Seleccion de campo numerico en test | 100 % |
| Peticiones multi-clausula con todos los objetivos correctos | 95,14 % |
| Rechazo de clausulas negativas en test | 76 de 103 (73,79 %) |
| Prueba manual de 38 comandos (primera ejecucion) | 25 de 26 peticiones soportadas aplicadas (96,15 %); 12 de 12 invalidas/ambiguas rechazadas |
| Prueba manual tras correccion del parser del anfitrion | 26 de 26 aplicadas (incluyendo 20 de 20 con comprobacion numerica y 13 de 13 multi-instruccion); 12 de 12 rechazadas |
| Latencia en navegador (Chromium 159, Intel Core i5-1235U, worker WASM caliente) | Mediana 184 ms (p95 324 ms) en ejecucion forzada en CPU; mediana 114 ms (p95 182 ms) en fallback automatico a CPU; 37 comandos calientes por ejecucion |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete ONNX int8 pesa 35.906.001 bytes para `controller.onnx` y el total de descarga es 38.350.031 bytes. El runtime puede consumir bastante mas memoria que los ficheros serializados.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en navegador con ONNX Runtime Web, con fallback a CPU.
- Cabe en cualquier equipo capaz de ejecutar un navegador moderno; no requiere GPU dedicada. La evaluacion se realizo en un Intel Core i5-1235U.
- Opciones de despliegue: ONNX Runtime Web (con WebGPU opcional; el runtime WebGPU anade un asset WASM de 28.747.738 bytes antes de compresion HTTP), tokenizador T5 y `labels.json`.
- Latencia y throughput estimados: mediana de 184 ms (p95 324 ms) en CPU forzada y mediana de 114 ms (p95 182 ms) en fallback automatico a CPU, sobre 37 comandos calientes por ejecucion en Chromium 159 para Linux e Intel Core i5-1235U. Los tiempos en frio incluyen carga local de assets e inicializacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenEE AI for CommWorld | No disponible (deriva de FLAN-T5-small) | 40 tokens por clausula, hasta 6 clausulas | Clasificacion de comandos en dominio de simulador de comunicaciones | Apache 2.0 | ONNX en Hugging Face |
| google/flan-t5-small | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Generacion de texto y clasificacion generica | Apache 2.0 | Hugging Face |
| Modelos de clasificacion de intenciones genericos (BERT/DistilBERT) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Clasificacion de intenciones en dominios generales | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica etiquetas; no ejecuta codigo, no calcula formas de onda ni aplica cambios. El anfitrion debe validar cada etiqueta contra el estado de la simulacion, comprobar rangos y contexto, rechazar palabras sobrantes y contradicciones, y aplicar el lote validado de forma atomica.
- Los valores numericos se eliminan antes de la clasificacion (se sustituyen por `value`), por lo que entradas numericas invalidas pueden producir una etiqueta valida que el anfitrion debe rechazar.
- El rechazo de clausulas negativas es limitado: 76 de 103 en test (73,79 %). No debe confiarse solo en la etiqueta de rechazo o en la confianza alta.
- Los conjuntos de entrenamiento, validacion y test son sinteticos y comparten vocabulario de control y operaciones nucleares, por lo que pueden sobreestimar el rendimiento sobre peticiones espontaneas.
- La prueba manual de 38 comandos es pequena y no predice la precision en lenguaje general.
- El modelo solo soporta ingles.
- No soporta modulacion digital, interferidores arbitrarios, operaciones de ficheros ni comandos de microfono.
- Es una ayuda de simulacion sin control de hardware fisico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base FLAN-T5-small impone sus propios terminos (Apache 2.0) que deben respetarse.
- El runtime puede consumir considerablemente mas memoria que los ficheros serializados; el asset WASM WebGPU anade 28.747.738 bytes antes de compresion HTTP.

## Enlaces

- Hugging Face: https://huggingface.co/dag12yi/openee-ai
- Modelo base: https://huggingface.co/google/flan-t5-small
- Revision del modelo base: `0fc9ddf78a1e988dac52e2dac162b0ede4fd74ab`

# HeOCR/heocr-reader-handwriting-mobile-full

## Resumen

HeOCR heocr-reader-handwriting-mobile-full v1.1 es un lector de lineas OCR para escritura manuscrita en hebreo sin puntos vocaicos (unpointed Hebrew), disenado para inferencia en dispositivo (incluido Android). Lo desarrolla HeOCR y se distribuye como un unico ONNX de 7,9 MB con cuantizacion INT8 calibrada, lo que lo hace adecuado para entornos con recursos muy limitados. La arquitectura es un reconocedor CTC de lineas: recibe una imagen en escala de grises de altura 64 pixeles y ancho variable (multiplo de 4, hasta 2.048) y emite logprobs sobre 55 clases CTC, incluida la clase blank.

La particularidad de esta variante "full" es que se ha destilado a partir del modelo docente heocr-reader-handwriting-full v1.3 incorporando en el conjunto de entrenamiento conjuntos abiertos que normalmente se usan como benchmark (Pinkas DEV y TEST, el benchmark de escritura manuscrita de ivrit.ai y el conjunto infantil F de HeOCR). Por ese motivo el autor lo marca explicitamente como **unmeasured**: no se ha evaluado ni se debe comparar en los benchmarks de HeOCR. Las cifras publicadas de la version mobile v1.0 (y de su docente v1.2) son la estimacion esperada, probablemente conservadora, para este modelo.

Es relevante porque cubre un nicho poco servido: OCR de manuscrito hebreo sin puntos en movil, con licencia Apache 2.0 y pesos ONNX listos para integrar, aunque con la advertencia critica de que sus metricas no son verificables de forma independiente por contaminacion de los conjuntos de evaluacion publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR de lineas con salida CTC (55 clases, incluida blank); convoluciones con cuantizacion INT8 con signo calibrada y pesos lineales INT8 |
| Parametros totales | no disponible (peso ONNX de 7.933.205 bytes en INT8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen: altura 64 px, ancho multiplo de 4 y maximo 2.048 px) |
| Tipos de cuantizacion | INT8 calibrada (convoluciones con signo, lineales con signo); calibracion con 128 recortes de TRAIN |
| Idiomas soportados | hebreo (he), escritura manuscrita sin puntos vocaicos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-handwriting-mobile-full-v1.1.onnx`), mas ficheros de decodificador JSON y priors gzip |

## Arquitectura y entrenamiento

El modelo es un lector de lineas con decodificacion CTC: la entrada es un tensor float32 `[1, 1, 64, width]` con la linea en gris normalizada como `1 - pixel/255`, y la salida son logprobs sobre 55 clases CTC. La red usa convoluciones cuantizadas a INT8 con signo de forma calibrada y capas lineales tambien en INT8 con signo. El decodificador emplea el alfabeto y los priors `heocr_lines_handwriting.alphabet.json` y `heocr_lines_handwriting.priors.json.gz`, identicos a los del docente heocr-reader-handwriting-full v1.3.

El entrenamiento consiste en una destilacion de 6.500 pasos (misma semilla y planificacion que mobile v1.0) a partir de las posteriores por frame del docente y las etiquetas de TRAIN. El conjunto de datos combina 24.000 lineas generadas (70% de los muestreos), 977 lineas de Pinkas (24%: 557 de paginas TRAIN de HeOCR, 154 de paginas DEV y 266 de las paginas oficiales de TEST del editor) y 544 lineas reales modernas (6%: 261 lineas adultas de TRAIN, lineas del conjunto infantil F y 206 lineas del benchmark de ivrit.ai). A diferencia de mobile v1.0, no se excluyo ninguna pagina de Pinkas. Las lineas de ivrit.ai se usan bajo la ivrit.ai License (CC BY 4.0 para entrenamiento de modelos de IA o investigacion academica). No se usaron HHD ni matan, BiblIA, el benchmark Rivok, obras con derechos, ni datos de socios o privados.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo sin puntos vocaicos a nivel de linea.
- Salida CTC con 55 clases, decodificable con alfabeto y priors proporcionados.
- Entrada de imagen en escala de grises con altura fija de 64 px y ancho variable hasta 2.048 px.
- Inferencia en dispositivo (incluido Android) gracias al formato ONNX y a la cuantizacion INT8.
- No soporta tool calling ni function calling (es un modelo OCR puro).
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de vision generativo, audio ni capacidades multimodales mas alla de la lectura de imagen a texto.
- Capacidad multilingue limitada al hebreo.

## Casos de uso

- Digitalizacion de notas manuscritas en aplicaciones Android: el modelo ONNX de 7,9 MB en INT8 puede ejecutarse en el propio dispositivo para convertir lineas de cuaderno en texto hebreo sin enviar imagenes a la nube, reduciendo latencia y coste de servidor.
- Procesamiento de formularios y registros historicos en hebreo: al aceptar lineas de hasta 2.048 px de ancho, puede segmentar y leer lineas de documentos escaneados de archivo, aunque conviene validar la calidad con muestras propias porque el modelo no tiene metricas publicadas.
- Extraccion de texto en pipelines de archivo digital: integrado como paso OCR en un flujo que segmenta paginas en lineas y luego decodifica con CTC, usando los priors del decodificador para mejorar la precision en hebreo sin puntos.
- Aplicaciones educativas para lectura infantil: el entrenamiento incluye el conjunto infantil F de HeOCR, por lo que puede emplearse en herramientas que transcriban ejercicios de escritura de ninos, siempre con supervision humana por la ausencia de evaluacion publicada.
- Indexacion y busqueda de documentos manuscritos: generar texto OCR para alimentar un indice de busqueda full-text sobre colecciones en hebreo, aceptando que la calidad exacta debe medirse en el corpus propio.
- Prototipado rapido de OCR hebreo en entornos sin GPU: al ser un ONNX pequeno y cuantizado, permite montar una demo o un MVP en CPU o en un movil antes de decidir si se necesita un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo es "unmeasured" y que las cifras publicadas de mobile v1.0 (y de su docente v1.2) son la estimacion esperada, probablemente conservadora, para este modelo. No se debe comparar este modelo en los benchmarks de HeOCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX ocupa 7,9 MB en INT8, por lo que cabe holgadamente en cualquier GPU consumer y en memoria de movil.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, en Android (via ONNX Runtime) o en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) sin aprovechar su capacidad.
- Cabe en consumer GPU: si, en practicamente cualquier GPU y tambien en CPU y dispositivos moviles.
- Opciones de despliegue: ONNX Runtime (escritorio, servidor y Android), integracion en pipelines Python con onnxruntime; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a un modelo OCR ONNX.
- Latencia y throughput estimados: no disponible (no se publican datos de latencia ni throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR heocr-reader-handwriting-mobile-full v1.1 | no disponible (ONNX 7,9 MB INT8) | Linea de imagen, altura 64 px, ancho hasta 2.048 px | Unmeasured; estimacion a partir de mobile v1.0 | Apache 2.0 | Hugging Face (ONNX) |
| HeOCR heocr-reader-handwriting-mobile v1.0 | no disponible | Igual que el anterior | Publicado por HeOCR (cifras no incluidas en esta ficha) | Apache 2.0 | Hugging Face |
| HeOCR heocr-reader-handwriting-full v1.3 (docente) | no disponible | Igual que el anterior | Publicado por HeOCR | Apache 2.0 | Hugging Face |
| HeOCR heocr-reader-handwriting v1.2 | no disponible | Igual que el anterior | Es el modelo medido que HeOCR evalua | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de parametros de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a linaje, formato y estado de evaluacion.

## Limitaciones y advertencias

- Modelo marcado como "unmeasured": no se ha evaluado en ningun conjunto y no debe compararse en los benchmarks de HeOCR.
- Contaminacion de evaluacion: se entreno con Pinkas DEV y TEST, el benchmark de escritura manuscrita de ivrit.ai, el conjunto infantil F y filas METATR derivadas de Pinkas; cualquier metrica sobre esos conjuntos seria invalida.
- Solo cubre hebreo sin puntos vocaicos; no soporta otros idiomas ni texto con nikud.
- Entrada restringida a lineas en escala de grises de altura 64 px y ancho maximo 2.048 px; requiere segmentacion previa de paginas en lineas.
- Riesgo de alucinacion y errores de transcripcion en manuscritos atipicos, caligrafias poco representadas o imagenes de baja calidad; al no haber evaluacion publicada, el riesgo real en produccion es desconocido.
- Sesgos conocidos: no disponible; el conjunto de entrenamiento incluye datos de adultos, ninos y benchmark publico, pero no se documentan analisis de sesgo.
- Restricciones de licencia: pesos y decodificador bajo Apache 2.0; las lineas de ivrit.ai se usan bajo ivrit.ai License (CC BY 4.0 para entrenamiento de IA o investigacion academica), por lo que conviene revisar NOTICE y la licencia del docente antes de uso comercial.
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento; su unica funcion es image-to-text a nivel de linea.
- El repositorio figura con tamano 0.0 GB en los metadatos de Hugging Face, lo que puede indicar que los ficheros no estan correctamente contabilizados o disponibles; verificar antes de integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting-mobile-full
- Version anterior (tag v1.0): https://huggingface.co/HeOCR/heocr-reader-handwriting-mobile-full/tree/v1.0
- Modelo mobile v1.0: https://huggingface.co/HeOCR/heocr-reader-handwriting-mobile
- Modelo docente full v1.3: https://huggingface.co/HeOCR/heocr-reader-handwriting-full
- Licencia ivrit.ai: https://www.ivrit.ai/en/the-license/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

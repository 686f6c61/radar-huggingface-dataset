# foliokestrel/folio-fraktur-line

## Resumen

Folio Fraktur Line es un modelo de reconocimiento óptico de caracteres (OCR) especializado en la transcripción de líneas de texto impreso histórico en alemán con tipografía Fraktur. Lo desarrolla el autor independiente foliokestrel y se distribuye bajo licencia CC BY-SA 4.0. El modelo resuelve un problema concreto: transcribir recortes de una sola línea horizontal de impreso antiguo alemán, preservando caracteres como la s larga (ſ), con un coste computacional mínimo que permite ejecutarlo en CPU.

Técnicamente es un modelo de image-to-text de 1.298.500 parámetros (aproximadamente 1,3 millones), exportado a ONNX con un peso de 5,20 MB, y también se distribuyen pesos en Safetensors para PyTorch. Emplea una arquitectura CTC (Connectionist Temporal Classification) para el alineamiento imagen-texto. Está entrenado exclusivamente con imágenes de línea normalizadas del Deutsches Textarchiv (DTA), el componente DTA19 de GT4HistOCR.

Su relevancia radica en dos aspectos: por un lado, obtiene un error de carácter (CER) del 0,74% en líneas del DTA retenidas frente al 6,49% del modelo Fraktur de Tesseract; por otro, su reducido tamaño y su formato ONNX permiten inferencia local sin GPU ni servicios externos. No obstante, la propia model card advierte de una transferencia deficiente a escaneos ajenos al DTA (CER del 27,18% en dos libros suizos), lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR image-to-text con decodificacion CTC (detalles de la red no disponibles) |
| Parametros totales | 1.298.500 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa una linea de imagen por inferencia) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX de 5,20 MB y pesos Safetensors) |
| Idiomas soportados | aleman (de) |
| Licencia | CC BY-SA 4.0 (pesos); codigo Python bajo Apache 2.0 |
| Formato de pesos | ONNX (model.onnx) y Safetensors (PyTorch) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo usa decodificacion CTC para mapear la imagen de una linea a una secuencia de caracteres, sin necesidad de segmentacion explicita a nivel de caracter. No se detallan en la model card la topologia concreta de la red (tipo de backbone convolucional o recurrente, numero de capas, dimensiones de las capas ocultas) ni la resolucion de entrada. El modelo se entreno desde cero con 74.248 lineas de 24 autores del DTA, con un esquema de particion por autor: cinco autores adicionales aportaron 960 lineas de validacion. El entrenamiento se ejecuto durante seis epocas en una H100, seleccionando la quinta epoca por menor error de validacion.

La evaluacion se diseno con congelacion previa de pesos, baseline y reglas antes de puntuar a los siete autores restantes (1.344 lineas). El corpus DTA se publico en 2018 y se desconoce el solapamiento con los datos de entrenamiento de Tesseract. La innovacion principal no es arquitectonica sino de eficiencia y de preservacion diplomatica del texto: mantiene la s larga (ſ) y otros caracteres historicos, y ofrece un tiempo de inferencia en CPU de 10,2 ms de mediana (percentil 95 de 12,1 ms) por linea en un procesador x86-64 con dos hilos, incluyendo preprocesado y decodificacion.

## Capacidades

- Transcripcion de texto impreso historico aleman en tipografia Fraktur a partir de recortes de una sola linea horizontal.
- Preservacion de caracteres historicos como la s larga (ſ), util para edicion diplomatica y para derivar variantes de busqueda normalizadas.
- Salida en Unicode con normalizacion NFC y de espacios en la evaluacion.
- Inferencia local en CPU sin servicio ni clave de API, mediante ONNX.
- Ejecucion por lotes mediante CLI (una transcripcion por imagen, en orden) y mediante API Python (`FrakturReader`).
- Pesos PyTorch en Safetensors para entrenamiento, ajuste fino o inspeccion.
- No soporta tool calling, agentes, vision general, audio ni modo de razonamiento; es un modelo puramente OCR de linea.
- No cubre escritura manuscrita, texto vertical ni otros alfabetos.

## Casos de uso

- Digitalizacion de corpus DTA y colecciones con tipografia Fraktur similar: el modelo transcribe lineas recortadas con un CER del 0,74% en el conjunto de prueba del DTA, lo que lo hace adecuado para generar indices de busqueda sobre obras ya digitalizadas con ese perfil tipografico.
- Creacion de indices de busqueda en bibliotecas digitales: almacenar la salida diplomatica y derivar una cadena de busqueda con `text.replace("ſ", "s")`, tal como recomienda la model card, para que ambas formas de la s sean equivalentes en la recuperacion.
- Pipelines de bajo coste en servidores sin GPU: al ejecutarse en CPU con 10,2 ms por linea de mediana, permite procesar lotes de recortes en infraestructura convencional, integrado en flujos de preprocesado OCR existentes.
- Prototipado e investigacion en OCR historico: los pesos Safetensors y el codigo de entrenamiento permiten reproducir el experimento y ajustar el modelo a nuevas colecciones con datos etiquetados.
- Verificacion cruzada de motores OCR: comparar las salidas de este lector con Tesseract Fraktur sobre una muestra pequena antes de procesar una coleccion completa, como aconseja el autor.
- Transcripcion asistida de ediciones diplomaticas: la preservacion de la s larga y de la puntuacion facilita la generacion de transcripciones cercanas al original para estudios filologicos.
- Procesamiento de lineas individuales en aplicaciones de escritorio o moviles: el modelo ONNX de 5,20 MB cabe en entornos con recursos muy limitados, siempre que la deteccion de lineas y el layout se resuelvan aguas arriba.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre lineas del DTA retenidas (siete autores, 1.344 lineas), con CER calculado tras normalizacion NFC y de espacios:

| Autor retenido (DTA) | Lineas | Folio CER | Tesseract Fraktur CER |
|---|---:|---:|---:|
| boerne | 192 | 0,43% | 4,36% |
| clauren | 192 | 0,38% | 4,87% |
| lenau | 192 | 0,52% | 7,44% |
| menzel | 192 | 0,57% | 5,53% |
| paul | 192 | 0,75% | 8,16% |
| storm | 192 | 1,70% | 7,68% |
| wackenroder | 192 | 1,16% | 8,81% |
| **Todos los caracteres agrupados** | **1.344** | **0,74%** | **6,49%** |

Con ponderacion equitativa por autor, el CER es del 0,79% frente al 6,69%. El modelo transcribio exactamente 1.129 lineas del DTA, frente a 204 de Tesseract.

Transferencia a escaneos de dos libros suizos (24 recortes, normalizacion orientada a busqueda con ſ a s):

| Recortes de pagina original | Lineas | Folio CER | Tesseract Fraktur CER |
|---|---:|---:|---:|
| Junod, 1840 | 12 | 12,44% | 1,58% |
| Wolf, 1873 | 12 | 45,23% | 11,25% |
| **Combinado** | **24** | **27,18%** | **5,93%** |

En el conjunto suizo el modelo no reprodujo ninguna linea completa de forma exacta, frente a seis de Tesseract. Restringiendo a las 23 referencias claras, el CER es del 27,81% frente al 6,12%.

Rendimiento de inferencia en CPU x86-64 con dos hilos: mediana de 10,2 ms y percentil 95 de 12,1 ms por linea retenida, incluyendo preprocesado y decodificacion con la imagen ya en memoria. Ambas variantes de CPU produjeron transcripciones identicas en las 1.344 lineas del DTA y en las 24 lineas suizas. La inferencia de una sola imagen en CPU difirio de la salida por lotes en GPU en una de las 960 lineas de validacion, anadiendo una edicion de caracter.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo ONNX en CPU; el modelo pesa 5,20 MB y no requiere GPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una H100, pero la inferencia esta disenada para CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el requisito practico es CPU x86-64 (o compatible) con al menos dos hilos para el rendimiento medido.
- Opciones de despliegue: ONNX Runtime mediante el script `folio_fraktur.py` incluido, o API Python `FrakturReader`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia: mediana de 10,2 ms y percentil 95 de 12,1 ms por linea en CPU de dos hilos; no se publican datos de throughput agregado ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en DTA (lineas retenidas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio Fraktur Line | 1.298.500 | no disponible (linea a linea) | 0,74% | CC BY-SA 4.0 (pesos), Apache 2.0 (codigo) | ONNX y Safetensors en Hugging Face |
| Tesseract `script/Fraktur` | no disponible | no disponible (pagina completa) | 6,49% | Apache 2.0 | Motor OCR de codigo abierto ampliamente desplegado |
| Tesseract `deu` | no disponible | no disponible (pagina completa) | 10,69% (validacion) | Apache 2.0 | Motor OCR de codigo abierto ampliamente desplegado |

Tesseract opera a nivel de pagina completa y este modelo a nivel de linea recortada, por lo que la comparacion es valida solo con deteccion de lineas previa en ambos casos. No se dispone de datos de otros lectores Fraktur en la informacion proporcionada.

## Limitaciones y advertencias

- Transferencia limitada fuera del DTA: el CER sube al 27,18% en 24 lineas de dos libros suizos, con un caso de 45,23%; el autor recomienda comparar ambos lectores en una muestra pequena antes de procesar una coleccion nueva.
- Requiere deteccion de lineas y layout aguas arriba; el modelo no segmenta paginas ni detecta lineas por si mismo.
- No cubre escritura manuscrita, texto vertical ni otros alfabetos, que quedan fuera del uso evaluado.
- Entrada restringida a una linea horizontal recortada cerca del texto, con tinta oscura sobre fondo claro.
- Riesgo de confusion en glifos y puntuacion: en la linea 03641 de Wackenroder transcribio todas las palabras correctamente pero cambio el punto final por un signo de interrogacion.
- Sesgos conocidos: el entrenamiento se limita a 24 autores del DTA (corpus de 2018), lo que puede introducir sesgo hacia esa composicion tipografica y de epoca; se desconoce el solapamiento con los datos de entrenamiento de Tesseract.
- Restricciones de licencia: los pesos son CC BY-SA 4.0, lo que impone atribucion y compartir igual las obras derivadas; el codigo es Apache 2.0. Revisar las notas de atribucion de las fuentes (NOTICE.md) antes de uso comercial.
- La inferencia en CPU puede diferir marginalmente de la salida por lotes en GPU (una edicion de caracter en 960 lineas de validacion).
- Solo idioma aleman; no se ha evaluado en otras lenguas ni en aleman moderno fuera del dominio historico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-fraktur-line
- GT4HistOCR (DOI): https://doi.org/10.5281/zenodo.1344132
- Notas de atribucion de fuentes: NOTICE.md (en el repositorio del modelo)
- Instrucciones de reproduccion del experimento: training/REPRODUCE.md (en el repositorio del modelo)
- Resultados completos y predicciones por linea: evaluation (en el repositorio del modelo)
- Mediciones de runtime: evaluation/runtime.json (en el repositorio del modelo)
- Recorte de ejemplo Wolf: examples/wolf.png (en el repositorio del modelo)
- Recorte de ejemplo Junod: examples/junod.png (en el repositorio del modelo)
- Predicciones suizas en bruto: evaluation/folio-swiss.jsonl (en el repositorio del modelo)

# HeOCR/heocr-reader-handwriting

## Resumen

heocr-reader-handwriting v1.0 es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en ingles) especializado en lineas sueltas de escritura hebrea, desarrollado por el proyecto HeOCR. Su funcion es leer una unica linea de texto manuscrito en hebreo o yiddish a partir de una imagen en escala de grises, y se integra como componente opcional dentro del paquete heocr (a partir de la version 0.4.8.4), donde sustituye la lectura de los lectores de texto impreso cuando esta contiene mas caracteres hebreos validos.

El modelo emplea una red HTR-VT (convoluciones seguidas de un vision transformer) con salida CTC, entrenada desde inicializacion aleatoria sin partir de pesos preentrenados. Se distribuye como un unico fichero ONNX de 47.406.011 bytes con cuantizacion int8 dinamica en las capas MatMul, lo que le permite ejecutarse en un procesador convencional con ONNX Runtime a un ritmo de aproximadamente un tercio de segundo por linea. El vocabulario de salida consta de 54 caracteres mas el simbolo blank.

El modelo es relevante para digitalizacion de documentos historicos y manuscritos en hebreo y yiddish, un nicho con pocos recursos abiertos. Su licencia Apache 2.0 y su formato ONNX ligero facilitan su integracion en pipelines de OCR sin necesidad de GPU. No obstante, el propio autor advierte de que comete errores frecuentes en caligrafias no vistas y de que no esta disenado para paginas completas ni para texto impreso o vocalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTR-VT (convoluciones + vision transformer) con salida CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de una linea de imagen de hasta 2048 px de ancho |
| Tipos de cuantizacion | int8 dinamica en capas MatMul (incluida en el fichero distribuido) |
| Idiomas soportados | hebreo (he), yiddish (yi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-handwriting-v1.0.onnx`) |
| Tamano del fichero | 47.406.011 bytes |
| Entrada | `pixels`, tensor `[1, 1, 64, width]`, escala de grises, valores `1 - pixel/255`, ancho multiplo de 4 hasta 2048 |
| Salida | `logprobs`, log-probabilidades CTC sobre 54 caracteres + blank |
| Ficheros auxiliares | `heocr_lines_handwriting.alphabet.json`, `heocr_lines_handwriting.priors.json.gz` |
| Hash SHA-256 | `058eb4f4e5037ac98f5c6b22d6f5bf423a8adfb0587a7a82ba06c0119e4779cc` |

## Arquitectura y entrenamiento

La red es una HTR-VT que combina capas convolucionales con un vision transformer y una cabeza de decodificacion CTC. Se entreno desde inicializacion aleatoria, sin continuar ningun modelo preentrenado, y sus pesos matriciales se almacenan en 8 bits mediante cuantizacion int8 dinamica de las capas MatMul. La decodificacion no se realiza con un CTC greedy simple: heocr lee cada linea a tres anchos distintos y decodifica con un beam search de 12 hipotesis fusionado con un modelo de caracteres de orden seis y un prior de palabras, ambos construidos exclusivamente a partir de los textos de las lineas de entrenamiento.

El conjunto de entrenamiento consta de aproximadamente 46.000 imagenes de linea: 43.588 lineas renderizadas con dos fuentes abiertas de estilo manuscrito (Gveret Levin y Playpen Sans Hebrew) con simulacion de desgaste de escaneo y fotografia, procedentes del dataset HeOCR/handwriting-line-pairs v1.0.0; 557 lineas del Pinkas Dataset (manuscrito historico hebreo, CC BY 4.0, de Rabaev, Kurar Bakarat y El-Sana); y 2.000 lineas generadas por el propio generador de difusion de HeOCR (1.000 en hebreo y 1.000 en yiddish), entrenado solo con renders de tres fuentes abiertas y texto propio. No se usaron datos de HHD, BiblIA, DiffusionPen Hebrew, IAM ni KHATT, ni pesos preentrenados, ni lineas de los conjuntos de evaluacion o benchmark de HeOCR.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) de una linea de escritura hebrea o yiddish a partir de una imagen en escala de grises.
- Salida de log-probabilidades CTC en orden de lectura (derecha a izquierda segun la escritura hebrea).
- Decodificacion con beam search de 12 hipotesis fusionado con un modelo de caracteres de orden seis y un prior de palabras.
- Ejecucion en CPU con ONNX Runtime, con latencia de aproximadamente 0,33 segundos por linea.
- Integracion nativa en el paquete heocr (version 0.4.8.4 en adelante), activada por defecto y desactivable con `--no-handwriting-lines`.
- Sustitucion condicional de la lectura impresa: solo se reemplaza cuando la lectura manuscrita contiene mas caracteres hebreos.
- No soporta tool calling, function calling, agentes, vision general, audio ni modo de razonamiento; es un modelo puramente OCR.

## Casos de uso

- Digitalizacion de manuscritos historicos en hebreo: el modelo lee lineas sueltas del Pinkas Dataset y otros manuscritos, permitiendo transcribir documentos historicos linea a linea cuando se dispone de un recortador previo de lineas.
- Procesamiento de documentos en yiddish: al cubrir yiddish ademas de hebreo, sirve para transcribir correspondencia, actas o textos comunitarios en esta lengua con alfabeto hebreo.
- Complemento de pipelines OCR de texto impreso: dentro de heocr, sustituye la lectura de los lectores de imprenta cuando la linea contiene mas caracteres hebreos manuscritos, mejorando la cobertura en documentos mixtos.
- Archivado y busqueda de fondos documentales: al generar transcripciones por linea, permite indexar y buscar texto en colecciones manuscritas digitalizadas sin intervencion manual linea a linea.
- Investigacion en HTR de lenguas semiticas: su licencia Apache 2.0 y su formato ONNX facilitan usarlo como linea base o componente en experimentos academicos sobre reconocimiento de escritura hebrea.
- Despliegue en entornos sin GPU: al ejecutarse en CPU a un tercio de segundo por linea, es adecuado para servidores modestos, estaciones de trabajo o procesos por lotes nocturnos.
- Verificacion asistida por humano: dado que el autor recomienda contrastar la lectura con la imagen, encaja en flujos de transcripcion semiautomatica donde un revisor corrige las lineas dudosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existe un resultado held-out para este fichero por si solo y que HeOCR solo publica cifras de lineas que no participaron en entrenamiento ni en seleccion de modelo, y para sistemas completos. Como referencia de desarrollo (no benchmark), el modelo se comprobo sobre 156 lineas de paginas Pinkas excluidas de su entrenamiento, donde obtuvo un 24,1 % de caracteres erroneos.

| Metrica | Valor | Nota |
|---|---|---|
| Tasa de error de caracteres (CER) | 24,1 % | Cifra de desarrollo, 156 lineas Pinkas fuera de entrenamiento; no es benchmark |
| Latencia | ~0,33 s por linea | CPU con ONNX Runtime |
| Resultado held-out oficial | no disponible | HeOCR publica cifras solo para sistemas completos |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo esta pensado para CPU; en GPU el consumo seria minimo dado el tamano del fichero (47 MB).
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime serviria, aunque el diseno apunta a ejecucion en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque no es el escenario previsto.
- Opciones de despliegue: ONNX Runtime (principal), integracion en el paquete heocr; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo OCR.
- Latencia y throughput: aproximadamente un tercio de segundo por linea en un procesador convencional.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos HTR de hebreo en la informacion proporcionada. Se indica a continuacion lo que se conoce de alternativas mencionadas en la model card, sin cifras de rendimiento comparables.

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| heocr-reader-handwriting v1.0 | HTR linea a linea (HTR-VT + CTC) | he, yi | Apache 2.0 | ONNX | Objeto de esta ficha |
| heb-ocr (Mishkefet) | OCR/HTR | he | MIT | no disponible | Fuente de la que se adaptaron diseno, receta y decodificador; sin pesos compartidos |
| Modelos basados en HHD / BiblIA / DiffusionPen Hebrew | HTR | he | no disponible | no disponible | Excluidos explicitamente del entrenamiento; sin datos comparativos disponibles |

## Limitaciones y advertencias

- Precision limitada en caligrafias no vistas: el autor advierte de que comete muchos errores de caracteres en manos desconocidas y recomienda contrastar la lectura con la imagen.
- No disenado para paginas completas: heocr aun no segmenta una pagina manuscrita en lineas para este modelo; solo procesa lineas ya recortadas.
- No apto para texto impreso ni para texto vocalizado (con puntos diacriticos).
- El 24,1 % de CER es una cifra de desarrollo sobre 156 lineas, no un benchmark representativo; no debe usarse como estimacion de rendimiento en produccion.
- Sesgos conocidos: el entrenamiento se apoya en gran medida en lineas renderizadas con dos fuentes y en lineas generadas por difusion, lo que puede introducir sesgo hacia esos estilos y alejarse de caligrafias reales diversas.
- Riesgo de alucinacion: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas; la sustitucion condicional en heocr mitiga parcialmente el problema al comparar con la lectura impresa.
- Restricciones de licencia: los pesos y ficheros del decodificador son Apache 2.0, pero las lineas de entrenamiento conservan sus propias licencias (CC0 1.0, CC BY 4.0, SIL OFL 1.1); el uso comercial de los pesos es posible bajo Apache 2.0, si bien conviene revisar el NOTICE.
- Ambito linguistico restringido a hebreo y yiddish; no cubre otras lenguas con alfabeto hebreo ni variantes no contempladas.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting
- Repositorio heocr: https://github.com/HeOCR/heocr
- Codigo del lector de manuscritos: https://github.com/HeOCR/heocr/blob/main/src/heocr/ocr/handwriting_reader.py
- Pagina de benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Dataset HeOCR/handwriting-line-pairs: https://huggingface.co/datasets/HeOCR/handwriting-line-pairs
- Dataset HeOCR/htext-cc0: https://huggingface.co/datasets/HeOCR/htext-cc0
- Pinkas Dataset (Zenodo): https://doi.org/10.5281/zenodo.3569694
- Paper Pinkas Dataset (ICDAR 2019): https://doi.org/10.1109/ICDAR.2019.00122
- Fuente Gveret Levin: https://github.com/AlefAlefAlef/gveret-levin
- Fuente Playpen Sans Hebrew: https://github.com/TypeTogether/Playpen-Sans
- Fuente Solitreo: https://github.com/ladinoprojects/solitreo
- heb-ocr (Mishkefet), origen del diseno: https://github.com/itayinbarr/heb-ocr

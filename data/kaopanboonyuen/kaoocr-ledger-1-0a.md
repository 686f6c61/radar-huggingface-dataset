# kaopanboonyuen/KaoOCR-Ledger-1.0a

## Resumen

KaoOCR-Ledger-1.0a es un modelo de OCR y parsing de documentos desarrollado por GSB AI Lab, el laboratorio de inteligencia artificial del Government Savings Bank (banco estatal de ahorros de Tailandia). Se trata de un modelo de 0,63 mil millones de parametros construido como un ajuste fino del modelo NVIDIA Nemotron-3.5-Parse, que recibe como entrada la imagen de una pagina de documento (o el recorte de una linea de texto) y devuelve Markdown estructurado con titulos, parrafos y tablas. Su enfoque principal es el reconocimiento de texto manuscrito en tailandes sin sacrificar la capacidad de parsing de documentos impresos.

La version 1.0a es la primera publicacion (alfa) de la familia Ledger. En este ajuste se mantiene congelado el codificador de vision y solo se entrena el decodificador autorregresivo sobre corpus de escritura manuscrita tailandesa, lo que permite entrenar en una GPU de 12 GB. El modelo esta pensado para ejecucion local, con soporte de vLLM para servir en produccion y una ruta de inferencia por CPU aunque lenta.

Es relevante ahora porque aborda un nicho poco cubierto: el OCR de documentos financieros tailandeses con tablas y caligrafia, en un contexto de banca que exige procesamiento local de documentos sensibles. Su licencia OpenMDW-1.1 y su tamano contenido lo hacen desplegable en infraestructura modesta, aunque sus resultados en el benchmark propio ThaiOCRBench quedan por detras de alternativas de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-encoder + decodificador autorregresivo (image-text-to-text, familia nemotron_parse) |
| Parametros totales | 630.800.504 (0,63B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (repo de 2,7 GB; requiere custom_code y el post-procesador nemotron_parse incluido) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas: un codificador de vision que procesa la imagen de la pagina o de la linea, y un decodificador autorregresivo que genera la secuencia de Markdown o texto plano. En el ajuste 1.0a el codificador de vision permanece congelado y solo se actualizan los pesos del decodificador (unicamente cambia `model.safetensors`), lo que reduce los requisitos de entrenamiento a una GPU de 12 GB.

El entrenamiento se realizo sobre dos corpus publicos de lineas manuscritas tailandesas, divididos mediante un hash MD5 de la frase normalizada para evitar fuga de datos entre train y validacion (2 % validacion, 3 % test). La tarea es entropia cruzada con teacher forcing sobre el prompt `<no_bbox><no_classes><output_plain><predict_text_in_pic>`, con lineas escaladas a unos 96 px de alto, margen de 16 px y maximo de 1600 px de ancho. Para mitigar el olvido catastrofico se reinyectaron aproximadamente un 20 % de muestras de lineas impresas renderizadas, y se aplico un blend WiSE-FT de pesos (`w = (1 − α)·w_original + α·w_finetuned`) con α elegido en validacion entre {0,3; 0,5; 0,7; 1,0}, buscando la mejor perdida en manuscrito mientras la perdida en impreso se mantiene dentro de `1,05 × baseline + 0,005`. El optimizador fue AdamW con β = (0,9; 0,95) y weight decay 0,01.

## Capacidades

- Conversion de imagen de pagina de documento a Markdown estructurado (titulos, parrafos, tablas).
- Reconocimiento de texto manuscrito en tailandes, con modo de linea que devuelve texto plano.
- Parsing de tablas en documentos, evaluado con la metrica TEDS.
- OCR bilingue tailandes-ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: prompt de control con etiquetas de tarea (`<no_bbox>`, `<no_classes>`, `<output_plain>`, `<predict_text_in_pic>`); no se documenta modo thinking, vision general ni audio.
- Despliegue local en GPU o CPU, y servicio mediante vLLM con `--trust-remote-code`.

## Casos de uso

- Digitalizacion de extractos y libros contables bancarios: el modelo convierte imagenes de paginas de documentos financieros tailandeses en Markdown con tablas, lo que facilita su ingestion en sistemas de contabilidad y auditoria sin enviar documentos sensibles a servicios en la nube.
- Procesamiento de formularios manuscritos: en modo linea, el modelo transcribe campos rellenados a mano en tailandes, util para digitalizar solicitudes y registros con caligrafia.
- Extraccion de tablas de informes: gracias al parsing con TEDS, puede transformar tablas de estados financieros en Markdown estructurado para su carga en bases de datos o hojas de calculo.
- Pipeline de archivo documental: integrado con vLLM como servicio, permite procesar lotes de imagenes de documentos y generar ficheros Markdown para repositorios de conocimiento internos.
- Verificacion de documentos en sucursal: al ejecutarse localmente en una GPU de 12 GB, puede desplegarse en equipos de oficina para leer documentos de clientes sin conexion externa.
- Preprocesado para RAG sobre documentos tailandeses: la salida Markdown limpia sirve como entrada para sistemas de recuperacion aumentada, preservando la estructura de tablas y titulos.
- Procesamiento de documentacion bilingue: combinacion de texto impreso en ingles y anotaciones manuscritas en tailandes en un mismo flujo de digitalizacion.

## Benchmarks y rendimiento

Resultados en ThaiOCRBench (escala 0-100, mayor es mejor; NLS = 1 − distancia de edicion normalizada; TEDS para paginas con tabla). Datos de la model card, ejecucion propia del autor y no leaderboard oficial:

| Modelo | OCR (NLS) | Parsing (TEDS/NLS) |
|---|---:|---:|
| KaoOCR-Ledger-1.0a | 45,2 | 61,6 |
| KaoOCR-Ledger-1.0b | 54,0 | 67,6 |
| KaoOCR-Ledger-1.0c | 54,0 | 66,7 |
| OpenThai2.1-OCR-Markdown (referencia) | 50,4 | 68,1 |
| typhoon-ocr2-2b (referencia) | 55,8 | 63,6 |

Frente a las referencias, 1.0a queda por detras en ambas metricas: −5,2 en OCR respecto a OpenThai2.1-OCR-Markdown y −10,6 respecto a typhoon-ocr2-2b; en parsing, −6,5 y −2,0 respectivamente. El benchmark no incluye tareas de VQA ni de informacion clave.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento cabe en 12 GB; el modelo completo ocupa 2,7 GB en safetensors, por lo que la inferencia en precision nativa requiere del orden de 3-4 GB de VRAM (estimacion a partir del tamano de pesos, no publicada por el autor).
- GPU recomendadas: se recomienda GPU; el autor no especifica modelos concretos. Una RTX 4090 o A100/H100 son adecuadas por capacidad, aunque el modelo es pequeno.
- Cabe en GPU de consumo: si, con 0,63B de parametros y pesos de 2,7 GB cabe en cualquier GPU consumer con 6 GB o mas; tambien funciona en CPU con `--device cpu`, aunque lento.
- Opciones de despliegue: transformers con el `inference.py` incluido, vLLM (`vllm serve . --served-model-name nemotron-parse --trust-remote-code`), y requiere el post-procesador `nemotron_parse/` incluido en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | OCR (NLS) | Parsing (TEDS/NLS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KaoOCR-Ledger-1.0a | 0,63B | th, en | 45,2 | 61,6 | OpenMDW-1.1 | Hugging Face |
| KaoOCR-Ledger-1.0b | no disponible | th, en | 54,0 | 67,6 | OpenMDW-1.1 | Hugging Face (misma familia) |
| OpenThai2.1-OCR-Markdown | no disponible | th, en | 50,4 | 68,1 | no disponible | no disponible |
| typhoon-ocr2-2b | 2B (segun nombre) | th, en | 55,8 | 63,6 | no disponible | no disponible |

## Limitaciones y advertencias

- Version alfa: el propio autor la califica de experimental de laboratorio; sus resultados son inferiores a las versiones 1.0b y 1.0c de la misma familia.
- Rendimiento por debajo de las referencias en OCR y parsing segun el benchmark propio del autor, que no es un leaderboard oficial.
- Benchmark limitado: no cubre VQA ni tareas de informacion clave; conviene validar sobre documentos propios.
- Idiomas restringidos a tailandes e ingles; no se documenta soporte de otras lenguas.
- Riesgo de alucinacion en la generacion autorregresiva de Markdown, especialmente en tablas complejas o caligrafia dificil.
- Entrenamiento centrado en lineas manuscritas y reinyeccion de lineas impresas; puede degradarse en paginas con layouts atipicos.
- Licencia OpenMDW-1.1 etiquetada como "other": es necesario revisar los terminos antes de uso comercial.
- Requiere `--trust-remote-code` y el post-procesador incluido, lo que anade dependencia de codigo personalizado en produccion.
- Longitud de contexto y opciones de cuantizacion no documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaopanboonyuen/KaoOCR-Ledger-1.0a
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Repositorio del autor (kaopanboonyuen): https://huggingface.co/kaopanboonyuen
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo o demos adicionales.

# Gabriel/diffu-nemotron-parse-htr

## Resumen

diffu-nemotron-parse-htr es un modelo de reconocimiento de texto manuscrito (HTR) especializado en documentos de archivo historicos suecos, desarrollado por el usuario Gabriel como fine-tune de NVIDIA Nemotron 3.5 Parse. El modelo lee una pagina completa de un registro manuscrito y devuelve el texto en orden de lectura, acompanado de una caja delimitadora (bounding box) y una clase para cada bloque detectado. Con 630,8 millones de parametros, se posiciona como un modelo compacto orientado a la digitalizacion masiva de fondos documentales.

La relevancia del modelo radica en su rendimiento sobre documentos historicos: alcanza un 4,55 % de tasa de error de caracter (CER) en 974 paginas de volumenes no vistos durante el entrenamiento y un 5,23 % en las paginas de test. Ademas, incluye un modelo borrador para decodificacion especulativa (DFlash2) y una exportacion ONNX en float16 de 1,4 GB, lo que facilita su despliegue tanto en infraestructura con GPU como en entornos sin PyTorch.

El modelo se distribuye bajo licencia OpenMDW-1.1, esta especializado exclusivamente en sueco y no constituye un lanzamiento oficial de NVIDIA. Su arquitectura deriva de Nemotron 3.5 Parse, un modelo multimodal de tipo image-text-to-text con codigo personalizado, y se integra en el proyecto diffu como lector de paginas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron Parse (image-text-to-text, transformer multimodal con codigo personalizado) |
| Parametros totales | 630.800.504 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (exportacion ONNX); bfloat16 en Transformers; no se detallan otras cuantizaciones |
| Idiomas soportados | sueco (sv) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors, ONNX (float16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de NVIDIA Nemotron 3.5 Parse, un modelo multimodal de 0,63 B parametros disenado para analisis de documentos. Hereda la arquitectura del modelo base, que procesa imagenes de pagina completa junto con un prompt de tarea fijo y genera una secuencia estructurada de bloques con coordenadas, texto y clase. La tarea se controla mediante el prompt `</s><s><predict_bbox><predict_classes><output_markdown><predict_text_in_pic>`, que instruye al modelo para predecir cajas, clases y texto en formato markdown.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor si menciona que el modelo se entreno sobre paginas de volumenes de archivo suecos y que se evaluo sobre 974 paginas de volumenes no vistos. Como innovacion tecnica destacable, el repositorio incluye un modelo borrador DFlash2 para decodificacion especulativa (16 tokens propuestos por paso y verificados en una sola pasada) y una exportacion ONNX en float16 con tres grafos para ejecucion sin PyTorch en el bucle de decodificacion.

## Capacidades

- Lectura de paginas completas de documentos manuscritos, devolviendo texto en orden de lectura.
- Deteccion de bloques con bounding box (coordenadas normalizadas como fracciones del ancho y alto de la pagina) y clase por bloque.
- Salida en formato estructurado con etiquetas de coordenadas y clase, procesable mediante la funcion `postprocess_document` incluida en el repositorio.
- Soporte de decodificacion especulativa mediante el modelo borrador DFlash2 para acelerar la inferencia.
- Ejecucion en Transformers, vLLM (con builds que incluyan soporte nativo para Nemotron 3.5 Parse) y ONNX Runtime.
- Capacidad multimodal image-text-to-text: recibe imagenes RGB de una pagina y un prompt de tarea.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del sueco.

## Casos de uso

- Digitalizacion de archivos parroquiales suecos: el modelo lee paginas manuscritas de registros historicos (nacimientos, matrimonios, defunciones) y devuelve el texto con bloques delimitados, lo que permite indexar y buscar en fondos documentales que de otro modo requeririan transcripcion manual.
- Extraccion de metadatos estructurados: gracias a la clasificacion por bloques, se pueden aislar numeros de pagina, encabezados y cuerpo de texto para alimentar bases de datos de archivo con campos separados.
- Procesamiento por lotes con vLLM: para volumenes grandes de paginas, el despliegue como servidor con vLLM y decodificacion especulativa DFlash2 permite aumentar el throughput manteniendo la misma interfaz de peticiones.
- Despliegue en entornos sin PyTorch: la exportacion ONNX en float16 (1,4 GB) permite ejecutar el modelo con ONNX Runtime en infraestructura ligera, util para pipelines de digitalizacion con recursos limitados.
- Investigacion historica y linguistica: la transcripcion con CER cercano al 5 % facilita la creacion de corpus textuales de sueco historico para estudios de linguistica diacronica.
- Control de calidad de digitalizaciones: al comparar la salida del modelo con transcripciones humanas existentes se pueden detectar paginas mal escaneadas o incompletas, ya que el modelo senala cuando una respuesta queda truncada o entra en bucle.
- Integracion en el proyecto diffu: el modelo actua como lector de paginas dentro de una plataforma de gestion documental, encajando con el resto de componentes del proyecto.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| CER en 974 paginas de volumenes no vistos | 4,55 % |
| CER en paginas de test | 5,23 % |
| CER de la exportacion ONNX float16 en paginas de test | 5,20 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros); las metricas reportadas son especificas de la tarea HTR sobre el corpus del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 630,8 M parametros; en bfloat16 requiere aproximadamente 1,3 GB solo para los pesos, mas memoria para activaciones y procesamiento de imagen. La exportacion ONNX float16 ocupa 1,4 GB.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores, asi como en A100 y H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: si, dado el reducido numero de parametros; se recomienda al menos 4-6 GB de VRAM para margen con imagenes de pagina completa.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), vLLM (builds con soporte nativo para Nemotron 3.5 Parse; el autor uso `0.33.0rc1.dev234` y NVIDIA valido `0.32.1rc1.dev505`; vLLM 0.26.0 no lo soporta) y ONNX Runtime.
- Latencia y throughput: no disponibles. El autor indica que el borrador DFlash2 acelera la decodificacion, pero no se aportan cifras concretas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffu-nemotron-parse-htr | 630,8 M | no disponible | HTR sueco sobre Nemotron Parse | OpenMDW-1.1 | Hugging Face |
| NVIDIA Nemotron 3.5 Parse (base) | 0,63 B | no disponible | Analisis de documentos multimodal | no disponible en la informacion | Hugging Face (nvidia) |
| Otros modelos HTR/OCR de documentos historicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos comparables, por lo que la comparativa cuantitativa queda limitada al modelo base y a las metricas CER reportadas por el autor.

## Limitaciones y advertencias

- Especializado exclusivamente en sueco: no se ha entrenado ni evaluado para otros idiomas, por lo que su uso en castellano u otras lenguas no esta respaldado.
- Entrada de una pagina por imagen en RGB: las aperturas de dos paginas deben cortarse por el pliegue antes de la inferencia.
- Riesgo de repeticion en listas largas: el autor recomienda `no_repeat_ngram_size=10` en Transformers y `repetition_detection` en vLLM para cortar respuestas que entran en bucle; una pagina que termina por esta causa o por `finish_reason == "length"` queda incompleta y debe releerse o descartarse.
- Riesgo de alucinacion inherente a los modelos generativos: no se documentan tasas especificas, pero la naturaleza generativa del modelo implica que las transcripciones deben validarse en contextos criticos.
- No es un lanzamiento oficial de NVIDIA: el autor lo declara explicitamente; la calidad y el soporte dependen del mantenedor del fine-tune.
- Licencia OpenMDW-1.1: deben revisarse los terminos del archivo LICENSE del repositorio para uso comercial; la model card no detalla restricciones adicionales.
- Dependencia de codigo personalizado: requiere `trust_remote_code=True` en Transformers y builds especificos de vLLM, lo que anade complejidad operativa y riesgo de incompatibilidades.
- La exportacion ONNX no se ha probado en navegador segun el autor.
- No se documentan sesgos conocidos ni limitaciones de contexto mas alla de las indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Modelo base NVIDIA Nemotron 3.5 Parse: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Proyecto diffu: https://github.com/Borg93/diffu2
- README del modelo borrador DFlash2: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/blob/main/dflash2/README.md
- README de la exportacion ONNX: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/blob/main/onnx/README.md
- Licencia OpenMDW-1.1: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/blob/main/LICENSE

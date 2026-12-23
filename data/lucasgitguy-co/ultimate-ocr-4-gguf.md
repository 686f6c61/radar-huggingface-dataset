# Lucasgitguy-co/Ultimate-OCR-4-GGUF

## Resumen

Ultimate-OCR-4-GGUF es la distribucion en formato GGUF de Ultimate-OCR-4, un modelo multimodal de reconocimiento optico de caracteres (OCR) desarrollado por Lucasgitguy-co y orientado a la extraccion de texto tanto impreso como manuscrito a partir de imagenes. El modelo base emplea una arquitectura derivada de Qwen3.5 (etiqueta "qwen3.5" en los metadatos), cuenta con 752.393.024 parametros y se distribuye como pesos BF16 mas un proyector de vision separado (`mmproj.gguf`), acompanados de cuantizaciones dinamicas con imatrix de menor tamano.

La relevancia de esta version radica en que permite ejecutar OCR multimodal localmente con llama.cpp y su CLI multimodal (`llama-mtmd-cli`), sin necesidad de GPU de gran capacidad: la cuantizacion Q4_K_M ocupa 517 MiB y la Q3_K_M 428 MiB, mientras que los pesos BF16 ocupan 1.446 MiB. El proyector de vision se mantiene siempre en BF16 para preservar la calidad de lectura.

El modelo se entreno sobre conjuntos de datos especificos de OCR y escritura manuscrita (Teklia/IAM-line, radhakrishnadeshpande/gnhk-pagelevel y nielsr/funsd) y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de digitalizacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text basada en Qwen3.5 (transformer con proyector de vision) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q5_K_M, Q4_K_M, Q3_K_M (variantes dinamicas con imatrix); proyector de vision siempre BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo y `mmproj.gguf` separados) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de un modelo de lenguaje multimodal con un proyector de vision que transforma las imagenes en tokens compatibles con el backbone de lenguaje. La etiqueta del repositorio indica que el backbone deriva de Qwen3.5, con 752 millones de parametros en los pesos completos. El proyector de vision se distribuye como archivo independiente (`mmproj.gguf`) y permanece en BF16 en todas las variantes cuantizadas.

El entrenamiento se realizo sobre tres datasets publicos de OCR: Teklia/IAM-line (lineas manuscritas en ingles), radhakrishnadeshpande/gnhk-pagelevel (paginas completas de escritura manuscrita) y nielsr/funsd (documentos de formularios escaneados). La model card del repositorio GGUF remite a la model card del modelo base para los detalles del metodo de entrenamiento y las puntuaciones, y menciona que los scripts de entrenamiento y evaluacion estan en el repositorio de GitHub del autor. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion es la generacion de cuantizaciones dinamicas con imatrix calibradas sobre un conjunto de texto reservado, manteniendo solo aquellas que superan a la cuantizacion estandar del mismo tipo. La divergencia KL frente a BF16 es de 0,0045 para Q5_K_M, 0,0186 para Q4_K_M y 0,0706 para Q3_K_M, frente a 0,0100, 0,0303 y 0,1127 de las cuantizaciones estandar equivalentes.

## Capacidades

- Extraccion de texto de imagenes (OCR) en documentos impresos y manuscritos.
- Reconocimiento de lineas manuscritas y paginas completas de escritura a mano.
- Procesamiento de formularios escaneados y documentos estructurados.
- Generacion de texto condicionada por imagen (pipeline image-text-to-text).
- Interfaz conversacional con prompts de extraccion, por ejemplo "Extract the text in the image.".
- Ejecucion local mediante llama.cpp con soporte multimodal (`llama-mtmd-cli`).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Digitalizacion de notas manuscritas: el modelo puede procesar fotografias de notas en papel y devolver el texto transcrito, usando la cuantizacion Q4_K_M (517 MiB) en equipos sin GPU dedicada mediante llama.cpp.
- Extraccion de campos en formularios escaneados: entrenado con nielsr/funsd, es adecuado para recuperar texto de formularios y documentos administrativos en pipelines de ingestion documental.
- Archivado de documentos historicos en ingles: el dataset IAM-line aporta lineas manuscritas, lo que permite transcribir correspondencia y registros manuscritos para su indexacion y busqueda posterior.
- Preprocesado para RAG documental: integrado en un pipeline que convierte PDFs e imagenes en texto antes de la indexacion vectorial, aprovechando el bajo consumo de memoria de las cuantizaciones Q3_K_M y Q4_K_M.
- Procesamiento en el borde (edge): las variantes de 428-517 MiB permiten ejecutar OCR en portatiles, Raspberry Pi con suficiente RAM o contenedores ligeros sin acceso a servicios en la nube.
- Automatizacion de entrada de datos: extraccion de texto de capturas y fotos en flujos internos donde la confidencialidad exige procesamiento local, evitando el envio de documentos a APIs externas.
- Evaluacion y ajuste fino: el repositorio incluye scripts de entrenamiento y calibracion, lo que permite adaptar el modelo a dominios especificos de OCR con datos propios.

## Benchmarks y rendimiento

La model card del repositorio GGUF no publica resultados de benchmarks de precision de OCR; remite a la model card del modelo base para las puntuaciones. Los unicos datos cuantitativos disponibles son las divergencias KL de las cuantizaciones frente a BF16:

| Archivo | Tamano | KL frente a BF16 | Cuantizacion estandar equivalente |
|---|---:|---:|---:|
| `model.gguf` (BF16) | 1.446 MiB | 0 | no aplica |
| `Ultimate-OCR-4-dyn-Q5_K_M.gguf` | 635 MiB | 0,0045 | 0,0100 |
| `Ultimate-OCR-4-dyn-Q4_K_M.gguf` | 517 MiB | 0,0186 | 0,0303 |
| `Ultimate-OCR-4-dyn-Q3_K_M.gguf` | 428 MiB | 0,0706 | 0,1127 |

La divergencia KL se mide sobre texto reservado y refleja el comportamiento del modelo de lenguaje, no la precision de lectura. No se han publicado resultados de benchmarks de OCR (como MMLU, HumanEval o GSM8K, no aplicables a esta tarea) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,43-0,64 GB para las cuantizaciones Q3_K_M a Q5_K_M, mas el proyector de vision en BF16; 1,45 GB para los pesos BF16.
- GPU recomendadas: no se especifican en la informacion disponible; el modelo esta pensado para ejecucion local con llama.cpp y puede correr en CPU.
- Cabe en GPU de consumo: si, dado el tamano de las cuantizaciones (por debajo de 1 GB), es viable en tarjetas consumer con 4 GB o mas de VRAM, aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` con `--mmproj mmproj.gguf`; existen variantes MLX y OpenVINO del modelo base para otros entornos.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ultimate-OCR-4-GGUF | 752 M | no disponible | Apache 2.0 | GGUF | OCR impreso y manuscrito, cuantizaciones dinamicas |
| Ultimate-OCR-4 (base) | 752 M | no disponible | Apache 2.0 | BF16 | Version original del mismo modelo |
| Ultimate-OCR-4-MLX | no disponible | no disponible | Apache 2.0 | MLX | Variante para Apple Silicon |
| Ultimate-OCR-4-OpenVINO | no disponible | no disponible | Apache 2.0 | OpenVINO | Variante para inferencia Intel |

No se dispone de datos de modelos de OCR comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente para ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como modelo generativo de texto, puede producir transcripciones inexactas o inventar caracteres en imagenes de baja calidad; se recomienda validacion en produccion.
- La divergencia KL mide el modelo de lenguaje, no la precision de lectura; las cuantizaciones agresivas (Q3_K_M) pueden degradar el OCR aunque la KL sea aceptable.
- El proyector de vision permanece en BF16, por lo que el ahorro de memoria de las cuantizaciones se limita al backbone de lenguaje.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones de los datasets de entrenamiento (IAM, FUNSD) para usos derivados.
- No se especifica la longitud de contexto, lo que limita la planificacion de documentos muy extensos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-MLX
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-OpenVINO
- Variante Autocorrect: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Codigo y scripts de entrenamiento: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset IAM-line: https://huggingface.co/datasets/Teklia/IAM-line
- Dataset gnhk-pagelevel: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd

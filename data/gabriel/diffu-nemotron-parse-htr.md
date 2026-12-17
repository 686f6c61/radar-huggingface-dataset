# Gabriel/diffu-nemotron-parse-htr

## Resumen

diffu-nemotron-parse-htr es un modelo de reconocimiento de texto manuscrito (HTR) especializado en paginas completas de registros de archivo suecos. Es un ajuste fino de NVIDIA Nemotron 3.5 Parse (0,63 B parametros) realizado por el autor Gabriel, y actua como lector de paginas del proyecto diffu. No es una publicacion oficial de NVIDIA.

El modelo recibe la imagen de una pagina (RGB, una pagina por imagen) y devuelve el texto en orden de lectura junto con una caja delimitadora (bounding box) y una clase para cada bloque, en formato Markdown. Su relevancia actual radica en que ofrece un error de caracteres (CER) del 3,73 % en paginas de texto corrido del conjunto de prueba y del 4,55 % en 974 paginas de 5 volumenes no vistos en entrenamiento, con soporte para Transformers, vLLM y exportacion ONNX (float16, 1,4 GB) para WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: nvidia/Nemotron-3.5-Parse; tag nemotron_parse) |
| Parametros totales | 630.800.504 (0,63 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (inferencia PyTorch), float16 (exportacion ONNX) |
| Idiomas soportados | sueco (sv) |
| Licencia | openmdw-1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors, ONNX (float16, 1,4 GB), packs WebGPU (1,44 GB con modelo draft) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base nvidia/Nemotron-3.5-Parse (tipo de transformer, mecanismo de atencion, datos de entrenamiento o uso de RLHF/DPO). El modelo se presenta como un ajuste fino (`base_model_relation: finetune`) del modelo base de NVIDIA, con 630.800.504 parametros y pipeline `image-text-to-text`.

El ajuste fino esta orientado a la lectura de paginas de registros manuscritos de archivo suecos. El modelo utiliza un prompt fijo de tarea (`</s><s><predict_bbox><predict_classes><output_markdown><predict_text_in_pic>`) que solicita simultaneamente cajas delimitadoras, clases de bloque, salida en Markdown y texto contenido en imagenes. Incluye un modelo draft en `dflash2/` para decodificacion especulativa mas rapida, y salvaguardas contra texto repetido (procesadores de logits `no_repeat_ngram` y `repetition_stop`, y un middleware `DropRepeatedBlocks` para vLLM). La decodificacion recomendada es greedy (`temperature: 0`), con `repetition_penalty` 1.0 y `no_repeat_ngram_size=10`.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre paginas completas de archivo, devolviendo texto en orden de lectura.
- Deteccion de bloques con bounding box y clase por bloque (`predict_bbox`, `predict_classes`).
- Salida estructurada en Markdown (`output_markdown`).
- Lectura de texto contenido en imagenes (`predict_text_in_pic`).
- Procesamiento de listas y tablas (evaluadas por separado en los resultados del autor).
- Soporte de inferencia en Transformers y vLLM.
- Exportacion ONNX float16 y packs WebGPU para ejecucion en navegador.
- Decodificacion especulativa mediante modelo draft incluido.
- Capacidad conversacional segun metadatos (`conversational`), aunque la tarea principal es de lectura de paginas.
- Idioma: exclusivamente sueco.

## Casos de uso

- Digitalizacion masiva de archivos historicos suecos: el modelo procesa paginas completas una a una y devuelve el texto con estructura de bloques y bounding boxes, lo que permite generar transcripciones alineadas espacialmente con la imagen original para proyectos de preservacion documental.
- Extraccion de inventarios y listas de registros: con `no_repeat_ngram_size=10` y las salvaguardas incluidas, el modelo evita la repeticion en listas largas, un fallo comun en HTR, y devuelve cada entrada como bloque clasificado.
- Indexacion y busqueda full-text en fondos de archivo: la salida Markdown con clases de bloque permite separar encabezados, cuerpo y tablas para construir indices buscables sobre colecciones manuscritas.
- Integracion en pipelines de digitalizacion con vLLM: el servidor vLLM con los logits processors y el middleware incluidos permite procesar lotes de paginas a tasas de 3,3 a 3,5 paginas por segundo con una sola GPU, adecuado para proyectos de digitalizacion a gran escala.
- Aplicaciones web de consulta de archivos en el navegador: los packs WebGPU (1,44 GB con el modelo draft) permiten ejecutar la lectura en cliente sin servidor, util para portales de archivo con privacidad de datos.
- Investigacion en HTR sobre documentos historicos: el modelo sirve como linea base reproducible (CER 3,73 % en texto corrido, 4,55 % en volumenes no vistos) para comparar tecnicas de preprocesado, decodificacion o ajuste fino adicional.
- Transcripcion asistida para historiadores: la salida con bounding boxes permite revisar y corregir la transcripcion bloque a bloque contra la imagen, reduciendo el coste de validacion manual.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER (texto corrido, test) | 3,73 % | 172 paginas, Transformers, `repetition_penalty` 1.0, `no_repeat_ngram_size=10`, 15 dic 2026 |
| CER (volumenes no vistos) | 4,55 % | 974 paginas de 5 volumenes, Transformers, penalty 1.1 |
| CER (volumenes no vistos sin tablas) | 4,40 % | 954 paginas, Transformers, penalty 1.1 |
| CER (ONNX float16) | 5,20 % | 195 paginas de test con listas y tablas, frente a 5,23 % en PyTorch, 7 dic 2026 |
| CER (vLLM, texto corrido) | 3,77 % | 172 paginas, penalty 1.0, vLLM 0.35.0rc1.dev833 con salvaguardas |
| CER (vLLM, sin tablas) | 3,99 % | 954 paginas de desarrollo, penalty 1.0 |
| CER (Transformers, todas las clases) | 5,33 % | 195 paginas de test con listas y tablas, penalty 1.0, frente a 5,23 % a 1.1 |

Nota del autor: las tablas de resultados se midieron con penalty 1.1 antes del cambio a 1.0 del 15 de diciembre de 2026 y no se han vuelto a medir a 1.0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,63 B parametros en bfloat16 el peso ocupa aproximadamente 1,3 GB, y la exportacion ONNX float16 ocupa 1,4 GB.
- GPU recomendadas: no disponible; el autor demuestra ejecucion en CUDA con Transformers y en vLLM.
- Cabe en GPU de consumo: si, por tamano de pesos, aunque no se especifican modelos concretos.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), vLLM (builds con soporte nativo de Nemotron 3.5 Parse: 0.33.0rc1.dev234, 0.35.0rc1.dev833; NVIDIA valido 0.32.1rc1.dev505; vLLM 0.26.0 no lo soporta), ONNX float16 y WebGPU mediante onnxruntime-web.
- Throughput estimado: 3,32 a 3,36 paginas por segundo en vLLM 0.33 con el modelo draft de 16 y una pagina cada vez (frente a 3,49 sin `--mm-processor-cache-gb 0`, 11 dic 2026).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia es el modelo base nvidia/Nemotron-3.5-Parse, del que este es un ajuste fino orientado a HTR en sueco; no se han publicado metricas del modelo base en la informacion disponible para comparar directamente.

| Modelo | Parametros | Contexto | CER (texto corrido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffu-nemotron-parse-htr | 0,63 B | no disponible | 3,73 % (test, 172 paginas) | openmdw-1.1 | Hugging Face |
| nvidia/Nemotron-3.5-Parse | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el autor advierte de que el modelo puede repetir texto en listas largas; por eso requiere `no_repeat_ngram_size=10` y las salvaguardas de vLLM. Con penalty 1.0, un inventario del conjunto de test (`559df35e3633_right`) pierde aproximadamente un tercio de su texto.
- Limitaciones de contexto o idioma: el modelo solo soporta sueco (sv) y una pagina por imagen en RGB; las aperturas de dos paginas deben cortarse por el pliegue antes de la inferencia.
- Restricciones de licencia: licencia openmdw-1.1 (campo `license: other`); no se detallan en la informacion disponible las condiciones para uso comercial.
- Caveats para produccion: el modelo no es una publicacion oficial de NVIDIA; la version publicada de vLLM 0.26.0 no dispone de soporte nativo de Nemotron 3.5 Parse; la precision y velocidad de vLLM se midieron solo en 0.35.0rc1.dev833; las tablas de resultados corresponden a penalty 1.1 y no se han remedido a 1.0; la exportacion ONNX puntua ligeramente peor (5,20 % frente a 5,23 % en PyTorch en 195 paginas con listas y tablas, segun la medicion del 7 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Proyecto diffu: https://github.com/Borg93/diffu2
- Modelo draft: `dflash2/README.md` (en el repositorio del modelo)
- Exportacion ONNX y packs WebGPU: `onnx/README.md` (en el repositorio del modelo)
- Licencia: `LICENSE` (en el repositorio del modelo)

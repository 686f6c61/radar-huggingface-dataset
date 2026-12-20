# Gabriel/diffu-nemotron-parse-htr

## Resumen

`diffu-nemotron-parse-htr` es un ajuste fino (fine-tune) del modelo NVIDIA Nemotron 3.5 Parse, de 0,63 B de parametros, especializado en reconocimiento de texto manuscrito (HTR) sobre documentos historicos de archivo en sueco. Lo desarrolla el usuario Gabriel como parte del proyecto diffu y no es una publicacion oficial de NVIDIA. El modelo recibe la imagen de una pagina completa en RGB y devuelve el texto en orden de lectura, acompanado de un bounding box y una clase para cada bloque detectado.

Su relevancia radica en que aborda un problema poco cubierto: la transcripcion de registros manuscritos de archivo con tablas y listas, donde la mayoria de los OCR fallan. Reporta un 3,73 % de tasa de error de caracteres (CER) en las 172 paginas de texto corrido del conjunto de test, y un 4,55 % en 974 paginas de 5 volumenes no vistos en entrenamiento. Incluye un modelo borrador para decodificacion especulativa, una exportacion ONNX en float16 (1,4 GB) y paquetes para WebGPU en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de NVIDIA Nemotron 3.5 Parse, codigo personalizado `nemotron_parse`) |
| Parametros totales | 630.800.504 (~0,63 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (exportacion ONNX); bfloat16 en Transformers; no se detallan otras |
| Idiomas soportados | sueco (sv) |
| Licencia | openmdw-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors, ONNX (float16, 1,4 GB), paquetes WebGPU (1,44 GB con el modelo borrador) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `nvidia/Nemotron-3.5-Parse`, un modelo de 0,63 B de parametros para tarea image-text-to-text con pipeline `nemotron_parse`. La model card no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, etc.), por lo que no se dispone de esa informacion. El ajuste se ha realizado sobre datos de archivo sueco manuscrito, con evaluacion separada de texto corrido frente a listas y tablas.

El repositorio incluye un modelo borrador en `dflash2/` para decodificacion especulativa y un export ONNX que obtiene 5,20 % CER frente al 5,23 % de PyTorch en 195 paginas de test con listas y tablas. El prompt de tarea es fijo (`<predict_bbox><predict_classes><output_markdown><predict_text_in_pic>`) y el modelo genera texto con bounding boxes y clases por bloque. Se recomienda `no_repeat_ngram_size=10` y `repetition_penalty=1.0` para evitar repeticiones en listas largas.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre paginas completas de archivo en sueco.
- Salida estructurada: texto en orden de lectura con bounding box y clase por bloque.
- Deteccion y transcripcion de tablas y listas (evaluadas por separado del texto corrido).
- Generacion en formato Markdown (`output_markdown`).
- Procesamiento de una pagina por imagen en RGB (requiere cortar aperturas de dos paginas por el pliegue).
- Ejecucion en Transformers y vLLM; export ONNX para CPU y paquetes WebGPU para navegador.
- Decodificacion especulativa mediante modelo borrador incluido (`dflash2/`).
- No se documentan capacidades de tool calling, agentes, razonamiento general ni multilingue (solo sueco).

## Casos de uso

- Digitalizacion de registros parroquiales y censos historicos suecos: el modelo transcribe paginas manuscritas completas con bounding boxes, lo que permite indexar y buscar sobre el texto extraido en proyectos de archivo.
- Extraccion de inventarios y tablas contables de archivo: al devolver clases por bloque, se pueden separar tablas y listas del texto corrido para su posterior procesamiento estructurado.
- Pipelines de archivado masivo con vLLM: el modelo se sirve con vLLM (build con soporte nativo de Nemotron 3.5 Parse) y procesa muchas paginas por segundo (3,49 frente a 3,32-3,36 paginas/s en las pruebas citadas), adecuado para lotes de miles de paginas.
- Lectura en navegador sin servidor: los paquetes WebGPU (onnxruntime-web, 1,44 GB con el borrador) permiten transcribir paginas localmente en el cliente, util para consulta de archivos en linea con privacidad.
- Investigacion historica y linguistica: la salida con CER del 3,73 % en texto corrido permite construir corpus de sueco historico con calidad suficiente para analisis lexico y estadistico.
- Control de calidad de digitalizaciones existentes: comparar la transcripcion del modelo con OCR previo para detectar paginas mal digitalizadas o con errores sistematicos.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| CER texto corrido (test) | 3,73 % | 172 paginas, Transformers, penalty 1.0, no_repeat_ngram 10 |
| CER volumenes no vistos | 4,55 % | 974 paginas de 5 volumenes, penalty 1.1 |
| CER volumenes no vistos sin tablas | 4,40 % | 954 paginas, penalty 1.1 |
| CER ONNX vs PyTorch | 5,20 % vs 5,23 % | 195 paginas de test con listas y tablas |
| CER vLLM texto corrido | 3,77 % (1.0) vs 4,05 % (1.1) | 172 paginas, vLLM 0.35.0rc1.dev833 |
| CER vLLM dev sin tablas | 3,99 % (1.0) vs 4,35 % (1.1) | 954 paginas |
| CER test con listas/tablas | 5,33 % (1.0) vs 5,23 % (1.1) | 195 paginas, Transformers |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas son especificas de HTR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 0,63 B de parametros en bfloat16 el peso ocupa ~1,3 GB, mas overhead de activaciones y procesador de imagen.
- GPU recomendadas: no se especifican; el ejemplo de la model card usa `cuda` con bfloat16.
- Cabe en GPU consumer: previsiblemente si, dado el tamano (0,63 B), aunque no se confirma en la informacion.
- Despliegue: Transformers (`trust_remote_code=True`), vLLM (build con soporte nativo de Nemotron 3.5 Parse; validado con 0.32.1rc1.dev505, servido con 0.33.0rc1.dev234 y 0.35.0rc1.dev833), ONNX (CPU) y WebGPU (navegador).
- Throughput: ~3,3-3,5 paginas/s en vLLM (0.33, un borrador de 16, una pagina a la vez) segun las pruebas citadas.
- El repo ocupa 8,2 GB en total (incluye borrador, ONNX y paquetes web).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffu-nemotron-parse-htr | 0,63 B | no disponible | 3,73 % CER test (sueco) | openmdw-1.1 | Hugging Face |
| nvidia/Nemotron-3.5-Parse (base) | 0,63 B | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR/OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta sueco; no hay capacidades multilingues documentadas.
- Procesa una pagina por imagen en RGB; las aperturas de dos paginas deben cortarse por el pliegue.
- Riesgo de repeticiones en listas largas: requiere `no_repeat_ngram_size=10` y los safeguards incluidos en vLLM (`NoRepeatNGram`, `RepetitionStop`, `DropRepeatedBlocks`).
- En vLLM es necesario `--override-generation-config` porque vLLM ignora `do_sample` y elimina tokens especiales por defecto.
- Con `repetition_penalty=1.0` una pagina de inventario (`559df35e3633_right`) pierde cerca de un tercio del texto segun la model card.
- Las tablas de resultados se midieron con penalty 1.1 y no se han vuelto a medir con 1.0.
- Licencia openmdw-1.1 (etiquetada como `other`): revisar terminos antes de uso comercial.
- No es una publicacion oficial de NVIDIA; es un fine-tune de terceros.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Requiere builds especificos de vLLM con soporte nativo de Nemotron 3.5 Parse; la version 0.26.0 no lo incluye.

## Enlaces

- Hugging Face: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Proyecto diffu: https://github.com/Borg93/diffu2
- Modelo borrador: `dflash2/README.md` (en el repositorio)
- Export ONNX: `onnx/README.md` (en el repositorio)
- Paquetes WebGPU: `onnx/web/README.md` (en el repositorio)

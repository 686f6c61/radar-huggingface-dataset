# Biomanticus/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-Basalt es una cuantización no uniforme en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, un MoE disperso de 763,2B parámetros con 384 expertos enrutados por capa (6 activos por token), codificador de visión y ventana de contexto de 1M de tokens. La publicación corre a cargo de Biomanticus y aplica dos métodos desarrollados en el DASLab del Institute of Science and Technology Austria: GSQ (Gumbel-Softmax Quantization) para la cuantización escalar de cada tensor y RCO (Riemannian Constrained Optimization) para asignar un tipo de cuantización distinto a cada tensor bajo una restricción de tamaño total.

El resultado es un GGUF de precisión mixta a 1,75 bits por peso (bpw) en el backbone, con 121,04 GB para los pesos del transformer y 110,60 GB para el fichero Engram compartido (tablas de búsqueda de 196,6B parámetros a IQ4_NL), lo que da un total de 231,64 GB. Frente a la cuantización uniforme, que aplica el mismo tipo a todos los tensores, el reparto por sensibilidad permite mantener calidad a un tamaño mucho menor.

Es relevante porque demuestra que un modelo de 763B parámetros puede ejecutarse en una GPU de 12 GB de VRAM mediante el runtime Strata, con el backbone paginado desde memoria del sistema y las tablas Engram mapeadas desde SSD. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con 384 expertos enrutados por capa (6 activos por token) y codificador de vision |
| Parametros totales | 763,2B (551,9B en backbone + 196,6B en tablas Engram) |
| Parametros activos | 6 de 384 expertos enrutados por capa (numero total de parametros activos no disponible) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | IQ1_S (1,50 bpw), IQ1_M (1,75 bpw), IQ2_XXS (2,00 bpw); asignacion por tensor via GSQ+RCO; Engram fijo a IQ4_NL (4,50 bpw); mmproj en BF16 o Q8_0; draft DSpark en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (5 shards por build) + fichero Engram GGUF + mmproj GGUF + dspark GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 763,2B parámetros con 384 expertos enrutados por capa, de los cuales 6 se activan por token. Incluye un codificador de visión para entrada de imágenes (pipeline image-text-to-text) y una ventana de contexto de 1M tokens. Los expertos enrutados concentran la mayor parte del recuento de parámetros y, por tanto, del presupuesto de tamaño, de modo que la búsqueda de GSQ+RCO asigna el tipo de cuantización por capa (GGUF no puede expresarlo por experto).

La cuantización se realiza en dos fases. GSQ (Gumbel-Softmax Quantization) es una cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación de Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits manteniendo formatos escalares estándar como GGUF. RCO (Riemannian Constrained Optimization) asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto de tamaño total, reformulando la restricción como una variedad de Riemann suave en espacio logit que permite optimizar por gradiente sobre la pérdida de la tarea con cumplimiento exacto del presupuesto y sin hiperparámetros específicos de la restricción.

Las tablas Engram (196,6B parámetros) son una búsqueda, no un peso de matmul, por lo que se mantienen a tipo fijo IQ4_NL en todos los builds y quedan excluidas de la búsqueda. El bpw reportado es la media sobre los 551,2B pesos del backbone sin el token embedding.

## Capacidades

- Generacion de texto y razonamiento en ventanas de hasta 1M tokens.
- Procesamiento de imagenes (pipeline image-text-to-text con codificador de vision y proyector mmproj).
- Razonamiento multi-paso y soporte de agentes (capacidad esperable de un MoE de este tamano; no se detalla en la informacion disponible).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa mediante el draft DSpark en MXFP4 (`dspark-DeepSeek-V4.1-Flash-1214-MXFP4.gguf`, 8,51 GB).
- Ejecucion con backbone paginado desde memoria del sistema (Strata) y tablas Engram mapeadas desde disco.

## Casos de uso

- Inferencia de un modelo de 763B en hardware de consumo: con Strata, cualquier build corre en una GPU de 12 GB de VRAM, con el backbone en memoria del sistema y el fichero Engram en SSD. Util para experimentacion y evaluacion sin acceso a clusters.
- Analisis de documentos largos: la ventana de 1M tokens permite procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion.
- Procesamiento de imagenes y texto combinados: el pipeline image-text-to-text con mmproj BF16 o Q8_0 sirve para extraccion de informacion de capturas, documentos escaneados o graficos.
- Servicio de chat multi-turno con contexto extenso: el modelo mantiene conversaciones largas gracias al contexto de 1M tokens, con la cuantizacion IQ1_M como compromiso entre tamano (121 GB de backbone) y calidad.
- Despliegue en entornos con VRAM limitada pero RAM y SSD abundantes: la paginacion del backbone y el mapeo disperso de las tablas Engram (una fila por token) reducen la huella en VRAM.
- Investigacion sobre cuantizacion de precisión mixta: los builds IQ1_S, IQ1_M e IQ2_XXS permiten comparar el impacto de 1,50, 1,75 y 2,00 bpw sobre el mismo modelo base.
- Aceleracion de generacion con decodificacion especulativa: el draft DSpark en MXFP4 se usa junto al backbone para reducir la latencia por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card se interrumpe en la seccion "Resul" y no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas de calidad frente al modelo base o a otras cuantizaciones.

## Requisitos de hardware

- VRAM: con Strata, todos los builds corren en una GPU de 12 GB de VRAM, con el resto del modelo en memoria del sistema. El backbone no necesita caber en VRAM.
- Tamano en disco por build: IQ1_S 214,44 GB (backbone 103,84 GB + Engram 110,60 GB); IQ1_M 231,64 GB (121,04 GB + 110,60 GB); IQ2_XXS 249,40 GB (138,81 GB + 110,60 GB). El fichero Engram se descarga una sola vez y sirve para todos los builds.
- Ficheros auxiliares: mmproj BF16 0,97 GB o Q8_0 0,52 GB; draft DSpark MXFP4 8,51 GB.
- Almacenamiento: se recomienda SSD para el fichero Engram, de modo que la paginacion sea barata.
- GPU recomendadas: no disponible. La model card solo acredita el funcionamiento en una GPU de 12 GB con Strata.
- Opciones de despliegue: llama.cpp (carga el fichero Engram con `--ple`) y Strata (https://github.com/Niko1221/Strata). vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-Basalt | 763,2B (551,9B backbone + 196,6B Engram) | 1M tokens | GGUF 1,75 bpw (backbone), IQ4_NL (Engram) | MIT | Hugging Face, 0 descargas, 1 like |
| DeepSeek-V4.1-Flash-1214 (base) | 763,2B | 1M tokens | Pesos sin cuantizar | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_S | 763,2B | 1M tokens | GGUF 1,50 bpw | MIT | Mismo repositorio, 214,44 GB |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS | 763,2B | 1M tokens | GGUF 2,00 bpw | MIT | Mismo repositorio, 249,40 GB |
| DeepSeek-V4.1-Flash-1017 (Engram) | no disponible | no disponible | Engram IQ4_NL con valores distintos | no disponible | Hugging Face; incompatible con este release |

No se dispone de datos de rendimiento para comparar la calidad de estas cuantizaciones frente al modelo base ni frente a alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 1,75 bpw (IQ1_M) implica una perdida de calidad frente al modelo base; no se han publicado benchmarks que cuantifiquen esa degradacion.
- El fichero Engram de DeepSeek-V4.1-Flash-1017 contiene valores distintos y no es intercambiable con el de este release.
- El fichero Engram (110,60 GB) es obligatorio para todos los builds y debe descargarse aparte; sin el, el modelo no funciona.
- La asignacion de cuantizacion es por capa, no por experto, porque GGUF no puede expresarlo por experto.
- El modelo base es de licencia no disponible en la informacion proporcionada; la licencia MIT de este repositorio cubre la cuantizacion, pero conviene verificar los terminos del modelo original antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like: no hay evidencia de uso en produccion ni de validacion comunitaria.
- La model card esta truncada en la seccion "Resul", por lo que faltan resultados de evaluacion y detalles de la busqueda de cuantizacion.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta documentado.
- Riesgo de alucinacion y sesgos: no se han documentado en la informacion disponible.
- La dependencia de paginacion desde RAM y SSD con Strata implica que el throughput estara limitado por el ancho de banda de memoria del sistema y del disco, no solo por la GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Biomanticus/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- DASLab: https://github.com/IST-DASLab
- Runtime Strata: https://github.com/Niko1221/Strata

# calibress/DT-OCR-1.0-MLX-6bit

## Resumen

DT-OCR-1.0-MLX-6bit es una cuantizacion en 6 bits del modelo de vision-lenguaje DT-OCR-1.0 de Ant Digital Technologies (inclusionAI), convertida por el usuario calibress mediante MLX-VLM 0.8.6 para su ejecucion en Apple silicon. Su proposito es el reconocimiento optico de caracteres y el parseo de documentos: extrae texto, tablas en formato OTSL y formulas en LaTeX a partir de recortes de imagen.

La cuantizacion aplica cuantizacion afin de 6 bits con tamano de grupo 64 al modelo de lenguaje, mientras que el codificador de vision permanece en BF16. El resultado son 813,2 MB de pesos en formato safetensors, lo que reduce de forma notable los requisitos de memoria frente al modelo original y permite inferencia local en equipos con chip Apple (serie M).

Es relevante porque cubre un nicho especifico (OCR estructurado de tablas y formulas, no solo texto plano) con despliegue local ligero y reproducible, y porque el repositorio documenta sumas de comprobacion SHA-256 y una bateria de seis pruebas de OCR que el modelo convertido paso igual que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (familia qwen3_5, segun tags); detalle interno no disponible |
| Parametros totales | No disponible (el recuento de parametros sin verificar no permite inferir tamano) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits con cuantizacion afin y tamano de grupo 64 (modelo de lenguaje); codificador de vision en BF16 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos en 813,2 MB; repositorio de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo es una adaptacion cuantizada del DT-OCR-1.0 original de inclusionAI (Ant Digital Technologies). El repositorio lo etiqueta con la familia de arquitectura qwen3_5 y con la libreria mlx-vlm, donde el modelo de lenguaje se compone de un transformador cuantizado a 6 bits con grupo de 64 y el codificador de vision se mantiene en precision BF16. No se proporciona en la informacion disponible el numero exacto de capas, dimensiones, parametros ni la longitud de contexto del modelo original.

Tampoco se detallan datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones tecnicas especificas del autor original. Lo que si se documenta es la trazabilidad de la conversion: se empleo MLX-VLM 0.8.6 y el modelo convertido supero las mismas seis pruebas de OCR que el original (texto en ingles y chino, dos tablas en OTSL y dos formulas en LaTeX), con reproducibilidad de tokens en una segunda ejecucion sobre una factura en ingles.

## Capacidades

- Reconocimiento optico de caracteres sobre recortes de imagen, con soporte para texto en ingles y chino.
- Parseo de tablas y representacion estructurada en formato OTSL.
- Identificacion de formulas matematicas y representacion en LaTeX.
- Comunicacion en formato conversacional de imagen a texto (pipeline image-text-to-text).
- Inferencia local en Apple silicon mediante MLX y la libreria mlx-vlm.
- Extraccion de texto mediante instruccion textual ("Extract the text in the image."), con control de temperatura y limite de tokens.
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Digitalizacion de facturas y albaranes: se recorta el bloque de texto o la tabla de importes y el modelo extrae el contenido en texto plano u OTSL, lo que facilita su volcado a un ERP o a una hoja de calculo dada la precision documentada en facturas en ingles.
- Extraccion de tablas financieras en informes: el prompt de parseo a OTSL permite reconstruir la estructura de filas y columnas sin OCR generico que aplane la disposicion, util para pipelines de analisis de series de tiempo.
- Lectura de formulas academicas: la conversion a LaTeX facilita la inclusion de ecuaciones de articulos, libros o apuntes en documentos tecnicos o bases de conocimiento matematicas.
- Procesamiento local en flujos graficos de Apple: con 813 MB de pesos puede ejecutarse en un MacBook con chip Apple sin conexion a la nube, algo adecuado para documentos confidenciales que no deben salir del dispositivo.
- Preprocesamiento para RAG documental: como paso previo a un sistema de recuperacion, el modelo convierte paginas escaneadas en texto y tablas estructuradas antes de la fragmentacion y la indexacion.
- Verificacion de transcripciones en chino e ingles: para validar salidas de otros motores OCR o para tareas de revision manual asistida donde el recorte se acompana de la transcripcion esperada.
- Automatizacion de generacion de codigo LaTeX: en pipelines de edicion cientifica se introduce cada formula como imagen y se obtiene su expresion LaTeX lista para insertar en el documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas evaluaciones descritas son seis comprobaciones cualitativas de OCR (ingles y chino, dos tablas en OTSL y dos formulas en LaTeX) y una prueba de reproducibilidad de tokens; no se reportan metricas cuantitativas como MMLU, HumanEval, GSM8K, CER o exactitud por prompt.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible como cifra publicada; el repositorio ocupa 0,8 GB y los pesos pesan 813,2 MB, por lo que la huella real es mayor al sumar codificador de vision en BF16, activaciones y cache de contexto.
- Plataforma objetivo: Apple silicon con soporte MLX; la ejecucion documentada es mediante `mlx_vlm.generate` con mlx-vlm 0.8.6.
- GPU recomendadas: no se documentan GPU CUDA ni modelos concretos; el artefacto esta pensado para chips Apple (serie M). Su uso en NVIDIA o AMD requeriria conversion a otro formato, no disponible.
- Capacidad en GPU de consumo: no confirmada por el autor; el tamano de pesos sugiere que puede caber en equipos con memoria unificada de 8 GB o mas, pero no hay mediciones publicadas.
- Despliegue: MLX y mlx-vlm en local; no se ofrecen variantes GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y plataforma | Licencia | Estado |
|---|---|---|---|---|---|
| calibress/DT-OCR-1.0-MLX-6bit | No disponible | No disponible | safetensors, MLX (Apple silicon) | Apache 2.0 | Publicado, 0 descargas y 0 likes en el momento de la consulta |
| inclusionAI/DT-OCR-1.0 (base) | No disponible | No disponible | original sin cuantizar, detalle no disponible | Apache 2.0 | Referencia del autor original |
| Otros modelos OCR de vision-lenguaje | No disponible en la informacion suministrada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Repositorio muy reciente (creado y actualizado el mismo dia) con cero descargas y cero likes: no hay validacion externa de la comunidad, solo las pruebas del autor de la conversion.
- Solo validado para ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado aunque la licencia lo permita.
- Uso orientado a recortes de imagen (bloques de texto, tablas, formulas), no a documentos completos de gran formato; el contexto no esta documentado y el limite de tokens debe ajustarse manualmente.
- No se proporcionan metricas cuantitativas de acierto (CER, exactitud de tablas), por lo que la calidad real en produccion debe medirse con un conjunto propio.
- La cuantizacion a 6 bits con grupo 64 puede introducir degradaciones respecto al original; el autor indica equivalencia en seis pruebas, no en todo el dominio.
- El codificador de vision permanece en BF16: la memoria total no se reduce en esa parte.
- Restriccion de plataforma: el formato MLX limita el despliegue a Apple silicon; para servidores NVIDIA u otros entornos habria que convertir el modelo base.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; conviene conservar el archivo LICENSE incluido.
- Riesgo de alucinacion en caracteres o celdas ilegibles no cuantificado; no hay informacion sobre sesgos del modelo base.

## Enlaces

- Repositorio del modelo: https://huggingface.co/calibress/DT-OCR-1.0-MLX-6bit
- Perfil del autor de la cuantizacion: https://huggingface.co/calibress
- Modelo base (inclusionAI/DT-OCR-1.0): https://huggingface.co/inclusionAI/DT-OCR-1.0/tree/5013ff115d34528a2b99fe664cc7c03041f9bb15
- Model card original: https://huggingface.co/inclusionAI/DT-OCR-1.0/blob/5013ff115d34528a2b99fe664cc7c03041f9bb15/README.md
- Licencia: https://huggingface.co/calibress/DT-OCR-1.0-MLX-6bit/blob/main/LICENSE

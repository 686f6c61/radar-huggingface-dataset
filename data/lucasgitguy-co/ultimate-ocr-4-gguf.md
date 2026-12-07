# Lucasgitguy-co/Ultimate-OCR-4-GGUF

## Resumen

Ultimate-OCR-4-GGUF es la version cuantizada en formato GGUF de Ultimate-OCR-4, un modelo especializado en reconocimiento optico de caracteres (OCR) y lectura de texto manuscrito. Lo desarrolla el autor independiente Lucasgitguy-co y se distribuye con licencia Apache 2.0. El modelo resuelve la tarea de extraer texto de imagenes (image-text-to-text), con especial enfasis en escritura manual y documentos escaneados, y su relevancia practica radica en que ofrece una version de muy bajo peso (desde 428 MiB en Q3_K_M) que puede ejecutarse en hardware modesto mediante llama.cpp.

El modelo base cuenta con 752.393.024 parametros (aproximadamente 0,75 mil millones) y sigue una arquitectura multimodal derivada de la familia Qwen (etiquetada como qwen3.5 en los tags), con un proyector de vision separado que se mantiene en BF16 en todas las cuantizaciones. El repositorio GGUF incluye los pesos del modelo de lenguaje cuantizados de forma dinamica ("imatrix") y el proyector visual en `mmproj.gguf`, lo que permite su uso con la CLI multimodal de llama.cpp.

La publicacion incluye una tabla de divergencia KL frente a BF16 para cada cuantizacion, lo que permite evaluar la perdida de calidad del modelo de lenguaje de forma objetiva. No se han publicado en la informacion disponible datos de benchmarks de precision OCR ni especificaciones detalladas de contexto o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text basada en Qwen (tag qwen3.5) con proyector de vision |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q5_K_M, Q4_K_M, Q3_K_M (variantes dinamicas imatrix); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`model.gguf`, `mmproj.gguf`) |

## Arquitectura y entrenamiento

El modelo es multimodal de tipo image-text-to-text: combina un modelo de lenguaje (derivado de la familia Qwen, segun los tags) con un proyector de vision que transforma la imagen en embeddings consumibles por el modelo de lenguaje. En la version GGUF, el proyector de vision se mantiene siempre en BF16, mientras que los pesos del modelo de lenguaje se cuantizan de forma dinamica con calibracion imatrix, de modo que cada nivel de cuantizacion conserva solo si supera en divergencia KL a la cuantizacion plana equivalente.

Los datasets de entrenamiento citados en la model card son Teklia/IAM-line (texto manuscrito en lineas), radhakrishnadeshpande/gnhk-pagelevel (paginas manuscritas) y nielsr/funsd (documentos de formularios escaneados). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card remite a la ficha del modelo principal para los detalles del metodo de entrenamiento y las puntuaciones.

## Capacidades

- Extraccion de texto a partir de imagenes (OCR) en documentos impresos y escaneados.
- Reconocimiento de escritura manual, entrenado especificamente con datasets de lineas y paginas manuscritas.
- Procesamiento de documentos de formularios (dataset FUNSD), orientado a la lectura de campos y estructura de documentos.
- Generacion de texto condicionada a imagen mediante prompt de instruccion (por ejemplo, "Extract the text in the image.").
- Ejecucion local con llama.cpp a traves de la CLI multimodal `llama-mtmd-cli`.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y modo conversacional.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision general o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Digitalizacion de notas manuscritas: el modelo recibe una imagen de una nota y devuelve el texto transcrito, aprovechando su entrenamiento sobre IAM-line y gnhk-pagelevel para manuscritos en linea y a nivel de pagina.
- Procesamiento de formularios escaneados: al estar entrenado con FUNSD, puede extraer el texto de campos y documentos administrativos digitalizados en pipelines de captura de datos.
- Digitalizacion masiva en local: con cuantizaciones de 428-635 MiB, permite procesar lotes de imagenes en equipos sin GPU dedicada mediante llama.cpp, reduciendo costes frente a servicios en la nube.
- Integracion en aplicaciones de escritorio o moviles: el reducido tamano del modelo (menos de 1 GB en Q4_K_M) facilita su empaquetado en herramientas de escaneo o toma de notas que requieran OCR sin conexion.
- Archivado y busqueda de documentos: extraccion de texto de imagenes escaneadas para indexar y hacer buscable el contenido de archivos historicos o administrativos.
- Preprocesado en pipelines de datos: uso del modelo como paso de OCR previo a tareas de NLP (clasificacion, extraccion de entidades) sobre documentos convertidos a texto.
- Prototipado e investigacion en OCR: al publicarse scripts de calibracion y entrenamiento, sirve como base reproducible para experimentar con cuantizacion dinamica y ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la divergencia KL frente a BF16 de las cuantizaciones, medida sobre texto reservado (no sobre precision de lectura):

| Cuantizacion | Tamano | Divergencia KL (dinamica) | Divergencia KL (plana) |
|---|---:|---:|---:|
| BF16 (`model.gguf`) | 1.446 MiB | 0 | - |
| Q5_K_M | 635 MiB | 0,0045 | 0,0100 |
| Q4_K_M | 517 MiB | 0,0186 | 0,0303 |
| Q3_K_M | 428 MiB | 0,0706 | 0,1127 |

## Requisitos de hardware

- VRAM estimada: inferior a 2 GB en todas las cuantizaciones (1.446 MiB en BF16, 635 MiB en Q5_K_M, 517 MiB en Q4_K_M, 428 MiB en Q3_K_M), mas el proyector de vision en BF16.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en equipos integrados.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli`; el ecosistema incluye variantes MLX y OpenVINO en repositorios separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables, por lo que la comparacion se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ultimate-OCR-4-GGUF | 752 M | no disponible | Apache 2.0 | GGUF |
| Ultimate-OCR-4 (original) | 752 M | no disponible | Apache 2.0 | safetensors (BF16) |
| Alternativas OCR especializadas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- No se han publicado benchmarks de precision OCR en la informacion disponible; la divergencia KL mide el modelo de lenguaje, no la exactitud de lectura.
- El autor es un desarrollador independiente; no hay evidencia de evaluacion externa ni auditoria del modelo.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir texto que no aparece en la imagen, especialmente en documentos degradados o con caligrafia dificil.
- Idiomas soportados no especificados; el entrenamiento se basa en datasets mayoritariamente en ingles (IAM, FUNSD), lo que puede limitar el rendimiento en otros idiomas.
- Longitud de contexto no disponible; documentos de muchas paginas pueden requerir procesamiento por fragmentos.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los datasets de entrenamiento citados.
- Las cuantizaciones Q3_K_M presentan una divergencia KL notablemente mayor (0,0706), lo que puede degradar la calidad de salida en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Version MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-MLX
- Version OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-OpenVINO
- Version Autocorrect: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Repositorio de codigo, entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate

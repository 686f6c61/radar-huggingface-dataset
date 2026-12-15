# Lucasgitguy-co/Ultimate-OCR-5-Autocorrect

## Resumen

Ultimate-OCR-5-Autocorrect es un modelo de visión-lenguaje especializado en lectura de documentos (OCR) y corrección ortográfica, desarrollado por el usuario Lucasgitguy-co. Se construye como un ajuste fino (fine-tuning) sobre Ultimate-OCR-4-Autocorrect, que a su vez deriva de la familia Qwen 3.5, y está orientado a un fallo concreto observado en clientes de chat con imágenes: la tendencia a devolver una única línea de descripción en lugar de una transcripción completa del documento.

El modelo incorpora una plantilla Jinja que convierte un prompt genérico como "What is in this picture?" en una instrucción de extracción de texto, mitigando la repetición de encabezados en páginas densas. Se distribuye en formato safetensors para Transformers y en GGUF (Q5_K_M) con su correspondiente archivo mmproj para llama.cpp, lo que permite ejecución local en equipos de consumo. El repositorio ocupa 3,1 GB y acumula 755 descargas.

Su relevancia radica en que aborda un caso de uso práctico —la transcripción fiable de documentos en entornos locales— con un entrenamiento ligero y verificable, aunque con limitaciones claras en cuanto a generalización y calidad de OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen 3.5, pipeline image-text-to-text) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (cuantización estándar en v5; dinámica en v4) |
| Idiomas soportados | No disponible (los datos de entrenamiento usan texto corto en neerlandés e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (con mmproj.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Ultimate-OCR-4-Autocorrect, basado en Qwen 3.5, y se ajusta mediante LoRA de rango 8 aplicado a los residuos de los últimos ocho bloques del modelo de lenguaje, actualizando 450.560 parámetros que posteriormente se fusionan en pesos BF16. El entrenamiento se realizó localmente en una CPU Apple silicon con 128 mini-documentos generados sintéticamente, que contienen texto corto en neerlandés e inglés, precios, fechas, códigos y líneas de cabecera y pie, además de tres prompts distintos.

La entropía cruzada media en modo teacher-forced sobre 12 ejemplos generados adicionales pasó de 0,4878 a 0,1007 tras el ajuste. La validación emplea el mismo generador que el entrenamiento, por lo que no mide generalización a documentos reales. En una prueba de regresión con cuatro imágenes sintéticas adicionales (174 caracteres de referencia), con el prompt "What is in this picture?" y decodificación greedy, el modelo produjo 0 ediciones de caracteres frente a 1599 del modelo v4. Esta comparación usa builds Q5_K_M (cuantización dinámica para v4 y estándar para v5) y normaliza los espacios en blanco; se trata de una prueba pequeña que no establece la precisión general de OCR.

## Capacidades

- Extracción de texto de imágenes de documentos (OCR) con soporte para texto impreso y manuscrito (etiquetas `ocr` y `handwriting`).
- Corrección ortográfica y reformulación de texto extraído; el autor recomienda la versión literal para citas exactas o identificadores.
- Conversación multimodal image-text-to-text mediante plantillas de chat.
- Plantilla Jinja incluida que transforma prompts genéricos en instrucciones de extracción y reduce la repetición de encabezados en páginas densas.
- Ejecución local con llama.cpp (GGUF + mmproj) y con Transformers (safetensors).
- Integración con un runner en Python que combina extracción nativa de texto, Tesseract para diseños impresos y un captioner opcional VisionPsy2.
- No se documenta soporte explícito de tool calling, agentes, modo thinking, audio ni otras capacidades avanzadas.

## Casos de uso

- Digitalización de documentos en local: el modelo permite transcribir páginas escaneadas sin enviar datos a servicios en la nube, usando llama.cpp con el GGUF Q5_K_M y el mmproj asociado, lo que resulta adecuado para documentos con datos sensibles.
- Corrección ortográfica de transcripciones: tras una extracción OCR, el modelo puede normalizar erratas y reformular frases, útil en pipelines de digitalización de archivos históricos o administrativos.
- Procesamiento de documentos densos por lotes: el runner en Python combina Tesseract para diseños impresos y el modelo para texto manuscrito o corrección, permitiendo generar un transcript único y una descripción Markdown separada.
- Integración en clientes de chat con imágenes: la plantilla Jinja convierte consultas genéricas en instrucciones de extracción, evitando que el cliente devuelva solo una línea de descripción en lugar de la transcripción completa.
- Extracción de campos estructurados en documentos cortos: precios, fechas, códigos y líneas de cabecera y pie, que son el tipo de contenido presente en los datos de entrenamiento del modelo.
- Pruebas de regresión de pipelines OCR: el modelo puede servir como referencia para comparar ediciones de caracteres entre versiones de un sistema de transcripción, tal como hizo el autor con v4 y v5.
- Lectura de notas manuscritas en neerlandés e inglés: aunque el autor advierte que la calidad en manuscrito no está establecida, el modelo está etiquetado para handwriting y puede usarse con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas internas de entrenamiento y una prueba de regresión:

| Prueba | Ultimate-OCR-4 | Ultimate-OCR-5 |
|---|---|---|
| Entropía cruzada teacher-forced (12 ejemplos) | 0,4878 | 0,1007 |
| Ediciones de caracteres (4 imágenes sintéticas, 174 caracteres de referencia) | 1599 | 0 |

Ambas pruebas usan datos sintéticos generados por el mismo generador que el entrenamiento y no permiten extrapolar precisión general de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 3,1 GB y el GGUF Q5_K_M es el artefacto principal para ejecución local, por lo que el modelo cabe en GPUs de consumo con 8 GB o más de VRAM, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en CPU Apple silicon, lo que sugiere que la inferencia es viable en hardware modesto.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más, dado el tamaño del GGUF Q5_K_M, aunque no hay confirmación oficial.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli con mmproj.gguf), Transformers con model.safetensors, y el runner Python del autor en GitHub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (OCR multimodal de tamaño similar) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El entrenamiento y la validación usan el mismo generador sintético, por lo que la generalización a documentos reales no está demostrada.
- El modelo puede omitir, duplicar, traducir, inventar o reescribir texto; el autor recomienda revisar letra pequeña, fechas, identificadores, orden de tablas, nombres, manuscritos, texto tachado y mezclas de idiomas.
- Las descripciones fuera de tema pueden generar más ediciones de caracteres que caracteres de referencia.
- La plantilla Jinja puede ser ignorada por algunos clientes, en cuyo caso se recomienda usar el prompt "Extract the text in the image." con decodificación greedy.
- La estirpe de entrenamiento original incluye IAM, GNHK y FUNSD; el archivo NOTICE recoge términos de datos anteriores, incluidos los términos de investigación no comercial de IAM, lo que puede afectar a usos comerciales derivados de esa estirpe aunque la licencia del modelo sea Apache 2.0.
- La actualización v5 usa solo imágenes sintéticas y no incluye ningún modelo de caption externo.
- Los idiomas soportados no están declarados oficialmente; los datos de entrenamiento usan neerlandés e inglés.
- El recuento de parámetros y la longitud de contexto no están disponibles, lo que dificulta estimar requisitos de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-5-Autocorrect
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Runner Python: https://github.com/Gitguy268/Ultimate-OCR-5

# Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF

## Resumen

Ultimate-OCR-4-Autocorrect-GGUF es la version cuantizada en formato GGUF de Ultimate-OCR-4-Autocorrect, un modelo multimodal de tipo image-text-to-text desarrollado por el usuario Lucasgitguy-co. Su tarea principal es el reconocimiento optico de caracteres (OCR) sobre texto manuscrito, devolviendo la transcripcion con correcciones ortograficas y gramaticales aplicadas. El modelo base tiene 752.393.024 parametros (aproximadamente 752 M) y esta construido sobre una arquitectura Qwen 3.5, segun las etiquetas del repositorio.

La relevancia de esta publicacion radica en que ofrece pesos GGUF listos para ejecutarse con llama.cpp, incluyendo un proyector visual separado (`mmproj.gguf`) y cuantizaciones dinamicas con divergencia KL medida frente a BF16. Esto permite desplegar un OCR multimodal con correccion integrada en hardware de consumo, algo poco habitual en modelos de vision-lenguaje de esta categoria. El repositorio ocupa 3,4 GB e incluye BF16, Q5_K_M, Q4_K_M y Q3_K_M, con 1030 descargas registradas en el Hub.

La ficha se centra en la variante GGUF; los detalles de entrenamiento y las puntuaciones de evaluacion se remiten a la model card del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text basada en Qwen 3.5 (transformer con proyector visual) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q5_K_M, Q4_K_M, Q3_K_M (dinamicas, con imatrix) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `mmproj.gguf` en BF16 para el proyector visual) |

## Arquitectura y entrenamiento

La model card indica que el modelo esta basado en Qwen 3.5 y pertenece al pipeline `image-text-to-text`, es decir, combina un codificador de imagen con un modelo de lenguaje para procesar imagenes y generar texto. El repositorio GGUF separa los pesos del modelo de lenguaje (`model.gguf`) del proyector visual (`mmproj.gguf`), que se mantiene en BF16 en todas las variantes cuantizadas.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los datasets referenciados en las etiquetas son `radhakrishnadeshpande/gnhk-pagelevel`, `vklinhhh/iam_paragraph` y `nielsr/funsd`, todos ellos orientados a OCR de manuscritos y documentos. La model card remite al repositorio de GitHub `Gitguy268/ultimate-ocr-v4` y a la carpeta `training/` para conocer el metodo de entrenamiento y el proceso de fine-tuning.

La innovacion tecnica destacable de esta variante es el uso de cuantizaciones dinamicas con imatrix, calibradas sobre un conjunto de validacion propio (`calibration/`). La model card reporta la divergencia KL respecto a BF16 para cada cuantizacion: 0,0039 para Q5_K_M (frente a 0,0090 de la cuantizacion plana equivalente), 0,0193 para Q4_K_M (frente a 0,0296) y 0,0691 para Q3_K_M (frente a 0,0965). Solo se conservan las cuantizaciones dinamicas que superan a la cuantizacion plana del mismo tipo.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes, con salida de transcripcion.
- Correccion ortografica y gramatical integrada en la salida del OCR.
- Procesamiento de imagenes de documentos y parrafos (pipeline image-text-to-text).
- Ejecucion multimodal mediante llama.cpp (`llama-mtmd-cli`) con proyector visual separado.
- Soporte de conversacion (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Capacidad de generacion de texto larga: la model card recomienda `-n 512` o mas para parrafos.
- Soporte de tool calling, agentes, razonamiento multi-paso, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de notas manuscritas: el modelo recibe una imagen de una nota o pagina y devuelve el texto transcrito con erratas corregidas, lo que reduce el trabajo de post-edicion manual en archivos personales o academicos.
- Procesamiento de formularios escaneados: los datasets referenciados (FUNSD, IAM) apuntan a documentos con campos y parrafos manuscritos; el modelo puede extraer el contenido textual de cada region para alimentar un pipeline de extraccion de datos.
- Correccion automatica de apuntes de estudiantes: al combinar OCR y correccion en una sola pasada, es adecuado para revisar ejercicios o dictados manuscritos y devolver una version limpia del texto.
- Digitalizacion de archivos historicos o administrativos en ingles: con cuantizaciones Q4_K_M o Q5_K_M (517-635 MiB) puede ejecutarse en equipos modestos para lotes de documentos en ingles.
- Integracion en aplicaciones de escritorio o moviles con llama.cpp: el formato GGUF y el proyector visual separado permiten desplegar el modelo en local sin GPU dedicada de gran capacidad, por ejemplo en una app de escaneo de documentos.
- Preprocesado para pipelines de RAG sobre documentos fisicos: la transcripcion corregida puede indexarse directamente en un sistema de busqueda o base vectorial, evitando errores de OCR que degradarian la recuperacion.
- Validacion de calidad de digitalizaciones: al comparar la salida corregida con el texto original, puede usarse para detectar discrepancias en procesos de digitalizacion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante GGUF solo reporta divergencia KL respecto a BF16 para cada cuantizacion:

| Cuantizacion | Tamano | KL vs BF16 | KL de cuantizacion plana equivalente |
|---|---:|---:|---:|
| `model.gguf` (BF16) | 1.446 MiB | 0 | no aplica |
| `dyn-Q5_K_M` | 635 MiB | 0,0039 | 0,0090 |
| `dyn-Q4_K_M` | 517 MiB | 0,0193 | 0,0296 |
| `dyn-Q3_K_M` | 428 MiB | 0,0691 | 0,0965 |

Las puntuaciones de evaluacion del modelo base se remiten a la model card del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB para BF16 (1.446 MiB de pesos mas el proyector visual en BF16 y overhead de contexto); entre 430 y 640 MiB para las cuantizaciones Q3_K_M a Q5_K_M, mas el proyector visual y la cache KV.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para cuantizaciones Q4/Q5; el modelo cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores. Para BF16 se recomienda al menos 3-4 GB de VRAM.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` con `--mmproj mmproj.gguf`), y por la naturaleza GGUF, integraciones compatibles con llama.cpp como Ollama o servidores basados en llama.cpp. Existen variantes MLX y OpenVINO en repositorios separados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de uso: la model card recomienda `-n 512` o mas para transcribir parrafos completos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. A modo de contexto estructural, se comparan alternativas de OCR multimodal con licencia permisiva:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ultimate-OCR-4-Autocorrect-GGUF | 752 M | no disponible | Apache 2.0 | GGUF, MLX, OpenVINO | OCR de manuscrito con correccion integrada |
| Qwen2.5-VL (variantes pequenas) | 3B / 7B | no disponible en esta ficha | Apache 2.0 (segun variante) | safetensors, GGUF | Vision-lenguaje generalista, no especializado en correccion |
| GOT-OCR2.0 | 580 M | no disponible en esta ficha | Apache 2.0 | safetensors | OCR de documentos, sin correccion ortografica integrada |

La comparativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada; los datos de parametros y licencia de las alternativas deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Idioma: la model card etiqueta el modelo unicamente en ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado y no deberia asumirse.
- Riesgo de alucinacion: como modelo generativo multimodal, puede inventar texto no presente en la imagen, especialmente con cuantizaciones agresivas como Q3_K_M (KL de 0,0691 frente a BF16).
- La correccion ortografica y gramatical integrada puede alterar intencionadamente el texto original; para transcripciones literales existe el modelo separado Ultimate-OCR-4 ("Literal reader").
- La divergencia KL reportada mide el comportamiento del modelo de lenguaje, no la calidad de las correcciones; no hay evaluacion publicada del impacto de la cuantizacion en la tarea OCR.
- El proyector visual permanece en BF16 en todas las variantes, por lo que el ahorro de memoria de las cuantizaciones es parcial.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos completos antes de produccion.
- No hay datos publicados sobre sesgos, contexto maximo efectivo ni evaluacion en documentos de baja calidad o dominios distintos a los datasets de entrenamiento.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; la madurez y el soporte a largo plazo del proyecto no estan garantizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO
- Lector literal: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset GNHK page-level: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
- Dataset IAM paragraph: https://huggingface.co/datasets/vklinhhh/iam_paragraph
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd

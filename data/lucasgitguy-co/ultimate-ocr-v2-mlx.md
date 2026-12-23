# Lucasgitguy-co/Ultimate-OCR-v2-MLX

## Resumen

Ultimate-OCR-v2-MLX es la version cuantizada para el framework MLX de Apple del modelo Ultimate-OCR-v2, un modelo multimodal de tipo image-text-to-text especializado en reconocimiento optico de caracteres (OCR) sobre imagenes de documentos. Lo desarrolla el usuario Lucasgitguy-co y se publica bajo licencia Apache 2.0. El modelo esta construido sobre la arquitectura Qwen3.5, con 852.985.920 parametros en los pesos completos segun los metadatos del Hub, y un tamano de repositorio de 1,7 GB.

Su relevancia radica en que ofrece una via de ejecucion local en hardware Apple Silicon (probado en un Apple M4 de 16 GB) para tareas de OCR de formularios impresos y escritura manuscrita, con resultados medidos de tasa de error de caracteres (CER) del 3,80 % en 200 lineas del conjunto IAM y del 3,79 % en 200 campos del conjunto FUNSD. El modelo se distribuye tambien en formato GGUF y como modelo original, y la model card apunta a una version posterior, Ultimate-OCR-4-MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (image-text-to-text, multimodal) |
| Parametros totales | 852.985.920 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX (cuantizacion del modelo base); se mencionan quants dinamicos GGUF en la carpeta `calibration/` |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo deriva de Ultimate-OCR-v2 y emplea la arquitectura Qwen3.5 en configuracion multimodal image-text-to-text, con capacidad de recibir una imagen y un prompt de texto y devolver texto transcrito. La version publicada aqui es una cuantizacion MLX del modelo base en BF16, orientada a inferencia en Apple Silicon mediante la libreria `mlx-vlm`.

La model card no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset. Se referencia el conjunto `nielsr/funsd` (formularios escaneados) como dataset asociado, y se indica que el repositorio incluye carpetas `training/` (explicacion del entrenamiento y fine-tuning) y `calibration/` (conjunto de calibracion, conjunto de validacion, resultados y comandos para los quants dinamicos GGUF). No se menciona uso de RLHF, DPO ni innovaciones tecnicas especificas mas alla de la cuantizacion MLX.

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes de documentos, con soporte para texto impreso en formularios y escritura manuscrita.
- Generacion de texto condicionada a imagen (pipeline image-text-to-text) con prompts de tarea (`--task text`).
- Ejecucion local en Apple Silicon mediante MLX (`mlx-vlm`).
- Conversacional segun los tags del Hub, aunque la model card no detalla el formato de conversacion.
- Soporte multilingue: solo ingles declarado.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de formularios administrativos: el modelo transcribe campos de formularios impresos (tipo FUNSD) con un CER del 3,79 % en la evaluacion publicada, adecuado para pipelines de extraccion de datos estructurados a partir de escaneos.
- Reconocimiento de escritura manuscrita: con un CER del 3,80 % en 200 lineas del conjunto IAM, sirve para digitalizar notas y documentos manuscritos en flujos de archivo.
- Procesamiento local en equipos Apple: al ejecutarse con MLX en un Apple M4 de 16 GB, permite OCR en el dispositivo sin enviar documentos sensibles a servicios en la nube.
- Automatizacion de archivo documental: integrable en scripts de linea de comandos (`mirage_ocr.py`) para lotes de imagenes en procesos internos.
- Preprocesado para sistemas RAG: extraccion de texto de documentos escaneados antes de indexarlos en un motor de busqueda o base vectorial.
- Evaluacion y fine-tuning propio: el repositorio incluye scripts de entrenamiento y calibracion para adaptar el modelo a dominios concretos de documentos.

## Benchmarks y rendimiento

Evaluado el 2026-12-08 con `mlx-vlm` en un Apple M4 (16 GB), decodificacion greedy, usando las filas, prompt, preparacion de imagen y CER del proyecto ultimate-ocr-v4. Menor CER es mejor.

| Conjunto de prueba | Este repo (MLX) | PyTorch BF16 | Exact match (MLX) | Segundos en M4 |
|---|---:|---:|---:|---:|
| IAM, 200 lineas | 3,80 % | no medido | 45,5 % | 78 |
| FUNSD, 200 campos | 3,79 % | 3,79 % (model card principal, mismos 200 campos) | 74,5 % | 41 |

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 1,7 GB; la evaluacion se realizo en un Apple M4 con 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M4 probado); no hay datos de rendimiento en GPU NVIDIA.
- Cabe en hardware consumer Apple: si, probado en M4 de 16 GB.
- Opciones de despliegue: `mlx-vlm` (via `pip install mlx-vlm pillow`), script `mirage_ocr.py` con backend `mlx`; existe variante GGUF para otros entornos.
- Latencia y throughput: 78 segundos para 200 lineas IAM y 41 segundos para 200 campos FUNSD en M4 (greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-v2-MLX (este) | 852.985.920 | no disponible | CER 3,80 % IAM / 3,79 % FUNSD (MLX, M4) | Apache 2.0 | MLX, GGUF y original en HF |
| Ultimate-OCR-v2 (original BF16) | no disponible | no disponible | CER 3,79 % FUNSD (PyTorch BF16) | Apache 2.0 | Hugging Face |
| Ultimate-OCR-4-MLX | no disponible | no disponible | no disponible | no disponible | Hugging Face (version posterior referenciada) |

No se dispone de datos de otros modelos OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- La exactitud en IAM es del 45,5 % de coincidencia exacta, lo que implica que mas de la mitad de las lineas manuscritas contienen algun error de transcripcion.
- Riesgo de alucinacion en texto no presente en la imagen no cuantificado; no hay datos al respecto.
- La model card no documenta sesgos conocidos ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento (`nielsr/funsd`) deben verificarse por separado.
- La model card indica una version posterior (`Ultimate-OCR-4-MLX`), por lo que este modelo puede considerarse sustituido.
- El repo tiene 61 descargas y 0 likes: validacion comunitaria muy limitada.
- No se documentan restricciones de uso ni avisos de seguridad adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2
- Version GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-GGUF
- Repositorio de codigo y entrenamiento: https://github.com/Gitguy268/ultimate-ocr-v2
- Proyecto ultimate-ocr-v4 (evaluacion): https://github.com/Gitguy268/ultimate-ocr-v4
- Script de evaluacion MLX: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd

# Lucasgitguy-co/Ultimate-OCR-v2-MLX

## Resumen
Ultimate-OCR-v2-MLX es la conversión al formato MLX del modelo Ultimate-OCR-v2, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) para texto impreso y manuscrito. Lo desarrolla el usuario independiente Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. El modelo parte de una arquitectura de la familia Qwen 3.5 (tag `qwen3_5`) y se ha cuantizado para ejecutarse de forma eficiente en hardware Apple Silicon mediante la librería MLX.

Con 852.985.920 parámetros y un repositorio de 1,7 GB, es un modelo compacto orientado a tareas de image-text-to-text: recibe una imagen de un documento y devuelve el texto transcrito. Su relevancia práctica radica en que permite ejecutar OCR de calidad en un portátil con Apple M4 y 16 GB de memoria unificada, sin GPU dedicada ni servicios en la nube.

La ficha se basa únicamente en la información pública disponible en Hugging Face y en la model card del autor; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje de la familia Qwen 3.5 (tag `qwen3_5`), formato MLX |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Version MLX cuantizada del modelo base; el autor referencia cuantizaciones dinamicas GGUF en el repositorio original (detalles numericos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento
El modelo es una adaptacion MLX del modelo base Ultimate-OCR-v2, que a su vez emplea una arquitectura de vision-lenguaje de la familia Qwen 3.5: un codificador visual que procesa la imagen del documento y un decodificador de lenguaje que genera la transcripcion. El repositorio MLX es una version cuantizada (`base_model_relation: quantized`) del modelo original en BF16, pensada para inferencia en Apple Silicon.

El autor no detalla en la model card el numero de tokens de entrenamiento ni la composicion completa del dataset. Si se menciona el dataset `nielsr/funsd` (formularios escaneados) y se enlazan scripts de entrenamiento y ajuste fino en el repositorio de GitHub. El modelo original incluye un conjunto de calibracion (`calibration/`) con conjunto de validacion, resultados y comandos para generar cuantizaciones GGUF dinamicas, y documentacion de entrenamiento en `training/`. No se indica si hubo RLHF o DPO.

## Capacidades
- Reconocimiento de texto impreso en documentos y formularios escaneados (evaluado sobre FUNSD).
- Reconocimiento de escritura manuscrita (evaluado sobre lineas del dataset IAM).
- Generacion de texto a partir de imagen (pipeline `image-text-to-text`).
- Salida de transcripcion en texto plano evaluada mediante character error rate (CER).
- Ejecucion local en Apple Silicon mediante `mlx-vlm`.
- Integracion con la herramienta CLI `mirage_ocr.py` (`--backend mlx`).
- Soporte de tool calling, agentes, vision adicional, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Digitalizacion de formularios administrativos: el modelo transcribe campos de formularios impresos (tipo FUNSD) con un CER del 3,79% y un 74,5% de coincidencia exacta, adecuado para pipelines de extraccion de datos estructurados.
- Procesamiento de manuscritos y notas: con un CER del 3,80% sobre lineas de IAM, sirve para convertir apuntes o correspondencia manuscrita en texto editable.
- OCR en local para privacidad de datos: al ejecutarse con MLX en un Mac, los documentos no salen del dispositivo, lo que encaja en entornos con requisitos de confidencialidad.
- Herramienta de escritorio para escaneo rapido: el script `mirage_ocr.py scan.png --backend mlx --model .` permite integrar la transcripcion en utilidades de linea de comandos.
- Preprocesado de corpus documental: transcripcion masiva de imagenes antes de indexarlas en sistemas de busqueda o RAG, ejecutando el modelo en un M4 de 16 GB.
- Prototipado e investigacion en OCR: al ser Apache 2.0 y con scripts de entrenamiento publicos, permite ajuste fino sobre dominios especificos (facturas, tickets, formularios propios).

## Benchmarks y rendimiento
Resultados publicados en la model card, medidos el 2026-12-08 con `mlx-vlm` en un Apple M4 (16 GB), decodificacion greedy, usando el prompt y la preparacion de imagen de `ultimate-ocr-v4` y CER como metrica (menor es mejor):

| Conjunto de prueba | Este repo (MLX) | PyTorch BF16 | Coincidencia exacta (MLX) | Segundos en M4 |
|---|---:|---:|---:|---:|
| IAM, 200 lineas (manuscrito) | 3,80% | no medido | 45,5% | 78 |
| FUNSD, 200 campos (formularios) | 3,79% | 3,79% (mismos 200 campos) | 74,5% | 41 |

El rendimiento de la version MLX en FUNSD coincide con el del modelo original en BF16, lo que sugiere que la cuantizacion no degrada la precision en ese conjunto. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware
- Memoria: el repositorio ocupa 1,7 GB; el modelo cuantizado cabe holgadamente en los 16 GB de memoria unificada de un Apple M4, como demuestran las pruebas del autor.
- GPU: disenado para Apple Silicon (MLX); no se documenta soporte en GPU NVIDIA en este repositorio.
- GPU de consumo: si, en equipos Apple con memoria unificada suficiente (el autor lo ejecuta en un M4 de 16 GB).
- Despliegue: `mlx-vlm` y el script `mirage_ocr.py` con `--backend mlx`; existe una version GGUF en `Ultimate-OCR-v2-GGUF` para otros entornos.
- Latencia observada: 78 segundos para 200 lineas manuscritas y 41 segundos para 200 campos de formulario en un M4, es decir, del orden de 0,2-0,4 segundos por elemento.

## Comparativa con modelos similares
No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada. La comparacion mas directa disponible es con las otras distribuciones del mismo modelo:

| Modelo | Formato | Parametros | Licencia | Uso previsto |
|---|---|---|---|---|
| Ultimate-OCR-v2-MLX (este) | MLX safetensors | 852.985.920 | Apache 2.0 | Apple Silicon |
| Ultimate-OCR-v2 | BF16 (PyTorch) | 852.985.920 | Apache 2.0 | GPU/CPU generica |
| Ultimate-OCR-v2-GGUF | GGUF (cuantizado) | 852.985.920 | Apache 2.0 | llama.cpp y similares |

Comparativa con modelos OCR de terceros: no disponible.

## Limitaciones y advertencias
- Modelo de nicho con muy poca adopcion (32 descargas, 0 likes) y sin validacion externa conocida.
- Los benchmarks se limitan a 200 lineas de IAM y 200 campos de FUNSD; no hay evaluacion en documentos reales diversos, tablas complejas ni multiples idiomas.
- Idiomas soportados no documentados: no se puede asumir buen rendimiento fuera del ingles de los conjuntos de evaluacion.
- Longitud de contexto no publicada, lo que impide planificar documentos de muchas paginas.
- Riesgo de alucinacion inherente a los modelos de lenguaje: puede generar texto no presente en la imagen, especialmente con imagenes de baja calidad.
- La coincidencia exacta en manuscrito es del 45,5%, por lo que la transcripcion requiere revision en casos de uso criticos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Dependencia del ecosistema MLX: para otros entornos hay que recurrir a la version GGUF o al modelo original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2
- Version GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-GGUF
- Repositorio de codigo y entrenamiento: https://github.com/Gitguy268/ultimate-ocr-v2
- Proyecto ultimate-ocr-v4 (referencia de evaluacion): https://github.com/Gitguy268/ultimate-ocr-v4
- Script de evaluacion MLX: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd

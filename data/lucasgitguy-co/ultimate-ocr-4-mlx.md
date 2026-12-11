# Lucasgitguy-co/Ultimate-OCR-4-MLX

## Resumen

Ultimate-OCR-4-MLX es la conversión al formato MLX del modelo Ultimate-OCR-4, un modelo especializado en reconocimiento óptico de caracteres (OCR) para texto impreso y manuscrito. Lo desarrolla Lucasgitguy-co y está construido sobre la arquitectura qwen3_5, con 852.985.920 parámetros totales y un tamaño de repositorio de 1,7 GB. La versión MLX está pensada para ejecutarse de forma nativa en hardware Apple Silicon mediante la librería mlx-vlm.

El modelo resuelve la transcripción de imágenes a texto: líneas manuscritas, campos de formularios impresos y documentos escaneados. Se ha afinado sobre conjuntos de datos específicos de OCR como Teklia/IAM-line (manuscrito), radhakrishnadeshpande/gnhk-pagelevel y nielsr/funsd (formularios impresos). Al ser una conversión cuantizada del modelo base en BF16, mantiene prácticamente las mismas métricas de error que el original con un coste de cómputo menor en equipos Mac.

Su relevancia radica en que ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) para tareas de OCR en local, sin depender de servicios en la nube, y con un rendimiento medido en un Apple M4 de 16 GB. El ecosistema incluye variantes en GGUF, OpenVINO y un modelo de autocorrección, lo que facilita el despliegue en distintos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (image-text-to-text) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original); version MLX convertida con mlx-vlm; variante GGUF con cuantizaciones dinamicas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF y OpenVINO en repos separados |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_5 en configuración image-text-to-text, es decir, un modelo multimodal que recibe una imagen y genera texto. La versión MLX es una conversión cuantizada del modelo base BF16 realizada con mlx-vlm, orientada a la inferencia en Apple Silicon. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición completa del dataset más allá de los conjuntos citados: Teklia/IAM-line para líneas manuscritas, radhakrishnadeshpande/gnhk-pagelevel y nielsr/funsd para formularios impresos.

El repositorio incluye un directorio `calibration/` con el conjunto de calibración, el conjunto de validación (held-out), resultados y comandos para las cuantizaciones dinámicas GGUF, así como un directorio `training/` que documenta el método de entrenamiento y cómo afinar el modelo. La herramienta de calibración empleada es lvw-calibrate. No se detalla en la información disponible si hubo RLHF, DPO u otras fases de alineación.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de escritura (evaluado sobre IAM).
- Extracción de campos en formularios impresos (evaluado sobre FUNSD).
- Conversión de imagen a texto en formato conversacional (pipeline image-text-to-text).
- Ejecución nativa en Apple Silicon mediante mlx-vlm.
- Integración con el script mirage_ocr.py, que permite seleccionar backend (MLX) y tarea (texto) con opción de desactivar el postprocesado de autocorrección.
- Disponibilidad de variantes GGUF y OpenVINO para despliegue en otros entornos.
- No se dispone de información sobre soporte de tool calling, agentes o capacidades multilingües.

## Casos de uso

- Digitalización de notas manuscritas: el modelo transcribe líneas de escritura a mano con un CER del 3,04% en el conjunto IAM, adecuado para convertir cuadernos y apuntes en texto editable.
- Extracción de datos de formularios: sobre FUNSD obtiene un CER del 3,45% y un 76,5% de coincidencia exacta, útil para automatizar la lectura de campos en documentos administrativos escaneados.
- Procesamiento local en Mac: al ejecutarse con mlx-vlm en un Apple M4 de 16 GB, permite montar un pipeline de OCR sin conexión ni costes de API.
- Preprocesado para pipelines de datos: la salida de texto puede alimentar sistemas de búsqueda, indexación o análisis posteriores en flujos documentales.
- Archivado y conservación: transcripción masiva de documentos históricos o escaneados para generar copias textuales consultables.
- Prototipado rápido: el tamaño reducido (852 millones de parámetros) y la licencia Apache 2.0 facilitan experimentar e integrar el modelo en aplicaciones propias.
- Afinado específico: el repositorio documenta cómo fine-tunear el modelo, lo que permite adaptarlo a dominios concretos (facturas, partes médicos, etc.).

## Benchmarks y rendimiento

Evaluado el 2026-12-08 con mlx-vlm en un Apple M4 (16 GB), decodificación greedy, usando las filas, el prompt, la preparación de imagen y el CER del repositorio ultimate-ocr-v4. CER más bajo es mejor. La columna PyTorch corresponde al modelo BF16 original sobre las mismas filas.

| Conjunto de prueba | Este repo (MLX) | PyTorch BF16 | Coincidencia exacta (MLX) | Segundos en M4 |
|---|---:|---:|---:|---:|
| IAM, 200 líneas | 3,04% | 2,98% | 59,0% | 77 |
| FUNSD, 200 campos | 3,45% | 3,49% | 76,5% | 41 |

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 1,7 GB; en BF16 el modelo de 852 millones de parámetros requiere aproximadamente 1,7 GB de memoria para los pesos, más el overhead de activaciones e imagen.
- GPU recomendadas: hardware Apple Silicon (el benchmark se realizó en un Apple M4 de 16 GB). Para la variante GGUF pueden emplearse GPUs convencionales con llama.cpp.
- Cabe en GPU de consumo: sí, tanto en Mac con memoria unificada como en GPUs de consumo mediante la variante GGUF.
- Opciones de despliegue: mlx-vlm (nativo para MLX), llama.cpp/Ollama para la variante GGUF, OpenVINO para la variante correspondiente.
- Latencia y throughput: en el M4, 200 líneas IAM en 77 segundos (unas 0,385 s por línea) y 200 campos FUNSD en 41 segundos (unas 0,205 s por campo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (IAM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-4-MLX | 852.985.920 | no disponible | 3,04% | Apache 2.0 | Hugging Face (MLX) |
| Ultimate-OCR-4 (BF16) | 852.985.920 | no disponible | 2,98% | Apache 2.0 | Hugging Face |
| Ultimate-OCR-4-GGUF | 852.985.920 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Ultimate-OCR-4-OpenVINO | 852.985.920 | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se limita a 200 líneas IAM y 200 campos FUNSD; no hay datos sobre otros dominios, idiomas o tipos de documento.
- No se dispone de información sobre sesgos ni sobre el comportamiento del modelo con idiomas distintos de los presentes en los conjuntos de entrenamiento.
- Riesgo de alucinación inherente a los modelos generativos: puede producir texto que no aparece en la imagen, especialmente en regiones de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (IAM, FUNSD) si se redistribuye el modelo.
- La variante MLX está pensada para Apple Silicon; en otras plataformas debe usarse la versión GGUF u OpenVINO.
- No se documentan la longitud de contexto ni los idiomas soportados, lo que dificulta planificar su uso en documentos largos o multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-GGUF
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-OpenVINO
- Variante Autocorrect: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Repositorio de código y entrenamiento: https://github.com/Gitguy268/ultimate-ocr-v4
- Script de evaluación MLX: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate

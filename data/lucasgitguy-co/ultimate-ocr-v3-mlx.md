# Lucasgitguy-co/Ultimate-OCR-v3-MLX

## Resumen

Ultimate-OCR-v3-MLX es la conversión a formato MLX del modelo Ultimate-OCR-v3, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) desarrollado por Lucasgitguy-co. Está construido sobre la arquitectura Qwen3.5 (etiqueta `qwen3_5` en el Hub) y cuenta con aproximadamente 853 millones de parámetros en pesos completos, lo que lo sitúa en la categoría de modelos pequeños capaces de ejecutarse en hardware de consumo.

El modelo resuelve la extracción de texto tanto de documentos impresos (formularios) como de escritura manuscrita, con un enfoque específico en líneas de texto y campos de formulario. Su relevancia radica en que ofrece una alternativa ligera y de código abierto (licencia Apache 2.0) para tareas de digitalización documental, con métricas publicadas de tasa de error de caracteres (CER) en conjuntos de referencia como IAM y FUNSD.

La versión MLX está optimizada para ejecutarse en Apple Silicon mediante la librería `mlx-vlm`, lo que permite inferencia local en equipos Mac sin necesidad de GPU dedicada. Existe una versión posterior, Ultimate-OCR-4, con mejoras en escritura manuscrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (visión-lenguaje, image-text-to-text) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original); cuantizaciones dinámicas GGUF disponibles en el repo hermano |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer multimodal de tipo visión-lenguaje que procesa imágenes y texto para generar transcripciones. El pipeline declarado es `image-text-to-text` y el modelo base es Ultimate-OCR-v3 (BF16), del cual esta versión MLX es una conversión cuantizada/optimizada para el framework MLX de Apple.

El entrenamiento se realizó sobre el conjunto de datos `nielsr/funsd` (formularios escaneados) y datos adicionales de escritura manuscrita, según se desprende de las métricas publicadas en IAM y FUNSD. La model card indica que los scripts de entrenamiento, evaluación y ajuste fino están disponibles en el repositorio de GitHub del autor. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO.

Una innovación destacable es la disponibilidad de múltiples formatos de despliegue (original BF16, GGUF, MLX, OpenVINO) y un conjunto de calibración para cuantizaciones dinámicas GGUF, lo que facilita la ejecución en distintos entornos de hardware.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de texto impreso en formularios y documentos.
- Reconocimiento de escritura manuscrita (evaluado en el conjunto IAM).
- Extracción de campos de formulario (evaluado en FUNSD).
- Procesamiento de imagen y texto de forma conversacional (pipeline image-text-to-text).
- Generación de transcripciones con métricas de exactitud publicadas (exact match del 43,0% en IAM y 73,0% en FUNSD con MLX).
- Soporte de tareas de OCR mediante el script `mirage_ocr.py` con opciones de backend MLX y tareas de texto.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés.

## Casos de uso

- Digitalización de formularios impresos: el modelo puede extraer campos de formularios escaneados (FUNSD) con un CER del 3,82% en MLX, adecuado para pipelines de captura documental en oficinas y administraciones.
- Transcripción de notas manuscritas: con un CER del 4,20% en líneas de IAM, es útil para digitalizar apuntes, cartas o registros manuscritos en entornos donde no se requiere perfección absoluta.
- Procesamiento local en Mac: al estar en formato MLX, permite ejecutar OCR en Apple Silicon (probado en M4 de 16 GB) sin conexión a la nube, ideal para aplicaciones con requisitos de privacidad.
- Integración en flujos de automatización documental: el script `mirage_ocr.py` con backend MLX facilita la incorporación del modelo en scripts de procesamiento por lotes de imágenes.
- Evaluación comparativa de OCR: el repositorio incluye scripts de benchmark (`ocr_mlx_eval.py`) que permiten reproducir métricas y comparar con modelos BF16 en PyTorch.
- Prototipado de asistentes de lectura de documentos: al ser un modelo de 853M parámetros, es viable para experimentación rápida en investigación sobre OCR multimodal sin grandes recursos de cómputo.
- Digitalización de archivos históricos o administrativos en inglés: el soporte de inglés y la licencia Apache 2.0 permiten uso comercial en proyectos de digitalización documental.

## Benchmarks y rendimiento

Evaluado el 2026-12-08 con `mlx-vlm` en un Apple M4 (16 GB), decodificación greedy, usando las filas, prompt, preparación de imagen y CER del repositorio ultimate-ocr-v4. La columna PyTorch corresponde al modelo BF16 original en las mismas filas.

| Conjunto de prueba | Este repo (MLX) | PyTorch BF16 | Exact match (MLX) | Segundos en M4 |
|---|---:|---:|---:|---:|
| IAM, 200 líneas | 4,20% | 4,15% | 43,0% | 77 |
| FUNSD, 200 campos | 3,82% | 3,71% | 73,0% | 41 |

Menor CER es mejor. La diferencia entre MLX y PyTorch BF16 es mínima (0,05 y 0,11 puntos porcentuales respectivamente), lo que indica que la conversión a MLX preserva prácticamente el rendimiento del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,7 GB en safetensors; en BF16 el modelo de 853M parámetros requiere aproximadamente 1,7 GB de memoria para los pesos, más overhead de activaciones y procesamiento de imagen.
- GPU recomendadas: Apple Silicon (probado en Apple M4 de 16 GB). No se especifican requisitos para GPU NVIDIA en esta versión MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 16 GB de memoria unificada; también es viable en GPUs de consumo con 4-8 GB de VRAM si se usan cuantizaciones GGUF del repo hermano.
- Opciones de despliegue: `mlx-vlm` (backend MLX), `mirage_ocr.py` (script incluido), GGUF (repo Ultimate-OCR-v3-GGUF), OpenVINO (repo Ultimate-OCR-v3-OpenVINO). No se menciona soporte de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: en Apple M4, 200 líneas IAM en 77 segundos (aproximadamente 0,385 s por línea) y 200 campos FUNSD en 41 segundos (aproximadamente 0,205 s por campo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER IAM | CER FUNSD | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Ultimate-OCR-v3-MLX (este) | 853M | no disponible | 4,20% | 3,82% | Apache 2.0 | MLX, GGUF, OpenVINO, BF16 |
| Ultimate-OCR-v3 (BF16) | 853M | no disponible | 4,15% | 3,71% | Apache 2.0 | PyTorch BF16 |
| Ultimate-OCR-4 | no disponible | no disponible | 2,63% | 3,49% | no disponible | MLX (versión posterior) |
| Ultimate-OCR-4-Autocorrect | no disponible | no disponible | no disponible | no disponible | no disponible | MLX, con corrección ortográfica |

La versión 4 mejora el CER en IAM de 3,89% a 2,63% y en GNHK de 7,69% a 6,07% respecto a la v3, según la model card. No se dispone de datos de otros modelos OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse principalmente con datos en inglés (FUNSD, IAM), el rendimiento en otros idiomas o alfabetos no está garantizado.
- Riesgo de alucinación: como modelo generativo de visión-lenguaje, puede producir transcripciones incorrectas o inventar caracteres en imágenes de baja calidad; el exact match del 43,0% en IAM indica que más de la mitad de las líneas no coinciden exactamente.
- Limitaciones de contexto o idioma: solo se declara soporte de inglés; la longitud de contexto no está documentada. El rendimiento en escritura manuscrita (CER 4,20%) es inferior al de formularios impresos (CER 3,82%).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el modelo es una versión cuantizada/optimizada para MLX, por lo que su uso en producción está orientado a entornos Apple Silicon; para otros entornos se recomienda usar los repos GGUF u OpenVINO. Existe una versión más reciente (Ultimate-OCR-4) con mejor rendimiento en escritura manuscrita, por lo que la v3 puede considerarse desactualizada para nuevos proyectos. No se especifica el número de tokens de entrenamiento ni la composición completa del dataset, lo que limita la evaluación de su generalización.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-GGUF
- Versión OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO
- Versión posterior Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Versión con autocorrección: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Repositorio GitHub (código, scripts de entrenamiento y evaluación): https://github.com/Gitguy268/ultimate-ocr-v3
- Repositorio de benchmark MLX: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd

# Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX

## Resumen

Ultimate-OCR-4-Autocorrect-MLX es la version cuantizada en formato MLX del modelo Ultimate-OCR-4-Autocorrect, desarrollado por el usuario Lucasgitguy-co. Se trata de un modelo de vision-lenguaje (image-text-to-text) especializado en OCR de escritura manuscrita que, ademas de transcribir el texto, devuelve la salida con la ortografia y la gramatica corregidas. Esta construido sobre la arquitectura Qwen 3.5 y cuenta con aproximadamente 853 millones de parametros, lo que lo situa en el rango de modelos pequenos optimizados para tareas de vision concretas.

La relevancia de esta variante MLX radica en que permite ejecutar el modelo de forma nativa en hardware de Apple (chips de la serie M) mediante el framework MLX y la libreria mlx-vlm, sin necesidad de GPU dedicada. El modelo base esta disponible tambien en formatos GGUF, OpenVINO y safetensors originales, lo que facilita su despliegue en distintos entornos. La licencia Apache 2.0 permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (transformer multimodal image-text-to-text) |
| Parametros totales | 852.985.920 (~853 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX (BF16 convertido con mlx-vlm); el modelo base ofrece GGUF con cuantizacion dinamica y OpenVINO int4 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen 3.5 en su variante multimodal image-text-to-text, con capacidad para procesar imagenes y generar texto. La version MLX se ha obtenido convirtiendo los pesos BF16 del modelo base mediante la herramienta mlx-vlm, lo que preserva la arquitectura original adaptando el formato de pesos al ecosistema MLX de Apple.

El entrenamiento se realizo sobre tres conjuntos de datos orientados a OCR y escritura manuscrita: `radhakrishnadeshpande/gnhk-pagelevel` (GNHK, escritura manuscrita), `vklinhhh/iam_paragraph` (IAM, parrafos manuscritos) y `nielsr/funsd` (FUNSD, formularios escaneados). El objetivo del modelo es doble: transcribir texto manuscrito y aplicar correccion ortografica y gramatical a la salida. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El repositorio incluye directorios `calibration/` y `training/` con el conjunto de calibracion, el conjunto de validacion y scripts de fine-tuning, asi como la herramienta lvw-calibrate para los cuantizados GGUF dinamicos.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre texto manuscrito e impreso.
- Correccion ortografica y gramatical integrada en la transcripcion (modo autocorrect).
- Procesamiento de imagenes de documentos, formularios y notas manuscritas.
- Generacion de texto conversacional a partir de imagenes (pipeline image-text-to-text).
- Modo de lectura literal disponible en el modelo hermano Ultimate-OCR-4 (sin correccion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Digitalizacion de notas manuscritas: el modelo transcribe notas de campo o apuntes a mano y devuelve el texto con la ortografia corregida, lo que reduce el trabajo manual de limpieza posterior. Es adecuado porque su entrenamiento incluye GNHK e IAM, centrados en escritura manuscrita.
- Procesamiento de formularios escaneados: permite extraer campos de formularios (FUNSD) y corregir errores tipograficos, util en flujos de digitalizacion de documentacion administrativa.
- Archivado y busqueda de documentos historicos: al convertir manuscritos a texto limpio, facilita la indexacion y busqueda posterior en repositorios documentales.
- Automatizacion de entrada de datos en back-office: integrado en pipelines que reciben imagenes de documentos, el modelo genera texto estructurado y corregido que puede volcarse a bases de datos o ERP.
- Asistencia a la revision de manuscritos academicos: transcripcion de borradores a mano con correccion automatica de erratas antes de pasar a edicion digital.
- Despliegue en portatiles Apple: gracias al formato MLX y a sus ~853 M de parametros, puede ejecutarse en un Mac con chip M4 y 16 GB de RAM, lo que habilita casos de uso en local sin conexion a servicios en la nube.
- Preprocesado para modelos de lenguaje: la salida corregida puede alimentar pipelines de LLM o sistemas RAG que necesiten texto limpio extraido de imagenes.

## Benchmarks y rendimiento

Datos publicados en la model card, evaluados el 2026-12-08 con mlx-vlm sobre un Apple M4 (16 GB), decodificacion greedy. chrF sobre 100 bloques de test de GNHK (mayor es mejor) y CER sobre 200 campos de test de FUNSD (menor es mejor).

| Test set | Este repo (MLX) | PyTorch BF16 | OpenVINO int4 | Segundos en M4 |
|---|---:|---:|---:|---:|
| GNHK, 100 bloques, chrF | 84.5 | 85.0 | 82.8 | 111 |
| FUNSD, 200 campos, CER | 3.20% | 3.34% | 3.53% | 41 |

El rendimiento de la version MLX es practicamente equivalente al BF16 original en GNHK (84.5 frente a 85.0) y ligeramente mejor en CER sobre FUNSD (3.20% frente a 3.34%). El script de evaluacion es `ocr_mlx_eval.py` del repositorio lvw-clone (commit `3a9e149`).

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 1.7 GB en disco; con ~853 M de parametros en BF16 se estima un uso de memoria en torno a 2 GB para los pesos, mas overhead de inferencia. La evaluacion se realizo en un Apple M4 con 16 GB de RAM.
- GPU recomendadas: hardware Apple con chip de la serie M (M1 o superior) por el uso de MLX; para el modelo base en otros formatos, GPU NVIDIA con CUDA o CPU via GGUF/OpenVINO.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada de 8-16 GB; en GPU NVIDIA consumer (RTX 3060, 4060, 4090) mediante el formato GGUF u OpenVINO.
- Opciones de despliegue: mlx-vlm (MLX), llama.cpp/Ollama (GGUF), OpenVINO (int4), PyTorch (BF16 original).
- Latencia y throughput: en Apple M4, 111 s para 100 bloques GNHK y 41 s para 200 campos FUNSD con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ultimate-OCR-4-Autocorrect-MLX (este) | ~853 M | no disponible | Apache 2.0 | MLX safetensors | OCR manuscrito + autocorreccion, optimizado para Apple |
| Ultimate-OCR-4-Autocorrect (original) | ~853 M | no disponible | Apache 2.0 | BF16 safetensors | Version de referencia, chrF 85.0 en GNHK |
| Ultimate-OCR-4-Autocorrect-GGUF | ~853 M | no disponible | Apache 2.0 | GGUF | Cuantizacion dinamica para llama.cpp/Ollama |
| Ultimate-OCR-4-Autocorrect-OpenVINO | ~853 M | no disponible | Apache 2.0 | OpenVINO int4 | Optimizado para CPU Intel |
| Ultimate-OCR-4 | no disponible | no disponible | no disponible | no disponible | Lector literal sin correccion |

Las cuatro variantes comparten arquitectura y pesos base; difieren en el formato de despliegue y en el rendimiento asociado (por ejemplo, OpenVINO int4 obtiene 82.8 chrF frente a 84.5 de MLX). No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: como modelo generativo image-text-to-text, puede producir transcripciones incorrectas o correcciones no solicitadas; el modo autocorrect modifica el texto original, lo que puede ser indeseable en documentos legales o literales.
- Limitaciones de idioma: el modelo esta etiquetado unicamente para ingles (`language: en`), por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Limitaciones de contexto: no se ha publicado la longitud de contexto; no se recomienda para documentos de gran extension sin fragmentacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveats para produccion: el modelo es una cuantizacion MLX del original, por lo que pequenas diferencias de precision son esperables; para entornos no Apple conviene usar los formatos GGUF u OpenVINO. El repo tiene pocas descargas (76) y ningun like, lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Version GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF
- Version OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO
- Lector literal: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Repositorio de codigo y entrenamiento: https://github.com/Gitguy268/ultimate-ocr-v4
- Script de evaluacion MLX: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate

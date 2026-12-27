# Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-8bit

## Resumen

MiniCPM Mermaid Heretic Trial65 MLX 8-bit es una cuantización en 8 bits para Apple Silicon (formato MLX) de un modelo multimodal de tipo image-text-to-text derivado de la familia MiniCPM v4.7 y afinado por el usuario Lucasgitguy-co. Convierte el checkpoint base BF16 `minicpm-mermaid-heretic-trial65` a pesos MLX de 8 bits mediante `mlx_vlm.convert` y las herramientas de calibración `lvw-calibrate`, manteniendo el pipeline de generación de texto condicionada por imagen.

El modelo resuelve la necesidad de ejecutar un modelo visión-lenguaje de la familia MiniCPM en equipos Apple con memoria unificada limitada, reduciendo el coste de inferencia respecto al checkpoint BF16 sin degradar perceptiblemente la distribución de salida: el autor reporta una divergencia KL media de 0,0014 frente al original y un 98,1 % de coincidencia en el token más probable. Con un repositorio de 2,8 GB, está pensado para prototipado local y despliegue en portátiles Mac, no para servidores GPU.

Su relevancia es acotada pero concreta: demuestra una metodología reproducible de cuantización MLX verificada con métricas tipo llama-perplexity (KLD por trozos, percentil 99, coincidencia de top-1 y tokens por segundo) que permite comparar objetivamente cuantizaciones de 8 y 4 bits del mismo modelo base. La licencia Apache 2.0 facilita su reutilización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MiniCPM v4.7 (familia MiniCPM-V, multimodal imagen-texto); detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX); el autor también publica variante MLX 4-bit y GGUF Q4_K_M plain/dynamic |
| Idiomas soportados | inglés (según `language: en` y `language: en` en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`), 8 bits |

## Arquitectura y entrenamiento

El checkpoint deriva de `minicpm-mermaid-heretic-trial65`, un modelo de la familia MiniCPM v4.7 con pipeline image-text-to-text. La model card del repositorio cuantizado no detalla la arquitectura interna (número de capas, heads, mecanismo de visión o atención), los datos de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO; esos datos corresponderían al modelo base y no aparecen aquí. El sufijo "heretic" y "mermaid" sugiere un afinado orientado a generación de diagramas Mermaid, pero no hay documentación técnica en la información disponible que lo confirme ni describa el proceso.

La innovación técnica documentada es de proceso de cuantización, no de arquitectura. La conversión se realizó con `mlx_vlm.convert` de la librería MLX y con el conjunto de herramientas `lvw-calibrate`. El autor evalúa la cuantización frente al BF16 en PyTorch usando 32 trozos de 512 tokens del fichero `calibration/heldout.txt`, puntuando la segunda mitad de cada trozo (8.160 tokens), con el mismo protocolo que emplea llama-perplexity en GGUF. Los resultados se reportan en KLD medio, percentil 99, tasa de coincidencia del top-1 y tokens por segundo en un Apple M4 de 16 GB. No se midió la calidad de lectura de diagramas en imágenes, sólo la salida del modelo de lenguaje.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Conversación multimodal multi-turno (tag `conversational`).
- Generación de diagramas Mermaid, presumiblemente como objetivo del afinado, aunque no está verificado en la model card disponible.
- Inferencia local en Apple Silicon mediante MLX (`mlx_vlm.generate`).
- Soporte de tool calling, agentes, reasoning multietapa, matemáticas o visión de documento detallada: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la etiqueta `language: en`.

## Casos de uso

- **Generación de diagramas Mermaid desde texto**: usar el modelo para convertir descripciones en lenguaje natural en código Mermaid dentro de una herramienta de documentación técnica; el afinado del checkpoint base parece orientado a esta tarea, aunque la model card no lo valida con ejemplos.
- **Edición local de documentación con imágenes**: el pipeline image-text-to-text permite pasar una captura de un diagrama y pedir una descripción textual o una posible traducción a Mermaid; encaja en flujos de trabajo en portátiles Mac sin GPU dedicada.
- **Prototipado rápido de asistentes multimodales en Mac**: con 8 bits y 75,7 tok/s en un M4 de 16 GB, este repositorio sirve para validar prompts y flujos conversacionales antes de pasar a producción con el modelo BF16 o a un cuantizado GGUF en servidor.
- **Evaluación comparativa de cuantizaciones**: investigadores que necesiten reproducir la metodología KLD/top-1 de `lvw-calibrate` pueden usar este repo como referencia frente a la variante MLX 4-bit (KLD 0,0818, top-1 87,2 %) y a los GGUF Q4_K_M (KLD 0,0714 plain, 0,0339 dynamic).
- **Pipelines de CI para comprobar cuantizaciones**: integrar `lm_kld.py` en un job que compare KLD y tasa de coincidencia del top-1 cada vez que se regenere una cuantización, bloqueando despliegues si la KLD supera un umbral (por ejemplo 0,01).
- **Asistente conversacional bilingüe de bajo coste**: aunque el modelo está etiquetado sólo en inglés, puede usarse como base para experimentos de ajuste fino multilingüe en Mac, tal como apunta la carpeta `training/` del repo.

## Benchmarks y rendimiento

Datos del autor evaluando la cuantización frente al checkpoint BF16 `minicpm-mermaid-heretic-trial65` (commit `4a6f0b4`, PyTorch) sobre `calibration/heldout.txt`, 32 trozos de 512 tokens, 8.160 tokens puntuados, greedy, Apple M4 de 16 GB (MLX en GPU, OpenVINO en CPU).

| Variante | KLD medio | Percentil 99 KLD | Coincidencia top-1 | tok/s |
|---|---:|---:|---:|---:|
| MLX 8-bit (este repo) | 0,0014 | 0,009 | 98,1 % | 75,7 |
| MLX 4-bit | 0,0818 | 0,637 | 87,2 % | 86,2 |
| GGUF Q4_K_M plain (llama.cpp) | 0,0714 | no disponible | no disponible | no disponible |
| GGUF Q4_K_M dynamic (llama.cpp) | 0,0339 | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación de la parte visión no se realizó.

## Requisitos de hardware

- VRAM (memoria unificada en Apple Silicon): el repositorio ocupa 2,8 GB en disco; la inferencia cabe en un equipo de 16 GB de memoria unificada (el autor la midió en un Apple M4 de 16 GB). No se dispone de medidas de pico de memoria.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en cualquier configuración con al menos 16 GB de memoria unificada para este 8-bit); no aplica a NVIDIA porque el formato MLX requiere GPU de Apple.
- ¿Cabe en GPU de consumo? Sí, en Apple Silicon; en GPUs NVIDIA habría que recurrir a los GGUF del autor (Q4_K_M plain/dynamic).
- Opciones de despliegue: MLX (`mlx_vlm.generate`), y mediante los GGUF asociados del mismo autor, llama.cpp u otras herramientas compatibles con GGUF. vLLM, TGI y Ollama no se mencionan en la información proporcionada.
- Rendimiento estimado: 75,7 tok/s en MLX 8-bit y 86,2 tok/s en MLX 4-bit, medido con 128 tokens nuevos en greedy sobre Apple M4 de 16 GB. Latencia no disponible.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar con modelos externos de la misma categoría (otros VLM ligeros como MiniCPM-V, Qwen2-VL, InternVL o LLaVA): no se dispone de sus cifras KLD ni de sus tiempos en el mismo hardware. La comparativa directa disponible es entre cuantizaciones del mismo modelo base, mostrada en la tabla de benchmarks anterior.

| Variante | Formato | KLD medio | Top-1 | tok/s (M4 16 GB) | Tamaño repo |
|---|---|---:|---:|---:|---:|
| Este repo (MLX 8-bit) | MLX | 0,0014 | 98,1 % | 75,7 | 2,8 GB |
| MLX 4-bit | MLX | 0,0818 | 87,2 % | 86,2 | no disponible |
| GGUF Q4_K_M plain | GGUF | 0,0714 | no disponible | no disponible | no disponible |
| GGUF Q4_K_M dynamic | GGUF | 0,0339 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de prueba con pocas señales de uso: 82 descargas y 0 likes en el momento de la consulta; el autor lo etiqueta explícitamente como "trial".
- Sólo se etiqueta como inglés; no hay datos de calidad en otros idiomas, incluido el castellano.
- La evaluación KLD cubre únicamente la rama de texto (`mlx-vlm`); la calidad de lectura de imágenes y diagramas no se ha medido, por lo que puede degradarse más de lo que sugiere la KLD.
- Todas las métricas se midieron sobre el mismo `heldout.txt` usado para calibración, lo que reduce la independencia de la evaluación.
- Riesgo de alucinación típico de modelos generativos de este tamaño; sin benchmarks de precisión factual no se puede acotar.
- Licencia Apache 2.0 permite uso comercial y modificación con atribución; aun así, al ser un derivado de MiniCPM conviene revisar los términos del modelo original y de los datos de entrenamiento del checkpoint base antes de su uso en producción.
- Formato MLX implica dependencia de hardware Apple; en otros entornos hay que usar los GGUF del autor.
- No hay información sobre longitud de contexto efectiva, sesgos o comportamiento en modo thinking (etiquetas think) en el material disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-MLX-8bit
- Modelo base BF16: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65
- GGUF del mismo modelo: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-trial65-GGUF
- Herramienta de cuantización/calibración: https://github.com/Gitguy268/lvw-calibrate
- Scripts de benchmark (lm_kld.py): https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep

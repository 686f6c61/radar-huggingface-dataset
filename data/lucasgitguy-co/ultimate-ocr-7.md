# Lucasgitguy-co/Ultimate-OCR-7

## Resumen

Ultimate-OCR-7 es un modelo de reconocimiento óptico de caracteres (OCR) y reconocimiento de escritura manuscrita (HTR) desarrollado por Lucasgitguy-co, afinado a partir de Xiaomi-OCR-0 de Xiaomi Research. Está especializado en la lectura de texto impreso y manuscrito en neerlandés e inglés, con especial énfasis en escritura neerlandesa antigua del siglo XIX procedente de archivos notariales.

El modelo se distribuye en formato GGUF cuantizado (Q8_0 y Q5_K_M) para su uso con llama.cpp, así como en safetensors en BF16 para Transformers. Su relevancia radica en la mejora sustancial frente a su versión anterior (v6) y al modelo base en la transcripción de manuscritos neerlandeses históricos: reduce la tasa de caracteres erróneos del 24,59 % al 10,90 % en las pruebas publicadas. El repositorio ocupa 3,4 GB e incluye pesos, proyector multimodal y sumas de verificación SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text basado en Xiaomi-OCR-0, etiquetado como qwen3_5) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso configura `-c 8192` en llama.cpp |
| Tipos de cuantizacion | GGUF Q8_0, GGUF Q5_K_M, BF16 (safetensors) |
| Idiomas soportados | Neerlandés (nl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0, Q5_K_M) y mmproj.gguf para el proyector multimodal |

## Arquitectura y entrenamiento

El modelo parte de Xiaomi-OCR-0 (commit `bbd8cf8d21f256b3644b44cb860f3a7cecb93c30`) y se ha afinado mediante LoRA de rango 32 sobre 200 proyecciones, aplicando la mitad del cambio entrenado. El conjunto de entrenamiento comprende 12.000 ejemplos extraídos de 9.691 imágenes procedentes de cinco fuentes: GNHK (CC BY 4.0), escrituras notariales de Haarlem (CC BY 4.0), tachones manuscritos (CC BY 4.0), SYNTH-OCR de PleIAs (Apache 2.0) y notas generadas con PenGPT-Local (CC0). La arquitectura interna del modelo base no se detalla en la model card; las etiquetas del repositorio lo clasifican como `qwen3_5` y `image-text-to-text`.

Como innovación destacable, el modelo maneja tachones ilegibles sustituyéndolos por la marca `[doorgehaald]`, y corrige aproximadamente una cuarta parte de las faltas de ortografía manuscritas sin señalarlo. Las líneas impresas con errores tipográficos empleadas en el entrenamiento se publicaron como el dataset Misspelled-Print-Lines.

## Capacidades

- Reconocimiento de texto impreso y manuscrito en neerlandés e inglés.
- Reconocimiento de escritura histórica neerlandesa del siglo XIX (documentos notariales).
- Detección y marcado de texto tachado ilegible mediante la etiqueta `[doorgehaald]`.
- Entrada multimodal imagen-texto con salida de texto conversacional.
- Corrección implícita de parte de las faltas de ortografía manuscritas.
- Soporte de inferencia mediante llama.cpp con proyector multimodal (`mmproj.gguf`) y mediante Transformers.
- No se documenta soporte de tool calling, agentes, modo de razonamiento ni otras modalidades (audio, vídeo).

## Casos de uso

- Digitalización de archivos notariales históricos: el modelo transcribe escrituras neerlandesas del siglo XIX con una tasa de error del 10,90 % en caracteres, menos de la mitad que la versión 6, lo que lo hace adecuado para proyectos de preservación documental.
- Procesamiento de notas manuscritas en inglés: con un 5-7 % de caracteres erróneos en las pruebas publicadas, sirve para digitalizar apuntes y documentos personales.
- Extracción de texto en pipelines de OCR con llama.cpp: los GGUF de 595-834 MB permiten desplegar la inferencia en equipos modestos sin GPU dedicada de gran tamaño.
- Revisión de documentos con tachones: la etiqueta `[doorgehaald]` permite conservar la estructura del documento original al digitalizarlo.
- Aplicación de escritorio en macOS: el autor publica código y una aplicación Studio para macOS en su repositorio de GitHub, orientada a la lectura de manuscritos.
- Generación de datasets de OCR con errores tipográficos: el dataset Misspelled-Print-Lines derivado del entrenamiento puede reutilizarse para entrenar o evaluar otros sistemas de OCR.

## Benchmarks y rendimiento

Caracteres leídos erróneamente sobre páginas excluidas del entrenamiento (reglas de prueba fijadas de antemano y ejecutadas una sola vez):

| Lector | Neerlandés, 50 escrituras notariales | Inglés, 24 notas y 385 palabras y frases |
|---|---:|---:|
| Ultimate-OCR-7 Q8 | 10,90 % | 7,08 % |
| Ultimate-OCR-7 Q5 | 10,89 % | 5,00 % |
| Ultimate-OCR-6 Q8 | 24,59 % | 7,13 % |
| Ultimate-OCR-5 Q5 | 24,24 % | 8,71 % |
| Xiaomi-OCR-0 | 19,67 % | 7,18 % |

Notas del autor: las páginas neerlandesas son manuscritos del siglo XIX del mismo archivo que parte de los datos de entrenamiento (otros volúmenes); no se probaron notas neerlandesas modernas. La mejora del Q8 en inglés no está demostrada: el intervalo de confianza del 95 % de la diferencia con la versión 6 va de −5,5 a +5,7 puntos, y en una página el Q8 mezcla dos columnas.

## Requisitos de hardware

- Tamaño de los pesos: 834 MB (Q8_0), 595 MB (Q5_K_M) y 207 MB adicionales para `mmproj.gguf`; 1,75 GB en safetensors BF16.
- VRAM estimada: no disponible de forma explícita; por el tamaño de los GGUF, la inferencia Q5/Q8 debería caber en GPU de consumo con 2-4 GB de VRAM libre, aunque el dato no está confirmado en la model card.
- GPU recomendadas: no disponible.
- Despliegue: llama.cpp mediante `llama-mtmd-cli` con `--mmproj mmproj.gguf`; Transformers con `model.safetensors` en BF16.
- Latencia y throughput: no disponibles.
- El ejemplo de uso emplea `--temp 0 -c 8192 -n 2048`, lo que sugiere decodificación determinista y contextos de hasta 8.192 tokens en la configuración probada.

## Comparativa con modelos similares

| Modelo | Contexto | Rendimiento neerlandés (caracteres erróneos) | Rendimiento inglés (caracteres erróneos) | Licencia |
|---|---|---|---|---|
| Ultimate-OCR-7 Q8 | No disponible | 10,90 % | 7,08 % | Apache 2.0 |
| Ultimate-OCR-6 Q8 | No disponible | 24,59 % | 7,13 % | No disponible |
| Ultimate-OCR-5 Q5 | No disponible | 24,24 % | 8,71 % | No disponible |
| Xiaomi-OCR-0 | No disponible | 19,67 % | 7,18 % | No disponible |

La comparativa con otros sistemas de OCR ajenos a la familia Ultimate-OCR no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las pruebas en neerlandés se limitaron a manuscritos del siglo XIX de un mismo archivo; no se evaluaron notas neerlandesas modernas.
- La mejora en inglés del Q8 respecto a la versión 6 no es estadísticamente significativa (intervalo del 95 %: −5,5 a +5,7 puntos).
- En una página de prueba el Q8 mezcló dos columnas.
- El modelo corrige aproximadamente una cuarta parte de las faltas de ortografía manuscritas sin avisar, lo que puede alterar la transcripción fiel del original.
- El autor recomienda verificar nombres, fechas y números contra la página original.
- Solo cubre neerlandés e inglés; no hay soporte documentado para otros idiomas.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo NOTICE con los créditos completos de los datasets de entrenamiento (GNHK, escrituras de Haarlem, tachones, SYNTH-OCR y PenGPT-Local).
- Riesgo de alucinación en texto manuscrito degradado o tachado no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-7
- Código y Studio para macOS: https://github.com/Gitguy268/Ultimate-OCR-7
- Resultados completos: https://github.com/Gitguy268/Ultimate-OCR-7/blob/main/RESULTS.md
- Reglas de prueba: https://github.com/Gitguy268/Ultimate-OCR-7/blob/main/FINAL-TEST.md
- Modelo base Xiaomi-OCR-0: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Dataset SYNTH-OCR: https://huggingface.co/datasets/PleIAs/SYNTH-OCR
- Dataset Misspelled-Print-Lines: https://huggingface.co/datasets/Lucasgitguy-co/Misspelled-Print-Lines
- Dataset GNHK: https://github.com/GoodNotes/GNHK-dataset
- Escrituras notariales de Haarlem: https://doi.org/10.5281/zenodo.3906480
- Tachones manuscritos: https://doi.org/10.1007/s10032-026-00603-8
- PenGPT-Local: https://github.com/Gitguy268/PenGPT-Local
- Versión anterior Ultimate-OCR-6: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-6

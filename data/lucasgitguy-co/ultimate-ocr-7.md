# Lucasgitguy-co/Ultimate-OCR-7

## Resumen
Ultimate-OCR-7 es un modelo de reconocimiento óptico de caracteres (OCR) y reconocimiento de escritura manuscrita (HTR) publicado por Lucasgitguy-co, derivado del modelo base xiaomi-research/Xiaomi-OCR-0 mediante ajuste fino. Su propósito es transcribir texto impreso y manuscrito en neerlandés e inglés, con especial atención a documentos de archivo históricos (siglos XIX y XX) y notas manuscritas contemporáneas. La versión 7.1 mejora la lectura de páginas de archivo neerlandesas respecto a la versión 7.0, que sigue disponible bajo la etiqueta `v7.0.0`.

El modelo se distribuye en formato safetensors en precisión BF16 y en cuantizaciones GGUF (Q8_0 y Q5_K_M), acompañadas de un proyector multimodal (`mmproj.gguf`) para su uso con llama.cpp. El repositorio ocupa 6,8 GB en total, aunque los archivos individuales de pesos son sensiblemente menores (1,75 GB en safetensors, 834 MB en Q8_0 y 595 MB en Q5_K_M). La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, con soporte conversacional.

La relevancia del modelo radica en su orientación práctica: incluye métricas de precisión medidas sobre páginas excluidas del entrenamiento, un conjunto de datos propio de líneas impresas con errores tipográficos y una aplicación macOS con interfaz gráfica, además de scripts de verificación de integridad (SHA256SUMS). Está dirigido a desarrolladores y archivistas que necesiten digitalizar fondos documentales en neerlandés e inglés sin depender de servicios de OCR en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (etiqueta `qwen3_5`; modelo base Xiaomi-OCR-0, multimodal image-text-to-text) |
| Parámetros totales | No disponible (el tamaño del recuento de parámetros figura sin verificar y no debe inferirse) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como especificación del modelo; el ejemplo de uso en llama.cpp emplea `-c 8192` y `-n 2048` |
| Tipos de cuantización | BF16 (safetensors), Q8_0 y Q5_K_M (GGUF) |
| Idiomas soportados | Neerlandés (nl) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,75 GB, BF16) y GGUF (Q8_0 834 MB; Q5_K_M 595 MB), más proyector multimodal `mmproj.gguf` de 207 MB |

## Arquitectura y entrenamiento
No se detalla en la información disponible la arquitectura interna del modelo base Xiaomi-OCR-0 más allá de su naturaleza multimodal image-text-to-text y de la etiqueta `qwen3_5` presente en el repositorio. Tampoco se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se distribuye con un proyector multimodal separado (`mmproj.gguf`) para el procesamiento de imágenes en llama.cpp.

El ajuste fino se realizó a partir de Xiaomi-OCR-0 (revisión `bbd8cf8d21f256b3644b44cb860f3a7cecb93c30`) mediante tres ejecuciones de entrenamiento de 28.000, 12.000 y 2.000 ejemplos cuyos resultados se promediaron. Las imágenes de entrenamiento proceden de: GNHK (escritura manuscrita en inglés), escrituras notariales de Haarlem, el archivo del Ministerio de Colonias (todos CC BY 4.0), tachaduras manuscritas (CC BY 4.0), SYNTH-OCR (Apache 2.0), notas generadas con PenGPT-Local y líneas impresas (CC0). Las líneas impresas con errores tipográficos se publicaron como el dataset Misspelled-Print-Lines. Un detalle técnico destacable es la gestión de texto tachado ilegible, que el modelo transcribe como `[doorgehaald]`.

## Capacidades
- Reconocimiento de texto impreso y manuscrito (OCR y HTR) en neerlandés e inglés.
- Procesamiento de documentos históricos de los siglos XIX y XX: escrituras manuscritas, formularios, texto impreso y mecanografiado.
- Transcripción de notas manuscritas contemporáneas.
- Marca de palabras tachadas de forma ilegible con la etiqueta `[doorgehaald]`.
- Corrección implícita de aproximadamente una quinta parte de las faltas de ortografía manuscritas, sin señalarlo en la salida.
- Salida en formato de texto plano mediante instrucciones en lenguaje natural ("Extract the text in the image.").
- Interfaz conversacional (pipeline image-text-to-text, etiqueta `conversational`).
- Inferencia con temperatura cero recomendada para transcripción determinista.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni entrada de audio en la información disponible.

## Casos de uso
- Digitalización de archivos notariales neerlandeses: el modelo transcribe escrituras manuscritas de los siglos XIX y XX con una tasa de error de caracteres del 6,51% en la evaluación publicada, adecuada para proyectos de archivado masivo con revisión humana posterior.
- Procesamiento de formularios administrativos históricos: la combinación de texto impreso, mecanografiado y manuscrito en un mismo documento se cubre con un único modelo, evitando pipelines de OCR separados.
- Reconocimiento de notas manuscritas en inglés: con un 9,03% de error de caracteres sobre 334 fragmentos de notas, resulta útil para digitalizar cuadernos de campo o apuntes de reuniones.
- Lectura de documentos con tachaduras: la transcripción explícita de palabras tachadas como `[doorgehaald]` permite conservar la estructura del original en estudios filológicos o jurídicos.
- Integración en aplicaciones de escritorio: la disponibilidad de pesos GGUF junto con `mmproj.gguf` y el ejemplo con `llama-mtmd-cli` permiten ejecutar la transcripción localmente en un portátil sin conexión a servicios externos.
- Pipelines de verificación documental: el script `SHA256SUMS` incluido en el repositorio facilita la validación de integridad en despliegues reproducibles.
- Aplicación macOS con Studio: el repositorio GitHub del autor ofrece una interfaz gráfica para usuarios finales que no quieran manejar línea de comandos.
- Limpieza de datos sintéticos: el modelo se entrenó con SYNTH-OCR y líneas impresas con errores, por lo que puede emplearse en generación de pares imagen-texto para aumento de datos en proyectos de OCR.

## Benchmarks y rendimiento
Los resultados publicados miden el porcentaje de caracteres leídos incorrectamente sobre páginas excluidas del entrenamiento, con reglas definidas antes del entrenamiento y una sola ejecución del test.

| Lector | Neerlandés, 307 fragmentos de archivo | Inglés, 334 fragmentos de notas |
|---|---:|---:|
| **7.1 Q8** | **6,51%** | **9,03%** |
| **7.1 Q5** | **6,61%** | **9,03%** |
| 7 Q8 | 7,05% | 9,30% |
| Xiaomi-OCR-0 | 9,86% | 10,92% |

Observaciones estadísticas publicadas por el autor:
- La mejora en neerlandés respecto a la versión 7 es pequeña pero demostrada: intervalo de confianza del 95% para la diferencia entre −0,96 y −0,15 puntos.
- La mejora en inglés no está demostrada: intervalo de confianza entre −0,64 y +0,13 puntos.
- La cuantización Q5_K_M obtiene prácticamente los mismos resultados que Q8_0 (6,61% frente a 6,51% en neerlandés; idéntico 9,03% en inglés).
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; a partir de los tamaños de archivo publicados, el uso en llama.cpp con Q5_K_M (595 MB) más `mmproj.gguf` (207 MB) ocupa aproximadamente 0,8 GB de pesos, y con Q8_0 (834 MB) más el proyector, aproximadamente 1,0 GB, a lo que se suma la memoria de la ventana de contexto (el ejemplo usa `-c 8192`).
- GPU recomendadas: no se especifican en la model card. Por el tamaño de los pesos, cualquier GPU con 2-4 GB de VRAM libre debería ser suficiente para las cuantizaciones GGUF.
- GPU de consumo: cabe holgadamente en tarjetas consumer, incluidas las de gama baja y media con más de 2 GB de VRAM; los pesos BF16 (1,75 GB) requieren alrededor de 4 GB con contexto.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` (ejemplo oficial), GGUF compatible con el ecosistema llama.cpp, y Transformers con `model.safetensors` en BF16. No se documenta soporte explícito de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. El ejemplo recomienda `--temp 0 -c 8192 -n 2048`, lo que indica transcripciones de hasta 2.048 tokens por imagen.

## Comparativa con modelos similares

| Modelo | Error caracteres neerlandés | Error caracteres inglés | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Ultimate-OCR-7.1 Q8 | 6,51% | 9,03% | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Ultimate-OCR-7 Q8 | 7,05% | 9,30% | Apache 2.0 | Tag `v7.0.0` en el mismo repositorio |
| Xiaomi-OCR-0 | 9,86% | 10,92% | No disponible en esta ficha | Hugging Face (modelo base) |

Las tres variantes comparten arquitectura y licencia del modelo base; las diferencias se limitan al ajuste fino con datos de archivo neerlandesas y notas en inglés. No se dispone de datos comparativos frente a otros modelos de OCR populares (como TrOCR o modelos OCR basados en Qwen-VL) en la información proporcionada.

## Limitaciones y advertencias
- El modelo solo cubre neerlandés e inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Las páginas neerlandesas evaluadas son manuscritas, formularios, impresas y mecanografiadas de los siglos XIX y XX; no se probaron notas neerlandesas modernas.
- La mejora en inglés frente a la versión 7 no es estadísticamente significativa según el propio autor.
- Las líneas impresas con palabras tachadas se leen ligeramente peor que en la versión 7.
- El modelo corrige aproximadamente una quinta parte de las faltas de ortografía manuscritas sin avisar, lo que puede ser indeseable en transcripciones paleográficas fieles.
- Riesgo de alucinación: el propio autor recomienda verificar nombres, fechas y números contra la página original.
- No se documentan sesgos específicos; al entrenarse con documentos históricos del Ministerio de Colonias y archivos neerlandeses, la distribución de los datos puede introducir sesgos en vocabulario y nombres propios.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; el archivo `NOTICE` del repositorio recoge los créditos de los datasets utilizados.
- Los pesos GGUF deben usarse con el `mmproj.gguf` de la misma versión; mezclar versiones puede degradar los resultados.
- El recuento de parámetros del repositorio figura como no verificado; no debe usarse para inferir el tamaño real del modelo ni los requisitos de VRAM.

## Enlaces
- Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-7
- Código y Studio para macOS: https://github.com/Gitguy268/Ultimate-OCR-7
- Resultados completos: https://github.com/Gitguy268/Ultimate-OCR-7/blob/main/RESULTS.md
- Reglas del test final 7.1: https://github.com/Gitguy268/Ultimate-OCR-7/blob/main/FINAL-TEST-7.1.md
- Modelo base Xiaomi-OCR-0 (revisión usada): https://huggingface.co/xiaomi-research/Xiaomi-OCR-0/tree/bbd8cf8d21f256b3644b44cb860f3a7cecb93c30
- Dataset SYNTH-OCR: https://huggingface.co/datasets/PleIAs/SYNTH-OCR
- Dataset Misspelled-Print-Lines: https://huggingface.co/datasets/Lucasgitguy-co/Misspelled-Print-Lines
- Dataset GNHK: https://github.com/GoodNotes/GNHK-dataset
- Escrituras notariales de Haarlem: https://doi.org/10.5281/zenodo.3906480
- Archivo del Ministerio de Colonias: https://doi.org/10.5281/zenodo.19549948
- Tachaduras manuscritas: https://doi.org/10.1007/s10032-026-00603-8
- Herramienta PenGPT-Local: https://github.com/Gitguy268/PenGPT-Local

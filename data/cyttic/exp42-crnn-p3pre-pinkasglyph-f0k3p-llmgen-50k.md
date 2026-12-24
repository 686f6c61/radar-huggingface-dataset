# cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) de línea manuscrita, no un modelo de lenguaje generativo pese a la inclusión de "llmgen" en su identificador. Lo publica el usuario `cyttic` (sin afiliación institucional declarada en la información disponible) como parte de su serie de experimentos "Pinkas pilot" (experimento 42, ejecución `crnn_f0k3p_p3pre`, semilla 42).

Resuelve la lectura automática de texto hebreo manuscrito procedente del *Pinkas Dataset* (registros comunitarios históricos), combinando un backbone CRNN con decodificación CTC entrenado desde cero sobre un conjunto sintético propio de 50 000 muestras (`cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`). Es relevante como ejemplo reproducible de un pipeline de OCR histórico de bajo coste computacional: 5,3 millones de parámetros y un repo de 0,0 GB, lo que permite entrenar y desplegar en hardware muy modesto.

El modelo se encuentra en fase experimental temprana: cuenta con 0 descargas y 0 likes en el Hub, y sus métricas de desarrollo son todavía muy pobres (CER 0,5674 y WER 0,9987), por lo que debe considerarse una prueba de concepto y no una herramienta lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC (red convolucional recurrente) |
| Parámetros totales | 5 329 926 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de secuencia) |
| Tipos de cuantización | no disponible (solo pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponibles (el conjunto de datos es de manuscrito hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de CRNN: extractor de características convolucional sobre la imagen de la línea de texto, capas recurrentes para modelar la secuencia y decodificación CTC (greedy en evaluación). Se entrenó desde cero ("pretrain from scratch") con semilla 42, sin aumento de datos en tiempo de entrenamiento ("Train-time augmentation: off" de la model card) y con una validación cruzada de tipo A1 rotation, fold 0.

Los datos de entrenamiento provienen del conjunto sintético `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k` (50 000 muestras), y la evaluación se realiza sobre páginas retenidas del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0): `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`. No se documenta número de tokens, composición del dataset real ni uso de RLHF o DPO, que en un modelo CTC no aplican.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (OCR) mediante CRNN + CTC.
- Lectura de manuscrito hebreo histórico procedente del dominio del *Pinkas Dataset*.
- Extracción de transcripciones en bruto; la decodificación greedy está integrada en la evaluación.
- No dispone de generación de texto en lenguaje natural, razonamiento ni matemáticas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas ni de modo "thinking", visión natural (más allá de la lectura de texto en imagen) o audio.

## Casos de uso

- Digitalización de registros comunitarios históricos: el modelo puede procesar líneas escaneadas de un *pinkas* hebreo y producir transcripciones preliminares para revisión humana posterior; es adecuado porque el dominio de entrenamiento coincide con ese tipo de manuscrito.
- Investigación en OCR histórico: sirve como línea base reproducible (semilla fijada, datos sintéticos identificados) para comparar mejoras de backbone, aumentos de datos o decodificadores.
- Pipelines de etiquetado asistido: las predicciones greedy (en `dev_predictions.tsv`) pueden usarse como preetiquetado inicial de un corpus que luego se corrige manualmente.
- Prototipado en hardware sin GPU: con 5,3 M de parámetros y un repo de 0 GB, se puede entrenar y ejecutar en CPU para experimentos académicos o docentes.
- Estudio de datos sintéticos para OCR: permite evaluar el impacto de sustituir datos reales por 50 000 muestras sintéticas en un idioma con escasez de anotaciones.
- Evaluación de métricas CER/WER en textos históricos: útil como referencia para calibrar métricas con manuscritos de ortografía no estándar.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contrast-stretched, decodificación greedy) | CER | 0,5674 |
| Dev (3 páginas, 108 líneas, contrast-stretched, decodificación greedy) | WER | 0,9987 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja para inferencia; con 5,3 M de parámetros, los pesos en FP32 ocupan alrededor de 21 MB y en FP16 unos 11 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requiere GPU dedicada; A100, H100, RTX 4090 o incluso una GPU integrada son suficientes, aunque para entrenamiento en este tamaño las diferencias son marginales.
- Cabe en consumer GPU: sí, con holgura.
- Opciones de despliegue: al ser un modelo visual con safetensors y sin pipeline declarado, requiere código propio (por ejemplo, un script PyTorch con el CRNN y el decoder CTC); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k` | 5,3 M | no disponible | CER 0,5674 / WER 0,9987 en dev | cc-by-nc-sa-4.0 | 0 descargas, 0 likes |
| Modelos CRNN+CTC de OCR histórico (genéricos) | no disponible | no disponible | no disponible | variable | no disponible |
| OCR de manuscrito hebreo basado en transformers (p. ej. TrOCR adaptado) | no disponible | no disponible | no disponible | variable | no disponible |

No hay datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: CER 0,5674 y WER 0,9987 implican que más de la mitad de los caracteres y prácticamente todas las palabras se predicen mal; no es apto para producción sin entrenamiento adicional.
- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir las obras derivadas con la misma licencia, con atribución.
- Dominio muy restringido: entrenado sobre 50 000 muestras sintéticas derivadas de un conjunto concreto del *Pinkas Dataset*; no se garantiza generalización a otros manuscritos, idiomas o estilos.
- Sin aumentos de datos en entrenamiento ("Train-time augmentation: off"), lo que reduce la robustez frente a variaciones de rotación, contraste o ruido.
- Evaluación sobre solo 3 páginas (108 líneas) con contraste estirado: la señal estadística es débil.
- Sesgos conocidos: riesgo de sobreajuste a la distribución sintética; puede fallar en ortografías o grafías no representadas.
- Riesgo de alucinación: en OCR se manifiesta como transcripciones plausibles pero erróneas; requiere validación humana.
- Restricciones de contexto o idioma: no declaradas en el Hub; el uso real queda limitado al hebreo histórico.
- Repo vacío en metadatos (0,0 GB): aunque se cita `model.safetensors`, no se ha podido verificar el contenido de otros artefactos (log, `results.json`, `dev_predictions.tsv`) en la información disponible.
- Estado experimental: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k
- Conjunto de datos sintético citado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-f0k3p-llmgen-50k
- *The Pinkas Dataset*, Rabaev, Kurar Barakat, El-Sana, Zenodo 2019: https://zenodo.org/records/ (URL exacta no disponible)

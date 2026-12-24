# cyttic/exp42-ctc-p3augft-aug-k3p-seed43

## Resumen

`cyttic/exp42-ctc-p3augft-aug-k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) para escritura manuscrita hebrea histórica, concretamente para el corpus Pinkas. Lo desarrolla el usuario cyttic como parte de la serie experimental «exp42», y corresponde a una ejecución concreta de ajuste fino (finetune) de un lector CTC basado en Vision Transformer (ViT) sobre el modelo previo `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, con semilla 43.

El modelo no es un modelo de lenguaje generativo, sino un reconocedor secuencia-a-secuencia con decodificación CTC: recibe imágenes de líneas de texto manuscrito y produce la transcripción de caracteres. Su relevancia es de nicho dentro de la investigación en humanidades digitales y reconocimiento de documentos históricos, ya que aborda un dominio de muy bajos recursos (solo 83 líneas reales del corpus Pinkas en el ajuste) mediante aumento de datos en tiempo de entrenamiento.

El repositorio pesa 0,3 GB y contiene los pesos en formato safetensors (87.279.756 parámetros), junto con `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. La licencia es CC-BY-NC-SA-4.0, por lo que el uso comercial queda restringido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de reconocimiento CTC |
| Parámetros totales | 87.279.756 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa líneas de imagen; sin ventana de tokens textual) |
| Tipos de cuantización | No disponible (solo pesos safetensors publicados) |
| Idiomas soportados | Hebreo manuscrito (corpus Pinkas); no se declaran idiomas en los metadatos |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,3 GB |
| Pipeline declarado | No disponible |
| Semilla de entrenamiento | 43 |

## Arquitectura y entrenamiento

La arquitectura es un lector CTC basado en ViT: un extractor Visual Transformer procesa cada imagen de línea y una cabeza lineal proyecta las características a las clases de caracteres, que se decodifican de forma voraz (greedy) mediante CTC. El modelo se inicializa desde el checkpoint `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k` y se ajusta con 83 líneas reales del corpus Pinkas, distribuidas en 3 páginas de adaptación.

Durante el entrenamiento se activó aumento de datos implementado en `exp42_pinkas/pinkas_augment.py` (por ejemplo, realce de contraste, coherente con la evaluación con contraste estirado). No se documentan en la información disponible datos sobre número total de tokens, composición del dataset ampliado, ni fases de RLHF o DPO, que no aplican a un modelo de reconocimiento de secuencias de imagen.

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo del corpus Pinkas (transcripción carácter a carácter mediante CTC).
- Salida de transcripción a nivel de línea, evaluable con CER y WER.
- Robustez parcial a variaciones de contraste gracias al aumento de entrenamiento y a la evaluación con contraste estirado.
- Decodificación voraz (greedy) como modo de inferencia documentado.
- No se documenta capacidad multilingüe más allá del hebreo del corpus.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio.
- No se documenta «thinking mode» ni etiquetas think.

## Casos de uso

- Digitalización de registros comunitarios manuscritos (pinkasim): transcripción asistida de las 3 páginas de adaptación y páginas similares para indexar contenido hebreo histórico.
- Investigación en humanidades digitales: generación de transcripciones preliminares sobre las que un paleógrafo humano revisa y corrige, como punto de partida en lugar de transcripción manual íntegra.
- Estudio de técnicas de aumento de datos en OCR de bajos recursos: reproducir el experimento con la semilla 43 para medir la variabilidad de resultados frente a otras semillas del mismo ajuste.
- Evaluación comparativa de lectores CTC sobre el dataset Pinkas: usar `dev_predictions.tsv` y `results.json` como referencia de CER/WER en los 3 conjuntos de desarrollo (108 líneas).
- Prototipado de pipelines de OCR hebreo: integrar el modelo como componente de línea dentro de un sistema mayor (detección de líneas → reconocimiento) para pruebas de concepto en archivos con caligrafía semejante al corpus.
- Línea base para ajuste posterior: utilizar el checkpoint como inicialización en nuevos corpus de escritura hebrea histórica con pocas líneas etiquetadas.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación voraz):

| Métrica | Valor |
|---|---|
| CER | 0,2610 |
| WER | 0,7387 |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en precisión completa (≈87 M de parámetros en float16 ≈ 0,18 GB de pesos), más el coste de activaciones de una imagen de línea; cabe holgadamente en cualquier GPU de consumo actual.
- GPU recomendadas: innecesarias GPUs de数据中心; cualquier RTX (incluso RTX 3050 u inferiores) es suficiente. Para alto rendimiento en lotes, A100/H100 son más que suficientes pero sobredimensionadas.
- Cabe en GPU de consumo: sí, en prácticamente todas, y también en CPU para inferencia puntual.
- Opciones de despliegue: carga directa con `transformers`/`safetensors`; el despliegue con vLLM, TGI o llama.cpp no está documentado para este modelo (no es un LLM estándar).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Estado |
|---|---|---|---|---|
| `cyttic/exp42-ctc-p3augft-aug-k3p-seed43` | 87,3 M | OCR ViT-CTC hebreo (Pinkas) | CC-BY-NC-SA-4.0 | Checkpoint publicado |
| `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k` | No disponible | OCR ViT-CTC hebreo (pre-entrenamiento) | No disponible | Checkpoint base declarado |
| Modelos OCR genéricos (Tesseract, TrOCR) | No disponible | OCR general / manuscrito | Variable | No comparados en la documentación |

No se dispone de comparativas numéricas de benchmarks frente a modelos externos en la información proporcionada; la única referencia directa es el checkpoint base del que parte el ajuste.

## Limitaciones y advertencias

- Conjunto de entrenamiento extremadamente pequeño (83 líneas reales), lo que hace improbable la generalización fuera de páginas de caligrafía muy similar al corpus Pinkas.
- WER elevado (0,7387) en el conjunto de desarrollo: las transcripciones no son fiables sin revisión humana.
- El CER/WER se mide con contraste estirado y decodificación voraz; en otras condiciones de imagen puede degradarse.
- Sesgos: el modelo está entrenado solo sobre escritura del corpus Pinkas; no representa la variedad de escrituras hebreas históricas.
- Riesgo de alucinación a nivel de carácter: el modelo puede insertar, omitir o sustituir letras en líneas ambiguas.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligatoria la compartición del derivado bajo la misma licencia.
- Datos de entrenamiento con licencia CC-BY-4.0 (Zenodo 2019); al redistribuir derivados deben respetarse las condiciones de atribución del dataset.
- No se documentan idiomas distintos del hebreo ni evaluación en otros dominios.
- No hay metadatos de pipeline; hay que fijar manualmente el tokenizer/procesador de caracteres y el vocabulario CTC para poder ejecutar inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3augft-aug-k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/ (referencia citada en la model card; enlace directo no incluido en la información proporcionada)

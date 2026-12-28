# cyttic/exp42-crnn-p3augft-aug-fixed100-f0k3p-seed43

## Resumen

`exp42-crnn-p3augft-aug-fixed100-f0k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro del piloto experimental `exp42`. Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`, entrenado con la semilla 43 sobre 108 líneas reales del corpus Pinkas procedentes de 3 páginas de adaptación.

El modelo ocupa un nicho muy específico: la transcripción de texto manuscrito histórico del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), que contiene registros comunitarios en escritura hebrea cursiva. No es un modelo de lenguaje generalista ni un transformer multimodal, sino un lector de líneas de texto que emite secuencias de caracteres mediante CTC, con 5.329.926 parámetros en sus pesos completos.

Su relevancia es estrictamente de investigación: se publica con licencia MIT, sin descargas ni valoraciones en el momento de la consulta, y con resultados de desarrollo documentados (CER 0,1519 y WER 0,4862 sobre 3 páginas de dev). Sirve como punto de referencia reproducible dentro de una serie de experimentos de aumento de datos y ajuste fino sobre un corpus documental muy concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabeza CTC; no disponible el detalle de capas y unidades recurrentes |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de línea, sin ventana de contexto definida) |
| Tipos de cuantización | no disponible (solo se distribuyen pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (los metadatos del Hub no declaran idiomas; el corpus de entrenamiento es texto hebreo manuscrito del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), acompañado de `results.json`, `dev_predictions.tsv` y registro de entrenamiento |

## Arquitectura y entrenamiento

Por la nomenclatura del identificador (`crnn`, `ctc`) y la descripción de la model card, el modelo es un lector CRNN con decodificación CTC: una pila convolucional extrae características de la imagen de línea y una capa recurrente modela la secuencia antes de la salida CTC. La model card no detalla el número de capas convolucionales, el tipo de celda recurrente (LSTM/GRU), las dimensiones ocultas ni el vocabulario de salida, por lo que esos datos deben considerarse no disponibles.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` y aplica un ajuste fino con la semilla 43 sobre 108 líneas reales de 3 páginas de adaptación del corpus Pinkas, con aumento de datos activo mediante el script `exp42_pinkas/pinkas_augment.py` (pliegue 0 de rotación A1). El plan de entrenamiento fue fijo: 100 épocas y selección del modelo final, sin elegir modelo según las páginas de desarrollo. Las páginas retenidas para evaluación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se documenta uso de RLHF, DPO ni técnicas de entrenamiento por preferencias, algo coherente con un modelo discriminativo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes del corpus Pinkas (registros comunitarios con escritura hebrea cursiva histórica).
- Segmentación implícita de caracteres mediante CTC, sin necesidad de anotación alineada a nivel de píxel.
- Transcripción con métricas de calidad publicadas en CER y WER sobre páginas de desarrollo.
- Robustez frente a variaciones de contraste: la evaluación en desarrollo se hizo con imágenes estiradas en contraste (contrast-stretched) y decodificación greedy.
- Aumento de datos durante el entrenamiento orientado a variaciones geométricas (rotación A1).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión general, audio ni capacidad multilingüe declarada.

## Casos de uso

- Digitalización de registros comunitarios históricos: el modelo transcribe líneas manuscritas del corpus Pinkas y permite generar capas de texto buscable sobre escaneos de archivo, con CER de referencia del 15,19 % en desarrollo.
- Evaluación reproducible de pipelines de HTR (handwritten text recognition): al publicarse junto a `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, sirve como punto de comparación para nuevas técnicas de aumento de datos o arquitecturas en el mismo corpus.
- Ajuste fino sobre colecciones documentales reducidas: con 108 líneas reales de adaptación, demuestra un flujo de trabajo viable para instituciones con pocos datos etiquetados.
- Investigación en aumento de datos para escritura cursiva hebrea: el script `pinkas_augment.py` y el pliegue de rotación A1 documentan una receta concreta reproducible en otros experimentos de la serie `exp42`.
- Prototipado de extracción de nombres y anotaciones en libros de registro: como paso previo a un postprocesado con reglas o corrección manual, el modelo reduce el trabajo de tecleado de transcripciones históricas.
- Línea base en estudios de transferencia entre scripts: al derivar de un checkpoint preentrenado con datos generados por LLM (`llmgen-50k`) y ajustarse con texto real, permite medir la brecha entre datos sintéticos y manuscritos auténticos.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son las métricas de desarrollo del propio modelo sobre 3 páginas y 108 líneas (imágenes con contraste estirado y decodificación greedy). No se han publicado resultados de benchmarks en la información disponible para comparar con otros modelos.

| Conjunto | Líneas | Imágenes | Decodificación | CER | WER |
|---|---|---|---|---|---|
| Páginas de desarrollo (3 páginas retenidas) | 108 | contraste estirado | greedy | 0,1519 | 0,4862 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.329.926 parámetros, los pesos en float32 ocupan aproximadamente 21 MB y en float16 alrededor de 11 MB. La VRAM real la determina el tamaño del lote de imágenes de línea y las activaciones de la pila convolucional, no el peso del modelo; no se publican mediciones.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no hay datos de referencia publicados para modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: previsiblemente sí, en cualquier GPU de consumo moderna, dado el tamaño de parámetros; no se proporcionan mediciones de VRAM pico.
- Opciones de despliegue: no se documenta ninguna. El repositorio solo distribuye `model.safetensors` y artefactos de evaluación, sin código de inferencia, sin `config.json` visible en la información proporcionada y sin soporte declarado en vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a CRNN de OCR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks en la información disponible que permitan una comparativa cuantitativa con modelos de la misma categoría (lectores CRNN-CTC para HTR). A continuación se resume lo que sí está documentado del modelo frente a alternativas de la serie experimental del mismo autor.

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `exp42-crnn-p3augft-aug-fixed100-f0k3p-seed43` | CRNN + CTC | 5.329.926 | no disponible | CER 0,1519 / WER 0,4862 en dev (108 líneas) | MIT | Hugging Face, 0 descargas y 0 likes en la consulta |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` (checkpoint base del finetune) | CRNN + CTC | no disponible | no disponible | no disponible en la información proporcionada | no disponible | referenciado en la model card |
| Otros lectores CRNN-CTC para HTR (p. ej. los asociados al dataset Pinkas) | CRNN / redes recurrentes | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente estrecho: entrenado y evaluado sobre el corpus Pinkas; no hay evidencia de generalización a otros manuscritos, otras lenguas u otro tipo de documento.
- Métricas de desarrollo modestas: CER de 0,1519 y WER de 0,4862 indican que aproximadamente una de cada seis o siete transcripciones de carácter es incorrecta y que cerca de la mitad de las palabras contienen errores; requiere revisión humana en cualquier uso documental.
- Riesgo de sobreajuste al conjunto de adaptación: solo 108 líneas reales y 3 páginas de adaptación, con un plan de entrenamiento fijo de 100 épocas sin selección de modelo por validación.
- Evaluación en condiciones concretas: las páginas de desarrollo se evaluaron con contraste estirado y decodificación greedy; no se documentan resultados con otras condiciones de imagen ni con búsqueda de haz (beam search).
- Sin datos de idiomas ni de vocabulario de salida en los metadatos del Hub, lo que dificulta predecir el comportamiento fuera del alfabeto de entrenamiento.
- Ausencia de código de inferencia, `config.json` documentado y dependencias en el repositorio: integrar el modelo exige reproducir la arquitectura y el preprocesado de imágenes por cuenta propia.
- Riesgo de alucinación en el sentido de inserciones y sustituciones de caracteres propio de la decodificación CTC sobre manuscrito; no es aplicable la noción de alucinación de modelos generativos.
- Licencia MIT permisiva, sin restricciones de uso comercial declaradas; el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), por lo que debe respetarse la atribución de los datos.
- Advertencia de madurez: el repositorio tiene 0 descargas y 0 likes en la fecha de consulta y su última actualización es del mismo día de creación, lo que sugiere un artefacto de experimento no validado por terceros.
- El tamaño de repo informado por el Hub es de 0,0 GB, coherente con un modelo de 5,3 millones de parámetros; no implica ausencia de archivos, sino redondeo del dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-fixed100-f0k3p-seed43
- Checkpoint base del finetune: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada
- Repositorio de código con el script `exp42_pinkas/pinkas_augment.py`: no disponible
- Paper o blog del autor sobre la serie `exp42`: no disponible

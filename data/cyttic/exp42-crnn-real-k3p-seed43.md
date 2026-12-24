# cyttic/exp42-crnn-real-k3p-seed43

## Resumen

`cyttic/exp42-crnn-real-k3p-seed43` es una red neuronal convolucional recurrente (CRNN) con decodificación CTC y lector de líneas, publicada por el usuario `cyttic` como parte de un piloto experimental («exp42») sobre el conjunto de datos Pinkas. El modelo se ha entrenado desde cero («from scratch») en la semilla 43 con 83 líneas reales extraídas de tres páginas de adaptación, lo que lo convierte en una prueba de concepto muy acotada dentro de un experimento mayor de reconocimiento óptico de escritura manuscrita histórica.

Su relevancia radica no en una capacidad generalista, sino en la reproducibilidad del flujo experimental: el repositorio incluye los pesos (`model.safetensors`), el registro de entrenamiento, las predicciones de desarrollo (`dev_predictions.tsv`) y un `results.json`, lo que permite auditar la configuración y los resultados. En las tres páginas de desarrollo evaluadas (108 líneas, con estirado de contraste y decodificación voraz) el modelo obtiene un CER de 0,3792 y un WER de 0,8982.

El modelo tiene 5.329.926 parámetros de pesos completos según los metadatos del Hub y se distribuye bajo licencia CC BY-NC-SA 4.0, por lo que no es apto para uso comercial sin autorización. El tamaño del repositorio aparece como 0,0 GB en los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 (metadatos Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de reconocimiento de líneas, no de secuencia lingüística); no disponible |
| Tipos de cuantización | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponible (tarea de transcripción de escritura manuscrita, no de generación de lenguaje) |
| Licencia | CC BY-NC-SA 4.0 (`cc-by-nc-sa-4.0`) |
| Formato de pesos | safetensors (`model.safetensors`); acompañado de `results.json`, `dev_predictions.tsv` y registro de entrenamiento |

## Arquitectura y entrenamiento

Se trata de una arquitectura CRNN clásica para reconocimiento de texto en imágenes: capas convolucionales que extraen rasgos visuales de la línea de texto, seguidas de capas recurrentes que modelan la secuencia y una salida con pérdida CTC con decodificación voraz. El autor indica explícitamente «crnn CTC reader, finetune from scratch, seed 43», es decir, el modelo se ha entrenado desde inicialización aleatoria, sin partir de un punto de control preentrenado, y con la semilla fijada a 43.

El conjunto de entrenamiento son 83 líneas reales del corpus Pinkas, procedentes de tres páginas de adaptación. La evaluación se realiza sobre páginas de desarrollo (3 páginas, 108 líneas) con estirado de contraste y decodificación greedy. Los datos provienen de *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), publicado bajo CC-BY-4.0. No se detalla en la información proporcionada la composición del vocabulario, el número de épocas ni el esquema de aumento de datos.

## Capacidades

- Reconocimiento de líneas de texto manuscrito en imágenes, mediante segmentación implícita característica de la salida CTC.
- Transcripción secuencial de imágenes de línea con estirado de contraste aplicado en la fase de evaluación.
- Producción de predicciones a nivel de línea exportables (`dev_predictions.tsv`), lo que facilita la comparación automática con transcripciones de referencia.
- Decodificación voraz (greedy) documentada por el autor.
- No hay soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la entrada de imagen.
- No hay capacidad multilingüe declarada ni lista de idiomas soportados.

## Casos de uso

- Investigación en reconocimiento de escritura manuscrita histórica: este modelo sirve como línea base reproducible para medir el efecto del número de líneas reales de entrenamiento en tareas de transcripción de documentos Pinkas, gracias a los artefactos de entrenamiento y evaluación publicados.
- Reproducción de experimentos: la semilla fijada (43), el registro de entrenamiento y `results.json` permiten reejecutar el pipeline y comparar variantes con rigor.
- Evaluación de estrategias de preprocesado: al estar documentado el estirado de contraste en la evaluación, puede usarse como referencia para cuantificar la mejora o el deterioro que introduce dicho paso frente a la imagen original.
- Audición de métricas OCR: las predicciones línea a línea permiten recalcular CER y WER con tokenizadores propios, útil para equipos que necesitan armonizar métricas entre sistemas de transcripción.
- Prototipado académico de lectores CTC: sirve como plantilla de arquitectura CRNN+CTC de tamaño reducido (aproximadamente 5,3 millones de parámetros) para validar tuberías de lectura de líneas antes de escalar a corpus mayores.
- Estudio de transferencia con pocos datos: al haberse entrenado desde cero con solo 83 líneas reales, constituye un punto experimental de referencia sobre el régimen de datos reducidos y su impacto en CER/WER.

## Benchmarks y rendimiento

| Conjunto | Páginas | Líneas | Preprocesado | Decodificación | CER | WER |
|---|---|---|---|---|---|---|
| Dev (Pinkas) | 3 | 108 | Estirado de contraste | Greedy | 0,3792 | 0,8982 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la información disponible, lo cual es coherente con la naturaleza no generativa del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 5,3 millones de parámetros en precisión de 32 bits los pesos ocupan aproximadamente 21 MB, y en 16 bits unos 11 MB, cifras compatibles con cualquier GPU de gama baja.
- GPU recomendadas: no especificadas por el autor; por el tamaño del modelo puede ejecutarse en GPUs de consumo y, previsiblemente, en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, por tamaño de pesos; el cuello de botella real será la carga de imagen y la latencia del pipeline de preprocesado, no la memoria.
- Opciones de despliegue: no documentadas; el formato safetensors requiere un runtime compatible (PyTorch o similar), y no se mencionan exportaciones a GGUF ni integraciones con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cyttic/exp42-crnn-real-k3p-seed43` | CRNN + CTC para líneas manuscritas | 5,33 M | Imagen de línea | CER 0,3792 / WER 0,8982 en dev | CC BY-NC-SA 4.0 | Hugging Face |
| Otros runs «exp42» del mismo autor | CRNN + CTC | No disponible | Imagen de línea | No disponible | No disponible | No disponible |
| Sistemas OCR comerciales de escritura manuscrita | No disponible | No disponible | Imagen | No disponible | Propietaria | Servicios/API |
| Alternativas open source comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada, más allá de la referencia al propio experimento y al dataset Pinkas.

## Limitaciones y advertencias

- Rendimiento limitado en la evaluación de desarrollo: un WER de 0,8982 implica que la mayoría de las palabras se transcriben de forma incorrecta, por lo que el modelo no es utilizable en producción sin un entrenamiento adicional sustancial.
- Entrenado desde cero con solo 83 líneas reales, lo que favorece un sobreajuste severo y una escasa generalización a documentos fuera de las tres páginas de adaptación.
- La evaluación aplica estirado de contraste; no se documenta el comportamiento sin ese preprocesado, por lo que las cifras no son directamente comparables con las de otros sistemas sobre imagen cruda.
- Sesgos conocidos: no se documentan análisis de sesgo; al depender de un corpus histórico concreto, el modelo heredará las peculiaridades caligráficas y léxicas de ese corpus.
- Riesgo de alucinación: aplicable en su sentido específico de caracteres insertados erróneamente por la decodificación CTC, especialmente en ausencia de un modelo de lenguaje externo.
- No hay lista de idiomas soportados ni longitud de contexto aplicable; se debe tratar como un lector de líneas, no como un modelo de lenguaje.
- Restricción de licencia: CC BY-NC-SA 4.0 prohíbe el uso comercial sin permiso expreso y obliga a compartir derivados con la misma licencia, condición relevante si se prevé integrar los pesos en un producto.
- Los metadatos indican 0 descargas y 0 likes, sin pipeline declarado y con tamaño de repositorio de 0,0 GB, señales compatibles con un artefacto de investigación sin mantenimiento ni soporte.
- No se especifican ni la composición del vocabulario ni las condiciones de licencia de los datos de entrenamiento más allá de la mención al dataset Pinkas (CC-BY-4.0), lo que conviene verificar antes de cualquier reutilización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k3p-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; URL directa no disponible en la información proporcionada.

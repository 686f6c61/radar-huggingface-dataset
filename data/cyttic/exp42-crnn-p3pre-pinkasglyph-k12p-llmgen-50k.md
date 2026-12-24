# cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k

## Resumen
El modelo `exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k` es un lector de escritura hebrea basado en una red neuronal recurrente convolucional (CRNN) con capa CTC, desarrollado por el usuario `cyttic`. Es un experimento de reconocimiento óptico de manuscritos (HTR) entrenado desde cero sobre un conjunto sintético de 50.000 muestras (`cyttic/heb-pinkasglyph-k12p-llmgen-50k`), con semilla 42, y evaluado sobre páginas reales del *Pinkas Dataset*.

Con 5.329.926 parámetros, el modelo muestra los resultados típicos de un prototipo de investigación: CER 0.5416 y WER 0.9950 en 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy). El error de palabra cercano al 100 % indica que la calidad del reconocimiento es aún muy baja, aunque el CER reduce parcialmente la gravedad y señala que el modelo aprende estructura local de caracteres.

El interés del modelo es documental y reproducible: incluye `results.json`, predicciones de desarrollo (`dev_predictions.tsv`) y el log de entrenamiento. Su licencia no comercial y su carácter experimental lo hacen inadecuado para producción directa, pero es una referencia útil para metodologías de reconocimiento hebreo y la combinación de datos sintéticos y páginas reales de Pinkas.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con capa CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión/secuencia, sin ventana de contexto lingüístico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de reconocimiento de escritura hebrea según el dataset Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

Otros datos del repositorio: tamaño del repo 0,0 GB, creado el 2026-12-02, actualizado el 2026-12-17, 0 descargas y 0 likes. El pipeline no está disponible en los metadatos del Hub.

## Arquitectura y entrenamiento
La arquitectura es una CRNN, es decir, una red convolucional para extracción de rasgos seguida de una componente recurrente y una cabeza de clasificación CTC para decodificar secuencias de caracteres sin segmentación previa. Se entrena desde cero (*pretrain from scratch*) con el run `crnn_p3pre_k12`, semilla 42, sobre el conjunto sintético `cyttic/heb-pinkasglyph-k12p-llmgen-50k` de 50.000 muestras.

Los datos reales de evaluación provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0), que contiene escritura histórica en *pinkas* (registros comunitarios judíos). No se dispone de información sobre número de tokens, composición del corpus, tokenizador o técnicas de alineación RLHF/DPO; al ser un modelo CTC no se aplican fases de ajuste por preferencias.

## Capacidades
- Reconocimiento de líneas de texto manuscrito hebreo mediante decodificación CTC.
- Procesamiento de imágenes de página con contraste estirado (según la configuración de evaluación del autor).
- Generación de predicciones a nivel de línea, evaluadas con CER y WER en decodificación greedy.
- Salida en formato tabular de resultados (`results.json`, `dev_predictions.tsv`) para trazabilidad experimental.
- No se ha documentado soporte de tool calling, función de agente, razonamiento multi-paso, visión general, audio ni modo de pensamiento (*thinking*).
- No hay información sobre capacidades multilingües más allá del hebreo del *Pinkas Dataset*.

## Casos de uso
- Digitalización de archivos históricos hebreos: transliterar líneas de *pinkas* escaneados para indexación y búsqueda, con verificación humana posterior dado el CER actual. Es adecuado como punto de partida experimental, no como pipeline final.
- Investigación en reconocimiento óptico de manuscritos (HTR): reproducir el protocolo de entrenamiento sintético (50k muestras) frente a datos reales del *Pinkas Dataset* y analizar la brecha de dominio.
- Generación de líneas sintéticas de entrenamiento: reutilizar el pipeline `llmgen` del conjunto `cyttic/heb-pinkasglyph-k12p-llmgen-50k` para aumentar datos en tareas de HTR hebreo.
- Evaluación reproducibilidad de experimentos: el repositorio incluye log de entrenamiento y predicciones de desarrollo, útil como referencia en comparativas de arquitecturas CRNN vs. transformer.
- Pruebas de decodificación CTC: analizar el comportamiento del modelo con variantes de decodificación (greedy frente a búsqueda por haz) para medir la mejora potencial sobre el WER del 0,9950.
- Prototipado educativo: estudio de la implementación CRNN+CTC desde cero en un lenguaje con escritura de derecha a izquierda.

## Benchmarks y rendimiento
Datos publicados en la model card (páginas de desarrollo del *Pinkas Dataset*, 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,5416 |
| WER (Word Error Rate) | 0,9950 |
| Paginas de evaluacion | 3 |
| Lineas evaluadas | 108 |
| Decodificacion | greedy |
| Preprocesado | contraste estirado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la ficha; con 5.329.926 parámetros, la inferencia en fp32 ocuparía aproximadamente 21,3 MB solo en pesos, más buffers de activaciones de la CRNN, por lo que cualquier GPU consumer reciente es suficiente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer (RTX 3060, RTX 4090) y en CPU, pero el autor no lo documenta.
- Opciones de despliegue: no disponible; los pesos están en `safetensors` y no se han publicado integraciones con vLLM, llama.cpp, Ollama o TGI (es un modelo de visión/secuencia, no un LLM de generación de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k | 5.329.926 | no disponible (imagen→secuencia) | CER 0,5416; WER 0,9950 (dev, 108 lineas) | cc-by-nc-sa-4.0 | Hugging Face |
| Modelos comparables de HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos de la misma categoría en la búsqueda web proporcionada.

## Limitaciones y advertencias
- Calidad baja: WER 0,9950 y CER 0,5416 sobre solo 3 páginas de desarrollo y 108 líneas; la muestra es pequeña y no permite conclusiones firmes.
- Riesgo alto de alucinación a nivel de palabra: el decodificador CTC puede producir secuencias plausibles pero incorrectas, especialmente con escritura ligada y contraste variable.
- Dependencia del preprocesado: los resultados se obtuvieron con contraste estirado; otras condiciones de imagen no están evaluadas.
- Sin documentación de idiomas, tokenizador o granularidad de caracteres: no se puede garantizar el soporte de variantes ortográficas del hebreo ni de otras lenguas.
- Licencia CC-BY-NC-SA 4.0: prohibido el uso comercial; obligación de atribución y de compartir derivados bajo la misma licencia.
- Sesgos: el modelo está entrenado con datos sintéticos generados por `llmgen` y evaluado con un subconjunto pequeño del *Pinkas Dataset*; el sesgo de dominio y de escritura es desconocido.
- No apto para producción: no hay benchmarks de robustez, ni evaluación de latencia, ni versiones cuantizadas.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k
- Dataset sintético de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k12p-llmgen-50k
- *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (referencia indicada por el autor; enlace directo no disponible)
- Archivos del repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento (disponibles en la URL del modelo)

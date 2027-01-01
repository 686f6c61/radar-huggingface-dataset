# mahi9/distilhubert-finetuned-gtzan

## Resumen
`mahi9/distilhubert-finetuned-gtzan` es un modelo de clasificación de audio basado en DistilHuBERT, la variante destilada de HuBERT de Meta AI, afinado por el usuario mahi9 sobre el conjunto de datos GTZAN. El modelo recibe audio y produce etiquetas de género musical, resolviendo el problema de etiquetado automático de clips musicales en diez categorías típicas del corpus GTZAN (blues, clásica, country, disco, hip-hop, jazz, metal, pop, reggae y rock, aunque la model card no explicita la lista de etiquetas en la información disponible).

Con 23.691.402 parámetros de pesos según los metadatos del Hub, es un modelo pequeño, adecuado para inferencia en CPU o GPU de consumo. Se distribuye en formato safetensors con arquitectura HuBERT/DistilHuBERT, según los tags del repositorio. La relevancia actual radica en que ejemplos de este tipo sirven como referencia para pipelines de clasificación de audio con modelos de menos de 30 millones de parámetros, coste de entrenamiento bajo y despliegue ligero.

No se dispone de información detallada sobre la model card en los datos proporcionados; los campos de licencia, idiomas y pipeline aparecen como no disponibles en la ficha del Hub. El repositorio ocupa 3,9 GB, un tamaño llamativamente grande para un modelo de ~24 M parámetros, lo que sugiere la inclusión de checkpoints intermedios o ficheros auxiliares de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilHuBERT (transformer de audio auto-supervisado destilado a partir de HuBERT) |
| Parametros totales | 23.691.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
DistilHuBERT es una versión destilada de HuBERT en la que el estudiante parte de dos capas transformer y aprende a imitar las representaciones de las capas del profesor HuBERT-base. HuBERT extrae representaciones auto-supervisadas de audio mediante predicción de unidades discretas similares a códigos acústicos. El modelo "finetuned" ha sido adaptado por el autor mahi9 sobre GTZAN, un dataset clásico de 1.000 clips de 30 segundos de audio etiquetados en diez géneros musicales, lo que convierte al modelo en un clasificador de género musical.

No se dispone en la información proporcionada de detalles sobre el número de épocas, hiperparámetros, composición exacta del dataset o el método de fine-tuning (cabecera de clasificación, congelación de capas, etc.). Tampoco se especifica si se aplicó aumento de datos o validación cruzada. No hay evidencia de RLHF/DPO, dado que es un modelo de clasificación de audio.

## Capacidades
- Clasificación de clips de audio en géneros musicales (GTZAN); número exacto de etiquetas no disponible.
- Extracción de características acústicas a partir de spectrogramas o waveform según el pipeline de HuBERT.
- Adecuado para entradas de audio de duración limitada (típicamente clips de ~30 segundos como los de GTZAN).
- Inferencia en CPU y GPU de consumo por su tamaño reducido (~24 M parámetros).
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües (no es un modelo de lenguaje).
- No se documentan capacidades multimodales más allá del audio.

## Casos de uso
- Clasificación automática de género musical en catalogación de bibliotecas de audio: el modelo asigna una etiqueta a cada clip de 30 segundos en un pipeline batch, facilitando la organización de colecciones por género sin intervención manual.
- Segmentación previa en plataformas de streaming o radio digital: usar la predicción de género como señal auxiliar para recomendaciones o programación automática de listas de reproducción.
- Análisis de tendencias musicales en estudios de mercado: procesar muestras de audio de un catálogo o de emisiones para estimar la distribución de géneros en el tiempo.
- Filtrado de contenido en archivos de audio (por ejemplo, detectar heavy metal o música explícita) en entornos educativos o empresariales con audio grabado.
- Etiquetado asistido en herramientas de anotación de datasets: clasificación preliminar que reduce el coste humano en la construcción de nuevos corpora musicales.
- Prototipado de sistemas de recomendación musical académicos: modelo base pequeño para integrar en un sistema de recomendación basado en contenido sin necesidad de GPU dedicada.
- Monitorización de radio o podcasts pregrabados: clasificar fragmentos musicales intercalados en emisiones para su posterior indexación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene ~23,7 M parámetros; en FP32 ocupa aproximadamente 95 MB de pesos, y en FP16 unos 47 MB. La memoria total vendrá dominada por activaciones y búferes de audio (unos cientos de MB adicionales como máximo).
- GPU recomendadas: funciona sin problemas en cualquier GPU NVIDIA moderna (RTX 3060, RTX 4090, A100, H100). También es viable en CPU y en Apple Silicon.
- Cabe con holgura en consumer GPU y en sistemas con menos de 2 GB de RAM/VRAM libres.
- Opciones de despliegue: es compatible con el ecosistema `transformers` de Hugging Face (pipeline de clasificación de audio). También puede exportarse a ONNX o TorchScript para despliegue ligero; no es un modelo GGUF, por lo que llama.cpp/Ollama no son aplicables sin conversión a formatos compatibles con audio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mahi9/distilhubert-finetuned-gtzan | DistilHuBERT (audio) | 23,7 M | no disponible | no disponible | Hugging Face |
| facebook/wav2vec2-base | Wav2Vec 2.0 (audio) | ~95 M | no disponible | MIT (según el repositorio original) | Hugging Face |
| MIT/ast-finetuned-audioset-10-10-0.4593 | Audio Spectrogram Transformer | ~87 M | no disponible | BSD-3-Clause (upstream) | Hugging Face |
| facebook/hubert-base-ls960 | HuBERT-base | ~94 M | no disponible | Apache 2.0 (upstream) | Hugging Face |

Los datos de licencia y tamaño de los modelos de comparación proceden de conocimiento general del ecosistema; deberían verificarse en los repositorios oficiales, ya que no se han incluido en la información proporcionada.

## Limitaciones y advertencias
- El conjunto GTZAN presenta problemas conocidos en la literatura: duplicados, clips con silencio y etiquetas ruidosas, lo que puede sesgar el modelo.
- La lista exacta de etiquetas y el pipeline declarado no están disponibles en la información del Hub, lo que dificulta integrar el modelo sin inspeccionar el repositorio.
- Licencia no disponible: no se puede asumir uso comercial libre sin consultar la licencia upstream de DistilHuBERT (MIT según el repositorio original de Facebook) y la política del autor del fine-tuning.
- Riesgo de alucinación: al ser un clasificador, no genera texto; sin embargo, puede producir predicciones erróneas en géneros ambiguos o grabaciones de baja calidad.
- El repositorio ocupa 3,9 GB, desproporcionado respecto al tamaño del modelo; conviene revisar si contiene checkpoints intermedios innecesarios antes de descargarlo en producción.
- El modelo está entrenado para clips musicales similares a GTZAN; en audios largos, voz parlada o flujos continuos su precisión podría degradarse sin segmentación previa.
- No hay métricas de evaluación publicadas en la información disponible, por lo que no se puede garantizar un rendimiento mínimo en producción.

## Enlaces
- Hugging Face: https://huggingface.co/mahi9/distilhubert-finetuned-gtzan
- Repositorio upstream de DistilHuBERT (referencia general del ecosistema, no enlazado en la información proporcionada): https://github.com/hfawaz/distilhubert
- Paper de HuBERT (base conceptual del modelo): https://arxiv.org/abs/2106.07447
- Dataset GTZAN (referencia del fine-tuning): https://www.kaggle.com/datasets/andradaolteanu/gtzan-dataset-music-genre-classification

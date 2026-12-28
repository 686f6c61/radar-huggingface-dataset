# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k`, publicado por el usuario `cyttic`, es un reconocedor de texto manuscrito (HTR, *handwritten text recognition*) basado en una red neuronal recurrente convolucional (CRNN) con cabecera CTC. Se trata de un experimento (`exp42`, run `new_f0k3p_pre_s42`, semilla 42) entrenado desde cero sobre un conjunto sintético propio llamado `cyttic/heb-pinkasglyph-recut-f0k3p-llmgen-50k`, generado a partir del corpus manuscrito histórico *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).

El modelo resuelve la transcripción automática de líneas de manuscrito histórico hebreo, evaluándose sobre páginas retenidas (*held-out*) de Pinkas con métricas de carácter y palabra (CER y WER). Su relevancia es acotada: se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, asociado a una línea de investigación sobre reconocimiento de escritura histórica y no a un modelo de lenguaje general.

Con 5.329.926 parámetros de pesos completos y un repositorio de prácticamente 0 GB, es un modelo pequeño orientado a inferencia ligera. La información pública disponible es muy limitada: no consta pipeline declarado ni lista explícita de idiomas, y la model card se limita a describir la configuración del experimento y los resultados en el conjunto de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (recurrente convolucional para reconocimiento de texto) |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa imágenes de líneas de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en metadatos; el corpus de entrenamiento y evaluación es manuscrito hebreo (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline (Hub) | No disponible |
| Repositorio | 0.0 GB |
| Semilla de entrenamiento | 42 |
| Conjunto sintético de entrenamiento | `cyttic/heb-pinkasglyph-recut-f0k3p-llmgen-50k` |
| Aumento de datos en entrenamiento | Activo (`exp42_pinkas/pinkas_augment.py`), A1 rotation fold 0 |

## Arquitectura y entrenamiento

La model card describe el modelo como un lector CRNN con decodificación CTC (`crnn CTC reader`), entrenado desde cero (*pretrain from scratch*) con semilla 42. El pipeline es el habitual en HTR: una etapa convolucional extrae características de la imagen de la línea manuscrita, una etapa recurrente modela la secuencia y una capa de salida CTC permite alinear la predicción de caracteres con la imagen sin segmentación explícita a nivel de carácter. No se detallan el número de capas convolucionales o recurrentes, las dimensiones de los mapas de características, el vocabulario de salida ni la función de pérdida exacta más allá de CTC.

El entrenamiento utiliza datos sintéticos generados con el conjunto `cyttic/heb-pinkasglyph-recut-f0k3p-llmgen-50k`, derivado del *Pinkas Dataset*. Se aplica aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py` (con variante `A1 rotation`, *fold 0*). Las páginas retenidas del corpus Pinkas son: Page 127_1, Page 122_2, Page 113_2, Page 121_1, Page 114_2 y Page 116_1. No se indica si hubo ajuste fino posterior, destilación, RLHF/DPO (no aplica a un modelo de reconocimiento) ni esquemas de decodificación especulativa.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante CRNN + CTC sobre el dominio de manuscritos históricos Pinkas.
- Transcripción de imágenes de líneas manuscritas en hebreo (dominio de entrenamiento); no consta soporte multilingüe adicional.
- Evaluación con métricas CER y WER en el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación *greedy*).
- Decodificación *greedy* con umbral y contraste aplicados según la model card; no se documenta decodificación con modelo de lenguaje ni *beam search*.
- No consta soporte de *tool calling*, *function calling*, capacidad de agentes, modo *thinking*, ni capacidades de visión más allá del propio reconocimiento de imagen de texto.
- No es un modelo generativo de texto general: no se describe capacidad de razonamiento, matemáticas ni generación de código.

## Casos de uso

- Digitalización de archives históricos judíos europeos: el modelo transcribe líneas de manuscrito hebreo del corpus Pinkas, permitiendo recuperar contenido textual indexable a partir de imágenes escaneadas de registros comunitarios.
- Proyectos de investigación en HTR: sirve como *baseline* reproducible (semilla 42, conjuntos y páginas de evaluación documentados) para comparar estrategias de aumento de datos o de generación sintética en manuscritos históricos.
- Generación de transcripciones preliminares para revisión humana: con CER de 0.3177 y WER de 0.8436 en desarrollo, el modelo puede producir borradores que reducen el coste de transcripción manual, siempre con revisión posterior.
- Aumento de datos y destilación: al ser un modelo pequeño (5.3 M parámetros) y licencia MIT, puede embeberse en pipelines de generación de pseudoetiquetas sobre nuevas páginas del mismo dominio tipográfico.
- Despliegue en entornos con recursos limitados: su tamaño permite ejecución en CPU o GPU de gama baja para experimentos de HTR en laboratorio.
- Evaluación comparativa de conjuntos sintéticos: el modelo está entrenado sobre un conjunto sintético concreto (`heb-pinkasglyph-recut-f0k3p-llmgen-50k`), por lo que puede usarse para medir la transferencia de datos sintéticos a páginas reales retenidas del Pinkas Dataset.
- Estudio de robustez frente a aumentos: la configuración documentada (rotación `A1`, *fold 0*) permite reproducir y analizar el impacto del aumento de datos en la calidad de transcripción.

## Benchmarks y rendimiento

Los únicos resultados reportados en la model card son del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación *greedy*):

| Métrica | Valor |
|---|---|
| CER (dev) | 0.3177 |
| WER (dev) | 0.8436 |
| Páginas de dev | 3 |
| Líneas de dev | 108 |
| Decodificación | Greedy, con contraste estirado |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5.329.926 parámetros y pesos en `safetensors`, la huella en memoria es del orden de decenas de MB en FP32 (aproximadamente 21 MB solo para los parámetros), a lo que se añaden las activaciones de la etapa convolucional y recurrente según el tamaño de la imagen de entrada.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) sería sobrada; también es viable en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no se documenta el consumo real de VRAM ni el tamaño de entrada esperado.
- Opciones de despliegue: no se documentan. El formato de pesos es `safetensors`, por lo que sería necesario el código de inferencia del proyecto `exp42_pinkas` (no incluido en la información disponible) para cargarlo; no consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k` | 5.329.926 | No aplica (HTR por líneas) | CER 0.3177 / WER 0.8436 en dev | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de HTR en la documentación proporcionada; no se inventan cifras ni referencias.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0.3177 y WER de 0.8436 en el conjunto de desarrollo indican una tasa de error elevada para uso productivo sin revisión humana.
- Dominio muy restringido: entrenado sobre un conjunto sintético derivado del Pinkas Dataset; no hay evidencia de generalización a otras escrituras, idiomas o documentos.
- Idiomas no declarados en metadatos: aunque el corpus es manuscrito hebreo, la ficha del Hub no lista idiomas, lo que dificulta su descubrimiento y uso.
- Evaluación reducida: solo 3 páginas y 108 líneas de desarrollo, con contraste estirado y decodificación *greedy*; no hay resultados en test independiente ni intervalos de confianza.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: el decodificador CTC puede producir sustituciones, omisiones e inserciones de caracteres; no se documenta mecanismo de confianza por token.
- Licencia MIT: permite uso comercial y modificación, pero el corpus fuente (*The Pinkas Dataset*) está bajo CC-BY-4.0, por lo que deben respetarse las condiciones de atribución de los datos originales en caso de redistribución.
- Repositorio sin código de inferencia documentado: la model card menciona archivos (`model.safetensors`, `results.json`, `dev_predictions.tsv`, *train log*), pero no se describe la API de carga ni el preprocesado exacto de imagen.
- Sin pipeline declarado en el Hub: no es directamente consumible con las utilidades estándar de `transformers` sin código propio.
- Modelo de nicho con 0 descargas y 0 likes: no hay evidencia de mantenimiento ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k
- Conjunto sintético de entrenamiento: `cyttic/heb-pinkasglyph-recut-f0k3p-llmgen-50k` (referenciado en la model card; URL no proporcionada en la información disponible)
- *The Pinkas Dataset*: Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0) (referenciado en la model card; URL no proporcionada en la información disponible)
- Código de aumento de datos: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card; repositorio no enlazado en la información disponible)

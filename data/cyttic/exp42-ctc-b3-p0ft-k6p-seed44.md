# cyttic/exp42-ctc-b3-p0ft-k6p-seed44

## Resumen

`cyttic/exp42-ctc-b3-p0ft-k6p-seed44` es un punto de control experimental de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) publicado por el usuario `cyttic`. Corresponde al run `b3_k6_s44` del piloto interno "exp42" y se describe en la model card con el acrónimo "vit CTC reader": un lector basado presumiblemente en un codificador de tipo Vision Transformer acoplado a una cabeza de conexionista temporal (CTC). El peso de los metadatos del Hub es de 87.279.756 parámetros y el repositorio ocupa 0,3 GB.

El modelo es un ajuste fino del punto de control previo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, entrenado con semilla 44 sobre 136 líneas reales del corpus Pinkas (documentos manuscritos históricos), distribuidas en 6 páginas del conjunto de adaptación. Se trata, por tanto, de una variante especializada en transcripción de manuscritos históricos, no de un modelo conversacional de propósito general.

Su relevancia es metodológica: documenta un experimento reproducible de adaptación de dominio con pocas muestras (136 líneas anotadas) y publica las métricas obtenidas (CER 0,4180 y WER 0,9077 sobre 3 páginas de desarrollo, 108 líneas, con imágenes estiradas en contraste y decodificación voraz) junto con las predicciones de desarrollo y el registro de entrenamiento. Los resultados son pobres en términos absolutos, lo que lo convierte en una pieza de interés para investigadores que trabajan en transferencia de dominio con datos escasos, no para despliegues en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT + CTC (denominación "vit CTC reader" de la model card; no se detallan capas, dimensión oculta ni cabezas) |
| Parámetros totales | 87.279.756 (metadatos del Hub) |
| Parámetros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto secuencial en el sentido habitual; procesa imágenes de página o línea) |
| Tipos de cuantización | No disponible (solo se distribuye `model.safetensors` en precisión nativa; no hay ficheros GGUF ni AWQ/GPTQ en el repo) |
| Idiomas soportados | No disponibles como metadato explícito; el corpus Pinkas es de manuscritos históricos en escritura hebrea |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | Safetensors (`model.safetensors`), 0,3 GB de repositorio |

## Arquitectura y entrenamiento

La model card describe el sistema como "vit CTC reader", lo que indica un codificador visual de tipo Vision Transformer que produce una secuencia de características sobre la que se aplica una cabeza de *Connectionist Temporal Classification* para alinear la salida con la transcripción de la línea sin necesidad de segmentación a nivel de carácter. No se especifican en el material disponible el número de capas, la resolución de entrada, el tamaño de parche, el vocabulario de salida ni el esquema de aumento de datos.

El entrenamiento parte de `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` y realiza un ajuste fino con 136 líneas reales del Pinkas Dataset sobre 6 páginas de adaptación, con semilla 44. La evaluación se hizo en modo voraz sobre 3 páginas de desarrollo (108 líneas) con las imágenes estiradas en contraste (*contrast-stretched*). No se reportan detalles sobre ética de datos, mitigaciones de sesgo, bucle RLHF ni uso de refuerzo; el proceso es supervisión directa con CTC.

## Capacidades

- Transcripción de líneas manuscritas a texto (*offline handwriting recognition*) mediante decodificación voraz posterior a una salida CTC.
- Especialización en manuscritos históricos del dominio Pinkas (documentos históricos judíos en escritura hebrea), no en escritura impresa ni en texto moderno genérico.
- Procesamiento de líneas extraídas de páginas; el modelo está calibrado para el preprocesado descrito (estirado de contraste).
- Capacidad multilingüe: no documentada; el vocabulario de salida no se detalla en la información disponible.
- Generación de texto libre, razonamiento, matemáticas, tool calling, agentes, visión de propósito general: no son funcionalidades de este modelo. Es un modelo específico de OCR manuscrito.
- No dispone de `pipeline` declarado en el Hub, por lo que no hay una API de inferencia estandarizada publicada.

## Casos de uso

- Transcribir corpus de manuscritos históricos digitalizados: el modelo está afinado sobre 136 líneas reales de Pinkas y puede integrarse en un flujo de OCR por líneas para digitalizar colecciones, aunque con la advertencia de que el CER de 0,4180 implica aproximadamente 4 errores cada 10 caracteres.
- Investigación en adaptación de dominio con datos escasos: sirve como referencia reproducible (semilla 44, 136 líneas, resultados publicados en `results.json`) para comparar estrategias de *fine-tuning* de lectores CTC sobre fondos preentrenados grandes como `exp39-ctc-human10bi-hhdgeom-llmgen-50k`.
- Análisis de impacto del preprocesado: la model card indica que la evaluación se hizo con imágenes *contrast-stretched*; un equipo puede medir la sensibilidad del modelo a distintas normalizaciones, binarizaciones y estirado de contraste para calibrar su pipeline.
- Generación de líneas candidatas para etiquetado asistido: usar las predicciones (`dev_predictions.tsv` publicado como parte del repo) como propuesta inicial para revisores humanos que reetiquetan colecciones pequeñas.
- Diagnóstico de errores en HTR: el `dev_predictions.tsv` y el registro de entrenamiento permiten analizar patrones de sustitución, inserción y borrado por página y por token.
- Evaluación comparativa de cabezas CTC frente a decodificadores autorregresivos (*LLMgen* del checkpoint origen): el modelo precedente sugiere que el proyecto explora la hibridación con decodificación basada en lenguajes, y este ajuste sirve para aislar el efecto de la adaptación con pocas muestras.
- Lín(e)a base negativa en pipelines de datos: por su CER alto, es adecuado para cuantificar la ganancia real de mejoras arquitectónicas o de preprocesado en la misma tarea.

## Benchmarks y rendimiento

Los únicos resultados que existen en la información disponible son los publicados por el autor en la model card, sobre 3 páginas de desarrollo (108 líneas), con imágenes estiradas en contraste y decodificación voraz:

| Conjunto | Líneas | Preprocesado | Decodificación | CER | WER |
|---|---|---:|---|---:|---:|
| Pinkas, páginas de desarrollo (3) | 108 | Estirado de contraste | Voraz | 0,4180 | 0,9077 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, IAM, Bentham, READ 2016, etc.) en la información disponible. No se reportan métricas de producción ni evaluciones con longitudes de haz (*beam search*), ni sobre conjuntos fuera de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,17 GB en FP16 (87,3 M parámetros x 2 bytes) y ~0,35 GB en FP32, más el coste activaciones de las imágenes. Aproximadamente 0,5 GB en FP16 en la práctica, incluyendo activaciones de un ViT de tamaño moderado.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 2060 6 GB, RTX 3060 12 GB, RTX 4090 24 GB) es más que suficiente; también profesionales como A10G, A100 40 GB y H100, aunque son sobredimensionadas.
- Cabe sobradamente en GPU consumer y en hardware integrado (CPU con 4-8 GB de RAM). El limitante real es el rendimiento del codificador visual, no la memoria.
- Opciones de despliegue: dado el formato `safetensors`, la carga habitual es mediante `transformers`/`timm`/PyTorch (según el código de entrenamiento del autor, no publicado en el repo). No hay ficheros GGUF publicados, por lo que `llama.cpp`, `Ollama` o `LM Studio` no funcionan sin una conversión previa; `vLLM` y `TGI` tampoco soportan por defecto modelos CTC de OCR visual.
- Latencia y throughput: no disponibles. Como referencia orientativa no documentada, un ViT de 87 M parámetros sobre líneas de imagen procesa decenas de imágenes por segundo en una RTX 4090 en FP16, pero es una estimación, no un dato del autor.
- Almacenamiento: 0,3 GB por copia del repositorio (incluye también `results.json`, `dev_predictions.tsv` y el registro de entrenamiento).

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Licencia | Disponibilidad | Resultados publicados |
|---|---|---:|---|---|---|
| `cyttic/exp42-ctc-b3-p0ft-k6p-seed44` | ViT+CTC para HTR histórico | 87,3 M | CC BY-NC-SA 4.0 | Hugging Face (0 descargas, 0 likes) | CER 0,4180 / WER 0,9077 en dev interno |
| `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` | Modelo base del que se parte (CTC + decodificación tipo LLMgen) | No disponible | No disponible en esta consulta | Hugging Face (referenciado por el autor) | No disponible |
| TrOCR (Microsoft, ViT+decodificador) | HTR impreso y manuscrito (variantes handwritten) | ~62 M (small) / ~334 M (base) | MIT (código) / licencias por modelo | Hugging Face | No disponible en esta consulta |
| Modelos Kraken / Calamari específicos | HTR por líneas clásicos | Decenas de millones | MIT / EUPL según proyecto | Repositorios independientes | No disponibles en esta consulta |

La comparación se limita a categorías porque no hay cifras públicas de alternativas en la información proporcionada. El punto de comparación más fiable es el propio checkpoint origen `exp39`, que presumiblemente tiene un CER distinto (el autor no lo publica en este repositorio).

## Limitaciones y advertencias

- Calidad muy baja en la evaluación publicada: CER de 0,4180 y WER de 0,9077 sobre 108 líneas de desarrollo indican que aproximadamente 4 de cada 10 caracteres salen erróneos y que más del 90 % de las líneas contienen al menos una palabra incorrecta. No es apta para transcripción automática en producción.
- Entrenamiento con datos escasos: solo 136 líneas reales de 6 páginas de adaptación. Es probable sobreajuste y una generalización muy limitada a nuevas páginas, manuscritos o escritores.
- Sensibilidad al preprocesado: la evaluación se hizo con imágenes estiradas en contraste; el comportamiento con imágenes en su resolución o contraste originales no está documentado.
- Decodificación voraz: los resultados no reflejan el efecto de *beam search*, diccionario o corrección posterior, que podrían cambiar la precisión de forma sustancial.
- Sesgo de dominio: el modelo está afinado para manuscritos históricos del Pinkas Dataset; su aplicación a otros dominios (formularios, cartas modernas, otras lenguas) no está evaluada y previsiblemente degradará el resultado.
- Idiomas: no hay declaración de idiomas soportados en el Hub ni en la model card. La escritura hebrea es probable por el dominio, pero no se detalla el vocabulario de salida.
- Licencia CC BY-NC-SA 4.0: **prohíbe el uso comercial**. Además impone atribución y *share-alike* sobre la obra derivada. Une restricción de atención si el modelo se usa como base para otro sistema.
- Riesgo de alucinación de caracteres y palabras: como cualquier OCR generativo, puede producir transcripciones plausibles pero inexistentes; no debe usarse en contextos legales o históricos sin revisión humana línea a línea.
- Trazabilidad del código de inferencia: el repositorio no publica código de entrenamiento ni de inferencia; el pipeline del Hub no está declarado, lo que complica la reproducción sin escribir un cargador propio.
- Reputación nula en el Hub (0 descargas y 0 likes a la fecha de consulta): no hay evidencia de uso público ni de validación comunitaria.
- Fecha de creación: el modelo fue subido el 2026-12-01 y actualizado el 2026-12-17; es un experimento temprano y es probable que evolucione o sea retirado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k6p-seed44
- Checkpoint origen (referenciado por el autor): https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
- Resultados y predicciones del run: `results.json`, `dev_predictions.tsv` y registro de entrenamiento incluidos en el repositorio del modelo.

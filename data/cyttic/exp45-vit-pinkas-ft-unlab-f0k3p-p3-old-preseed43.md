# cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-preseed43

## Resumen

`cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-preseed43` es un modelo de visión por ordenador especializado en reconocimiento de texto manuscrito histórico (lectura CTC), desarrollado por el usuario `cyttic` y publicado en Hugging Face. Se trata de un ajuste fino (*fine-tune*) de un modelo previo del mismo autor, `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43`, entrenado con semilla 42 sobre 108 líneas reales del dataset Pinkas y 3 páginas de adaptación.

El problema que aborda es la transcripción automática de manuscritos hebreos/rabínicos del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), un caso de uso de OCR histórico (*Handwritten Text Recognition*) con datos escasos y dominios muy específicos. El modelo se presenta como un lector ViT + CTC, con alrededor de 88,5 millones de parámetros de pesos, un tamaño de repositorio de 0,4 GB y licencia MIT.

Su relevancia es limitada y experimental: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, pensado para reproducir experimentos concretos (run `ft_unlab-f0k3p_P3_old_ps43_s42`) más que para uso productivo general. Los resultados publicados en la model card son modestos (CER 0,1733 y WER 0,5641 sobre 3 páginas de desarrollo), lo que refleja la dificultad del dominio y el reducido tamaño del conjunto de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT con decodificacion CTC (lector de texto manuscrito) |
| Parametros totales | 88.496.664 (pesos completos, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset Pinkas contiene manuscritos hebreos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector de texto manuscrito basado en Vision Transformer (ViT) con cabeza de decodificación CTC (*Connectionist Temporal Classification*), según la descripción de la model card ("vit CTC reader"). Se obtiene por ajuste fino del checkpoint `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43`, con semilla 42 y sobre 108 líneas reales del dataset Pinkas más 3 páginas de adaptación ("3 adapt page(s)").

El entrenamiento incluyó aumento de datos ("train-time augmentation: on", mediante `exp42_pinkas/pinkas_augment.py`) y una configuración de rotación "A1 rotation fold 0". Las páginas retenidas para validación fueron pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. No se reportan en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset más allá del Pinkas Dataset, ni sobre uso de RLHF/DPO (poco habitual en tareas CTC de OCR). El protocolo de evaluación de desarrollo ("dev pages, greedy") emplea 3 páginas y 108 líneas con contraste estirado.

## Capacidades

- Reconocimiento de texto manuscrito histórico (HTR) sobre páginas del dataset Pinkas, mediante decodificación CTC.
- Transcripción línea a línea (el modelo se entrenó con 108 líneas reales).
- Procesamiento de imágenes de manuscritos con páginas de adaptación específicas.
- Aumento de datos durante entrenamiento (rotaciones del fold 0) para robustez ante variaciones de escaneo.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, tool calling, agentes ni multimodalidad general más allá de imagen-a-texto en el dominio de manuscritos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de archivos históricos rabínicos: el modelo puede transcribir líneas de manuscritos del corpus Pinkas para proyectos de preservación documental, aprovechando que fue ajustado específicamente sobre ese dominio.
- Investigación en HTR con datos escasos: sirve como punto de partida reproducible (semilla 42, página de adaptación y configuración de rotación documentadas) para experimentos de *fine-tuning* con pocas muestras.
- Evaluación comparativa de lectores ViT+CTC: permite medir el efecto de ajustes concretos (por ejemplo, `unlab-f0k3p_P3_old`) manteniendo la arquitectura constante.
- Extracción de líneas para anotación asistida: las predicciones (`dev_predictions.tsv`) pueden usarse como preanotaciones para revisión humana en proyectos de transcripción.
- Validación de pipelines de OCR histórico: sirve para probar cadenas de preprocesado (como el estirado de contraste empleado en desarrollo) antes de desplegar modelos mayores.
- Reproducción académica: dado que la model card documenta las páginas de desarrollo y las métricas exactas (CER 0,1733, WER 0,5641), facilita la réplica de resultados en papers o tesis.
- Filtrado y control de calidad de lotes en digitalización: con CER cercano a 0,17 sobre el conjunto de desarrollo, puede emplearse como detector de líneas mal digitalizadas que requieran revisión manual.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al conjunto de desarrollo del propio autor (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1733 | Dev, 3 paginas, 108 lineas |
| WER | 0,5641 | Dev, 3 paginas, 108 lineas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco se ofrecen comparativas con otros modelos HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 88,5 millones de parámetros en precisión completa (fp32) el peso de los tensores rondaría los 350 MB, coherente con el tamaño de repositorio de 0,4 GB; en fp16 serían aproximadamente 177 MB. Son estimaciones derivadas de los metadatos, no datos publicados.
- GPU recomendadas: no disponibles. Por el tamaño del modelo, cabría en GPU de consumo como RTX 3060 o superiores, pero el autor no documenta requisitos.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño de 0,4 GB, aunque no hay datos oficiales.
- Opciones de despliegue: no disponibles. Al ser un checkpoint safetensors de un ViT+CTC, requeriría inferencia vía PyTorch/Transformers o un cargador propio; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos de la misma categoría. Como referencia estructural, podría compararse con otros lectores ViT+CTC de OCR histórico, pero no hay datos de rendimiento ni de disponibilidad de esos modelos en la información consultada.

| Modelo | Parametros | Contexto | CER/WER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-preseed43 | 88,5 M | no disponible | 0,1733 / 0,5641 | MIT | Hugging Face |
| Modelos HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre un corpus pequeño y muy específico (Pinkas), cabe esperar un rendimiento degradado fuera de ese dominio.
- Riesgo de alucinación: en un modelo CTC de OCR, el equivalente es producir transcripciones erróneas o caracteres inventados en manuscritos degradados; el WER de 0,5641 indica un riesgo alto de errores a nivel de palabra.
- Limitaciones de contexto o idioma: no hay información sobre cobertura lingüística; el modelo está especializado en manuscritos del dataset Pinkas, de temática hebrea/rabínica.
- Restricciones de licencia: MIT en el modelo, pero los datos originales del Pinkas Dataset están bajo CC-BY-4.0 (Zenodo 2019), lo que implica obligaciones de atribución si se redistribuyen derivados.
- Caveat para producción: se trata de un experimento con 0 descargas y 0 likes, evaluación sobre solo 3 páginas de desarrollo, y ajuste con 108 líneas reales. No es un modelo validado para uso productivo.
- El resultado de desarrollo usa contraste estirado y decodificación greedy; sin ese preprocesado el rendimiento puede ser inferior y no está documentado.
- No hay especificación de preprocesado de imágenes, resolución de entrada ni vocabulario; sin estos datos no se puede replicar la inferencia con fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-preseed43
- Modelo base del ajuste: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la información consultada.
- Archivos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, `train log`; URL individual de cada archivo no disponible.

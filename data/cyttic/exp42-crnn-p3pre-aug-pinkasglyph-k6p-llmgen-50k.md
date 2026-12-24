# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k

## Resumen
`exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k` es un modelo OCR de reconocimiento de texto manuscrito (lector CRNN con CTC) desarrollado por el usuario `cyttic` en el marco de su proyecto "Pinkas pilot". El modelo se ha entrenado desde cero (codigo semilla 42) sobre un conjunto sintético propio denominado `cyttic/heb-pinkasglyph-k6p-llmgen-50k`, y se ha evaluado contra 3 páginas de desarrollo de 108 líneas del *Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), obteniendo un CER de 0,3275 y un WER de 0,8448 en decodificación greedy.

No es un modelo de lenguaje generativo al uso: es un reconocedor de líneas de texto histórico hebreo con 5.329.926 parámetros y un único checkpoint de pesos en formato safetensors. Su relevancia es experimental y de nicho: documenta una línea de trabajo reproducible sobre OCR de manuscritos históricos con aumento de datos y generación sintética, y permite replicar o extender el pipeline con los artefactos publicados (`results.json`, `dev_predictions.tsv`, log de entrenamiento).

El modelo no declara pipeline ni idiomas en los metadatos del Hub, y no tiene descargas ni likes en el repositorio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no secuencia-contextual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no declarados en el Hub; el dataset de referencia es manuscrito hebreo (*Pinkas Dataset*) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura CRNN, es decir, una torre convolucional 2D que extrae rasgos de la imagen de la línea de texto, seguida de una etapa recurrente que modela la secuencia y una cabeza de salida con pérdida CTC, lo que permite alinear imagen y transcripción sin segmentación a nivel de carácter. El checkpoint corresponde a la ejecución `crnn_p3pre_aug_k6` del experimento `exp42`, denominada "p3pre", con entrenamiento "from scratch" y semilla 42.

El entrenamiento utiliza el conjunto sintético `cyttic/heb-pinkasglyph-k6p-llmgen-50k` (50.000 ejemplos según el nombre del dataset) con aumento de datos activado en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. La evaluación de desarrollo se realiza sobre 3 páginas, 108 líneas, con "contrast-stretched" (realce de contraste) y decodificación greedy. No se han publicado detalles del número total de tokens ni de la composición del dataset en la información disponible, ni si se aplicó RLHF o DPO (no aplica a un modelo CTC).

## Capacidades
- Reconocimiento de texto manuscrito (OCR) a nivel de línea en imágenes preprocesadas con realce de contraste y decodificación CTC greedy.
- Transcripción de líneas del corpus histórico *Pinkas* (manuscrito hebreo), con CER de 0,3275 y WER de 0,8448 en el split de desarrollo.
- Capacidad de trabajar con datos sintéticos generados (`hebpinkasglyph-k6p-llmgen-50k`) además de páginas reales del dataset de referencia.
- Entrenamiento reproducible: semilla 42, código de aumento de datos referenciado en la model card.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modos de "thinking".
- No se declaran capacidades multilingües en el Hub.

## Casos de uso
- Transcripción de manuscritos históricos hebreos: el modelo procesa líneas de la página y devuelve una secuencia de caracteres mediante CTC; encaja en proyectos de digitalización de archivos *Pinkas* con preprocesado de contraste.
- Investigación en OCR histórico con datos sintéticos: el checkpoint permite reproducir el experimento `exp42` con la semilla 42 y el dataset sintético publicado, y comparar CER/WER frente a líneas base.
- Generación de datos sintéticos para otras tareas: el dataset `heb-pinkasglyph-k6p-llmgen-50k` puede usarse como fuente para preentrenar o ajustar reconocedores de líneas en dominios similares.
- Validación de pipelines de aumento de datos: el caso documenta el efecto de `pinkas_augment.py` sobre el rendimiento, sirviendo como referencia para elegir políticas de augmentation en OCR.
- Prototipos académicos de reconocimiento de escritura con presupuesto de cómputo reducido: con 5,3 M de parámetros y pesos safetensors, el modelo puede ejecutarse en CPU o en GPU de gama baja para experimentación offline.
- Auditoría de calidad de transcripción: `dev_predictions.tsv` y `results.json` permiten inspeccionar errores por línea y ajustar el umbral de aceptación de un sistema de digitalización humano-en-el-bucle.

## Benchmarks y rendimiento
| Conjunto | Métrica | Valor |
|---|---|---|
| Dev Pinkas (3 páginas, 108 líneas, contrast-stretched, greedy) | CER | 0,3275 |
| Dev Pinkas (3 páginas, 108 líneas, contrast-stretched, greedy) | WER | 0,8448 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo OCR y no de un LLM.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información; con 5,3 M de parámetros, el checkpoint cabe con holgura en cualquier GPU consumer (estimación cualitativa, no confirmada en datos del autor).
- GPU recomendadas: no disponibles; por tamaño, ejecutable en RTX 4090, así como en GPUs de gama media o en CPU para inferencia por lotes de líneas.
- Opciones de despliegue: no se documentan en la model card; al usar safetensors, requiere cargador propio del código de inferencia del autor (no se enlaza en la información disponible).
- Latencia y throughput estimados: no disponibles.
- No se han publicado requisitos de memoria, batch óptimo ni configuración de despliegue (vLLM, llama.cpp, Ollama, TGI no aplican a un CRNN CTC).

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k` | 5.329.926 | no disponible | CC-BY-NC-SA-4.0 | Hub, 0 descargas | CER 0,3275 / WER 0,8448 en dev Pinkas |
| Kraken (OCR histórico) | no disponible | no disponible | MIT (según proyecto) | Código abierto | No hay resultados comparables en la información |
| Recogedores OCR sobre *Pinkas Dataset* | no disponible | no disponible | según autores | Dataset Zenodo CC-BY-4.0 | Requiere consultar el dataset para bases comparativas |

No se dispone de comparativas cuantitativas con modelos similares en la información proporcionada.

## Limitaciones y advertencias
- Licencia CC-BY-NC-SA-4.0: prohíbe uso comercial y exige compartir las obras derivadas con la misma licencia.
- El dataset de referencia *Pinkas Dataset* está bajo CC-BY-4.0 y su uso debe atribuirse a Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).
- El CER de 0,3275 y el WER de 0,8448 son altos; el modelo no es apto para producción sin revisión humana.
- La evaluación se limita a 3 páginas y 108 líneas de desarrollo: el rendimiento en otras colecciones o dominios no está validado.
- Sin datos de cuantización, idiomas declarados, pipeline ni requisitos de hardware en los metadatos del Hub.
- Riesgo de sobreajuste al dominio sintético del dataset de entrenamiento y a la transformación de contraste usada en la evaluación.
- Cero descargas y cero likes: no hay evidencia externa de uso ni validación independiente.
- No hay información sobre sesgos; al tratarse de un modelo de OCR, los sesgos se manifiestan principalmente como errores de transcripción en grafías poco representadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k6p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible el enlace directo en la información; referencia `Zenodo 2019, CC-BY-4.0`
- Repositorio de código del autor: no disponible en la información (se cita `exp42_pinkas/pinkas_augment.py`)

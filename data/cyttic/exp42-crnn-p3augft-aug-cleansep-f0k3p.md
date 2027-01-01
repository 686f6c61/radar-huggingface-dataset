# cyttic/exp42-crnn-p3augft-aug-cleansep-f0k3p

## Resumen

`exp42-crnn-p3augft-aug-cleansep-f0k3p` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/HTR) basado en una red convolucional recurrente (CRNN) con cabeza CTC, desarrollado por el autor de Hugging Face `cyttic` dentro de la serie experimental "Pinkas pilot (exp42)". El modelo está especializado en la lectura de líneas de texto manuscrito del corpus Pinkas, un conjunto de manuscritos históricos en hebreo, y se ha afinado (*finetune*) a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k` con la semilla 42.

La relevancia de este modelo es acotada y experimental: se trata de un ajuste fino sobre 108 líneas reales de 3 páginas del corpus Pinkas, con aumento de datos activado en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`, A1 rotation fold 0). Su interés principal es como pieza de una investigación en curso sobre lectura automática de manuscritos históricos, no como modelo de propósito general.

El modelo se distribuye en formato `safetensors` con licencia MIT y ocupa un tamaño de repositorio de 0.0 GB según los metadatos del Hub. No se dispone de información sobre arquitectura detallada, número de parámetros activos, contexto ni idiomas soportados más allá de lo inferible del corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del corpus Pinkas, en hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una CRNN con decodificación CTC, una arquitectura habitual para reconocimiento de texto en imagen: capas convolucionales para extraer características visuales de la línea de texto, seguidas de capas recurrentes y una cabeza CTC que produce la secuencia de caracteres sin necesidad de segmentación previa. El modelo es un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k`, con semilla 42 y el run identificado como `sep_f0_ft_s42`.

El entrenamiento se realizó sobre 108 líneas reales de 3 páginas del corpus Pinkas, con aumento de datos activado (`pinkas_augment.py`, rotación A1 fold 0). Las páginas de validación retenidas (*held-out*) son: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se han publicado detalles sobre composición completa del dataset, número de tokens de entrenamiento ni uso de RLHF/DPO (no aplica en un modelo CTC).

## Capacidades

- Reconocimiento de texto manuscrito en imagen (HTR) a nivel de línea, con salida de secuencia decodificada por CTC.
- Decodificación greedy de las predicciones (según la model card).
- Especialización en manuscritos del corpus Pinkas (texto histórico en hebreo).
- Aumento de datos integrado en el pipeline de entrenamiento (rotación A1 fold 0).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión general o capacidades multilingües.
- No se dispone de información sobre modo de razonamiento (*thinking*) ni otras capacidades especiales.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo puede transcribir líneas manuscritas de páginas retenidas o nuevas del mismo corpus, aprovechando su entrenamiento específico sobre 108 líneas reales.
- Evaluación comparativa de pipelines HTR: sirve como referencia experimental para medir el efecto del aumento de datos y del ajuste fino sobre un checkpoint base (`exp42-crnn-p3pre-...`).
- Investigación en reconocimiento de escritura histórica: útil para estudiar el impacto de la rotación A1 fold 0 en la robustez del reconocimiento.
- Integración en un pipeline de transcripción por líneas: combinado con un detector de líneas, puede procesar páginas completas de forma secuencial.
- Generación de predicciones de desarrollo (`dev_predictions.tsv`) para depuración y análisis de errores CER/WER.
- Reproducción de experimentos: al incluir el log de entrenamiento y `results.json`, permite reproducir y auditar el run `sep_f0_ft_s42`.

## Benchmarks y rendimiento

Métricas publicadas en la model card sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0.1277 |
| WER | 0.4202 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no son aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,33 M de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, aunque no se han publicado cifras exactas.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería suficiente.
- Cabe en consumer GPU: sí, por el reducido número de parámetros.
- Opciones de despliegue: no disponible; el formato `safetensors` sugiere carga con PyTorch, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna de la misma serie experimental, el checkpoint base `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k` es el punto de partida del ajuste fino, pero no se han publicado métricas comparativas entre ambos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-cleansep-f0k3p | 5.329.926 | no disponible | CER 0.1277 / WER 0.4202 (dev) | MIT | Hugging Face |
| exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros modelos HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre un conjunto muy reducido (108 líneas de 3 páginas), por lo que la generalización a otras páginas o manuscritos es dudosa.
- El WER de 0.4202 en desarrollo indica una tasa de error elevada a nivel de palabra, pese al CER de 0.1277.
- Riesgo de sobreajuste a las páginas y al estilo de escritura del corpus Pinkas.
- No se dispone de información sobre sesgos; al tratarse de manuscritos históricos, puede reflejar particularidades lingüísticas y ortográficas del corpus.
- No se documenta el comportamiento fuera del dominio (otros idiomas, escritura impresa, otras colecciones).
- Licencia MIT: permite uso comercial, pero el corpus de origen (Pinkas Dataset, Zenodo 2019) está bajo CC-BY-4.0, por lo que deben respetarse las condiciones de atribución de los datos.
- No se han publicado detalles de arquitectura, cuantización ni despliegue, lo que dificulta su integración en producción sin trabajo adicional.
- El modelo no incluye pipeline declarado en el Hub, por lo que la inferencia debe implementarse manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleansep-f0k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible (enlace no incluido en la información proporcionada)

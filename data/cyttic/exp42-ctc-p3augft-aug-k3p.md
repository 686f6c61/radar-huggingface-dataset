# cyttic/exp42-ctc-p3augft-aug-k3p

## Resumen

`cyttic/exp42-ctc-p3augft-aug-k3p` es un modelo de reconocimiento de texto manuscrito (OCR de línea completa) desarrollado por el autor `cyttic` dentro del proyecto experimental "Pinkas" (exp42). Se trata de un lector CTC basado en Vision Transformer (ViT) afinado desde el checkpoint previo `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k` con la semilla 42, entrenado sobre 83 líneas reales del dataset Pinkas (manuscritos históricos en hebreo) con aumento de datos activado.

El modelo resuelve la transcripción automática de líneas manuscritas históricas mediante una cabeza Connectionist Temporal Classification (CTC) sobre representaciones visuales de un ViT, lo que permite alinear secuencias de caracteres sin segmentación previa. Con 87,28 millones de parámetros y un repositorio de 0,3 GB, es un modelo compacto orientado a investigación en reconocimiento de escritura histórica más que a producción general.

Su relevancia es acotada pero específica: es un punto de control intermedio documentado de una línea de experimentos sobre el corpus Pinkas, con métricas publicadas en el conjunto de desarrollo (CER 0,2635, WER 0,7362 en 3 páginas y 108 líneas con estirado de contraste y decodificación greedy), lo que permite reproducir y comparar ablaciones de aumento de datos y ajuste fino. No hay pipeline declarado ni idiomas documentados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC (lector de líneas manuscritas) |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32/fp16 sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible en metadatos; el corpus de entrenamiento (Pinkas) es manuscrito histórico en hebreo |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de lector CTC: un backbone Vision Transformer procesa la imagen de una línea de texto manuscrito y una cabeza lineal proyecta las características en un vocabulario de glifos, entrenada con pérdida CTC para alinear la secuencia de salida sin segmentación explícita. El checkpoint procede de un ajuste fino (`vit_p3augft_aug_k3_s42`) sobre `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, con semilla 42 y 83 líneas reales de 3 páginas de adaptación del corpus Pinkas.

El entrenamiento emplea aumento de datos en tiempo de entrenamiento implementado en `exp42_pinkas/pinkas_augment.py`. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos históricos. No se documenta en la model card el número total de tokens, la composición completa del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo CTC de OCR). El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) a nivel de línea sobre manuscritos históricos, con salida de secuencia de glifos.
- Decodificación CTC greedy (documentada en la evaluación de desarrollo).
- Robustez parcial ante variaciones de contraste: la evaluación de desarrollo se realizó con estirado de contraste sobre las páginas.
- Aumento de datos durante el entrenamiento (transformaciones de imagen definidas en `pinkas_augment.py`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión más allá del OCR de línea, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles en los metadatos; el dominio de entrenamiento es manuscrito hebreo histórico del corpus Pinkas.

## Casos de uso

- Transcripción asistida de manuscritos históricos: digitalización de libros de actas y registros comunitarios (pinkasim) línea a línea, usando el modelo como primer paso de un pipeline de OCR con revisión humana posterior.
- Investigación en reconocimiento de escritura histórica: reproducción de la ablación de aumento de datos comparando este checkpoint con el modelo base `exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k` y con otros runs de la serie exp42.
- Generación de datos etiquetados sintéticos o semi-supervisados: uso de las predicciones CTC como pseudoetiquetas para preentrenar modelos de lenguaje o correctores ortográficos sobre texto histórico.
- Indexación y búsqueda en archivos: conversión de páginas escaneadas a texto plano para permitir búsqueda por palabras clave en colecciones documentales.
- Evaluación comparativa de backbones ViT para OCR: el modelo sirve como referencia compacta (87,28 M de parámetros) para medir el efecto del ajuste fino con pocas líneas (83 líneas reales de 3 páginas).
- Prototipado académico de lectores CTC: base para experimentar con decodificación (greedy frente a beam search o corrección con modelo de lenguaje) sin necesidad de gran presupuesto de cómputo.
- Extracción de líneas en proyectos de humanidades digitales: integración en herramientas de anotación para prellenar transcripciones que luego validan paleógrafos.

## Benchmarks y rendimiento

| Conjunto | Paginas | Lineas | Decodificacion | CER | WER |
|---|---|---|---|---|---|
| Dev Pinkas (contraste estirado) | 3 | 108 | Greedy | 0,2635 | 0,7362 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos (87,28 M de parámetros), más activaciones de imagen; en fp16 alrededor de 0,18 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; modelos como RTX 3060, RTX 4090, A100 o H100 son suficientes y el modelo no aprovechará el exceso de cómputo.
- Cabe en GPU consumer: sí, en práctica totalidad de GPU consumer y también en CPU para volúmenes moderados.
- Opciones de despliegue: no hay pipeline declarado en el Hub; al ser un ViT con safetensors, requiere cargar los pesos con PyTorch o con un runtime compatible con ViT (por ejemplo, ONNX Runtime si se exporta). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a modelos CTC de OCR.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-p3augft-aug-k3p | 87,28 M | no disponible | CER 0,2635 / WER 0,7362 (dev Pinkas, 108 líneas) | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas |
| cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | referenciado como checkpoint base en la model card |
| Kraken / TrOCR y otros lectores OCR históricos | no disponible | no disponible | no disponible | no disponible | no se dispone de datos comparativos en la información proporcionada |

No se dispone de datos verificados de modelos alternativos en la informacion proporcionada; la única comparación documentada es con el checkpoint base del que deriva este modelo, y sus métricas no aparecen en la model card.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia; no es apta para productos comerciales.
- El modelo se ha afinado con solo 83 líneas reales de 3 páginas: riesgo alto de sobreajuste y de degradación fuera del dominio del corpus Pinkas.
- Las métricas publicadas (CER 0,2635, WER 0,7362) son altas para OCR en producción y corresponden a un conjunto de desarrollo muy pequeño (108 líneas), por lo que su fiabilidad estadística es limitada.
- La evaluación se realizó con estirado de contraste y decodificación greedy; el rendimiento fuera de esas condiciones no está caracterizado.
- No hay pipeline declarado ni idiomas documentados en el Hub, lo que dificulta su integración automatizada en pipelines estándar.
- El corpus Pinkas es manuscrito histórico en hebreo; no hay evidencia de generalización a otros idiomas, alfabetos o tipos de documento.
- Riesgo de alucinación a nivel de glifos: un modelo CTC puede producir secuencias plausibles pero incorrectas, especialmente en trazos degradados.
- Sesgos: no documentados explícitamente, pero heredados del corpus de origen (manuscritos históricos de una comunidad concreta).
- El repositorio tiene 0 descargas y 0 likes, y su pipeline no está definido: es un artefacto experimental sin validación comunitaria.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue ligero sin trabajo adicional de exportación.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3augft-aug-k3p
- Checkpoint base referenciado: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible
- Papel y repositorios adicionales: no disponibles en la informacion proporcionada

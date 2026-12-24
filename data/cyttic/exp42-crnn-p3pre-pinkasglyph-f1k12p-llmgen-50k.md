# cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el contexto del proyecto Pinkas pilot (experimento 42, ejecución `crnn_f1k12p_p3pre`). No es un modelo de lenguaje generativo pese a su nombre: el sufijo `llmgen` hace referencia al conjunto de datos sintéticos de entrenamiento (`cyttic/heb-pinkasglyph-f1k12p-llmgen-50k`), generado con un LLM.

El modelo se ha entrenado desde cero (pretrain from scratch, semilla 42) sobre glifos hebreos sintéticos, con el objetivo de leer líneas de texto manuscrito del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). Con 5.329.926 parámetros, es un modelo compacto orientado a la transcripción de líneas de manuscritos históricos en hebreo.

Su relevancia radica en que aborda un dominio muy específico (manuscritos hebreos de libros de registro comunitarios) con un modelo ligero y reproducible, aunque sus métricas actuales en el conjunto de desarrollo (CER 0.5189, WER 0.9956) indican que se trata de un experimento piloto y no de un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre glifos hebreos sinteticos) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC (Connectionist Temporal Classification), un esquema clásico para reconocimiento de texto en imágenes que combina capas convolucionales para extraer características visuales, capas recurrentes para modelar la secuencia y una cabeza CTC para alinear la salida con la transcripción sin necesidad de segmentación por carácter. El modelo se entrenó desde cero con semilla 42 sobre el conjunto sintético `cyttic/heb-pinkasglyph-f1k12p-llmgen-50k`, con aumento de datos desactivado en tiempo de entrenamiento (train-time augmentation: off).

El entrenamiento emplea una partición de validación rotacional (A1 rotation fold 1) con páginas reservadas del dataset Pinkas: Page 130_2, Page 115_1, Page 121_2, Page 130_1, Page 107_1 y Page 122_1. No se dispone de información sobre el número total de tokens o muestras de entrenamiento, la composición detallada del dataset sintético ni si se aplicaron técnicas de ajuste posteriores (RLHF, DPO u otras), que en cualquier caso no son habituales en modelos de OCR.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imágenes, orientado a glifos hebreos.
- Decodificación CTC greedy sobre secuencias de caracteres.
- Entrenamiento específico sobre el dataset Pinkas (libros de registro comunitarios hebreos).
- No dispone de capacidades de generación de texto, razonamiento, código o matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento se limita a glifos hebreos sintéticos.
- No incluye modo de pensamiento (thinking), visión general ni audio.

## Casos de uso

- Digitalización de libros de registro comunitarios hebreos (Pinkas): el modelo puede transcribir líneas manuscritas de páginas escaneadas del dataset Pinkas, aunque con las métricas actuales (CER 0.5189) requiere revisión humana posterior.
- Investigación en OCR de manuscritos históricos: sirve como línea base reproducible (semilla 42, partición documentada) para comparar arquitecturas CRNN frente a modelos transformer en escritura hebrea.
- Generación de datos sintéticos para aumento de datasets: el modelo y su pipeline asociado (`heb-pinkasglyph-f1k12p-llmgen-50k`) pueden emplearse para estudiar cómo el entrenamiento con glifos generados por LLM afecta al rendimiento en manuscritos reales.
- Evaluación de robustez a particiones rotacionales: la partición A1 fold 1 permite medir la generalización del modelo a páginas no vistas y detectar sobreajuste.
- Prototipado de pipelines de transcripción en entornos con recursos limitados: con 5,3 millones de parámetros, el modelo cabe en CPU y GPU de gama baja, lo que facilita experimentos rápidos.
- Análisis de errores en OCR hebreo: los archivos `dev_predictions.tsv` y `results.json` permiten estudiar patrones de confusión entre caracteres y guiar mejoras en el conjunto sintético.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.5189 | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) |
| WER | 0.9956 | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (5,3 millones de parámetros, aproximadamente 21 MB en fp32 y 11 MB en fp16), más el coste de activaciones de la CRNN, que depende de la resolución de las líneas de entrada.
- GPU recomendadas: cualquier GPU consumer es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: no se documentan en la model card; al ser un modelo CRNN con pesos safetensors, requeriría un script de inferencia propio o un framework de OCR compatible. No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k | 5.329.926 | no disponible | CER 0.5189 / WER 0.9956 en dev | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| Modelos OCR CRNN clasicos (p. ej. CRNN original de Shi et al.) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos OCR basados en transformer para manuscritos (p. ej. TrOCR) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa fiable con alternativas concretas; los modelos citados se incluyen solo como referencia de categoría.

## Limitaciones y advertencias

- Métricas de desarrollo muy bajas: CER de 0.5189 y WER de 0.9956 indican que la transcripción es mayoritariamente incorrecta a nivel de palabra; no es apto para producción sin mejoras sustanciales.
- Sesgo de dominio: entrenado exclusivamente sobre glifos hebreos sintéticos del conjunto `heb-pinkasglyph-f1k12p-llmgen-50k`, por lo que no se espera buen rendimiento en otros alfabetos, idiomas o estilos de escritura.
- Riesgo de sobreajuste al conjunto sintético: el entrenamiento desde cero con datos generados por LLM puede no transferir bien a manuscritos reales del dataset Pinkas.
- Restricción de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Evaluación limitada: solo se reportan métricas en 3 páginas de desarrollo (108 líneas), lo que reduce la fiabilidad estadística de los resultados.
- Sin información sobre cuantización, idiomas soportados ni pipeline de inferencia en los metadatos del Hub.
- El nombre del modelo puede inducir a confusión: no es un modelo de lenguaje generativo pese al sufijo `llmgen`.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k
- Dataset sintético de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-f1k12p-llmgen-50k (referenciado en la model card)
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.

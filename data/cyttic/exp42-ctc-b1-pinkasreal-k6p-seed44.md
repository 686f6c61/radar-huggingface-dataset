# cyttic/exp42-ctc-b1-pinkasreal-k6p-seed44

## Resumen

exp42-ctc-b1-pinkasreal-k6p-seed44 es un modelo de reconocimiento óptico de escritura manuscrita histórica desarrollado por cyttic, un grupo de investigación que trabaja con el dataset Pinkas. Se trata de un lector CTC (Connectionist Temporal Classification) basado en arquitectura Vision Transformer (ViT) entrenado desde cero sobre 136 líneas reales del corpus Pinkas, un conjunto de manuscritos hebreos históricos digitalizados y anotados por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019). El modelo tiene 87,3 millones de parámetros y se distribuye en formato safetensors bajo licencia MIT.

El modelo resuelve el problema de transcripción automática de texto manuscrito en documentos históricos, un dominio donde los OCR convencionales fallan por la variabilidad caligráfica, la degradación del soporte y la ausencia de separación clara entre líneas. La aproximación CTC permite alinear secuencias de imagen con secuencias de caracteres sin necesidad de segmentación explícita a nivel de carácter, lo que simplifica el preprocesado y hace el modelo robusto ante variaciones de espaciado.

Es relevante ahora porque los resultados publicados en su propia model card son preliminares y modestos (CER 0,5408 y WER 0,9899 sobre 3 páginas de desarrollo con 108 líneas), lo que lo sitúa como un experimento piloto dentro de la serie exp42. No obstante, su interés radica en la combinación de ViT con CTC para manuscritos históricos y en la liberación abierta de pesos, predicciones de desarrollo y log de entrenamiento, lo que facilita la reproducibilidad y la comparación con futuros runs de la misma línea de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un Vision Transformer como extractor de características visuales seguido de una cabeza de clasificación CTC para la transcripción de secuencias. La elección de CTC elimina la necesidad de etiquetado a nivel de carácter y permite entrenar directamente con pares imagen-línea y transcripción completa. El entrenamiento se realizó desde cero (finetune from scratch) sobre 136 líneas reales del corpus Pinkas, distribuidas en 6 páginas adaptadas, con semilla 44. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de las líneas Pinkas, ni si se aplicaron técnicas de aumento de datos, RLHF o DPO.

El run se identifica como `b1_k6_s44` dentro del experimento exp42, y la model card indica que las páginas de desarrollo fueron contrast-stretched antes de la inferencia greedy. Esta decisión de preprocesado sugiere que el modelo es sensible al contraste y que el pipeline de inferencia incluye normalización explícita de la imagen. No se documentan innovaciones adicionales como decodificación especulativa, atención lineal o mecanismos híbridos SSM.

## Capacidades

- Reconocimiento óptico de escritura manuscrita histórica sobre imágenes de líneas de texto del corpus Pinkas.
- Transcripción a nivel de línea completa mediante decodificación CTC greedy.
- Alineación implícita entre secuencias visuales y secuencias de caracteres sin segmentación previa.
- Entrenamiento y evaluación reproducibles gracias a la publicación de `results.json`, `dev_predictions.tsv` y el log de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; el dominio de entrenamiento es el hebreo histórico del corpus Pinkas.
- No se documentan modos especiales como thinking mode, visión general, audio o vídeo.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo puede transcribir líneas completas de documentos del corpus Pinkas, lo que permite generar índices de búsqueda sobre archivos que hasta ahora solo existían como imágenes. Es adecuado porque su cabeza CTC está diseñada para secuencias de caracteres sin segmentación y su entrenamiento se realizó sobre el mismo dominio.
- Investigación en paleografía computacional: sirve como línea base reproducible para comparar futuros runs de la serie exp42, ya que publica predicciones de desarrollo y log de entrenamiento que permiten analizar errores por carácter y por línea.
- Evaluación de pipelines de preprocesado: al requerir contrast-stretching en las páginas de desarrollo, el modelo puede usarse para medir el impacto de distintas normalizaciones de imagen sobre la tasa de error, comparando CER y WER con y sin preprocesado.
- Prototipado de lectores CTC para otros corpus históricos: la combinación ViT + CTC es transferible a otros conjuntos de manuscritos con anotación a nivel de línea, sirviendo como plantilla de arquitectura y de pipeline de evaluación.
- Docencia y formación en visión por computador: el modelo, con 87,3 M de parámetros y 0,3 GB de pesos, es lo bastante pequeño para ejecutarse en entornos docentes y para ilustrar el funcionamiento de CTC sobre secuencias visuales.
- Auditoría de calidad de transcripciones: las predicciones publicadas en `dev_predictions.tsv` permiten a terceros calcular métricas propias y detectar patrones de error sistemáticos antes de desplegar el modelo en un pipeline de digitalización a mayor escala.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contrast-stretched, greedy) | CER | 0,5408 |
| Dev (3 páginas, 108 líneas, contrast-stretched, greedy) | WER | 0,9899 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87,3 M de parámetros en safetensors, repo de 0,3 GB); no se dispone de datos de cuantización.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en modelos como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de visión con cabeza CTC, requeriría un wrapper de inferencia específico (por ejemplo, PyTorch con `transformers` o código propio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k6p-seed44 | 87,3 M | no disponible | CER 0,5408 / WER 0,9899 (dev) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (lectores CTC para manuscritos históricos) en la documentación proporcionada.

## Limitaciones y advertencias

- Los resultados publicados son preliminares: CER 0,5408 y WER 0,9899 sobre solo 108 líneas de desarrollo indican un rendimiento bajo para producción.
- El entrenamiento se realizó con únicamente 136 líneas reales, lo que limita la generalización a otras manos, épocas o estilos caligráficos.
- El modelo es sensible al preprocesado: las páginas de desarrollo se contrast-stretched, por lo que imágenes sin normalización pueden degradar aún más las métricas.
- No se documentan sesgos conocidos, pero el corpus Pinkas tiene una distribución específica de escritura hebrea histórica que puede no representar otros dominios.
- Riesgo de alucinación: en modelos CTC la salida está restringida al vocabulario de caracteres aprendido, pero la decodificación greedy puede producir secuencias plausibles incorrectas en zonas de baja calidad visual.
- Limitaciones de idioma: no se documenta soporte multilingüe; el uso fuera del hebreo histórico del corpus Pinkas no está validado.
- La licencia MIT permite uso comercial, pero la procedencia de los datos de entrenamiento (Pinkas Dataset, CC-BY-4.0) debe respetarse en cualquier redistribución.
- No se documentan requisitos de atribución adicionales ni restricciones de uso más allá de la licencia MIT del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k6p-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible en la información proporcionada (referenciado en la model card sin URL directa)

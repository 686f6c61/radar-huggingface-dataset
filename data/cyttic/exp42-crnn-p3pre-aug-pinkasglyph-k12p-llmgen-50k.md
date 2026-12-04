# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k

## Resumen

`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) de escritura manuscrita histórica, concretamente un lector CTC basado en una red neuronal convolucional recurrente (CRNN). Lo desarrolla el autor `cyttic` en el marco de su proyecto experimental "Pinkas pilot" (experimento número 42, ejecución `crnn_p3pre_aug_k12`) y se publica bajo licencia MIT. No es un modelo de lenguaje: pese a que el identificador contiene el sufijo `llmgen`, este hace referencia al conjunto de datos sintético de preentrenamiento, no a la arquitectura del modelo.

El modelo resuelve la transcripción de líneas de texto manuscrito en documentos históricos del tipo *pinkas* (registros comunitarios judíos), un dominio con escritura cursiva, variabilidad de escribano y degradación documental. Se ha entrenado desde cero sobre un conjunto sintético de glifos generados (`cyttic/heb-pinkasglyph-k12p-llmgen-50k`) y se ha validado sobre tres páginas del corpus real *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).

Con 5.329.926 parámetros totales, es un modelo muy compacto, pensado para entrenamiento e inferencia en recursos modestos. Su relevancia es acotada: se trata de un artefacto de investigación con métricas de validación todavía altas (CER 0,2797; WER 0,7959), útil como referencia reproducible de un pipeline CRNN+CTC con aumento de datos sobre datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: manuscrito histórico tipo pinkas, presumiblemente hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC (*Connectionist Temporal Classification*), el esquema clásico para reconocimiento de texto en imágenes sin segmentación explícita a nivel de carácter. El pipeline combina capas convolucionales para extraer rasgos visuales de la línea de texto con capas recurrentes que modelan la secuencia, y una cabecera CTC que alinea la salida con la transcripción. El identificador `k12p` sugiere un vocabulario o alfabeto de 12 caracteres/clases, aunque este dato no se detalla en la model card.

El entrenamiento parte de cero (*pretrain from scratch*) con semilla 42 sobre el conjunto sintético `cyttic/heb-pinkasglyph-k12p-llmgen-50k`, que actúa como preentrenamiento. Se aplica aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py` del autor. No se especifican en la información disponible el número de tokens, la composición detallada del dataset, ni si hubo ajuste fino supervisado, RLHF o DPO (ninguno de estos últimos es habitual ni aplicable a un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de documentos históricos (transcripción a nivel de línea).
- Decodificación greedy CTC sobre imágenes de entrada.
- Preprocesamiento previsto: las páginas de validación se procesaron con estiramiento de contraste (*contrast-stretched*) antes de la inferencia.
- Entrenado específicamente sobre glifos sintéticos de estilo pinkas; la transferencia a otros dominios de escritura no está documentada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües documentadas.
- Sin modo de razonamiento (*thinking*), visión general, audio ni generación de texto libre.

## Casos de uso

- Transcripción asistida de registros comunitarios históricos: el modelo puede procesar líneas recortadas de páginas de pinkas y generar una transcripción preliminar que un paleógrafo revise y corrija, reduciendo el esfuerzo manual de tecleo.
- Digitalización masiva de archivos con revisión humana en el bucle: dado su tamaño reducido (5,3 M de parámetros), puede desplegarse en CPU o GPU de gama baja para preanotar grandes volúmenes de líneas antes de la corrección experta.
- Generación de datos de entrenamiento aumentados: sus predicciones sobre páginas reales pueden servir como pseudoetiquetas para ampliar corpus de entrenamiento de modelos de OCR más grandes.
- Prototipado e investigación en OCR histórico: sirve como línea base reproducible (semilla 42, configuración documentada) para comparar técnicas de aumento de datos o estrategias de preentrenamiento sintético.
- Evaluación de pipelines de preprocesamiento: al estar validado con estiramiento de contraste, permite medir el impacto de distintas normalizaciones de imagen sobre la tasa de error de carácter.
- Despliegue en entornos con restricciones de recursos: su licencia MIT y su huella mínima permiten integrarlo en herramientas de escritorio o servicios ligeros de transcripción sin dependencias de infraestructura pesada.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| CER | 0,2797 | 3 paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy) |
| WER | 0,7959 | 3 paginas de desarrollo (108 lineas, contraste estirado, decodificacion greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, los pesos en precisión completa ocupan aproximadamente 21 MB (5.329.926 × 4 bytes), por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes, una RTX 3060 o superior es más que suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM efectiva; también en CPU.
- Opciones de despliegue: al ser un modelo CRNN+CTC y no un transformer de lenguaje, no es compatible con vLLM, TGI ni llama.cpp. Requiere cargar los pesos safetensors con el código del autor (PyTorch) y ejecutar el pipeline de inferencia correspondiente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, los pipelines CRNN+CTC clásicos para OCR histórico (por ejemplo, los basados en arquitecturas tipo CRNN originales de Shi et al.) comparten el mismo planteamiento, pero no se han facilitado parámetros, contexto, rendimiento ni licencia de alternativas concretas para establecer una comparación numérica fiable. Por tanto: no disponible.

## Limitaciones y advertencias

- Métricas de validación débiles: CER de 0,2797 y WER de 0,7959 sobre solo 3 páginas y 108 líneas indican que la transcripción aún requiere corrección humana sustancial; el WER cercano a 0,8 refleja un rendimiento pobre a nivel de palabra.
- Validación muy limitada: la evaluación se apoya en un conjunto de desarrollo minúsculo, por lo que las métricas tienen alta varianza y no garantizan generalización.
- Dependencia del preprocesamiento: los resultados reportados se obtuvieron con estiramiento de contraste; sin ese paso, el rendimiento puede degradarse.
- Sesgo de dominio: entrenado sobre glifos sintéticos de estilo pinkas; su comportamiento sobre otros escribanos, épocas o tipos documentales no está documentado.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas, especialmente en zonas degradadas o con escritura ambigua.
- Idiomas soportados no declarados: aunque el dominio sugiere hebreo, la model card no lo confirma explícitamente.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene verificar la licencia del corpus de validación (Pinkas Dataset, CC-BY-4.0) si se redistribuyen datos derivados.
- Artefacto de investigación: sin descargas ni likes, sin pipeline declarado y con documentación mínima; no está pensado como producto listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k
- Conjunto de datos sintético de preentrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k12p-llmgen-50k
- The Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se ha proporcionado la URL directa en la información disponible.

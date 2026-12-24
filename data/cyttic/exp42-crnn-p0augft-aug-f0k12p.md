# cyttic/exp42-crnn-p0augft-aug-f0k12p

## Resumen

`exp42-crnn-p0augft-aug-f0k12p` es un modelo de reconocimiento de texto manuscrito (HWR) basado en una arquitectura CRNN (red convolucional recurrente) con cabecera CTC, desarrollado por `cyttic` como parte de los experimentos «exp42» sobre el dataset Pinkas. El modelo realiza la transcripción línea a línea de manuscritos históricos en escritura hebrea, resolviendo el problema del reconocimiento de texto en documentos patrimoniales digitalizados.

Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, entrenado con semilla 42 sobre 428 líneas reales del dataset Pinkas procedente de 12 páginas de adaptación, con aumento de datos activado (rotación A1, fold 0) y páginas retenidas como validación. El modelo tiene 5.329.926 parámetros totales según los metadatos del Hub.

Su relevancia es acotada: es un modelo de nicho para OCR/HWR histórico en hebreo, con licencia no comercial (CC BY-NC-SA 4.0) y resultados de evaluación en desarrollo de CER 0,1089 y WER 0,3744 medidos sobre 3 páginas (108 líneas) con estiramiento de contraste y decodificación greedy. No es un modelo de lenguaje generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos en hebreo del dataset Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN: un extractor de características convolucional seguido de una capa recurrente que modela la secuencia temporal producida por las convoluciones y una cabecera de Connectionist Temporal Classification (CTC) para alinear la secuencia de salida sin segmentación previa. El checkpoint se obtiene por ajuste fino del modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 42.

Los datos de entrenamiento consisten en 428 líneas reales del dataset Pinkas, distribuidas en 12 páginas de adaptación. Durante el entrenamiento se aplicó aumento de datos mediante `exp42_pinkas/pinkas_augment.py`, con la configuración de rotación A1 y fold 0. Las páginas retenidas para validación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se indica en la información disponible si hubo etapas de RLHF, DPO u otras fases de alineación; en un modelo CRNN-CTC de reconocimiento no serían de aplicación.

## Capacidades

- Reconocimiento de texto manuscrito (HWR) línea a línea en escritura hebrea del corpus Pinkas.
- Transcripción con alineación CTC, lo que permite procesar líneas sin segmentación previa de caracteres.
- Clasificación de secuencias de ancho variable producidas por el extractor convolucional.
- Robustez parcial frente a rotaciones gracias al aumento de datos (rotación A1, fold 0).
- Procesamiento de imágenes con estiramiento de contraste (configuración usada en la evaluación de desarrollo).
- No dispone de capacidades de generación de texto libre, razonamiento, tool calling, agentes ni multimodalidad general.
- Soporte multilingüe: no disponible; el entrenamiento se limita al corpus Pinkas.

## Casos de uso

- Digitalización de manuscritos históricos en hebreo: el modelo transcribe líneas de documentos del corpus Pinkas directamente desde imágenes, lo que permite indexar y buscar contenido en archivos patrimoniales. Es adecuado porque está entrenado específicamente sobre esta distribución de escritura.
- Proyectos de humanidades digitales: integración en pipelines de transcripción asistida para investigadores que necesitan texto plano de documentos históricos, usando el modelo como fase inicial refinada manualmente después.
- Investigación en OCR histórico: como línea base reproducible (seed 42, páginas retenidas documentadas) para comparar técnicas de aumento de datos o arquitecturas CRNN frente a otros métodos.
- Preprocesado de corpus para modelos de lenguaje histórico: generar transcripciones preliminares que alimenten búsqueda semántica o análisis estilométrico de textos históricos.
- Evaluación de robustez a rotación: el aumento de datos con rotación A1 permite estudiar la resistencia del modelo a inclinaciones del texto en documentos escaneados, útil como caso de estudio metodológico.
- Prototipado académico de reconocimiento de escritura: por su tamaño reducido (5,3 M de parámetros), puede ejecutarse en CPU para experimentos docentes o de validación de hipótesis sin infraestructura de GPU.

## Benchmarks y rendimiento

Resultados evaluados en el conjunto de desarrollo indicado en la model card (3 páginas, 108 líneas, estiramiento de contraste, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1089 |
| WER (Word Error Rate) | 0,3744 |
| Conjunto de evaluacion | 3 paginas de desarrollo, 108 lineas |

No se han publicado resultados de benchmarks comparativos adicionales en la información disponible (no hay MMLU, HumanEval, GSM8K; son benchmarks de lenguaje y no aplican a un CRNN-CTC de OCR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,33 M de parámetros en safetensors (formato float estándar, presumiblemente fp32), el modelo ocupa aproximadamente 21 MB en memoria, por lo que cabe holgadamente en cualquier GPU o incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (por ejemplo GTX/RTX de gama media o baja) es suficiente; también A100, H100, etc., aunque no son necesarias dada la escala.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs actuales y en CPU.
- Opciones de despliegue: no disponible en la información proporcionada; al ser un checkpoint safetensors de arquitectura CRNN personalizada, requeriría cargarlo con el código del autor o una implementación equivalente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible en la información proporcionada. No se conocen modelos comparables en la documentación facilitada (podrían ser otros CRNN-CTC entrenados sobre el dataset Pinkas, pero no hay datos para comparar).

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: uso no comercial, con obligación de atribución y de compartir obra derivada bajo la misma licencia; no apto para productos comerciales sin permiso expreso.
- Especialización estrecha: entrenado sobre 428 líneas de 12 páginas del corpus Pinkas; el rendimiento fuera de esa distribución de escritura no está caracterizado.
- WER de 0,3744 en desarrollo: el error por palabra es elevado; el modelo transcribe correctamente aproximadamente dos de cada tres palabras en las páginas de evaluación, con CER 0,1089. No es necesario ser igual, pero hay que documentarlo.
- Riesgo de alucinación: como todo modelo CTC, la salida está restringida al vocabulario de caracteres aprendido, pero puede producir transcripciones plausibles incorrectas en zonas ilegibles o con ruido.
- Sin datos de cobertura idiomática: no disponible; el rol del hebreo se deduce de la descripción del corpus Pinkas, no de metadatos explícitos.
- Resultados de evaluación con estiramiento de contraste y decodificación greedy: no se garantiza el mismo comportamiento con otras condiciones de imagen o decodificadores.
- Estado del repositorio: tamaño de repo 0.0 GB y 0 descargas en el momento de la información, lo que sugiere que los artefactos pueden no estar publicados en su totalidad o el modelo es reciente.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f0k12p
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)

# cyttic/exp42-crnn-p3ft-k12p

## Resumen

`exp42-crnn-p3ft-k12p` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/OCR) basado en una red convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` como parte del proyecto experimental «Pinkas pilot (exp42)», ejecución `crnn_p3ft_k12_s42`. Está especializado en la lectura de líneas de texto manuscrito procedentes del corpus Pinkas (documentos históricos hebreos anotados).

El modelo se obtiene mediante ajuste fino (*finetune*) a partir del checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k`, entrenado a su vez con datos generados sintéticamente. En esta fase de ajuste se emplearon 326 líneas reales del corpus Pinkas distribuidas en 12 páginas de adaptación, con semilla 42. Sobre las tres páginas de desarrollo (108 líneas, contraste estirado y decodificación greedy) se reporta un CER de 0,1675 y un WER de 0,5264.

Es relevante porque documenta un flujo completo de adaptación de dominio para HTR (Handwritten Text Recognition) sobre manuscritos históricos: preentrenamiento con glifos sintéticos, ajuste fino con un conjunto reducido de líneas reales y publicación de los pesos junto con las predicciones de desarrollo y el registro de entrenamiento, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN clásica para reconocimiento de texto en imagen: una pila de capas convolucionales extrae características visuales de la línea de texto, una capa recurrente modela la secuencia temporal de las características y una salida CTC permite alinear la secuencia de caracteres predicha con la imagen sin segmentación previa. Con ~5,3 millones de parámetros, es un modelo de tamaño reducido, adecuado para inferencia en CPUs o GPUs modestas.

El entrenamiento parte de `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k`, un checkpoint entrenado previamente con glifos sintéticos de Pinkas generados por un modelo de lenguaje. El ajuste fino `crnn_p3ft_k12_s42` utilizó 326 líneas reales del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0) correspondientes a 12 páginas de adaptación, con semilla 42. La evaluación de desarrollo se realizó sobre 3 páginas (108 líneas) aplicando estirado de contraste y decodificación greedy, lo que arroja CER 0,1675 y WER 0,5264. No se dispone de información sobre optimizador, número de épocas, tasa de aprendizaje ni técnicas de regularización.

## Capacidades

- Reconocimiento de texto manuscrito (HTR/OCR) sobre líneas de documentos históricos del corpus Pinkas.
- Decodificación CTC a secuencia de caracteres con alineación automática.
- Adaptación específica a documentos de escritura hebrea histórica.
- Inferencia sobre imágenes de línea preprocesadas con contraste estirado, que es la condición reportada en la evaluación.
- No dispone de generación de texto abierto, razonamiento, tool calling, soporte de agentes ni capacidades multimodales más allá del reconocimiento de imagen a texto.
- No se documentan capacidades multilingües; el autor no declara idiomas soportados en la model card.

## Casos de uso

- Digitalización de archivos históricos con textos en hebreo: el modelo puede transcribir líneas manuscritas de libros de actas (*Pinkas*) comunales, y su ajuste específico al dominio lo hace adecuado frente a OCR genérico en este tipo de fuentes.
- Proyectos de investigación en humanidades digitales: sirve como base reproducible (pesos, predicciones de desarrollo y log de entrenamiento publicados) para experimentos de HTR sobre manuscritos con datos etiquetados muy escasos.
- Punto de partida para ajuste fino adicional: al tener solo 5,3 millones de parámetros y partir de un preentrenamiento con glifos sintéticos, puede adaptarse con pocas líneas reales a nuevas colecciones de manuscritos.
- Validación de pipelines de preprocesado: permite medir de forma cuantitativa (CER/WER) cómo afectan variantes de realce de contraste, binarización o recorte a la precisión de lectura.
- Transcripción asistida de pequeños lotes en entornos con recursos limitados: el tamaño reducido del modelo posibilita ejecutarlo en CPU o GPU consumer para pruebas de concepto y validación manual posterior.
- Generación de pseudoetiquetas para conjuntos documentales nuevos: las transcripciones del modelo, filtradas por confianza, pueden emplearse como datos de partida en un ciclo iterativo de entrenamiento.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | CER | 0,1675 |
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | WER | 0,5264 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de reconocimiento de texto en imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño (~5,3 millones de parámetros, aproximadamente 21 MB de pesos); las activaciones de las capas convolucionales sobre imágenes de línea son el factor dominante y dependen de la resolución de entrada, no disponible.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; no es necesario hardware de centro de datos como A100 u H100.
- Cabe en GPU consumer: sí, en cualquier tarjeta con soporte CUDA (por ejemplo, GTX 1060 o superiores); también es viable en CPU.
- Opciones de despliegue: al estar en formato `safetensors`, requiere cargar los pesos con código Python (PyTorch u otro framework compatible); no se ha publicado integración con vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un CRNN de OCR.
- Latencia y throughput estimados: no disponible; no se especifican tiempos de inferencia en la información proporcionada.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks comparables en la información proporcionada. Como referencia estructural, el propio checkpoint base `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k` es el antecesor directo y punto de comparación natural del ajuste fino, pero no se han publicado sus métricas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-k12p | 5,3 M | no disponible | CER 0,1675 / WER 0,5264 (dev) | cc-by-nc-sa-4.0 | Hugging Face |
| exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR de manuscritos hebreos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restricción de licencia: `cc-by-nc-sa-4.0` prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia; no es apta para productos comerciales sin autorización.
- Tamaño del conjunto de evaluación muy reducido: 3 páginas y 108 líneas de desarrollo, por lo que las métricas tienen alta varianza y no garantizan generalización.
- WER elevado (0,5264): un número considerable de palabras se reconoce con errores, lo que limita su uso directo en transcripción sin revisión humana.
- Dependencia del preprocesado: la evaluación se hizo con contraste estirado y decodificación greedy; el rendimiento puede degradarse con otras condiciones de imagen.
- Dominio muy restringido: entrenado específicamente sobre el Pinkas Dataset; se desconoce su comportamiento en otras escrituras, idiomas o documentos.
- Sesgos conocidos: no disponible; el autor no documenta análisis de sesgos.
- Riesgo de alucinación: en OCR, el riesgo se manifiesta como sustituciones o inserciones de caracteres plausibles; requiere verificación humana en contextos críticos.
- Idiomas soportados no declarados en la model card; no debe asumirse cobertura multilingüe.
- Metadatos limitados: el repositorio declara un tamaño de 0,0 GB y no lista pipeline, lo que puede indicar que la integración con la API de Hugging Face no está configurada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/ (referencia citada en la model card; no se incluye URL completa en la información disponible)

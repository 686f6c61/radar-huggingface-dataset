# cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k

## Resumen

`exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito, no un modelo de lenguaje generativo pese a las siglas "llmgen" en su nombre. Lo publica el usuario `cyttic` y se enmarca en un experimento piloto denominado "Pinkas pilot (exp42)", concretamente la ejecución `crnn_p0pre`. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC entrenada desde cero sobre un conjunto sintético de escritura hebrea.

El modelo resuelve el problema de transcripción de texto manuscrito en documentos históricos hebreos, en concreto sobre el corpus Pinkas (registros comunitarios judíos digitalizados). Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea de visión por computador secuencial: recibe una imagen de línea de texto y produce una secuencia de caracteres.

Su relevancia es limitada y experimental: registra 0 descargas y 0 likes, y sus propios resultados en el conjunto de desarrollo son muy pobres (CER 0,8632 y WER 1,0000 sobre 3 páginas y 108 líneas). Debe interpretarse como un artefacto de investigación en fase temprana, no como una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR, no procesa texto de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (escritura manuscrita historica), segun el dataset de entrenamiento |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabecera CTC, un diseno clasico para reconocimiento de texto en imagen: una pila convolucional extrae rasgos visuales de la imagen de entrada, una capa recurrente modela la secuencia temporal de esos rasgos y la capa CTC permite alinear secuencias de longitud variable sin segmentacion previa a nivel de caracter. El nombre de la ejecucion (`p0pre`) indica preentrenamiento desde cero (from scratch) sobre el conjunto sintetico `cyttic/heb-human10bi-hhdgeom-llmgen-50k`, con semilla 42.

El entrenamiento se realizo exclusivamente sobre datos sinteticos de escritura hebrea generados con un pipeline denominado "llmgen" y con geometria "hhdgeom". No se dispone de informacion sobre el numero de tokens o muestras, la composicion exacta del dataset ni si hubo etapas de ajuste fino, RLHF o DPO (no aplicables en un modelo OCR). El repositorio incluye el log de entrenamiento, `results.json` y `dev_predictions.tsv`, pero sus contenidos no estan disponibles en la informacion proporcionada.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de linea, en escritura hebrea, mediante decodificacion CTC voraz (greedy).
- Transcripcion de documentos historicos del corpus Pinkas.
- Entrenamiento y evaluacion sobre datos sinteticos de escritura hebrea.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo de texto ni tiene capacidades multilingues mas alla del hebreo del dataset.
- No dispone de modo de razonamiento (thinking), vision general, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion en OCR de manuscritos hebreos: sirve como punto de partida reproducible (semilla 42, pipeline documentado) para experimentar con arquitecturas CRNN-CTC sobre el corpus Pinkas.
- Generacion de datos sinteticos de escritura: el conjunto `heb-human10bi-hhdgeom-llmgen-50k` puede reutilizarse para entrenar o aumentar otros modelos OCR de hebreo.
- Reproduccion de experimentos academicos: al incluir log de entrenamiento, `results.json` y predicciones de desarrollo, permite auditar y replicar el flujo completo.
- Linea base (baseline) de comparacion: sus metricas de desarrollo (CER 0,8632) sirven como referencia inferior frente a la que medir mejoras en futuros experimentos.
- Docencia sobre pipelines OCR: util para ilustrar el funcionamiento de CRNN + CTC en un caso real con datos historicos.
- Prototipado de digitalizacion de archivos comunitarios judios: solo en entornos de investigacion y con revision humana obligatoria, dado su bajo rendimiento.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del conjunto de desarrollo reportados por el autor: 3 paginas, 108 lineas, con estiramiento de contraste y decodificacion greedy.

| Metrica | Valor |
|---|---|
| CER (dev, 3 paginas / 108 lineas) | 0,8632 |
| WER (dev, 3 paginas / 108 lineas) | 1,0000 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parametros, el modelo ocupa del orden de decenas de MB en precision completa (estimacion a partir del recuento de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un CRNN-CTC personalizado, probablemente requiere cargar los pesos con el codigo del autor; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no disponibles para esta arquitectura).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0pre (este modelo) | 5,3 M | OCR manuscrito hebreo | no aplica | MIT | Hugging Face |
| Alternativas OCR especializadas en hebreo historico | no disponible | OCR manuscrito | no aplica | no disponible | no disponible |
| Modelos OCR genericos (p. ej. TrOCR, Kraken) | no disponible en la informacion | OCR impreso/manuscrito | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Rendimiento muy bajo: CER de 0,8632 y WER de 1,0000 en desarrollo implican que la practica totalidad de las palabras se transcriben mal; no es utilizable en produccion.
- Evaluacion sobre solo 3 paginas y 108 lineas: muestra demasiado pequena para extraer conclusiones fiables.
- Entrenado solo con datos sinteticos: probable brecha de dominio respecto a manuscritos reales del corpus Pinkas.
- Idiomas: limitado al hebreo del dataset sintetico; no se documentan otros idiomas.
- Riesgo de alucinacion: como modelo CTC, puede emitir secuencias de caracteres plausibles pero incorrectas, especialmente con entradas fuera de dominio.
- Sesgos: no documentados; al derivarse de un generador sintetico, heredaria los sesgos de ese pipeline de generacion.
- Licencia MIT: permite uso comercial, pero el bajo rendimiento hace inviable ese escenario sin un reentrenamiento profundo.
- El corpus Pinkas subyacente (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019) esta bajo CC-BY-4.0, por lo que debe respetarse la atribucion si se reutilizan los datos.
- El nombre del modelo incluye "llmgen", lo que puede inducir a error: no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset sintetico: https://huggingface.co/datasets/cyttic/heb-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; URL exacta no disponible)

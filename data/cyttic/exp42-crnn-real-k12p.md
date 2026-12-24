# cyttic/exp42-crnn-real-k12p

## Resumen

exp42-crnn-real-k12p es un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para reconocimiento de texto manuscrito en líneas de manuscritos históricos, desarrollado por el autor cyttic dentro de una serie experimental denominada "Pinkas pilot (exp42)". El modelo se ha entrenado desde cero (fine-tuning from scratch) sobre 326 líneas reales del corpus Pinkas, correspondientes a 12 páginas adaptadas, y se evaluó sobre un conjunto de desarrollo de 3 páginas (108 líneas) con contraste extendido usando decodificación greedy.

El modelo resuelve el problema de reconocimiento de líneas de texto manuscrito (line-level HTR) en documentos históricos del corpus Pinkas, un dataset de la comunidad judía publicado en Zenodo en 2019. Con 5.329.926 parámetros, es un modelo compacto orientado a experimentación académica más que a despliegue en producción. Su relevancia actual es limitada: se trata de un checkpoint experimental con 0 descargas y 0 likes en el Hub, con métricas de desarrollo modestas (CER 0,2044 y WER 0,5967), lo que lo sitúa como una referencia de línea base en lugar de una herramienta lista para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de texto en líneas: una etapa convolucional que extrae características visuales de la imagen de la línea, seguida de una etapa recurrente que modela la secuencia y una cabecera CTC (Connectionist Temporal Classification) que permite alinear secuencia de caracteres sin segmentación explícita carácter a carácter. El modelo se entrenó desde cero ("finetune from scratch", según la model card) con semilla 42 en la ejecución `crnn_real_k12_s42`, sin indicación de inicialización desde otro checkpoint.

Los datos de entrenamiento son 326 líneas reales del corpus Pinkas, extraídas de 12 páginas adaptadas. La evaluación de desarrollo se realizó sobre 3 páginas (108 líneas) con contraste extendido y decodificación greedy, obteniendo CER 0,2044 y WER 0,5967. No se documenta el número de tokens de entrenamiento, la composición detallada del dataset, ni el uso de RLHF, DPO u otras técnicas de alineación; tampoco se mencionan innovaciones arquitectónicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) mediante transcripción de imágenes de líneas a secuencias de caracteres.
- Salida de transcripción sin segmentación explícita de caracteres gracias a la alineación CTC.
- Entrenamiento específico sobre el dominio del corpus Pinkas (manuscritos históricos en escritura hebrea/cursiva, según la naturaleza del dataset).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, function calling, agentes, razonamiento multi-paso ni modo "thinking" (etiquetas think).
- No se documenta soporte multilingüe explícito; los idiomas no están declarados en los metadatos.

## Casos de uso

- Línea base experimental para HTR: sirve como punto de comparación reproducible (CER/WER con decodificación greedy) en investigaciones sobre reconocimiento de manuscritos históricos, gracias a la semilla fija y a la documentación del run.
- Transcripción de líneas del corpus Pinkas en proyectos de digitalización archivística: el modelo puede aplicarse a líneas segmentadas de páginas del corpus para obtener transcripciones preliminares, con la advertencia de que la tasa de error es alta (WER cercano al 60 %).
- Estudio de adaptación de dominio con pocos datos: el entrenamiento con 326 líneas de 12 páginas permite analizar cuánto rendimiento se obtiene con datasets muy reducidos en un CRNN+CTC.
- Evaluación de preprocesado de imagen: la mención a páginas con "contrast-stretched" permite estudiar el impacto del realce de contraste en el CER de un modelo CRNN.
- Benchmark de pipelines de OCR histórico: integrable como componente de línea en un pipeline mayor (detección de líneas + CRNN + postprocesado lingüístico) para medir el cuello de bote estructural.
- Docencia y formación en OCR/HTR: modelo pequeño (5,3 M de parámetros) adecuado para explicar el funcionamiento de CTC y CRNN en clase sin requisitos de hardware elevados.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de desarrollo del propio modelo:

| Conjunto | Lineas | Decodificacion | CER | WER |
|---|---|---|---|---|
| Dev (3 paginas, contraste extendido) | 108 | Greedy | 0,2044 | 0,5967 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (5,3 M de parámetros); en la práctica dominada por el tamaño de los mapas de activación de la imagen de entrada.
- GPU recomendadas: no se documentan; cualquier GPU con al menos 1-2 GB de VRAM es suficiente, incluidas GPU integradas o CPU.
- Cabe en cualquier GPU de consumo (RTX 3050, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: no se documentan; el checkpoint está en safetensors y requiere el código de inferencia del autor (no incluido en el Hub). No hay indicación de soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de arquitectura).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada; el modelo no declara métricas comparativas frente a otros CRNN, TrOCR, Kraken u otros sistemas HTR. No disponible.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas. No apto para productos comerciales sin permiso adicional.
- Tasa de error elevada: WER 0,5967 y CER 0,2044 en desarrollo implican transcripciones poco fiables para uso final sin revisión humana.
- Evaluación muy limitada: solo 3 páginas (108 líneas) de desarrollo, lo que hace que las métricas tengan alta varianza y no sean extrapolables a otros dominios o manuscritos.
- Modelo experimental: ejecución de una serie piloto ("exp42"), con 0 descargas y 0 likes, sin pipeline declarado, lo que indica ausencia de validación por terceros.
- Idiomas no declarados: no es posible asegurar el conjunto de lenguas o alfabetos soportados fuera del corpus de entrenamiento.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: al ser un modelo CTC de transcripción, los errores se manifiestan como sustituciones, inserciones y omisiones de caracteres; en un contexto de archivo histórico esto puede alterar nombres y fechas.
- Dependencia de preprocesado: el rendimiento reportado corresponde a páginas con contraste extendido; no se documenta el comportamiento con imágenes sin ese tratamiento.
- Reproducibilidad condicionada: no se incluye el código de entrenamiento ni de inferencia en la información del Hub; el tamaño del repositorio figura como 0.0 GB pese a existir `model.safetensors`, lo que conviene verificar.
- Dataset fuente: el corpus Pinkas se publica bajo CC-BY-4.0 (Zenodo 2019), pero la licencia del modelo derivado es NC-SA; revisar implicaciones si se reutiliza en contextos comerciales.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso; no debe utilizarse fuera de la tarea de transcripción de líneas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k12p
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se proporciona URL directa en la información disponible.
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.

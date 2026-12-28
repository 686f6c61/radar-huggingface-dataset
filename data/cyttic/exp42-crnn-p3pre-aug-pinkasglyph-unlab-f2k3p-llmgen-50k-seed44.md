# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed44

## Resumen

El modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed44` es un lector CRNN (red neuronal recurrente convolucional) entrenado con CTC para el reconocimiento de texto manuscrito en documentos del dataset Pinkas (manuscritos históricos judeo-alemanes). Lo publica el usuario cyttic como parte de su serie experimental `exp42` (piloto «Pinkas»), en la ejecución `letters_f2_pre_s44`, con preentrenamiento desde cero y semilla 44.

Pese a que la ficha en el Hub incluye etiquetas propias de un modelo de lenguaje, el contenido técnico de la model card describe claramente un sistema OCR/HTR, no un LLM: se entrena con el conjunto sintético `cyttic/heb-pinkasglyph-unlab-f2k3p-llmgen-50k` y se evalúa en líneas manuscritas del corpus Pinkas. Con 5.329.926 parámetros, ocupa un tamaño de repositorio de 0,0 GB (pesos compactos en safetensors) y su relevancia radica en documentar una línea de investigación sobre reconocimiento de escritura histórica con aumento de datos activado en preentrenamiento.

Debe tenerse en cuenta que la información disponible es escasa: no hay pipeline definido, no constan idiomas declarados ni benchmarks formales aparte de las métricas de desarrollo publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con capa CTC (reconocedor de líneas de texto) |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo OCR, no de lenguaje; procesa líneas de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre el corpus Pinkas de manuscritos judeo-alemanes) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un lector CRNN con salida CTC, diseñado para transcribir líneas manuscritas a secuencias de caracteres. El entrenamiento se realizó desde cero («pretrain from scratch») con semilla 44 sobre el conjunto sintético `cyttic/heb-pinkasglyph-unlab-f2k3p-llmgen-50k`. La model card indica que se activó aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`, con un pliegue de rotación A1 («rotation fold 2») y un conjunto de páginas reservadas del corpus Pinkas (`Page 112_2`, `127_2`, `131_1`, `116_2`, `105_2`, `113_1`).

No se detalla en la información disponible la composición interna de la red (número de capas convolucionales, dimensión de las capas recurrentes, algoritmo de decodificación) ni si se aplicó ajuste fino con optimización por preferencias (RLHF/DPO), algo que no resultaría esperable en un modelo OCR. La model card menciona decodificación voraz («greedy») en la evaluación de desarrollo.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen procedentes del corpus Pinkas.
- Decodificación CTC con estrategia voraz en la evaluación reportada.
- Aumento de datos durante el entrenamiento (rotación y otras transformaciones del módulo de augmentación).
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible (no se declaran idiomas en el Hub; el dominio es el corpus Pinkas).
- No consta modo «thinking» ni capacidades de visión general más allá del reconocimiento de texto.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo recibe recortes de líneas y produce transcripciones, útil en proyectos de humanidades digitales que procesan fondos con ese formato.
- Prototipado de pipelines HTR (handwritten text recognition) con CER/WER medibles: permite comparar configuraciones de augmentación y preentrenamiento dentro de la serie exp42.
- Evaluación reproducible de semillas: al estar fijada la semilla 44 y los pliegues de rotación, sirve como referencia controlada frente a otras ejecuciones del mismo autor.
- Construcción de datasets supervisados: las transcripciones generadas pueden usarse para preanotar páginas y acelerar la revisión humana, dado el CER de 0,2589 reportado en desarrollo.
- Investigación sobre reconocimiento de escritura judeo-alemana poco representada: el modelo está entrenado en un dominio específico con datos sintéticos complementarios.
- Análisis de robustez ante aumento de datos: el conjunto de páginas reservadas (112_2, 127_2, 131_1, 116_2, 105_2, 113_1) permite medir el impacto de la augmentación en condiciones controladas.

## Benchmarks y rendimiento

| Métrica | Valor | Condición |
|---|---|---|
| CER | 0,2589 | Conjunto de desarrollo (3 páginas, 108 líneas, «contrast-stretched», decodificación voraz) |
| WER | 0,7569 | Mismas condiciones |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de desarrollo autoinformadas por el autor. No hay comparación con modelos externos en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; con 5,33 millones de parámetros los pesos en safetensors ocupan una fracción muy pequeña de memoria, pero no se especifica el tamaño de las entradas de imagen ni el batch.
- GPU recomendadas: no disponibles.
- Cabida en GPU de consumo: previsiblemente sí por tamaño de parámetros, aunque no está verificado en la información disponible.
- Opciones de despliegue: no disponibles (la model card no menciona vLLM, llama.cpp, Ollama, TGI ni runtime concreto; el repo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y un registro de entrenamiento).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. La model card no cita líneas base alternativas, y el campo de pipeline del Hub aparece como no disponible, por lo que no es posible construir una comparativa fiable con otros reconocedores CRNN/CTC para el corpus Pinkas.

## Limitaciones y advertencias

- Sesgos: no documentados; al entrenarse sobre un corpus histórico específico (Pinkas, Zenodo 2019, CC-BY-4.0), el comportamiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación: propio de modelos CTC, puede producir inserciones o sustituciones de caracteres; el WER de 0,7569 en desarrollo sugiere una tasa de error elevada en transcripción a nivel de palabra.
- Limitaciones de contexto o idioma: no se declaran idiomas en el Hub y no se especifica el límite de longitud de línea procesable.
- Licencia: MIT para los pesos del repositorio; los datos fuente (Pinkas Dataset) tienen licencia CC-BY-4.0, por lo que su reutilización requiere atribución.
- Caveats para producción: las métricas son autoinformadas sobre 3 páginas y 108 líneas con preprocesado «contrast-stretched» y decodificación voraz; no hay validación independiente. El modelo no declara pipeline ni formato de entrada de inferencia.
- La etiqueta del Hub y el nombre del repositorio pueden sugerir un modelo de lenguaje, pero el contenido técnico corresponde a un reconocedor OCR; conviene no tratarlo como un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed44
- Conjunto sintético citado: `cyttic/heb-pinkasglyph-unlab-f2k3p-llmgen-50k` (referencia en la model card; sin URL directa disponible)
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona enlace directo en la información disponible
- Módulo de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` (sin URL disponible)

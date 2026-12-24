# cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k

## Resumen

`exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` es un modelo de reconocimiento óptico de caracteres manuscritos hebreos (OCR/HWR) desarrollado por el usuario `cyttic` en el marco de un proyecto piloto denominado "Pinkas (exp42)". Se trata de un lector CRNN (red convolucional recurrente) con decodificación CTC, entrenado desde cero (sin inicialización previa) con semilla 42 sobre un conjunto sintético de 50.000 muestras generado por el propio autor (`cyttic/heb-human10bi-hhdgeom-llmgen-50k`), complementado con aumento de datos a tiempo de entrenamiento.

Con 5.329.926 parámetros, el modelo ocupa un nicho muy específico: la transcripción de páginas manuscritas hebreas del corpus Pinkas, no la generación de texto. Su relevancia actual es limitada y experimental: se publica como artefacto reproducible de un experimento (run `crnn_p0pre_aug`) con resultados de desarrollo documentados (CER 0,6607 y WER 0,9937 sobre 3 páginas y 108 líneas), lo que indica un rendimiento todavía muy bajo y un estado claramente preliminar.

La model card es mínima y no documenta arquitectura detallada, datos de entrenamiento ni capacidades más allá de lo inferible del nombre del repositorio y del README. Todos los datos no confirmados se marcan como "no disponible" en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC; detalles internos no disponibles |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision secuencial, no LLM con ventana de contexto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible; orientado a hebreo manuscrito segun la model card |
| Licencia | CC BY-NC-SA 4.0 (uso no comercial, con atribucion y share-alike) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como un "CRNN CTC reader": una red convolucional que extrae características visuales de la línea o página de imagen y una capa recurrente que modela la secuencia, seguida de decodificación CTC para alinear las predicciones de caracteres sin segmentación explícita. El nombre del experimento (`crnn_p0pre_aug`) indica preentrenamiento desde cero (`p0pre`), sin pesos iniciales heredados, con semilla 42. No se publican detalles de número de capas, dimensiones de canales, tipo de celda recurrente (LSTM o GRU) ni función de pérdida auxiliar; todo ello se considera no disponible.

El entrenamiento combina un conjunto sintético de 50.000 muestras (`heb-human10bi-hhdgeom-llmgen-50k`, presumiblemente generado con un LLM y composición geométrica de texto hebreo bidi) con aumento de datos a tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`. La evaluación en desarrollo se realizó sobre 3 páginas (108 líneas) del corpus Pinkas con contraste estirado y decodificación greedy. No hay información sobre número de épocas, tokens o imágenes vistas, hiperparámetros, RLHF/DPO ni procedimiento de validación cruzada; todos estos aspectos figuran como no disponibles.

## Capacidades

- Reconocimiento de texto manuscrito hebreo (OCR/HWR) a nivel de línea o página mediante decodificación CTC.
- Lectura de imágenes con contraste estirado; la model card menciona explícitamente preprocesado de contraste durante la evaluación de desarrollo.
- Generación de transcripciones secuenciales alineadas por CTC (salida de caracteres, no texto libre).
- No soporta tool calling, function calling ni agentes: es un modelo de visión-discriminativo, no un LLM generativo.
- No hay capacidades multilingües documentadas; el conjunto de entrenamiento es específico de escritura hebrea.
- No se documenta modo de razonamiento, visión general ni audio.

## Casos de uso

- Procesamiento de archivos históricos: transcripción de páginas de libros de registro hebreos (como el corpus Pinkas) para proyectos de digitalización patrimonial, siempre que se acepte un nivel de error alto y se aplique una etapa de corrección manual o diccionario.
- Etiquetado asistido de líneas manuscritas: generación automática de transcripciones candidatas para revisión humana en flujos de anotación de corpus, reduciendo el tecleo manual línea a línea.
- Investigación en HWR de alfabetos de bajo recurso: línea base reproducible (semilla 42, script de aumento, dataset sintético publicado) para comparar técnicas de aumento de datos y arquitecturas CRNN en escritura hebrea.
- Generación de datos sintéticos y evaluación: reproducción del pipeline de 50.000 muestras sintéticas con composición bidi para entrenar o validar otros lectores OCR hebreos.
- Prototipos de OCR para documentos con contraste bajo: el modelo fue evaluado con contraste estirado, por lo que puede servir como referencia en pipelines de preprocesado que normalizan imágenes deterioradas.
- Filtrar o priorizar páginas en digitalizaciones masivas: usar el CER/WER del modelo como señal aproximada de calidad para decidir qué páginas requieren revisión humana frente a las que pueden procesarse con menos supervisión.

## Benchmarks y rendimiento

La model card proporciona únicamente métricas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Conjunto | CER | WER |
|---|---|---|
| Dev páginas (3 páginas, 108 líneas) | 0,6607 | 0,9937 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas frente a modelos OCR de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 M parámetros y pesos safetensors, la huella de memoria es de decenas de MB, muy inferior a 1 GB en FP32.
- GPU recomendadas: no disponible; el tamaño implica que cualquier GPU consumer (incluso integradas o CPU) puede ejecutar la inferencia, aunque no se publican tiempos.
- Cabe en cualquier GPU consumer por tamaño; sin embargo, el rendimiento real depende de la implementación del lector CRNN, que no se distribuye.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo); se espera carga directa de `model.safetensors` con Python y el código de inferencia del autor, no disponible en la información.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | CRNN CTC para HWR hebreo | 5.329.926 | Línea/página de imagen (no disponible) | CC BY-NC-SA 4.0 | Hugging Face (0 descargas) |
| No disponible | — | — | — | — | — |

No se conocen en la información proporcionada modelos comparables de la misma categoría (HWR hebreo con CRNN CTC); no disponible como referencia externa.

## Limitaciones y advertencias

- Rendimiento muy bajo en desarrollo: CER 0,6607 y WER 0,9937 sobre 108 líneas, lo que significa que la gran mayoría de líneas se transcriben con errores graves; no es apto para producción sin corrección humana intensiva.
- Evaluación mínima y no representativa: solo 3 páginas del conjunto Pinkas, sin partición de test independiente ni validación cruzada; el resultado puede no generalizar.
- Sesgos y dominio: entrenado exclusivamente con datos sintéticos de un corpus concreto (Pinkas) y aumento específico; el comportamiento fuera de ese dominio (otras caligrafías, otros idiomas, otras condiciones de imagen) es desconocido y probablemente peor.
- Riesgo de alucinación textual: la decodificación CTC greedy sobre un lector entrenado desde cero puede producir secuencias de caracteres plausibles pero incorrectas, especialmente en regiones de bajo contraste o ruido.
- Licencia restrictiva: CC BY-NC-SA 4.0 prohíbe el uso comercial, exige atribución, permite adaptaciones solo con la misma licencia y prohíbe añadir restricciones adicionales; cualquier integración en producto comercial requiere revisión legal.
- Datos de entrenamiento sintéticos: el conjunto `cyttic/heb-human10bi-hhdgeom-llmgen-50k` no documenta su licencia ni sus fuentes en la información disponible, lo que introduce riesgo adicional en su reutilización.
- Repositorio vacío en peso: el tamaño del repo es 0,0 GB según el Hub, por lo que la descarga efectiva de `model.safetensors` puede no estar disponible o estar incompleta.
- Sin código de inferencia ni dependencias documentadas: la model card no describe cómo cargar ni ejecutar el modelo.
- Ausencia de ficha técnica completa: idioma, cuantización, arquitectura detallada y hardware de entrenamiento figuran como no disponibles, impidiendo evaluar su idoneidad técnica.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset sintético referenciado: `cyttic/heb-human10bi-hhdgeom-llmgen-50k` (enlace directo no disponible en la información)
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) (enlace directo no disponible en la información)
- Script de aumento citado: `exp42_pinkas/pinkas_augment.py` (repositorio no disponible en la información)
- Archivos citados en la model card: `model.safetensors`, `results.json`, `dev_predictions.tsv`, `train log` (dentro del repositorio de Hugging Face)

# cyttic/exp42-ctc-b2-p3ft-pinkasadapt-seed44

## Resumen

exp42-ctc-b2-p3ft-pinkasadapt-seed44 es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) desarrollado por cyttic dentro de una serie experimental de investigación (exp42). Se trata de un lector CTC basado en arquitectura ViT (Vision Transformer) especializado en la transcripción de manuscritos históricos hebreos del corpus Pinkas, un conjunto de registros comunitarios judíos de la época moderna temprana. El modelo parte de un checkpoint previo de la misma familia y se ha ajustado finamente sobre 564 líneas reales procedentes de 18 páginas adaptadas.

Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a una tarea muy específica: la lectura de texto manuscrito hebreo en documentos históricos. Su relevancia es acotada al ámbito de la investigación en humanidades digitales y preservación documental, no a aplicaciones de propósito general. El checkpoint se publica con licencia MIT y semilla fija (seed 44), lo que facilita la reproducibilidad de los experimentos.

No se dispone de información sobre la longitud de contexto, los idiomas formalmente declarados ni el pipeline de Hugging Face, más allá de los datos técnicos inferibles de la model card y del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabeza CTC para reconocimiento de texto manuscrito |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (por la tarea, hebreo manuscrito histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Checkpoint base | cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed44 |
| Semilla | 44 |
| Datos de ajuste | 564 lineas reales de 18 paginas Pinkas |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de Vision Transformer con decodificación CTC (Connectionist Temporal Classification), un esquema habitual en reconocimiento de texto en imagen porque evita la necesidad de alinear explícitamente cada carácter con una posición de la secuencia. El checkpoint se obtiene por ajuste fino a partir de `cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed44`, un modelo previo de la misma serie entrenado presumiblemente sobre datos sintéticos o generados (la etiqueta "llmgen-50k" sugiere generación con un modelo de lenguaje y 50.000 muestras). El ajuste se realiza con semilla 44 sobre 564 líneas reales extraídas de 18 páginas del corpus Pinkas.

Los datos de entrenamiento provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), un conjunto de manuscritos hebreos históricos. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, algo poco habitual en modelos OCR. La innovación principal es el ajuste de un lector CTC genérico hacia un dominio documental muy concreto mediante un conjunto reducido de líneas reales.

## Capacidades

- Reconocimiento de texto manuscrito hebreo histórico en imágenes de líneas de documento.
- Transcripción a nivel de carácter y de palabra, evaluada mediante CER y WER.
- Adaptación a un dominio documental específico (registros comunitarios Pinkas).
- Procesamiento de imágenes con contraste realzado (el conjunto de desarrollo se evaluó con contraste estirado).
- Decodificación greedy en la evaluación reportada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- No se documentan capacidades multilingües más allá del hebreo manuscrito del corpus de entrenamiento.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas manuscritas de registros comunitarios (Pinkas), lo que permite convertir colecciones documentales en texto buscable para investigadores.
- Investigación en humanidades digitales: sirve como componente de un pipeline de reconocimiento para estudios cuantitativos sobre manuscritos históricos judíos.
- Preservación documental: genera transcripciones de respaldo de documentos frágiles que no deben manipularse físicamente con frecuencia.
- Indexación y búsqueda en archivos: las transcripciones producidas alimentan motores de búsqueda sobre corpus históricos que de otro modo solo serían consultables visualmente.
- Punto de partida para ajuste fino adicional: al ser un checkpoint pequeño (87 M de parámetros) con licencia MIT, puede reentrenarse sobre otros subcorpus manuscritos con recursos de cómputo modestos.
- Reproducción de experimentos académicos: la semilla fija y los artefactos publicados (results.json, dev_predictions.tsv, log de entrenamiento) permiten replicar y comparar resultados en estudios de HWR.
- Evaluación comparativa de lectores CTC: sirve como referencia de línea base para medir mejoras en arquitecturas de reconocimiento sobre el mismo corpus.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de desarrollo sobre 3 páginas (108 líneas), con contraste estirado y decodificación greedy:

| Metrica | Valor |
|---|---|
| CER (dev, 3 paginas / 108 lineas) | 0,2372 |
| WER (dev, 3 paginas / 108 lineas) | 0,6815 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 87 M de parámetros, los pesos en precisión completa ocupan aproximadamente 0,35 GB; la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomienda RTX 3060/4060 o superiores. En A100/H100 el modelo está sobredimensionado para la tarea y el cuello de botella será el preprocesado de imagen.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: al ser un ViT con pesos safetensors, puede servirse con PyTorch nativo, TorchScript u ONNX Runtime; no se documenta soporte específico para vLLM, llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La serie exp42 de cyttic incluye otros checkpoints de la misma familia (por ejemplo, el modelo base `exp42-ctc-p3-pinkasglyph-llmgen-50k-seed44`), pero no se detallan sus métricas ni especificaciones en la información disponible, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-ctc-b2-p3ft-pinkasadapt-seed44 | 87,3 M | no disponible | MIT | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy estrecho (manuscritos hebreos Pinkas); su rendimiento fuera de ese corpus es desconocido y probablemente deficiente.
- El CER de 0,2372 y el WER de 0,6815 en desarrollo indican una tasa de error elevada; el WER superior al 68 % implica que más de dos tercios de las palabras contienen errores, lo que limita su uso en producción sin revisión humana.
- La evaluación se realizó sobre solo 3 páginas (108 líneas) con contraste estirado y decodificación greedy, una muestra pequeña que puede no representar el rendimiento en otros documentos.
- Riesgo de alucinación y de sustituciones erróneas de caracteres en textos manuscritos ambiguos o degradados.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus histórico concreto puede heredar las particularidades de escritura, caligrafía y vocabulario de ese subconjunto.
- No se declaran idiomas soportados formalmente; no debe asumirse capacidad multilingüe.
- Licencia MIT: permite uso comercial y modificación, pero el corpus de entrenamiento Pinkas tiene licencia CC-BY-4.0, por lo que conviene verificar las obligaciones de atribución derivadas de los datos.
- No apto para tareas de propósito general (generación de texto, código, razonamiento); es exclusivamente un modelo de reconocimiento de texto en imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-pinkasadapt-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3235751 (referencia citada en la model card; URL no verificada en la información proporcionada)

# cyttic/exp42-crnn-p0augft-aug-k12p-seed43

## Resumen

exp42-crnn-p0augft-aug-k12p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una arquitectura CRNN (red convolucional recurrente) con decodificación CTC. Lo desarrolla el grupo cyttic como parte de su serie experimental «exp42», orientada al reconocimiento de texto en documentos históricos hebreos del corpus Pinkas. El modelo se obtiene por ajuste fino (fine-tuning) del checkpoint previo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 43 y 326 líneas reales del Pinkas provenientes de 12 páginas adaptadas.

Con 5.329.926 parámetros, es un modelo compacto diseñado para una tarea muy específica: transcribir líneas manuscritas del corpus Pinkas, un conjunto de registros comunitarios judíos históricos publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019). No es un modelo de lenguaje general ni un transformer generativo; es un lector CTC entrenado para producir secuencias de caracteres a partir de imágenes de líneas de texto.

Su relevancia es acotada pero concreta: sirve como referencia reproducible (semilla fija, log de entrenamiento y predicciones de desarrollo incluidas) para experimentos de OCR manuscrito sobre escritura hebrea histórica, un dominio con escasez de modelos públicos y donde los pipelines comerciales rinden mal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea, no secuencial de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre corpus Pinkas, escritura hebrea historica) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico CRNN: un extractor convolucional que procesa la imagen de la linea de texto, seguido de capas recurrentes que modelan la secuencia temporal y una cabeza de salida con perdida CTC para alinear caracteres sin segmentacion explicita. El checkpoint es un ajuste fino del modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, que a su vez parece haber sido preentrenado con datos sinteticos (el sufijo «llmgen» sugiere generacion con modelos de lenguaje) y datos humanos.

El ajuste fino se realizo con 326 lineas reales del corpus Pinkas extraidas de 12 paginas adaptadas, con aumento de datos activado en tiempo de entrenamiento (modulo `exp42_pinkas/pinkas_augment.py`). La semilla es 43. El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y auditar el experimento. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen del corpus Pinkas (escritura hebrea historica).
- Decodificacion CTC codiciosa (greedy) de secuencias de caracteres.
- Aumento de datos integrado en el pipeline de entrenamiento (contraste, transformaciones geometricas, segun el modulo `pinkas_augment.py`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del OCR.
- Capacidades multilingues: no disponibles; el modelo esta especializado en el dominio Pinkas.

## Casos de uso

- Digitalizacion de registros comunitarios judios historicos: el modelo transcribe lineas manuscritas del corpus Pinkas, lo que permite indexar y buscar en archivos comunitarios que de otro modo requeririan lectura manual.
- Investigacion en OCR de escritura hebrea historica: sirve como linea base reproducible (semilla fija, predicciones de desarrollo publicadas) para comparar nuevas tecnicas de aumento de datos o arquitecturas.
- Construccion de pipelines de transcripcion asistida: combinado con un detector de lineas, el modelo puede procesar paginas completas y generar borradores que un transcriptor humano corrige, reduciendo el coste de digitalizacion.
- Evaluacion de aumento de datos: al incluir el modulo de augmentacion y el log, permite medir el impacto del aumento sobre CER y WER en un conjunto de desarrollo controlado.
- Prototipado de bajo coste: con ~5,3 M de parametros, puede ejecutarse en CPU o GPU modesta, lo que facilita experimentos academicos sin infraestructura dedicada.
- Analisis cuantitativo de errores: el archivo `dev_predictions.tsv` permite estudiar patrones de confusion de caracteres y guiar mejoras en el preprocesado o en el vocabulario de salida.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de desarrollo (3 paginas, 108 lineas, con estiramiento de contraste y decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.1194 |
| WER (dev) | 0.3976 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,3 M de parametros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere el codigo de inferencia del autor o un wrapper propio (PyTorch); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a transformers generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de OCR manuscrito hebreo historico ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 326 lineas de 12 paginas del corpus Pinkas; el rendimiento fuera de ese corpus o de esa escritura no esta caracterizado.
- WER de desarrollo elevado (0.3976) frente a un CER de 0.1194, lo que indica errores frecuentes a nivel de palabra completa; no es apto para transcripcion sin revision humana.
- Riesgo de alucinacion de caracteres: como todo modelo CTC, puede emitir secuencias plausibles pero incorrectas en lineas degradadas o con ruido.
- Idiomas y sesgos: no se documentan sesgos ni cobertura multilingue; el vocabulario de salida esta ligado al corpus de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion, pero el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0, por lo que conviene verificar la atribucion de los datos de entrenamiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad; tratar como experimento de investigacion, no como modelo de produccion.
- No incluye pipeline declarado en Hugging Face, por lo que la integracion requiere codigo propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k12p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la informacion proporcionada.

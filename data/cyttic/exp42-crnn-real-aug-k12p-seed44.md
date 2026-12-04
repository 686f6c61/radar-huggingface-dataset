# cyttic/exp42-crnn-real-aug-k12p-seed44

## Resumen

`exp42-crnn-real-aug-k12p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en documentos del corpus Pinkas. Lo desarrolla el usuario `cyttic` como parte de una serie de experimentos de lectura CTC (Connectionist Temporal Classification) basados en arquitectura CRNN (red neuronal recurrente convolucional). No es un modelo de lenguaje generativo, sino un lector de líneas de texto que transcribe imágenes de manuscritos a secuencias de caracteres.

El modelo se ha entrenado desde cero (finetune from scratch) sobre 326 líneas reales del corpus Pinkas, correspondientes a 12 páginas adaptadas, con aumento de datos activado en tiempo de entrenamiento. Con 5.329.926 parámetros totales, es un modelo compacto orientado a una tarea muy concreta y de nicho: la transcripción de manuscritos históricos en hebreo.

Su relevancia radica en que aborda un problema poco cubierto por los modelos OCR generalistas: la lectura de escritura manuscrita cursiva histórica con variabilidad caligráfica alta. Los resultados reportados en el conjunto de desarrollo (CER 0,1447 y WER 0,4611 sobre 3 páginas y 108 líneas) sitúan el modelo en un régimen de error todavía elevado, propio de un piloto experimental más que de un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, es decir, una pila de capas convolucionales que extraen rasgos visuales de la imagen de la linea de texto, seguidas de capas recurrentes que modelan la secuencia temporal de esos rasgos. La salida se decodifica mediante CTC, lo que permite alinear secuencias de imagen de longitud variable con secuencias de caracteres sin necesidad de segmentacion previa a nivel de caracter. El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

El entrenamiento se realizo desde cero (sin pesos preentrenados) sobre 326 lineas reales del corpus Pinkas, extraidas de 12 paginas adaptadas, con semilla 44. Se aplico aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas_augment.py`. El conjunto de desarrollo consta de 3 paginas y 108 lineas, con contraste estirado y decodificacion greedy. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se documentan detalles sobre numero de tokens, composicion exacta del dataset ni uso de RLHF o DPO, dado que no es un modelo generativo.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas, especificamente sobre documentos historicos del corpus Pinkas.
- Transcripcion a nivel de caracter mediante decodificacion CTC greedy.
- Manejo de lineas de longitud variable sin segmentacion previa de caracteres.
- Robustez parcial a variabilidad caligrafica gracias al aumento de datos en entrenamiento.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo esta orientado al hebreo manuscrito historico.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la lectura de imagen de linea.

## Casos de uso

- Digitalizacion de archivos historicos hebreos: el modelo puede transcribir lineas de manuscritos del tipo Pinkas, facilitando la creacion de indices buscables sobre colecciones digitalizadas. Es adecuado por su entrenamiento especifico en ese dominio caligrafico.
- Investigacion en humanidades digitales: sirve como linea base experimental para comparar estrategias de aumento de datos y arquitecturas CRNN en la transcripcion de manuscritos, dado que el repositorio incluye predicciones de desarrollo y logs.
- Prototipado de pipelines OCR para escritura cursiva: puede integrarse como modulo de lectura de lineas en un sistema mayor de segmentacion y transcripcion, aunque su tasa de error actual limita su uso directo.
- Generacion de transcripciones asistidas para revisores humanos: dado su CER de 0,1447 en desarrollo, encaja en flujos de trabajo donde un humano corrige la salida del modelo (human-in-the-loop).
- Reproduccion de experimentos academicos: el identificador de semilla y la configuracion documentada permiten replicar el entrenamiento y comparar resultados con otras variantes de la serie exp42.
- Evaluacion de tecnicas de aumento de datos: al estar entrenado con `pinkas_augment.py`, sirve para medir el impacto del aumento en tareas de OCR historico con pocos datos (326 lineas).

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del conjunto de desarrollo del propio autor:

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0,1447 |
| WER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0,4611 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,33 millones de parametros, el modelo ocupa del orden de decenas de MB en precision completa (fp32), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100. Una GTX 1650, RTX 3060 o incluso CPU son viables.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual e incluso en hardware integrado.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un runtime compatible con PyTorch; no es desplegable directamente en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera baja latencia por linea en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (OCR de manuscritos hebreos historicos) con parametros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Tasa de error elevada: CER de 0,1447 y WER de 0,4611 en desarrollo indican que aproximadamente una de cada siete letras y casi la mitad de las palabras se transcriben incorrectamente; no es apto para produccion sin revision humana.
- Entrenamiento con datos escasos: solo 326 lineas reales de 12 paginas, lo que limita la generalizacion a otras caligrafias, epocas o manos no representadas.
- Dominio muy restringido: el modelo esta especializado en el corpus Pinkas y en hebreo manuscrito historico; no debe esperarse buen rendimiento en otros idiomas, escrituras impresas o documentos modernos.
- Riesgo de alucinacion de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en zonas de imagen degradadas o con ruido.
- Sesgos: no documentados por el autor; al derivarse de un unico corpus, hereda las caracteristicas paleograficas de esas manos y epoca.
- Restricciones de licencia: el modelo se distribuye bajo MIT, pero los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0, por lo que conviene verificar la atribucion correspondiente en usos derivados.
- Sin garantias de soporte: repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026; no hay evidencia de mantenimiento ni de validacion externa.
- Idiomas y contexto: no se documentan idiomas soportados ni ventana de contexto textual, al no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k12p-seed44
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): referencia citada en la model card, sin URL directa en la informacion disponible.

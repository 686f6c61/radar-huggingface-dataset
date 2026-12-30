# Linaat/bert-fine-tuned-cola

## Resumen

`Linaat/bert-fine-tuned-cola` es un modelo de clasificación de texto en inglés obtenido mediante ajuste fino de `google-bert/bert-base-cased` sobre el corpus CoLA (Corpus of Linguistic Acceptability), según se deduce del nombre del repositorio y de la metrica de evaluacion declarada (correlacion de Matthews). Lo publica el usuario Linaat en Hugging Face y esta pensado para tareas de aceptabilidad linguistica: determinar si una frase en ingles es gramaticalmente correcta o no.

El modelo conserva la arquitectura encoder-only de BERT-base (108,3 millones de parametros) y anade una cabeza de clasificacion binaria. Su relevancia practica es limitada: se trata de un ajuste fino experimental, con cero descargas y cero likes en el momento de la consulta, y con la model card generada automaticamente por el Trainer de Hugging Face sin documentacion adicional sobre el dataset, la composicion de los datos ni los usos previstos.

A pesar de su escaso respaldo documental, el modelo puede resultar util como referencia tecnica para experimentos de aceptabilidad gramatical, filtrado de datos sinteticos o evaluacion de calidad linguistica en pipelines de generacion de texto, siempre que se validen sus resultados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder-only, transformer bidireccional) |
| Parametros totales | 108.311.810 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-base usa habitualmente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-cased`, un transformer encoder-only de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con tokenizacion WordPiece sensible a mayusculas. Sobre esa base se ha realizado un ajuste fino supervisado para clasificacion de secuencias, anadiendo una cabeza de clasificacion sobre el token `[CLS]`.

Los hiperparametros declarados en la model card son: learning rate de 2e-5, batch de entrenamiento y evaluacion de 8, 3 epocas, semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-8, y planificador de learning rate lineal. El entrenamiento completo consta de 3207 pasos (1069 por epoca). No se especifica el dataset exacto, aunque el nombre del modelo apunta a CoLA. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

La evolucion por epoca registrada es la siguiente: en la epoca 1 la perdida de validacion es 0.4279 con correlacion de Matthews 0.5233; en la epoca 2 sube a 0.5949 con 0.5930; y en la epoca 3 alcanza 0.8007 con 0.5910. Es decir, la perdida de validacion empeora de forma clara mientras la metrica de Matthews se estanca, lo que sugiere sobreajuste a partir de la segunda epoca.

## Capacidades

- Clasificacion binaria de secuencias de texto en ingles (aceptable / no aceptable gramaticalmente).
- Puntuacion de aceptabilidad linguistica mediante la salida logit de la cabeza de clasificacion.
- Procesamiento de texto en ingles con sensibilidad a mayusculas y minusculas (`cased`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles: el modelo base es monolingue en ingles.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Filtrado de datos sinteticos: aplicar el modelo como clasificador para descartar frases generadas por LLM que no sean gramaticales antes de incorporarlas a un corpus de entrenamiento, usando la probabilidad de la clase aceptable como umbral.
- Evaluacion de calidad linguistica en pipelines de generacion: puntuar cada frase de salida de un sistema de generacion para detectar degradaciones gramaticales y activar revisiones o reintentos.
- Investigacion en aceptabilidad linguistica: reproducir o comparar resultados de CoLA con un modelo BERT-base ajustado, como linea base frente a otros fine-tunings disponibles en Hugging Face.
- Deteccion de errores gramaticales en textos academicos o periodisticos: usar la salida del clasificador como primera pasada para marcar frases sospechosas que despues revisa un humano o un corrector simbolico.
- Construccion de datasets de contraste: generar pares de frases aceptables e inaceptables y validar con el modelo que las etiquetas son coherentes antes de publicar el dataset.
- Educacion y ensenanza de ingles como lengua extranjera: integrar el modelo en una herramienta de ejercicios donde el estudiante escribe una frase y recibe una senal automatica de aceptabilidad gramatical, con la advertencia de que no explica el error.

## Benchmarks y rendimiento

El model-index declarado por el autor no contiene resultados. Los unicos datos disponibles son las metricas de evaluacion del entrenamiento:

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 (final) |
|---|---|---|---|
| Validation loss | 0.4279 | 0.5949 | 0.8007 |
| Matthews correlation | 0.5233 | 0.5930 | 0.5910 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, GLUE, etc. no aplican a un modelo de clasificacion de este tipo, y el model-index esta vacio).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,43 GB solo para pesos (108,3 millones de parametros); en FP16/BF16 alrededor de 0,22 GB; en INT8 unos 0,11 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060 6 GB, RTX 3050, RTX 4060 o superiores, y tambien en CPU para cargas moderadas.
- GPU recomendadas para produccion de alto throughput: T4, L4, A10G o A100; para entrenamiento adicional, A100 o H100.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference`), vLLM no es adecuado para un encoder de clasificacion, y ONNX Runtime o TorchScript para optimizacion en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en una T4 con batch razonable se espera un throughput de cientos a miles de secuencias por segundo, pero es una estimacion no verificada.
- El tamano del repositorio es de 3,0 GB, lo que incluye artefactos de entrenamiento ademas de los pesos; conviene descargar solo los archivos de safetensors y el tokenizer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Linaat/bert-fine-tuned-cola` | 108,3 M | no disponible | Clasificacion de aceptabilidad (CoLA) | apache-2.0 | Hugging Face, 0 descargas |
| `google-bert/bert-base-cased` | 108,3 M | 512 tokens (segun documentacion de BERT) | Modelo base sin cabeza de tarea | apache-2.0 | Hugging Face, ampliamente usado |
| `textattack/bert-base-uncased-CoLA` | 108,3 M | 512 tokens (segun documentacion de BERT) | Clasificacion CoLA | apache-2.0 | Hugging Face, referencia habitual en GLUE |

El modelo comparado mas directo es `textattack/bert-base-uncased-CoLA`, que tambien ajusta BERT-base sobre CoLA y suele reportar una correlacion de Matthews en torno a 0,60 en la particion de desarrollo de GLUE; no obstante, no se dispone de datos verificados en la informacion proporcionada para afirmar el valor exacto. `Linaat/bert-fine-tuned-cola` obtiene 0,5910 con BERT cased, ligeramente por debajo de las referencias tipicas, y carece de documentacion sobre el split utilizado, por lo que la comparacion directa no es fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de BERT-base entrenado con datos web, hereda los sesgos de ese corpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el clasificador puede producir falsos positivos y falsos negativos sin justificacion, especialmente en frases ambiguas o de dominio especializado.
- Limitaciones de contexto e idioma: el modelo base es monolingue en ingles y la longitud maxima de contexto no esta declarada en la model card; se asume el limite estandar de BERT-base (512 tokens) pero no esta confirmado.
- Sobreajuste: la perdida de validacion empeora entre las epocas 1 y 3 (0.4279 a 0.8007) mientras la correlacion de Matthews se estanca, lo que indica que el checkpoint final no es el mejor de la curva.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificacion, con obligacion de incluir el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: el modelo tiene cero descargas y cero likes, la model card esta sin completar ("More information needed" en descripcion, usos previstos y datos de entrenamiento), y el dataset exacto no se especifica. No se recomienda su uso en produccion sin una evaluacion independiente sobre datos propios.
- El repositorio ocupa 3,0 GB, desproporcionado para un modelo de 108 millones de parametros, probablemente por artefactos de entrenamiento; conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- [Hugging Face: Linaat/bert-fine-tuned-cola](https://huggingface.co/Linaat/bert-fine-tuned-cola)
- [Modelo base: google-bert/bert-base-cased](https://huggingface.co/google-bert/bert-base-cased)
- [Referencia de BERT en el repositorio original de Google Research](https://github.com/google-research/bert)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.

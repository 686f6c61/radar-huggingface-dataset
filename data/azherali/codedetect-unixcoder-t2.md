# azherali/CodeDetect-UniXCoder-T2

## Resumen

CodeDetect-UniXCoder-T2 es un clasificador de texto especializado en identificar el origen del codigo fuente: distingue entre codigo escrito por personas y codigo generado por distintos modelos de lenguaje. Lo desarrolla el usuario azherali y se construye mediante fine-tuning supervisado de microsoft/unixcoder-base, un encoder tipo RoBERTa preentrenado sobre codigo fuente. El modelo resuelve un problema creciente en entornos de desarrollo: la atribucion de autoria del codigo, util para auditoria de repositorios, deteccion de contribuciones sinteticas y estudios sobre la presencia de codigo generado por IA en proyectos reales.

Arquitectonicamente es un transformer encoder de 125.938.187 parametros con cabeza de clasificacion de secuencias de 11 etiquetas, una por cada origen considerado: human, qwen, phi, meta-llama, 01-ai, gemma, ibm-granite, bigcode, deepseek, gpt y mistral. Trabaja con una longitud maxima de 512 tokens y se distribuye en formato safetensors bajo licencia Apache 2.0, con un repositorio de 2,5 GB.

Su relevancia actual es practica: a medida que el codigo generado por asistentes LLM se mezcla con el humano en los repositorios, disponer de un detector ligero y desplegable en CPU permite etiquetar fragmentos a escala sin depender de servicios externos. No obstante, el rendimiento declarado por el autor es moderado y conviene interpretarlo con cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa), fine-tuning de microsoft/unixcoder-base |
| Parametros totales | 125.938.187 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length configurado en la model card) |
| Tipos de cuantizacion | No disponible (el autor no documenta cuantizaciones; al ser un encoder pequeno admite cuantizacion dinamica estandar en PyTorch) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo base esta orientado a codigo fuente) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/unixcoder-base, un encoder basado en RoBERTa entrenado con objetivos multimodales sobre codigo (MLM, unidirectional y bidirectional), y le anade una cabeza de clasificacion de secuencias con 11 clases. El fine-tuning se realizo con el Trainer de transformers durante 5 epocas, con learning rate 2e-05, batch de entrenamiento y evaluacion de 64, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con warmup del 10 % de los pasos y precision mixta nativa (AMP). La semilla fue 42.

El proceso de entrenamiento alcanzo los 66.175 pasos. La perdida de entrenamiento bajo de 0,9684 a 0,2443, pero la perdida de validacion empezo a subir a partir de la tercera epoca (de 1,0380 a 1,3991 en la quinta), senal clara de sobreajuste. El mejor punto de validacion se situo en la cuarta epoca, con accuracy 0,6573, F1 0,6139, precision 0,6089 y recall 0,6235. No se documenta el tamano ni la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de aumento de datos o balanceo de clases. Las versiones de framework declaradas son Transformers 5.13.1, PyTorch 2.11.0+cu130, Datasets 4.0.0 y Tokenizers 0.22.2.

## Capacidades

- Clasificacion de fragmentos de codigo fuente en 11 clases de origen: human, qwen, phi, meta-llama, 01-ai, gemma, ibm-granite, bigcode, deepseek, gpt y mistral.
- Salida de probabilidades por clase mediante softmax, lo que permite umbralizar la confianza y filtrar predicciones dudosas.
- Procesamiento de entradas de hasta 512 tokens con truncado automatico.
- Inferencia en CPU y GPU (el codigo de ejemplo selecciona CUDA si esta disponible).
- Compatibilidad con text-embeddings-inference y endpoints compatibles, segun las etiquetas del repositorio.
- Integracion directa con la API de transformers (AutoTokenizer y AutoModelForSequenceClassification).
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Auditoria de repositorios: recorrer un arbol de codigo y etiquetar cada fichero o funcion para estimar la proporcion de codigo generado por IA, usando la ventana de 512 tokens para analizar fragmentos individuales.
- Deteccion de contribuciones sinteticas en pull requests: clasificar los diffs antes de la revision humana y senalar los que el modelo considere generados por un LLM con alta probabilidad.
- Investigacion academica sobre codigo generado: construir corpus etiquetados por modelo de origen para estudiar sesgos estilisticos entre familias (qwen, gpt, mistral, etc.).
- Filtrado de datasets de entrenamiento: descartar o separar muestras de codigo sintetico antes de reutilizarlas en el entrenamiento de otros modelos, evitando contaminacion.
- Cumplimiento y trazabilidad: en entornos regulados, registrar la probable autoria de cada fragmento de codigo junto con su probabilidad, como evidencia auxiliar en auditorias.
- Educacion y evaluacion: detectar si un ejercicio entregado fue escrito por una persona o generado por un asistente, con la advertencia de que la accuracy declarada ronda el 65 %.
- Analisis de procedencia en pipelines de CI: ejecutar el clasificador como paso ligero en CPU sobre los ficheros modificados y generar un informe de atribucion por commit.

## Benchmarks y rendimiento

El model-index del autor no contiene resultados. Los unicos datos disponibles son las metricas de validacion registradas durante el entrenamiento:

| Epoca | Perdida validacion | Accuracy | F1 | Precision | Recall |
|---|---|---|---|---|---|
| 1 | 1,0380 | 0,6277 | 0,5885 | 0,5892 | 0,6279 |
| 2 | 1,0398 | 0,6485 | 0,6099 | 0,6051 | 0,6334 |
| 3 | 1,1497 | 0,6559 | 0,6108 | 0,6075 | 0,6221 |
| 4 | 1,2836 | 0,6573 | 0,6139 | 0,6089 | 0,6235 |
| 5 | 1,3991 | 0,6569 | 0,6143 | 0,6120 | 0,6191 |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval u otros) en la informacion disponible, ni comparaciones con detectores alternativos.

## Requisitos de hardware

- VRAM estimada: en torno a 0,5 GB en fp32 para los 125,9 millones de parametros, mas el overhead de activaciones; en fp16 aproximadamente 0,25 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con 2 GB o mas es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference (segun las etiquetas del repo), ONNX Runtime para exportacion, y servicios de inferencia compatibles con endpoints de Hugging Face. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo se espera una latencia de milisegundos por fragmento de 512 tokens en CPU moderna y aun menor en GPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeDetect-UniXCoder-T2 | 125,9 M | 512 tokens | Clasificacion de origen de codigo (11 clases) | Apache 2.0 | Hugging Face |
| microsoft/unixcoder-base | 125,9 M | 512 tokens | Encoder de codigo (representaciones, sin cabeza de clasificacion) | MIT | Hugging Face |
| Detectores de codigo generado basados en clasificadores binarios (p. ej. variantes de RoBERTa/CodeBERT) | Variable | 512 tokens | Clasificacion humano vs. IA (2 clases) | Variable | Hugging Face |

La comparativa directa con detectores binarios es limitada: CodeDetect-UniXCoder-T2 amplia la tarea a 11 clases de origen, lo que incrementa la dificultad y explica en parte su accuracy moderada. No se dispone de datos de rendimiento de alternativas en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Rendimiento moderado: la accuracy de validacion maxima es 0,6573 y el F1 0,6139, insuficiente para decisiones automatizadas sin revision humana.
- Sobreajuste evidente: la perdida de validacion crece a partir de la tercera epoca mientras la de entrenamiento sigue bajando; el checkpoint publicado corresponde a la epoca 5, no al mejor punto de validacion.
- Dataset de entrenamiento no documentado: se desconoce el volumen, la procedencia, el balance de clases y el posible sesgo hacia determinados modelos o lenguajes de programacion.
- Riesgo de alucinacion de clase: al ser un clasificador, siempre asigna una de las 11 etiquetas, incluso ante codigo ambiguo, mixto o escrito por modelos no incluidos en el conjunto de clases.
- Cobertura limitada de modelos: solo reconoce las familias listadas; codigo generado por otros modelos (p. ej. Claude, Gemini, Codex) se forzara a la clase mas proxima.
- Ambiguedad en la etiqueta "gpt": agrupa posibles variantes de OpenAI sin distincion, lo que reduce la granularidad real.
- Idiomas y lenguajes de programacion no declarados: la model card no especifica que lenguajes cubre ni como rinde en cada uno.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero al derivar de unixcoder-base conviene verificar las condiciones del modelo base (MIT) y citar la procedencia.
- Sin garantias de robustez ante ofuscacion, reformateo o traduccion de codigo, tacticas que pueden evadir la deteccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azherali/CodeDetect-UniXCoder-T2
- Modelo base: https://huggingface.co/microsoft/unixcoder-base
- Repositorio UniXcoder (paper y codigo): https://github.com/microsoft/CodeBERT

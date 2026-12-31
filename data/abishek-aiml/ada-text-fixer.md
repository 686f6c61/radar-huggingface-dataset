# abishek-aiml/ada-text-fixer

## Resumen

ADA Text Fixer v0.3 es un modelo de etiquetado de tokens (token classification) desarrollado por abishek-aiml que reconstruye la puntuación, las mayúsculas y la normalización numérica en texto procedente de sistemas de reconocimiento automático del habla (ASR). Parte de una versión recortada de MuRIL base (Google), reducida a 9 capas y al vocabulario de tamil e inglés, y se distribuye en formato ONNX para ejecutarse en CPU sin PyTorch ni GPU. El repositorio ocupa aproximadamente 0,1 GB (107 MB de descarga) y la inferencia de una línea de 20 palabras tarda unos 0,02 segundos en 4 hilos de CPU.

El modelo resuelve un problema concreto del pipeline de voz a texto: las transcripciones suelen llegar como una única línea sin puntuación, sin mayúsculas y con los números escritos en palabras. ADA Text Fixer añade puntos, comas y signos de interrogación, aplica mayúsculas en inglés y convierte palabras numéricas en dígitos mediante reglas; en tamil, además, corrige un subconjunto de errores ortográficos claros. Su relevancia radica en que compite con modelos multilingües de puntuación y truecasing de más de 1 GB con un artefacto diez veces más pequeño, lo que permite integrarlo en despliegues en producción sobre infraestructura sin acelerador.

Está orientado a dos idiomas (tamil e inglés), se publica con licencia CC BY 4.0 para los pesos y MIT para el código, y forma parte del ecosistema `ada-speech`, cuya librería y playground en línea permiten evaluarlo directamente desde el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MuRIL base recortado a 9 capas y vocabulario tamil/inglés), cabeza de token classification |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribución en ONNX, 107 MB) |
| Idiomas soportados | tamil (ta) e inglés (en) |
| Licencia | CC BY 4.0 (pesos); MIT (código) |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB (107 MB de descarga) |
| Libreria | ada-speech |
| Pipeline | token-classification |
| Modelo base | google/muril-base-cased |

## Arquitectura y entrenamiento

El modelo es un etiquetador pequeño que, para cada palabra, predice la marca de puntuación que la sigue y, en inglés, si debe llevar mayúscula inicial. No puede insertar ni eliminar palabras del texto de entrada. Se construyó a partir de MuRIL (Google, Apache 2.0), recortado a 9 capas y al vocabulario de tamil e inglés, y se entrenó con frases de corpus paralelos y párrafos web en ambos idiomas, además de conversaciones de tareas en inglés. La entrada se formateó imitando la salida de ADA-STT, es decir, sin puntuación y con números escritos en palabras.

La conversión de números a dígitos se realiza por reglas, no por aprendizaje. La corrección ortográfica en tamil aplica una lista léxica amplia: solo modifica una palabra cuando no está en el diccionario y existe una palabra común muy cercana; según la model card, en las pruebas modificó el 0,13 % de palabras correctas y reparó el 49 % de los errores tipográficos. La corrección ortográfica en inglés está desactivada por defecto porque alteraba demasiados nombres propios. La selección del modelo se hizo sobre frases de desarrollo separadas y el conjunto de test se evaluó una única vez al final.

El entrenamiento utilizó como datos el Bharat Parallel Corpus Collection (AI4Bharat), FineWeb y FineWeb-2 (Hugging Face, ODC-BY 1.0) y conversaciones de Taskmaster (Google, CC BY 4.0). No se menciona en la documentación disponible el uso de RLHF, DPO u otras técnicas de alineación por refuerzo.

## Capacidades

- Restauración de puntuación: añade puntos de fin de oración, comas y signos de interrogación en tamil e inglés.
- Truecasing en inglés: aplica mayúsculas iniciales a nombres propios y comienzos de oración.
- Normalización numérica inversa: convierte palabras numéricas en dígitos mediante reglas (por ejemplo, "two hundred fifty" -> "250").
- Corrección ortográfica en tamil sobre errores claros, con umbral de confianza controlado por diccionario.
- Detección automática de idioma a partir del sistema de escritura del texto de entrada.
- Ejecución en CPU sin PyTorch ni GPU, mediante ONNX.
- Integración como filtro de post-procesado en pipelines de speech-to-text (`ada-stt talk.wav | ada-fix`).
- Opción `digits=False` para desactivar la conversión de números.
- No soporta tool calling, function calling, agentes, visión ni audio de forma nativa; su función es exclusivamente de post-proceso textual.

## Casos de uso

- Post-proceso de transcripciones ASR en producción: encadenar la salida de un sistema de speech-to-text con `ada-fix` para obtener texto legible con puntuación y mayúsculas, con 0,02 s por línea de 20 palabras en 4 hilos de CPU.
- Subtitulado y transcripción de reuniones en inglés o tamil: el modelo inserta signos de interrogación y comas que facilitan la segmentación posterior en frases para generar subtítulos.
- Atención al cliente por voz: las conversaciones transcritas (incluidas las del dominio de diálogo de tareas, presente en el entrenamiento) salen con puntuación correcta, lo que mejora su lectura por agentes humanos o su indexación en bases de conocimiento.
- Normalización de cifras para formularios y extracción de datos: convierte "two hundred fifty" en "250" o "ten thirty" en "10 30", lo que simplifica el parseo posterior de cantidades, horas y precios.
- Limpieza de corpus web o de transcripciones para entrenamiento de modelos de lenguaje: aplicar el fixer a texto sin puntuar de FineWeb-2 en tamil o inglés mejora la calidad del corpus con un coste de CPU bajo.
- Despliegue en dispositivos sin GPU o en servidores de bajo coste: al pesar 107 MB y ejecutarse en ONNX sobre CPU, es viable en contenedores ligeros, edge computing o entornos con presupuesto de memoria reducido.
- Corrección ligera de errores tipográficos en tamil: en textos mecanografiados o transcripciones con erratas evidentes, repara cerca de la mitad de los errores de tecleo modificando solo el 0,13 % de palabras correctas.

## Benchmarks y rendimiento

Resultados publicados en la model card (F1, mayor es mejor):

| Benchmark | ADA Text Fixer v0.3 | 1-800-BAD-CODE | Horizon-Labs |
|---|---|---|---|
| Tamil, fin de oración | 91,2 | 85,5 | no disponible |
| Tamil, comas | 70,8 | 60,7 | no disponible |
| Tamil, signos de interrogación | 97,2 | 88,9 | no disponible |
| Inglés, fin de oración | 91,3 | no disponible | 89,7 |
| Inglés, comas | 69,5 | no disponible | 69,1 |
| Inglés, signos de interrogación | 90,2 | no disponible | 86,9 |
| Descarga | 107 MB | 1.112 MB | 1.230 MB |

Media de F1 de las tres marcas: tamil 86,4 frente a 78,3 (intervalo de confianza del 95 % de la ventaja: 5,5 a 10,8); inglés 82,8 frente a 81,2 (0,8 a 2,5). El conjunto de evaluación se construyó uniendo oraciones vecinas del test de TICO-19 (tamil, 783 líneas) y de NTREX-128 y Schema-Guided Dialogue (inglés, 1.623 líneas), escritas como las produce un ASR. En grabaciones reales (FLEURS transcrito con ADA-STT, con sus errores), los fines de oración obtienen 82,3 en tamil y 89,2 en inglés, y las comas 55,7 y 68,8 respectivamente. En noticias en inglés el modelo empata con Horizon-Labs (76,7 frente a 77,9); en noticias en tamil empata con 1-800-BAD-CODE (73,1 frente a 72,4) y queda por debajo en signos de interrogación (73,5 frente a 79,5).

## Requisitos de hardware

- Inferencia exclusivamente en CPU: no requiere GPU ni PyTorch; el artefacto ONNX pesa 107 MB.
- Latencia: aproximadamente 0,02 segundos por línea de 20 palabras con 4 hilos de CPU.
- VRAM estimada: no aplica (ejecución en CPU); el consumo de memoria RAM no está detallado en la información disponible.
- GPU recomendadas: no disponibles ni necesarias.
- Cabe en cualquier equipo consumer, incluidos portátiles y dispositivos edge, por su tamaño y su dependencia de ONNX Runtime.
- Opciones de despliegue: librería `ada-speech` (`pip install -U "ada-speech[fix]"`), CLI `ada-fix`, y ejecución directa del modelo ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible más allá de la cifra de 0,02 s por línea en 4 hilos.

## Comparativa con modelos similares

| Modelo | Tamano de descarga | Idiomas | F1 medio (tamil / inglés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA Text Fixer v0.3 | 107 MB | ta, en | 86,4 / 82,8 | CC BY 4.0 (pesos), MIT (código) | Hugging Face, PyPI, playground |
| 1-800-BAD-CODE (xlm-roberta punctuation fullstop truecase) | 1.112 MB | multilingüe | 78,3 / no disponible | no disponible | Hugging Face |
| Horizon-Labs multilingual-punctuation-truecase-base | 1.230 MB | multilingüe | no disponible / 81,2 | no disponible | Hugging Face |

El modelo se posiciona como la alternativa más ligera del grupo: diez veces menos peso que los comparables y mejor F1 en tamil y ligeramente superior en inglés, a cambio de cubrir solo dos idiomas frente a los modelos multilingües.

## Limitaciones y advertencias

- Las comas son en parte una cuestión de estilo; se esperan discrepancias en algunas colocaciones.
- No corrige palabras mal reconocidas por el ASR más allá de los errores ortográficos claros descritos.
- Los tiempos se emiten como dos números separados ("ten thirty" -> "10 30") y se eliminan los ceros iniciales ("zero eight" -> 8).
- Noticias es el dominio más difícil: en inglés empata con Horizon-Labs y en tamil queda por debajo en signos de interrogación; además, ese conjunto de noticias en tamil se usó para ajuste.
- El conjunto de test en tamil es texto sanitario con solo 35 signos de interrogación, lo que reduce la fiabilidad de esa métrica.
- Solo tamil e inglés; en texto mixto, las palabras inglesas dentro de una oración en tamil no reciben mayúsculas.
- La corrección ortográfica en inglés está desactivada por defecto porque modificaba demasiados nombres propios.
- Licencia CC BY 4.0 para los pesos: permite uso comercial con atribución; el código es MIT. Los datos de entrenamiento tienen términos propios por fuente (BPCC, FineWeb/FineWeb-2 con ODC-BY 1.0, Taskmaster con CC BY 4.0), por lo que conviene revisar sus condiciones antes de un uso comercial a gran escala.
- Riesgo de alucinación bajo en el sentido generativo, ya que el modelo no crea ni elimina palabras; el riesgo real es de clasificación errónea de marcas de puntuación y mayúsculas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-text-fixer
- Playground: https://huggingface.co/spaces/abishek-aiml/ada-playground
- Paquete PyPI: https://pypi.org/project/ada-speech/
- Dataset de benchmark: https://huggingface.co/datasets/abishek-aiml/ada-punctuation-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/abishek-aiml/ada-punctuation-train
- Modelo base MuRIL: https://huggingface.co/google/muril-base-cased
- Modelo comparable 1-800-BAD-CODE: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Modelo comparable Horizon-Labs: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-base
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Perfil del autor: https://huggingface.co/abishek-aiml

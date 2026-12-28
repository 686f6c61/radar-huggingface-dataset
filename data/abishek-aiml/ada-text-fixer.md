# abishek-aiml/ada-text-fixer

## Resumen

ADA Text Fixer v0.3 es un modelo de etiquetado de tokens (token classification) desarrollado por el usuario abishek-aiml, publicado el 25 de diciembre de 2026, que convierte la salida de sistemas de reconocimiento automático del habla (speech-to-text) en texto legible. Añade signos de puntuación (puntos, comas, interrogantes), aplica mayúsculas en inglés ("truecasing") y convierte palabras numéricas en cifras (inverse text normalization), además de corregir algunas erratas claras en tamil. No añade ni elimina palabras: actúa como un etiquetador que, para cada token, predice el signo que le sigue y, en inglés, si lleva mayúscula.

Está construido a partir de MuRIL de Google (google/muril-base-cased), recortado a 9 capas y a un vocabulario de tamil e inglés. Se distribuye como un artefacto ONNX de 107 MB (tamaño del repositorio 0,1 GB) pensado para ejecutarse en CPU sin PyTorch: según el autor, una línea de 20 palabras tarda unos 0,02 segundos con 4 hilos de CPU. Su relevancia actual radica en que resuelve un cuello de botella típico de los pipelines de ASR en idiomas indios (tamil) y en inglés con un modelo enano, licencia CC BY 4.0 y ejecución local en hardware modesto.

La integración se realiza mediante la librería `ada-speech` (extra `[fix]`) y también por línea de comandos (`ada-stt talk.wav | ada-fix`), detectando el idioma a partir del alfabeto del texto de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MuRIL, base de google/muril-base-cased). Configuracion concreta tras el recorte: 9 capas identificadas |
| Parametros totales | no disponible (tamano del repositorio 0,1 GB; artefacto ONNX de 107 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; el autor no documenta cuantizaciones adicionales) |
| Idiomas soportados | Tamil (ta) e ingles (en) |
| Licencia | CC BY 4.0 (codigo MIT; modelo base MuRIL bajo Apache 2.0) |
| Formato de pesos | ONNX |
| Pipeline | token-classification |
| Libreria | ada-speech |
| Modelo base | google/muril-base-cased |
| Tarea | punctuation, truecasing, inverse-text-normalization |
| Hardware objetivo | CPU con 4 hilos |
| Intervalo de parametros | no disponible |
| Imagen | no aplica |

## Arquitectura y entrenamiento

Se trata de un etiquetador de tokens basado en el encoder MuRIL de Google, deriva de google/muril-base-cased y reducido a 9 capas y a un vocabulario restringido al tamil y al inglés. Para cada palabra de entrada predice el signo de puntuación que la sigue y, en inglés, la capitalización. Completa el pipeline un componente determinista de normalización numérica por reglas que convierte palabras numéricas en cifras (por ejemplo, "two hundred fifty" pasa a "250").

El entrenamiento combinó frases de corpus paralelos (Bharat Parallel Corpus Collection, de AI4Bharat), párrafos web de FineWeb y FineWeb-2 (Hugging Face, procedentes de Common Crawl) en tamil e inglés y conversaciones de tareas en inglés (Taskmaster, de Google). El texto de entrada se formateó tal como lo genera ADA-STT, es decir, sin puntuación ni mayúsculas. La corrección ortográfica del tamil aplica reglas basadas en una lista léxica amplia: en sus pruebas, modificó el 0,13 % de palabras correctas y reparó el 49 % de erratas. La corrección ortográfica del inglés está desactivada por defecto porque modificaba demasiados nombres propios. La selección de hiperparámetros se hizo sobre frases de desarrollo separadas y el conjunto de test se evaluó una única vez al final.

## Capacidades

- Restauración de puntuación: puntos de fin de oración, comas e interrogantes en tamil e inglés.
- Truecasing en inglés: capitaliza nombres propios y palabras al inicio de oración.
- Inverse text normalization por reglas: convierte palabras numéricas en cifras en ambos idiomas (`digits=False` deja las palabras como están).
- Corrección ortográfica ligera en tamil (sobre lista léxica); en inglés está desactivada por defecto.
- Procesamiento sin GPU y sin PyTorch (artefacto ONNX).
- Detección automática de idioma por el alfabeto del texto.
- Entrada robusta a salidas de ASR sin puntuación ni mayúsculas.
- Integración por API Python (`ada.fix.Fixer`) y por línea de comandos (`ada-fix`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Postprocesado de transcripciones de llamadas en tamil: introducir signos e interrogantes en la salida de un ASR local antes de archivarla, aprovechando la latencia de unos 0,02 segundos por línea de 20 palabras con 4 hilos de CPU.
- Subtitulación broadcaster: restaurar puntuación y capitalización en subtítulos generados por ASR en inglés y tamil sin depender de GPU.
- Normalización de dígitos en memorandos clínicos hablados: convertir "ten thirty" en cifras (las limitaciones han de tenerse en cuenta: los tiempos salen como dos números y se pierden los ceros a la izquierda).
- Pipelines de atención al cliente: limpiar la salida de un sistema de diálogo transcrito (dominio Schema-Guided Dialogue) para reenviarla a un CRM o a un analista.
- Generación de texto legible a partir de notas de voz de campo y mensajería: combinar `ada-stt` y `ada-fix` en un mismo flujo de línea de comandos (`ada-stt talk.wav | ada-fix`).
- Investigación en ASR de bajos recursos: comparar modelos de restauración de puntuación en tamil con el dataset de benchmark asociado (`ada-punctuation-bench`).
- Corrección leve de erratas en tamil dentro de formularios transcritos, con un 49 % de reparaciones documentadas sobre el conjunto de prueba.

## Benchmarks y rendimiento

El autor publica F1 por marca de puntuación (cuanto más alto, mejor) comparando con [1-800-BAD-CODE](https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase) y [Horizon-Labs](https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-base):

| Benchmark (F1) | ADA Text Fixer v0.3 | 1-800-BAD-CODE | Horizon-Labs |
|---|---|---|---|
| Tamil, fin de oración | **91,2** | 85,5 | — |
| Tamil, comas | **70,8** | 60,7 | — |
| Tamil, interrogantes | **97,2** | 88,9 | — |
| Inglés, fin de oración | **91,3** | — | 89,7 |
| Inglés, comas | **69,5** | — | 69,1 |
| Inglés, interrogantes | **90,2** | — | 86,9 |
| Descarga | 107 MB | 1.112 MB | 1.230 MB |

Metodología declarada por el autor: puntuación media F1 de las tres marcas de tamil de 86,4 frente a 78,3 del mejor modelo abierto testado (intervalo del 95 % de la ventaja: 5,5 a 10,8); en inglés, 82,8 frente a 81,2 (0,8 a 2,5), con aproximadamente una décima parte del tamaño. Las frases consecutivas se unieron en tamil a partir del test de TICO-19 (783 líneas) y en inglés de NTREX-128 (noticias) y Schema-Guided Dialogue (1.623 líneas), y se escribieron como lo haría un ASR antes de pedir a cada sistema que repusiera las marcas. En grabaciones reales (FLEURS, transcritas con ADA-STT y sus errores), los fines de oración obtienen 82,3 en tamil y 89,2 en inglés, y las comas 55,7 y 68,8.

## Requisitos de hardware

- Sin necesidad de VRAM: el modelo está diseñado para inferencia en CPU (artefacto ONNX de 107 MB).
- 4 hilos de CPU ofrecen del orden de 0,02 segundos por línea de 20 palabras según el autor; no se documentan otras medidas de throughput ni latencia.
- Cabe en cualquier ordenador de consumo sin depender de GPU; no se documentan GPU recomendadas ni pruebas en A100, H100 ni RTX 4090 (no disponible).
- Despliegue mediante la librería `ada-speech` (extra `[fix]`) con el backend ONNX, bien desde Python (`ada.fix.Fixer`) o desde línea de comandos (`ada-fix`). No se documenta soporte propio para vLLM, TGI, llama.cpp ni Ollama.
- No requiere PyTorch en tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media F1, 3 marcas) | Licencia | Tamano de descarga |
|---|---|---|---|---|---|
| ADA Text Fixer v0.3 | no disponible (encoder recortado a 9 capas) | no disponible | Tamil 86,4 / Inglés 82,8 | CC BY 4.0 | 107 MB |
| 1-800-BAD-CODE (xlm-roberta_punctuation_fullstop_truecase) | no disponible | no disponible | Tamil 78,3 (referencia del autor) | no disponible | 1.112 MB |
| Horizon-Labs (multilingual-punctuation-truecase-base) | no disponible | no disponible | Inglés 81,2 (referencia del autor) | no disponible | 1.230 MB |

La ventaja declarada de ADA Text Fixer v0.3 es el tamaño (aproximadamente una décima parte de los comparadores) con F1 superior en las tres marcas evaluadas en ambos idiomas. En noticias, según admite el autor, el inglés queda a la par de Horizon-Labs (76,7 frente a 77,9) y el tamil a la par de 1-800-BAD-CODE (73,1 frente a 72,4), pero con interrogantes más débiles en tamil en ese dominio (73,5 frente a 79,5).

## Limitaciones y advertencias

- Las comas son en parte cuestión de criterio; es previsible que disienta en algunas.
- No corrige palabras mal reconocidas por el ASR, salvo las erratas claras del tamil tratadas por la lista léxica; en inglés la corrección ortográfica está desactivada por defecto.
- Las expresiones de tiempo salen como dos números ("ten thirty" pasa a "10 30") y se eliminan los ceros a la izquierda ("zero eight" pasa a 8).
- Las noticias son el dominio más difícil: en inglés queda ligeramente por debajo de Horizon-Labs en noticias (76,7 frente a 77,9); en tamil pierde en interrogantes frente a 1-800-BAD-CODE (73,5 frente a 79,5), aunque ese conjunto de noticias en tamil se usó también para ajustar.
- El test de tamil es texto sanitario con solo 35 interrogantes, lo que reduce la potencia estadística de esa métrica.
- Solo tamil e inglés; en texto mixto, las palabras inglesas dentro de una frase en tamil no reciben mayúsculas.
- No se documentan tasa de alucinación ni sesgos específicos (no disponible), si bien al no poder añadir ni eliminar palabras el riesgo de contenido inventado se limita a marcas y capitalización.
- Restricciones de licencia: modelo bajo CC BY 4.0 (atribución obligatoria), código MIT, modelo base MuRIL bajo Apache 2.0 y uso sujeto, según el autor, a las condiciones de las fuentes de los datasets (Bharat Parallel Corpus Collection con términos distintos por fuente; FineWeb y FineWeb-2 bajo ODC-BY 1.0).
- No se ha publicado información sobre licencia o condiciones de los modelos comparadores (no disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-text-fixer
- Perfil del autor: https://huggingface.co/abishek-aiml
- Paquete PyPI: https://pypi.org/project/ada-speech/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset de test (benchmark): https://huggingface.co/datasets/abishek-aiml/ada-punctuation-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/abishek-aiml/ada-punctuation-train
- Modelo base: https://huggingface.co/google/muril-base-cased
- Comparador 1-800-BAD-CODE: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Comparador Horizon-Labs: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-base

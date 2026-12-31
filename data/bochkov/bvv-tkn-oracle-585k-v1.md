# Bochkov/BVV-TKN-Oracle-585K-v1

## Resumen

BVV-TKN-Oracle-585K-v1 es un artefacto de tokenizer independiente, no un modelo neuronal. Lo desarrolla el usuario Bochkov y se publica bajo el identificador Bochkov/BVV-TKN-Oracle-585K-v1 en Hugging Face. Su proposito es servir como referencia de segmentacion exacta con el minimo numero de tokens posible sobre un vocabulario de bytes fijo de 585.741 entradas, combinando coincidencia Aho-Corasick con programacion dinamica de camino minimo.

El problema que aborda es la evaluacion intrinseca de tokenizers multilingues: permite comparar cuanto comprime realmente un vocabulario dado antes de entrenar un modelo neuronal, y ofrece una cota exacta de segmentacion frente a heuristicas como greedy o reverse. Es relevante porque separa la calidad del vocabulario de los efectos del entrenamiento posterior y porque da una referencia reproducible con reconstruccion exacta de bytes.

El repositorio contiene unicamente datos de vocabulario, configuracion y el script de referencia `bvv_oracle.py`; no incluye pesos neuronales, no requiere GPU y no se carga como un `tokenizer.json` estandar de Hugging Face. El tamano del repositorio figura como 0,0 GB y no se han registrado descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer basado en diccionario con Aho-Corasick y programacion dinamica de camino minimo (no es un modelo neuronal) |
| Parametros totales | No aplica (no contiene pesos neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de secuencia con ventana de contexto) |
| Tipos de cuantizacion | No aplica (artefacto de tokenizer, sin pesos que cuantizar) |
| Idiomas soportados | Multilingue a nivel de bytes UTF-8; evaluado en 40 ediciones de Wikipedia, con evaluacion primaria en ruso, ingles y chino; no se declara una lista cerrada de idiomas |
| Licencia | No disponible |
| Formato de pesos | No aplica; vocabulario y configuracion en el repositorio, mas script Python `bvv_oracle.py`. No es compatible con `tokenizer.json` estandar |

Datos adicionales del artefacto: version 1.0, vocabulario ordinario de 585.741 entradas, alfabeto inicial de 256 bytes, 0 tokens especiales registrados, normalizacion identidad, pre-tokenizacion por regex deshabilitada, sin entrenamiento adicional de frecuencias de pares, sin merges BPE binarios.

## Arquitectura y entrenamiento

El artefacto implementa un tokenizer de diccionario sobre bytes. La segmentacion en modo `optimal` enumera todas las coincidencias del vocabulario mediante Aho-Corasick y resuelve un problema de camino minimo con programacion dinamica, obteniendo la segmentacion con el menor numero de entradas de vocabulario para unos bytes de entrada fijos. Los tres modos disponibles (`optimal`, `greedy` y `reverse`) comparten exactamente las mismas entradas de vocabulario y los mismos identificadores; los 256 primeros identificadores corresponden a bytes individuales.

No hubo entrenamiento de frecuencias de pares sobre un corpus adicional: el vocabulario proviene de tokenizers previamente entrenados y publicados, y el pipeline de investigacion incluye extraccion canonica de vocabulario de bytes, analisis de soporte entre tokenizers, recuperacion de prerrequisitos UTF-8 y construccion de vocabulario con presupuesto fijo. Las variantes ejecutables de BPE usan evidencia de ranking normalizada de las fuentes y construccion de merges ordenada por dependencias. Las mediciones de validacion se usaron para desarrollo y seleccion de configuracion.

## Capacidades

- Codificacion y decodificacion exacta a nivel de bytes UTF-8, con cero fallos de reconstruccion en 9.919 documentos comprobados.
- Segmentacion optima exacta (minimo numero de tokens) en modo `optimal`.
- Segmentacion heuristica con coincidencia hacia delante (`greedy`) y hacia atras (`reverse`) como lineas base comparables.
- Evaluacion intrinseca multilingue de eficiencia de representacion, medida en bytes por token (BPT).
- Cubre sistemas de escritura latinos, cirilicos, arabes, indicos, de Asia oriental y otros en el conjunto de 40 idiomas.
- No incluye soporte de tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un artefacto de tokenizacion.
- No incluye vision, audio ni modo de razonamiento; no hay etiquetas think.

## Casos de uso

- Evaluacion comparativa de tokenizers: medir BPT macros sobre un corpus multilingue fijo para decidir que vocabulario conviene usar antes de invertir en entrenamiento, sabiendo que el modo `optimal` da la cota inferior de tokens alcanzable con ese vocabulario.
- Investigacion de composicion de vocabulario: analizar que entradas del diccionario de 585.741 elementos se usan realmente y cuales aportan cobertura UTF-8, con soporte para tareas de recuperacion de prerrequisitos de codificacion.
- Estudios sobre Unicode y segmentacion a nivel de bytes: comprobar el comportamiento con 581.112 entradas UTF-8 validas independientes y 4.629 entradas incompletas que requieren combinacion con otros bytes.
- Experimentos controlados de entrenamiento de modelos de lenguaje: usar el tokenizer como entrada fija para entrenar embeddings inicializados o adaptados de forma explicita, manteniendo constante la segmentacion entre ejecuciones.
- Reproducibilidad en entornos sin GPU: al depender solo de Python, `pyahocorasick` y `huggingface_hub`, se puede ejecutar en CPU para validaciones reproducibles anclando una revision exacta del repositorio.
- Demostraciones educativas sobre tokenizacion: comparar visualmente las diferencias de longitud entre `optimal`, `greedy` y `reverse` sobre ejemplos como ruso, ingles y chino.

## Benchmarks y rendimiento

Evaluacion primaria (Wikipedia, instantanea de noviembre de 2023, ruso, ingles y chino):

| Metrica | Valor |
|---|---:|
| Bytes por token, ruso | 6,823268 |
| Bytes por token, ingles | 4,842842 |
| Bytes por token, chino | 4,748309 |
| Macro BPT | 5,322462 |
| Documentos | 1.437 |
| Bytes UTF-8 de entrada | 6.299.068 |
| Tokens | 1.183.649 |
| Fallos de reconstruccion exacta | 0 |

Evaluacion multilingue adicional (40 idiomas):

| Metrica | Valor |
|---|---:|
| Documentos | 8.482 |
| Bytes UTF-8 de entrada | 43.201.608 |
| Tokens | 8.118.770 |
| Macro BPT | 5,281052 |
| BPT mediano por idioma | 5,118440 |
| BPT percentil 10 | 4,014890 |
| Fallos de reconstruccion exacta | 0 |

Comparacion de algoritmos de segmentacion con el mismo vocabulario:

| Algoritmo | Tokens TRI | Macro BPT TRI | Tokens XL40 | Macro BPT XL40 |
|---|---:|---:|---:|---:|
| optimal | 1.183.649 | 5,322462 | 8.118.770 | 5,281052 |
| greedy | 1.187.209 | 5,306508 | 8.190.857 | 5,234674 |
| reverse | 1.188.757 | 5,299576 | 8.199.406 | 5,229286 |

Verificacion del vocabulario:

| Comprobacion | Resultado |
|---|---:|
| Alfabeto completo de bytes individuales | 256/256 |
| Entradas UTF-8 validas independientes | 581.112 |
| Entradas UTF-8 incompletas independientes | 4.629 |
| Documentos primarios comprobados | 1.437 |
| Documentos adicionales comprobados | 8.482 |
| Documentos totales comprobados | 9.919 |
| Fallos de reconstruccion exacta | 0 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K y similares) porque el artefacto no es un modelo neuronal. El autor advierte que estas mediciones miden eficiencia representacional intrinseca y no establecen calidad de modelo aguas abajo ni rendimiento de inferencia.

## Requisitos de hardware

- Inferencia en CPU: el artefacto no requiere GPU; el propio autor indica "GPU required: No".
- VRAM estimada: no aplica al no existir pesos neuronales. El coste en memoria lo determina la carga del diccionario de 585.741 entradas y las estructuras de Aho-Corasick en RAM, no cuantificadas en la informacion disponible.
- GPU recomendadas: no disponibles ni necesarias.
- Compatibilidad con GPU de consumo: no aplica; no hay requisito de acelerador.
- Opciones de despliegue: script Python propio `bvv_oracle.py` con las dependencias `pyahocorasick` y `huggingface_hub`; el metodo `from_pretrained()` descarga solo vocabulario y configuracion y no ejecuta codigo remoto. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ni carga como `tokenizer.json` estandar.
- Latencia y throughput: no disponible. El autor senala que la implementacion de referencia busca sobre todo analisis offline y experimentos controlados, y que la segmentacion global optima puede revisar fronteras de tokens anteriores cuando se anade texto.

## Comparativa con modelos similares

| Aspecto | BVV-TKN-Oracle-585K-v1 | Tokenizers BPE de referencia | Tokenizers por frases o WordPiece |
|---|---|---|---|
| Tipo | Diccionario de bytes con segmentacion exacta por DP | Aprendizaje de merges por frecuencias de pares | Vocabulario de subpalabras con heuristicas |
| Tamano de vocabulario | 585.741 entradas | Habitualmente miles a cientos de miles | Habitualmente decenas de miles |
| Segmentacion optima exacta | Si, via Aho-Corasick y camino minimo | No garantizada | No garantizada |
| Reconstruccion exacta de bytes | Si, 0 fallos en 9.919 documentos | Depende de byte fallback | No siempre |
| Requiere entrenamiento sobre corpus | No para frecuencias de pares | Si | Si |
| Disponibilidad | Repositorio publico sin descargas ni likes registrados | Amplia | Amplia |
| Licencia | No disponible | Variable segun proyecto | Variable |

El autor no proporciona comparativas numericas directas frente a tokenizers concretos; los unicos puntos de comparacion publicados son sus propios modos `optimal`, `greedy` y `reverse`.

## Limitaciones y advertencias

- El artefacto contiene solo un tokenizer: no genera texto, no razona y no puede usarse como modelo de lenguaje por si mismo.
- No es compatible con `tokenizer.json` estandar de Hugging Face; requiere el script de referencia y sus dependencias.
- La licencia no figura en la informacion disponible, por lo que no se puede confirmar el permiso de uso comercial.
- Los modos `optimal` y similares operan sobre una segmentacion de bytes sin restricciones; la optimalidad se refiere al vocabulario fijo, no a un limite matematico universal de compresion del lenguaje.
- La segmentacion global optima es no causal: anadir texto al final puede cambiar fronteras de tokens en posiciones anteriores, lo que la hace inadecuada para flujos de decodificacion en tiempo real sin analisis offline.
- El vocabulario contiene 4.629 entradas UTF-8 incompletas que no son cadenas Unicode validas por si solas y dependen del contexto de bytes.
- No se han publicado mediciones de calidad aguas abajo ni de rendimiento de inferencia; los BPT reportados no deben extrapolarse a calidad de modelos entrenados con este tokenizer.
- No se declara una lista cerrada de idiomas soportados ni una licencia, y el repositorio muestra 0 descargas y 0 likes, lo que reduce la evidencia de uso en produccion.
- Existen sesgos potenciales derivados de las fuentes de vocabulario (tokenizers previamente entrenados y Wikipedia), aunque no se detallan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Oracle-585K-v1
- Dataset de evaluacion: https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia arXiv del tag del repositorio: arxiv:2612.48750 (no verificada)

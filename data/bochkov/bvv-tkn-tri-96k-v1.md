# Bochkov/BVV-TKN-Tri-96K-v1

## Resumen

BVV-TKN-Tri-96K-v1 es un tokenizador BPE de nivel de byte desarrollado por el usuario Bochkov, publicado en Hugging Face bajo el repositorio `Bochkov/BVV-TKN-Tri-96K-v1`. Forma parte de la línea de investigación BVV-TKN (Aggregate · Schedule · Merge) y constituye una configuración compacta y especializada del tokenizador equilibrado BVV-TKN, con un vocabulario ordinario de 98.304 entradas y 98.048 merges BPE binarios. No es un modelo de lenguaje: el repositorio contiene únicamente el artefacto `tokenizer.json`, sin pesos neuronales preentrenados.

El problema que aborda es el de construir un vocabulario multilingüe equilibrado por escritura (ruso, inglés y chino como idiomas principales, con validación añadida en 40 idiomas) sin recurrir a entrenamiento adicional de frecuencias sobre un corpus nuevo. El pipeline parte de vocabularios ya publicados de tokenizadores existentes y los destila en un prefijo ejecutable de tamaño reducido, pensado para experimentos donde el presupuesto de matriz de embeddings y de capa de salida está restringido.

Su relevancia actual reside en su carácter reproducible y verificable: declara 0 fallos de reconstrucción exacta en 9.919 documentos de Wikipedia (1.437 en el conjunto primario ru/en/zh y 8.482 en el conjunto ampliado de 40 idiomas), con una métrica macro BPT (bytes por token) de 4,509876 en el conjunto primario y 3,517523 en el ampliado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de nivel de byte (script-balanced / merge-prefix extraction) |
| Parametros totales | No aplica (artefacto de tokenizador, sin pesos neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ruso, ingles y chino (evaluacion principal); validado en 40 idiomas en evaluacion adicional |
| Licencia | No disponible |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`) |

Propiedades adicionales declaradas en la model card:

| Propiedad | Valor |
|---|---|
| Version | 1.0 |
| Rol | Configuracion compacta especializada |
| Vocabulario ordinario | 98.304 |
| Merges BPE binarios | 98.048 |
| Alfabeto inicial de bytes | 256 |
| Tokens especiales registrados | 0 |
| Normalizacion | Identidad |
| Pre-tokenizacion por regex | Deshabilitada |
| Entrenamiento adicional de frecuencias | Ninguno |
| Pesos neuronales requeridos | No |
| GPU requerida | No |
| Entradas UTF-8 validas independientes | 96.209 |
| Entradas UTF-8 incompletas independientes | 2.095 |

## Arquitectura y entrenamiento

El artefacto implementa un BPE de nivel de byte cuyo alfabeto inicial cubre los 256 valores de byte individuales, sin normalizacion (identidad) y sin pre-tokenizacion por expresion regular. Los 98.048 merges binarios se construyen mediante extraccion de prefijos de merges con dependencias ordenadas, usando evidencia de rangos normalizada procedente de tokenizadores fuente ya publicados, no de un corpus nuevo. El pipeline de investigacion BVV-TKN incluye extraccion canonica de vocabulario de bytes, analisis de soporte entre tokenizadores, recuperacion de prerrequisitos UTF-8 y construccion de vocabulario con presupuesto fijo.

Durante la construccion no se uso ningun corpus de texto adicional para entrenamiento directo de frecuencias de pares; las mediciones de validacion sirvieron para informar el desarrollo y la seleccion de configuracion. Los vocabularios fuente citados incluyen artefactos de repositorios como Kimi-K3.1-Pro, DeepSeek-V4-Pro, LongCat-2.5 y Ergo, entre otros que la model card no detalla por completo. Las comprobaciones de verificacion reportan alfabeto completo 256/256, 9.919 documentos verificados y 0 fallos de reconstruccion exacta.

## Capacidades

- Codificacion y decodificacion exacta de texto UTF-8 a nivel de byte, con reconstruccion verificada sin perdidas (0 fallos en 9.919 documentos).
- Segmentacion multilingue equilibrada por escritura, con cobertura declarada de alfabetos latino, cirilico, arabe, indic y de Asia oriental.
- Vocabulario compacto de 98.304 entradas ordinarias, adecuado para experimentos con presupuestos reducidos de embeddings y capa de salida.
- Funcionamiento sin PyTorch, sin GPU y sin implementaciones remotas de tokenizador: solo requiere `tokenizers` y `huggingface_hub`.
- Registro de 0 tokens especiales: no incluye BOS, EOS, PAD ni simbolos de control de chat, ni plantilla conversacional.

## Casos de uso

- Evaluacion intrinseca de tokenizadores multilingues: permite medir bytes por token sobre corpus paralelos o por idioma y comparar configuraciones de vocabulario con una metrica reproducible (BPT macro).
- Investigacion de composicion de vocabulario: sirve para estudiar como cambia la cobertura de escrituras al recortar un vocabulario equilibrado a un prefijo de 98.304 entradas frente a versiones mayores de la familia BVV-TKN.
- Experimentos de segmentacion byte-level y Unicode: su normalizacion identidad y la ausencia de pre-tokenizacion regex permiten aislar el efecto de los merges frente a heuristicas de pre-tokenizacion.
- Entrenamiento controlado de modelos de lenguaje pequeños: al no existir pesos asociados, se puede inicializar desde cero o adaptar explicitamente matrices de embeddings para estudiar el efecto del vocabulario en modelos de investigacion.
- Demostraciones educativas de BPE: el codigo de inicio rapido muestra encode/decode en pocas lineas sin dependencias pesadas, util para docencia sobre tokenizacion.
- Auditoria de artefactos de tokenizador: los informes de reconstruccion exacta y el desglose de entradas UTF-8 validas e incompletas permiten verificar integridad antes de integrar el tokenizador en un pipeline.

## Benchmarks y rendimiento

La model card publica mediciones de eficiencia intrinseca (bytes por token), no benchmarks de modelos de lenguaje. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Evaluacion primaria (ruso, ingles y chino; Wikipedia de noviembre de 2023):

| Idioma | Bytes por token |
|---|---:|
| Ruso | 5,749910 |
| Ingles | 4,185308 |
| Chino | 3,962594 |
| Macro BPT | 4,509876 |

| Metrica | Valor |
|---|---:|
| Documentos | 1.437 |
| Bytes UTF-8 de entrada | 6.299.068 |
| Tokens | 1.396.938 |
| Fallos de reconstruccion exacta | 0 |

Evaluacion multilingue adicional:

| Metrica | Valor |
|---|---:|
| Idiomas | 40 |
| Documentos | 8.482 |
| Bytes UTF-8 de entrada | 43.201.608 |
| Tokens | 12.208.825 |
| Macro BPT | 3,517523 |
| BPT mediano por idioma | 3,428916 |
| BPT percentil 10 | 2,588033 |
| Fallos de reconstruccion exacta | 0 |

La macro BPT se define como el reciproco de la media aritmetica de los recuentos de tokens por idioma divididos entre sus bytes UTF-8 de entrada correspondientes; un BPT mayor indica secuencias de tokens mas cortas para una misma cantidad de bytes. El conjunto de datos es el snapshot de noviembre de 2023 de `wikimedia/wikipedia`.

## Requisitos de hardware

- VRAM: no aplica. El tokenizador es una estructura de datos en CPU; no necesita GPU ni pesos neuronales.
- GPU recomendadas: ninguna; el propio autor declara que no se requiere GPU.
- Cabe en cualquier equipo: depende solo de `tokenizers` y `huggingface_hub`, y de espacio en disco para `tokenizer.json`.
- Opciones de despliegue: biblioteca `tokenizers` de Hugging Face (carga directa desde `tokenizer.json`); no procede el despliegue en vLLM, llama.cpp, Ollama o TGI porque no hay modelo neuronal asociado.
- Latencia y throughput: no se han publicado mediciones de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Criterio | BVV-TKN-Tri-96K-v1 | Tokenizadores fuente citados (Kimi-K3.1-Pro, DeepSeek-V4-Pro, LongCat-2.5, Ergo) |
|---|---|---|
| Tipo | Tokenizador BPE byte-level aislado | Tokenizadores integrados en modelos de lenguaje publicados |
| Vocabulario | 98.304 entradas ordinarias | No disponible en la informacion proporcionada |
| Contexto | No aplica | No disponible en la informacion proporcionada |
| Tokens especiales | 0 registrados | No disponible en la informacion proporcionada |
| Licencia | No disponible | No disponible en la informacion proporcionada |
| Pesos neuronales incluidos | No | Si (modelos completos) |
| Uso previsto | Investigacion y evaluacion intrinseca | Inferencia y entrenamiento de modelos |

No se dispone de datos suficientes en la informacion proporcionada para comparar el rendimiento de este tokenizador con alternativas concretas de la misma categoria (por ejemplo, tokenizadores BPE byte-level multilingues de otros proyectos) ni para comparar su BPT frente a ellos.

## Limitaciones y advertencias

- No se incluye ningun modelo neuronal preentrenado: el repositorio es solo un tokenizador.
- Los indices de tokens no son directamente compatibles con las matrices de embeddings de los modelos fuente; exigen inicializacion nueva o adaptacion explicita.
- No hay tokens especiales registrados (BOS, EOS, PAD ni simbolos de control de chat) ni plantilla conversacional.
- La evaluacion se realizo exclusivamente sobre articulos de Wikipedia; el comportamiento en otros dominios requiere evaluacion independiente.
- No se reclama ninguna calidad de modelo de lenguaje aguas abajo; una mejor compresion intrinseca no implica necesariamente mejor rendimiento del modelo.
- Los retests multilingues reutilizan los documentos de evaluacion originales y no constituyen conjuntos de prueba independientes nuevos.
- Las entradas de byte individual pueden no ser cadenas Unicode completas y validas por si mismas (2.095 entradas UTF-8 incompletas independientes).
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial requiere aclaracion previa con el autor.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el pipeline no esta informado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Tri-96K-v1
- Kimi-K3.1-Pro (proveedor de vocabulario fuente): https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/c51ef0766d2cef8b78c972f97710245f9866c939
- DeepSeek-V4-Pro (proveedor de vocabulario fuente): https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/tree/b5968e9190ef611bbf34a7229255be88a0e937c1
- LongCat-2.5 (proveedor de vocabulario fuente): https://huggingface.co/meituan-longcat/LongCat-2.5/tree/60032d966e6369b822f0e61d2eff01368d38b111
- Ergo (proveedor de vocabulario fuente): https://huggingface.co/Amazon-FMR/Ergo/tree/6c3135eb42c8ef2ae46eb693e1a503f57432ff26
- Dataset de evaluacion (Wikimedia Wikipedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia arXiv citada en las etiquetas del repositorio: arxiv:2612.48750 (contenido no disponible en la informacion proporcionada)

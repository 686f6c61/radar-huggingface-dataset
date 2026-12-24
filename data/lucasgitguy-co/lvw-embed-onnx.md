# Lucasgitguy-co/LvW-Embed-ONNX

## Resumen

LvW-Embed-ONNX es la version en formato ONNX de LvW-Embed, un modelo de embeddings multimodales derivado de EmbeddingGemma 2 al que se le ha reentrenado el codificador visual para que "lea" el texto presente en imagenes. Lo publica el usuario Lucasgitguy-co y esta orientado a la extraccion de caracteristicas (pipeline `feature-extraction`), con soporte para busqueda texto-imagen, similitud de frases, OCR y recuperacion de documentos visuales.

La propuesta tecnica es que un buscador con palabras sobre una pagina escaneada, una captura de pantalla, una diapositiva o un cartel encuentre esa imagen con mas frecuencia. Los embeddings de texto y audio son identicos a los de EmbeddingGemma 2 porque esos pesos no se tocaron, de modo que un indice de texto preexistente sigue siendo valido y los vectores de imagen caen en el mismo espacio de 768 dimensiones.

El codificador visual se entreno con dos profesores: Granite Embedding 748M vision r2 (multivector, fuerte en documentos) para texto renderizado y paginas, y Mistral Multimodal Embed 1B para fotos con texto. El autor advierte explicitamente de que la puerta de calidad fijada antes del entrenamiento no se supero: la busqueda de texto a pagina completa mejoro mucho con presupuesto de 560 tokens de imagen y los parrafos mejoraron en ambos presupuestos, pero la ganancia media de OCR quedo justo por debajo del objetivo de +5 y ViDoRe document QA empeoro a 560.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de embeddings multimodal basado en EmbeddingGemma 2 (codificador de texto, codificador visual y codificador de audio) |
| Parametros totales | no disponible (el repositorio ocupa 6,3 GB en todos los formatos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto visual de 280 y 560 tokens de imagen citado en la model card) |
| Tipos de cuantizacion | fp32, fp16, 8-bit (`quantized`) y 4-bit (`q4`, `q4f16`) por cada componente (modelo, vision encoder, audio encoder) |
| Idiomas soportados | multilingue (los conjuntos OCR de evaluacion cubren 17 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con ficheros `.onnx_data`), compatible con ONNX Runtime y transformers.js |
| Dimension del embedding | 768 |
| Libreria | transformers.js (el autor solo probo ONNX Runtime en Python) |
| Modelo base | google/embeddinggemma-2 |

## Arquitectura y entrenamiento

LvW-Embed mantiene la estructura de EmbeddingGemma 2 con tres codificadores separados: texto, vision y audio. Solo se reentreno el codificador visual; los ficheros de texto y audio se copiaron sin cambios desde el modelo base porque sus pesos son identicos. El vision encoder se entreno con destilacion desde dos profesores: Granite Embedding 748M vision r2, un modelo multivector especializado en documentos, para texto renderizado y paginas, y Mistral Multimodal Embed 1B para fotografias que contienen texto.

Los datos citados en la model card incluyen `wikimedia/wikipedia`, `google/docci` y `lmms-lab-encoder/TextCaps`. No se indica el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, que en un modelo de embeddings no seria el mecanismo habitual. La evaluacion OCR se hizo con 400 renders reservados por conjunto, en 17 idiomas, generados con fuentes DejaVu y Liberation y articulos de Wikipedia no usados en entrenamiento; la consulta es el titulo del articulo (30 % de las veces) o un fragmento de 5 a 10 palabras del texto visible (10 a 20 caracteres en chino, japones y coreano).

## Capacidades

- Generacion de embeddings multimodales en un espacio comun de 768 dimensiones para texto, imagen y audio.
- Extraccion de caracteristicas de imagen (`image-feature-extraction`) y busqueda texto-imagen.
- Similitud de frases (`sentence-similarity`) y recuperacion de documentos.
- Lectura del texto contenido en imagenes (OCR implicito) orientada a recuperacion visual de documentos.
- Recuperacion de documentos visuales (visual document retrieval), con presupuesto configurable de tokens visuales (280 o 560).
- Codificador de audio incluido en el repositorio, aunque el autor indica que no lo ha probado.
- Soporte multilingue en las consultas de recuperacion (17 idiomas en la evaluacion OCR).
- Compatible con la API de `transformers` (`AutoProcessor`) y con ONNX Runtime; se puede ejecutar en navegador mediante transformers.js sin cambios respecto a `onnx-community/embeddinggemma-2-ONNX`.
- Interoperabilidad con indices de texto existentes de EmbeddingGemma 2: los embeddings de texto coinciden exactamente (coseno 1.0).

## Casos de uso

- Busqueda de paginas escaneadas por contenido: el usuario escribe "factura con el importe total" y el modelo devuelve la imagen del escaneo cuyo texto contiene esa expresion, gracias al vision encoder reentrenado para texto renderizado y paginas.
- Recuperacion de capturas de pantalla en bases de conocimiento internas: se indexan capturas de herramientas y paneles con el ONNX de 4 bits o 8 bits y se consultan por palabras visibles en la interfaz.
- Indexado de diapositivas corporativas: embeddings de imagen de cada slide en el espacio de 768 dimensiones compartido con el texto, de modo que una consulta textual encuentra la slide que menciona el termino aunque el texto este dentro de una imagen.
- Busqueda sobre fotografias con rotulos o carteles: la parte del vision encoder destilada desde Mistral Multimodal Embed 1B cubre fotos con texto incrustado, util en catalogos, inventarios o inspeccion visual.
- Recuperacion visual de documentos (ViDoRe): integrable en pipelines RAG sobre PDF escaneados donde el texto no esta disponible como capa extraible.
- Deduplicacion y agrupacion de imagenes por contenido textual: al coincidir los embeddings de texto con EmbeddingGemma 2, se puede comparar la imagen con un corpus de texto existente sin reindexar.
- Despliegue en cliente ligero: al tener formato ONNX y un layout compatible con transformers.js, sirve para busqueda semantica en navegador o entornos edge sin servidor Python.
- Indexado mixto texto-imagen sobre un indice heredado: si ya hay un indice de EmbeddingGemma 2 para texto, basta agregar los vectores de imagen al mismo indice, porque el espacio vectorial es compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) porque el modelo es de embeddings, no generativo. La model card aporta medidas de paridad de cuantizacion y un resumen cualitativo de la evaluacion OCR.

Paridad de los ONNX frente al modelo safetensors, medida como coseno minimo del embedding final de imagen en dos imagenes de prueba (presupuestos 280 / 1120):

| Precision | Coseno minimo (280 / 1120) |
|---|---|
| fp32 | 1.0 / 1.0 |
| fp16 | 0.99999 / 0.99998 |
| 8-bit (`quantized`) | 0.9999 / 0.99996 |
| 4-bit (`q4`, `q4f16`) | 0.984 / 0.994 |
| Embeddings de texto (todas) | 1.0 exacto |

Resultados de recuperacion descritos por el autor (misma maquina Apple M4, mismo codigo para ambos modelos):

| Metrica | Resultado |
|---|---|
| Busqueda de texto a pagina completa (presupuesto 560) | mejora notable |
| Parrafos | mejora en ambos presupuestos (280 y 560) |
| Ganancia media de OCR | justo por debajo del objetivo de +5 |
| ViDoRe document QA a 560 | empeora |
| ViDoRe document QA a 280 | sin cambio significativo |

## Requisitos de hardware

- Tamanos de fichero reales del repo: modelo base fp32 1.034 MB, fp16 517 MB, 8-bit 299 MB, 4-bit 166 MB (`q4`) o 150 MB (`q4f16`); vision encoder fp32 640 MB, fp16 320 MB, 8-bit 224 MB, 4-bit 152 MB (`q4`) o 112 MB (`q4f16`); audio encoder fp32 1.118 MB en `.onnx_data`, 560 MB en fp16, 324 MB en 8-bit y 162-180 MB en 4 bits.
- VRAM estimada: perfil de extraccion de imagen con el modelo en 8 bits (~299 MB) mas el vision encoder en 8 bits (~224 MB) ronda los 0,5-1 GB de memoria, con margen para activaciones y buffer de ONNX Runtime. Con audio cargado se suma el codificador de audio (~324 MB en 8 bits o 1,1 GB en fp32).
- Configuracion de cuantizacion recomendada por el autor: fp32, fp16 u 8 bits para recuperacion; 4 bits cuesta precision y penaliza mas en presupuestos bajos de tokens de imagen.
- GPU recomendadas: no disponible de forma explicita; el perfil de memoria cabe con holgura en cualquier GPU consumer (GTX 1060 en adelante, RTX 3090, RTX 4090) y en portatiles, porque los pesos son del orden de megabytes.
- Opciones de despliegue: ONNX Runtime en Python (probado por el autor) y transformers.js en navegador (formatos y layout preparados; el autor indica que no lo ejecuto). Compatible con el mismo layout que `onnx-community/embeddinggemma-2-ONNX`, por lo que el codigo escrito para ese repositorio funciona cambiando el nombre.
- Latencia y throughput: no hay cifras publicadas. El autor indica que todas las mediciones de su tabla se ejecutaron en un Apple M4.

## Comparativa con modelos similares

| Modelo | Rol | Dimension | Licencia | Notas |
|---|---|---|---|---|
| LvW-Embed-ONNX | Embedding multimodal texto/imagen/audio | 768 | Apache 2.0 | Vision encoder reentrenado para leer texto en imagenes; puerta de calidad no superada segun el propio autor |
| google/embeddinggemma-2 | Embedding multimodal base | 768 | Apache 2.0 | Mismo text y audio; vision sin el reentrenamiento de LvW |
| onnx-community/embeddinggemma-2-ONNX | Conversion ONNX oficial de la comunidad | 768 | Apache 2.0 | Mismo layout de ficheros; LvW solo cambia los `vision_encoder*.onnx` |
| Granite Embedding 748M vision r2 | Embedding visual/multivector | no disponible | no disponible | Profesor de destilacion para paginas y texto renderizado |
| Mistral Multimodal Embed 1B | Embedding multimodal | no disponible | no disponible | Profesor de destilacion para fotos con texto |

## Limitaciones y advertencias

- El autor declara que la puerta de calidad definida antes del entrenamiento no se supero: la ganancia media de OCR queda por debajo del +5 objetivo y ViDoRe document QA retrocede con presupuesto de 560 tokens de imagen.
- La precision de imagen depende del presupuesto de tokens visuales: 280 o 560 soft tokens por imagen producen embeddings distintos; cambiar el presupuesto exige reindexar.
- La cuantizacion a 4 bits (`q4`, `q4f16`) degrada el embedding de imagen (coseno 0.984 a presupuesto 280); el autor recomienda fp32, fp16 u 8 bits para recuperacion.
- El codificador de audio esta copiado y presente, pero el autor indica explicitamente que no fue probado; no hay garantia de que la inferencia de audio funcione.
- Solo se verifico ONNX Runtime en Python; transformers.js no se llego a ejecutar en las pruebas del proyecto.
- La medicion de resultados se hizo exclusivamente en un Apple M4, sin comparativa en GPU, y no hay numeros publicados de latencia ni throughput.
- Los textos de OCR evaluados corresponden a renders con fuentes concretas (DejaVu, Liberation) y Wikipedia; el rendimiento en manuscritos, tipografias exoticas o baja resolucion no esta documentado.
- Riesgo de alucinacion no aplica del mismo modo que en modelos generativos, pero si existe riesgo de falsos positivos en la recuperacion cuando la imagen no contiene texto legible.
- Licencia Apache 2.0, permisiva para uso comercial; el modelo base es `google/embeddinggemma-2` y conviene revisar sus condiciones adicionales de uso aceptable si las hubiera.
- Sesgos derivados de los datasets de entrenamiento (Wikipedia, DocCI, TextCaps) en la cobertura lingueistica y tematica; no se documentan auditorias de sesgo.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Lucasgitguy-co/LvW-Embed-ONNX
- LvW-Embed (safetensors, sentence-transformers): https://huggingface.co/Lucasgitguy-co/LvW-Embed
- LvW-Embed-OpenVINO: https://huggingface.co/Lucasgitguy-co/LvW-Embed-OpenVINO
- LvW-Embed-GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Embed-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio ONNX de referencia: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
- Profesor de destilacion (documentos): https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Profesor de destilacion (fotos con texto): https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B

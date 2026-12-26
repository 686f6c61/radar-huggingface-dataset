# konradjr007/embeddinggemma-2-q4-ONNX

## Resumen

EmbeddingGemma 2 es un modelo de embeddings de Google DeepMind que proyecta texto (incluido codigo), imagenes, video y audio a un unico espacio compartido de 768 dimensiones a traves de mas de 100 idiomas. Esta ficha corresponde a una conversion a ONNX y cuantizacion en 4 bits realizada por onnx-community y redistribuida sin cambios por el usuario konradjr007, pensada para inferencia en navegador y en entornos con poca memoria mediante ONNX Runtime y Transformers.js.

El modelo base emplea Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a 512, 256 o 128 dimensiones sin reentrenamiento. La conversion separa tres grafos modulares (texto/fusion, audio y vision), de modo que la aplicacion solo carga las modalidades que necesita. El repo ocupa 0,5 GB e incluye unicamente los pesos q4 y los ficheros de configuracion y tokenizador, no los pesos en precision completa.

Su relevancia practica reside en la combinacion de multimodalidad, multilingue y formato ONNX cuantizado: permite busqueda semantica y similitud de frases en cliente o en servidores sin GPU dedicada, con un unico modelo para varias modalidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (backbone de texto y fusion, encoder de audio y encoder de vision, exportados a grafo ONNX) |
| Parametros totales | no disponible (pesos q4 del repo: 166 MB texto/fusion, 180 MB audio, 104 MB vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (4 bits) en todas las modalidades |
| Idiomas soportados | mas de 100 idiomas (multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_q4.onnx con pesos externos en .onnx_data; audio_encoder_q4.onnx; vision_encoder_q4.onnx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: se indica que es un modelo de embeddings multimodales con tres encoders modulares (texto con fusion, audio y vision) que convergen en un espacio compartido de 768 dimensiones. Se incorpora Matryoshka Representation Learning, que permite truncar la salida a 512, 256 o 128 dimensiones. El tokenizador es SentencePiece/BPE y el fichero tokenizer.json ocupa 31 MB.

No hay datos publicados en esta ficha sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas del entrenamiento. La unica informacion de proceso disponible es la relativa a la conversion: onnx-community genero los grafos ONNX y cuantizo a 4 bits; konradjr007 redistribuye esos ficheros sin modificaciones, con solo los pesos q4, el tokenizador y la configuracion.

## Capacidades

- Generacion de embeddings para similitud de frases (sentence-similarity) y recuperacion semantica.
- Embeddings multimodales: texto (incluido codigo), imagenes, video y audio en un espacio compartido de 768 dimensiones.
- Truncado MRL a 512, 256 y 128 dimensiones para ajustar coste de almacenamiento y comparacion.
- Cobertura multilingue en mas de 100 idiomas.
- Carga modular de encoders: es posible cargar solo texto, o anadir audio y vision segun la aplicacion.
- Inferencia en ONNX Runtime y en el navegador via Transformers.js (clase EmbeddingGemma2Model con dtype q4).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no contemplado; es un modelo de extraccion de embeddings, no generativo.

## Casos de uso

- Busqueda semantica en navegador: con Transformers.js y los grafos q4 se puede ejecutar el modelo en cliente para buscar en documentos o conocimiento local sin enviar datos a servidores.
- Busqueda code-to-code y code-to-text: al incluir codigo en el espacio comun, sirve para indexar repositorios y recuperar fragmentos por descripcion en lenguaje natural.
- Recuperacion aumentada (RAG) multilingue: generar embeddings de trozos de documentos en mas de 100 idiomas y consultar en otro idioma dentro del mismo espacio vectorial.
- Clasificacion de audio y busqueda por descripcion sonora: usando audio_encoder_q4 se pueden indexar clips de audio y buscar por texto o por otro audio.
- Busqueda visual y deduplicacion de imagenes: con vision_encoder_q4 se pueden comparar imagenes por similitud y agrupar duplicados o casi-duplicados.
- Recuperacion de video por contenido: al incorporar el tag de video, sirve para indexar fotogramas o segmentos y recuperarlos por consulta textual.
- Sistemas de recomendacion basados en similitud: usar embeddings truncados a 128d o 256d para reducir memoria y acelerar distancias coseno en indices vectoriales.
- Clasificacion ligera y clustering semantico en entornos edge: el formato q4 y la distribucion ONNX facilitan despliegue en dispositivos con CPU y poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria de los pesos q4: 166 MB para texto/fusion, 180 MB para audio y 104 MB para vision; alrededor de 0,5 GB en disco si se descargan todos los encoders.
- VRAM/RAM estimada para inferencia: el modelo puede ejecutarse solo en CPU; no se indican cifras de memoria de trabajo, pero con los encoders q4 deberia caber en menos de 1 GB por modalidad, sin confirmacion del autor.
- GPU recomendadas: no disponibles; no se requiere GPU para el uso previsto (ONNX Runtime).
- Compatibilidad con GPU consumer: si, aunque el formato esta orientado a CPU y navegador; la cuantizacion q4 no se indica como optimizada para kernels GPU especificos.
- Opciones de despliegue: ONNX Runtime (Python/JS), Transformers.js en navegador; no se indican soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Modalidades | Dimensiones | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| konradjr007/embeddinggemma-2-q4-ONNX | Texto, imagen, audio, video | 768 (MRL a 512/256/128) | no disponible | Apache 2.0 | ONNX q4 |
| google/embeddinggemma-2 | Texto, imagen, audio, video | 768 (MRL a 512/256/128) | no disponible | Apache 2.0 | no disponible |
| onnx-community/embeddinggemma-2-ONNX | Texto, imagen, audio, video | 768 (MRL a 512/256/128) | no disponible | Apache 2.0 | ONNX (varias precisiones) |

La diferencia entre los tres es de empaquetado y precision: este repo es un subconjunto q4 de los ficheros de onnx-community, con los pesos identicos y sin modificaciones. No se dispone de datos de benchmarks para comparar rendimiento entre precisiones.

## Limitaciones y advertencias

- No es una version oficial ni de Google DeepMind ni de onnx-community; es una redistribucion de ficheros ajenos.
- Solo se incluyen los pesos q4 (model_q4, audio_encoder_q4, vision_encoder_q4); no hay pesos en mayor precision para comparar calidad o hacer reajustes finos.
- La cuantizacion a 4 bits puede degradar la calidad de los embeddings respecto al modelo original; el autor no publica evaluacion al respecto.
- No se dispone de la longitud de contexto del modelo base, por lo que no puede planificarse el tamaño de chunk en RAG sin consultar la model card original.
- El modelo no genera texto ni razona; no debe usarse para tareas de generacion, agentes o tool calling.
- Riesgo de sesgos y de representaciones deficientes en idiomas minoritarios o en dominios muy especializados: no hay evaluacion publicada en esta ficha.
- El tokenizador (31 MB) y los grafos ONNX requieren un entorno que soporte ONNX Runtime; en navegador depende de Transformers.js y del soporte de la plataforma a los operadores del grafo.
- Licencia Apache 2.0 en el modelo base y en la conversion, segun el autor; conviene verificar el aviso de licencia de los repositorios originales antes de uso comercial en produccion.

## Enlaces

- https://huggingface.co/konradjr007/embeddinggemma-2-q4-ONNX
- https://huggingface.co/google/embeddinggemma-2
- https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
- https://www.apache.org/licenses/LICENSE-2.0

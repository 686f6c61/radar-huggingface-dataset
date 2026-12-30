# getwavery/primeline-whisper

## Resumen

primeLine Whisper es una conversion a formato GGUF y cuantizacion a 6 bits (Q6_K) del modelo de reconocimiento automatico del habla primeline/whisper-large-v3-turbo-german, publicado por el usuario getwavery. Se trata, por tanto, de un derivado cuantizado y no de un modelo entrenado desde cero: los pesos originales de primeLine se han transformado para su uso con el motor transcribe.cpp.

El modelo base deriva de la familia Whisper large-v3-turbo de OpenAI, adaptada al aleman, y conserva la tarea de transcripcion de audio a texto (pipeline automatic-speech-recognition). El repositorio ocupa 0,7 GB y los metadatos del Hub indican 808.904.208 parametros de pesos completos.

Su relevancia practica es acotada pero clara: ofrece una variante ligera y ejecutable en local de un modelo Whisper turbo especializado en aleman, con licencia Apache 2.0 y un unico fichero GGUF Q6_K listo para motores C++ de inferencia. La informacion disponible no incluye detalles de arquitectura, datos de entrenamiento, benchmarks ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), variante large-v3-turbo del modelo base; no se detallan capas ni dimensiones |
| Parametros totales | 808.904.208 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en Whisper se corresponde con ventanas de audio de 30 s, dato no confirmado en la informacion) |
| Tipos de cuantizacion | Q6_K (6 bits) |
| Idiomas soportados | No disponible (el nombre del modelo base indica aleman; no hay lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico fichero: `primeline-whisper-large-v3-turbo-german-Q6_K.gguf`) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de primeline/whisper-large-v3-turbo-german, que a su vez parte de la arquitectura Whisper large-v3-turbo. No se ha realizado ningun reentrenamiento: getwavery convirtio los pesos a GGUF y los cuantizo a Q6_K. La model card advierte explicitamente de que, al no haber reentrenamiento, la transcripcion puede diferir de la del modelo original.

No hay informacion disponible sobre el numero de tokens de audio empleados en el entrenamiento del modelo base, la composicion del dataset, el uso de tecnicas de ajuste (RLHF, DPO u otras) ni innovaciones tecnicas adicionales. Tampoco se detallan hiperparametros de la cuantizacion mas alla del tipo Q6_K.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) como tarea principal declarada en el pipeline.
- Especializacion en aleman segun el nombre del modelo base (no confirmada por una lista de idiomas en la ficha).
- Ejecucion en local mediante el motor transcribe.cpp, orientado a inferencia C++ de modelos Whisper en formato GGUF.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica / no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio generativo): no disponibles; el modelo solo procesa audio como entrada y produce texto.

## Casos de uso

- Transcripcion de reuniones en aleman en local: el fichero GGUF Q6_K puede cargarse con transcribe.cpp en un portatil o servidor sin GPU, permitiendo transcribir grabaciones sin enviar audio a servicios externos.
- Subtitulado de contenido en aleman: integracion del motor transcribe.cpp en un pipeline que procese ficheros de audio y genere texto con marcas temporales, aprovechando el bajo peso del modelo (0,7 GB de repositorio).
- Dictado por voz en aplicaciones de escritorio: al estar orientado a C++, puede embeberse en aplicaciones nativas para transcripcion en tiempo real con requisitos de memoria reducidos gracias a la cuantizacion Q6_K.
- Procesamiento por lotes de archivos de audio: el bajo consumo de recursos permite ejecutar varias instancias en paralelo en una maquina de CPU para transcribir volumenes grandes de grabaciones.
- Archivado y busqueda de audio: transcribir historicos de llamadas o grabaciones internas en aleman para indexarlos y hacerlos consultables por texto.
- Prototipado rapido de pipelines ASR: como derivado de Whisper large-v3-turbo, sirve para validar flujos de transcripcion en entornos con recursos limitados antes de pasar a modelos mayores o a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF Q6_K ocupa aproximadamente 0,7 GB (tamano del repositorio), por lo que la inferencia en CPU con memoria RAM del orden de 1-2 GB es plausible; no hay datos oficiales de consumo.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargarlo, aunque no hay confirmacion del autor.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, dado el tamano del fichero cuantizado.
- Opciones de despliegue: transcribe.cpp (motor indicado por el autor). Otros motores compatibles con GGUF para Whisper no se mencionan en la informacion disponible; llama.cpp, vLLM, Ollama o TGI no estan confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/primeline-whisper (Q6_K) | 808.904.208 | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face (615 descargas) |
| primeline/whisper-large-v3-turbo-german (original) | No disponible en la informacion | No disponible | No disponible | Apache 2.0 (segun la model card del derivado) | Hugging Face (referenciado como modelo base) |
| whisper-large-v3-turbo (OpenAI) | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion |

La informacion proporcionada no incluye datos de rendimiento ni especificaciones de los modelos comparables, por lo que la comparativa se limita a lo indicado.

## Limitaciones y advertencias

- Al ser una cuantizacion Q6_K de un modelo ya existente, la salida puede diferir de la del modelo original, tal como advierte el autor en la model card.
- No se ha reentrenado el modelo; cualquier limitacion del modelo base se hereda.
- No hay lista de idiomas oficial: el uso fuera del aleman no esta garantizado.
- No se han publicado benchmarks, por lo que el impacto de la cuantizacion en la tasa de error de palabra (WER) es desconocido.
- Riesgo de alucinacion propio de los modelos Whisper en segmentos de silencio o audio ruidoso; no hay datos especificos para esta variante.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion.
- El unico fichero es GGUF Q6_K; no se ofrecen otras precisiones (Q4, Q8, FP16) en la informacion disponible.
- El modelo tiene 0 likes y 615 descargas; no hay evidencia de validacion por la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/getwavery/primeline-whisper
- Modelo base: https://huggingface.co/primeline/whisper-large-v3-turbo-german
- Revision concreta del modelo base: https://huggingface.co/primeline/whisper-large-v3-turbo-german/tree/9e7012dad9247f07553aac8a99c4d50ad7c3d36d
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

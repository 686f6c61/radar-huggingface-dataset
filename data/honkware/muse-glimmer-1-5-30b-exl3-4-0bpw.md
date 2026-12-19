# Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-4.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por Honkware. El modelo base es un transformer denso de 30.000 millones de parametros y 52 capas con capacidad de vision (pipeline image-text-to-text), y esta version lo comprime a 4,0 bits por peso para reducir su huella en memoria hasta aproximadamente 16,5 GB.

La relevancia de esta ficha reside en que permite ejecutar un modelo multimodal de 30B en GPU de consumo de gama alta (24 GB de VRAM) sin renunciar a la modalidad de imagen y texto, algo inviable con los pesos en precision completa. La cuantizacion emplea un codebook `mul1`, 6 bits para las cabezas de atencion y 6 bits para el tower de vision, con 128 filas de calibracion sobre una mezcla de datos (c4, code, multilingual, technical, tiny, wiki).

La licencia declarada es Apache 2.0 y hereda los terminos del modelo base; la cuantizacion no anade restricciones adicionales. El repositorio no registra descargas ni likes en el momento de la consulta y la model card no documenta idiomas soportados ni datos de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (segun model card) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 4,0 bpw; cabezas a 6 bits; tower de vision a 6 bits; codebook `mul1` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | EXL3 (ExLlamaV3); tamano aproximado 16,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con 30.000 millones de parametros y soporte multimodal de imagen y texto. La cuantizacion EXL3 se aplica con 4,0 bits por peso, 6 bits para las cabezas, 6 bits para el tower de vision, 128 filas de calibracion y 2048 columnas de calibracion, usando datos de calibracion del paquete de exllamav3 (c4, code, multilingual, technical, tiny, wiki) y modo paralelo activado. La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y conversacion multimodal (image-text-to-text).
- Procesamiento de imagenes conjuntamente con texto, segun el pipeline declarado.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: con 16,5 GB de pesos, el modelo cabe en una GPU de 24 GB y permite conversaciones imagen-texto sin depender de APIs externas.
- Analisis de capturas y documentos escaneados: el pipeline image-text-to-text permite extraer informacion de imagenes y responder preguntas sobre ellas en un flujo local.
- Servidor compatible con OpenAI para prototipado: mediante TabbyAPI se expone el modelo como endpoint HTTP compatible con clientes OpenAI, util para integrar en aplicaciones existentes sin reescribir el cliente.
- Chat interactivo en interfaz web: con text-generation-webui y el loader ExLlamaV3 se puede desplegar una UI local para pruebas de prompts multimodales.
- Integracion en pipelines Python: la API directa de ExLlamaV3 permite embeber el modelo en scripts de procesamiento por lotes de imagenes y texto.
- Evaluacion comparativa de cuantizaciones: al existir una coleccion con varios bpw (2,5 a 6,0), este repositorio sirve para medir el compromiso entre calidad y memoria en un modelo de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,5 GB solo para los pesos en EXL3 a 4,0 bpw; hay que sumar la cache KV y los buffers de inferencia, por lo que se recomienda al menos 20-24 GB de VRAM.
- GPU recomendadas: RTX 3090/4090 (24 GB) para inferencia local; A100/H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como RTX 3090, RTX 4090 o RTX 5090, con margen limitado para contexto largo.
- Opciones de despliegue: TabbyAPI (servidor compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python de ExLlamaV3. No es compatible con llama.cpp, Ollama ni TGI, que no soportan el formato EXL3.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-4.0bpw | 30B (denso) | No disponible | EXL3 4,0 bpw (~16,5 GB) | Apache 2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B (base) | 30B (denso) | No disponible | Pesos originales | Apache 2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-exl3-6.0bpw | 30B (denso) | No disponible | EXL3 6,0 bpw (~24 GB) | Apache 2.0 | Hugging Face (Honkware, en cola) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4,0 bpw introduce perdida de precision respecto al modelo base; no hay benchmarks publicados que cuantifiquen esa degradacion.
- El modelo base no documenta idiomas soportados, por lo que el rendimiento multilingue es incierto.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos y la documentacion de seguridad del repositorio base.
- El formato EXL3 limita el despliegue a ExLlamaV3, TabbyAPI y text-generation-webui; no es portable a llama.cpp, Ollama ni TGI.
- La model card marca `inference: false`, lo que puede indicar que el repositorio no esta verificado para inferencia directa en el Hub.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de su funcionamiento en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant (herramienta de cuantizacion): https://github.com/Honkware/blockquant

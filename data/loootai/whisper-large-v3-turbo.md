# loootai/whisper-large-v3-turbo

## Resumen

`loootai/whisper-large-v3-turbo` es un espejo (mirror) del modelo de reconocimiento automatico del habla Whisper large-v3-turbo de OpenAI, en su variante cuantizada y convertida a ONNX. Lo publica el usuario `loootai` con el unico proposito de servir como copia estable de los ficheros que descarga la herramienta local `freefall` (https://github.com/walidboulanouar/freefall), de modo que la descarga no se rompa si cambia el historial del repositorio original.

No se trata de un modelo nuevo ni de un fine-tuning: los ficheros son identicos byte a byte a los de `onnx-community/whisper-large-v3-turbo` en la revision `360ebcde2559d60bb474678be3c1de9ef347d01a`, con hashes SHA-256 verificables incluidos en la model card. El repositorio pesa 1,1 GB y contiene dos grafos ONNX cuantizados: el encoder (unos 645 MB) y el decoder fusionado (unos 440 MB).

Su relevancia es practica para desarrolladores que necesitan transcripcion de voz local sin depender de la disponibilidad del repositorio upstream. Al ser un espejo sin modificaciones, hereda todas las caracteristicas del modelo original de OpenAI bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper), exportado a ONNX |
| Parametros totales | No disponible en la informacion proporcionada (el modelo original Whisper large-v3-turbo tiene 809 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | ONNX cuantizado (encoder y decoder en ficheros `*_quantized.onnx`); no se detalla el esquema exacto |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/encoder_model_quantized.onnx`, `onnx/decoder_model_merged_quantized.onnx`), mas `config.json`, `vocab.json` y `added_tokens.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder disenado para reconocimiento automatico del habla. La variante "turbo" reduce el numero de capas del decoder respecto a Whisper large-v3 para acelerar la inferencia manteniendo calidad cercana. En este repositorio concreto el modelo se distribuye exclusivamente como grafos ONNX cuantizados: un encoder y un decoder fusionado (`decoder_model_merged_quantized.onnx`), pensados para ejecucion en runtime ONNX (por ejemplo, ONNX Runtime) en local.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO en la informacion disponible; al ser un espejo, esos detalles corresponden al modelo original de OpenAI. Tampoco se documentan innovaciones tecnicas adicionales en este repositorio, salvo la propia conversion a ONNX cuantizado realizada por `onnx-community`. Los hashes SHA-256 de cada fichero estan listados en la model card para verificar la integridad de la copia.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) a partir de audio.
- Transcripcion local sin conexion mediante runtime ONNX.
- Ejecucion en CPU o GPU segun el proveedor de ejecucion de ONNX Runtime.
- Integracion en la herramienta `freefall` para transcripcion local.
- No se documentan capacidades de traduccion, diarizacion, tool calling, agentes, vision ni audio adicionales en la informacion disponible.
- No se documenta soporte multilingue explicito en este repositorio (aunque el modelo original Whisper large-v3-turbo es multilingue).

## Casos de uso

- Transcripcion local en aplicaciones de escritorio: usar los grafos ONNX con ONNX Runtime para convertir audio a texto sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Integracion en `freefall`: el proposito declarado del repositorio es servir de fuente estable para la descarga de ficheros de esta herramienta de speech-to-text local.
- Pipelines de accesibilidad: generar subtitulos o transcripciones de grabaciones en tiempo diferido en equipos sin GPU dedicada, aprovechando la cuantizacion ONNX.
- Procesamiento por lotes de audio archivado: transcribir grandes volumenes de grabaciones (reuniones, entrevistas) en servidores CPU con ONNX Runtime.
- Prototipado de asistentes de voz: base para experimentar con transcripcion local antes de integrar un LLM para respuestas.
- Reproducibilidad en CI/CD: fijar una copia con hashes SHA-256 conocidos para pruebas automatizadas que dependan de un modelo de speech-to-text estable.
- Aplicaciones offline en dispositivos edge: desplegar el modelo cuantizado en entornos con recursos limitados donde no se puede instalar PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,1 GB; los grafos ONNX cuantizados suman aproximadamente 1,08 GB (encoder ~645 MB, decoder ~440 MB), por lo que la inferencia requiere alrededor de 1-2 GB de memoria en funcion del runtime y del audio procesado.
- GPU recomendadas: no se especifican en la informacion disponible; al ser ONNX cuantizado puede ejecutarse en CPU y en GPU compatibles con ONNX Runtime (CUDA, DirectML, etc.).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 2 GB o mas de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integracion via `freefall`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio ONNX).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loootai/whisper-large-v3-turbo` (este) | No disponible (original ~809 M) | No disponible (audio 30 s en Whisper) | ONNX cuantizado | MIT | Espejo en HF, 0 descargas |
| `openai/whisper-large-v3-turbo` | ~809 M | Audio 30 s | Safetensors/PyTorch | MIT | Repositorio oficial de OpenAI |
| `onnx-community/whisper-large-v3-turbo` | ~809 M | Audio 30 s | ONNX (cuantizado y no cuantizado) | MIT | Repositorio comunitario de referencia |
| `openai/whisper-large-v3` | ~1.550 M | Audio 30 s | Safetensors/PyTorch | MIT | Repositorio oficial de OpenAI |

La diferencia clave de este repositorio frente a los anteriores es que no aporta cambios tecnicos: es una copia exacta con hashes verificables, pensada para garantizar disponibilidad. Frente a Whisper large-v3, la variante turbo reduce el tamano del decoder y acelera la inferencia a costa de una ligera perdida de calidad.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: cualquier limitacion del modelo original Whisper large-v3-turbo aplica igualmente aqui (sesgos en el reconocimiento de acentos, ruido de fondo, alucinaciones en audio silencioso o ambiguo).
- Riesgo de alucinacion: Whisper puede generar texto plausible en segmentos sin voz o con audio degradado.
- No se documentan idiomas soportados ni ventana de contexto en este repositorio; hay que consultar la documentacion del modelo original.
- La cuantizacion ONNX puede introducir una ligera degradacion de precision frente a los pesos originales en PyTorch.
- El repositorio tiene 0 descargas y 0 likes, y fue creado/actualizado en diciembre de 2026; su mantenimiento no esta garantizado.
- Aunque la licencia es MIT, conviene verificar los terminos del modelo original de OpenAI y de la conversion de `onnx-community` antes de uso comercial.
- No dispone de pipeline declarado en Hugging Face, por lo que no se puede cargar directamente con `transformers.pipeline` sin configuracion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loootai/whisper-large-v3-turbo
- Modelo original: https://huggingface.co/openai/whisper-large-v3-turbo
- Conversion ONNX de referencia: https://huggingface.co/onnx-community/whisper-large-v3-turbo
- Herramienta freefall: https://github.com/walidboulanouar/freefall

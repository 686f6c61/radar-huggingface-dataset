# ivanmisic/memoshore-hr-parla

## Resumen

memoshore-hr-parla es un modelo de reconocimiento automatico del habla (ASR) para croata, distribuido en formato GGML cuantizado a Q8_0 para su uso con whisper.cpp. No se trata de un entrenamiento nuevo: es una conversion de formato de los pesos afinados por GoranS en el modelo whisper-large-v3-turbo-hr-parla, realizada por el usuario ivanmisic para el proyecto Memoshore. Los pesos no se han reentrenado ni modificado, solo convertidos y cuantizados.

El modelo parte de Whisper large-v3-turbo de OpenAI, una variante reducida del decodificador de large-v3 que mantiene el codificador y recorta las capas del decodificador para acelerar la inferencia. Sobre esa base, el fine-tune de GoranS especializa el reconocimiento en croata, usando entre otros el corpus ParlaSpeech-HR. El resultado es un unico fichero binario de unos 874 MB listo para ejecutarse en CPU o GPU mediante whisper.cpp, sin necesidad de framework de deep learning.

Su relevancia es practica: cubre un idioma con poca representacion en los modelos ASR generalistas y lo empaqueta en un formato ligero y portable, adecuado para transcripcion local, sistemas embebidos o pipelines sin dependencias de Python. La licencia Apache-2.0 del fine-tune y la MIT del modelo base facilitan su integracion comercial, con la salvedad de los datos de entrenamiento heredados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible (variante turbo de large-v3; el repo pesa 0,9 GB en Q8_0) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | croata (hr) |
| Licencia | Apache-2.0 (fine-tune); pesos base Whisper bajo MIT |
| Formato de pesos | GGML binario (`ggml-hr-parla-q8_0.bin`) para whisper.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo: un transformer encoder-decoder con atencion completa, entrenado originalmente por OpenAI para transcripcion y traduccion multilingue sobre audio de 16 kHz dividido en ventanas de 30 segundos. La variante turbo reduce el numero de capas del decodificador respecto a large-v3, lo que disminuye el coste de decodificacion manteniendo el codificador. El fine-tune de GoranS ajusta estos pesos al croata; la model card upstream cita ParlaSpeech-HR (Ljubesic et al. 2022, CLARIN.SI, CC BY-SA 4.0) junto con datos no publicados por el autor del ajuste.

Esta publicacion concreta no incorpora entrenamiento adicional: Memoshore convirtio los pesos afinados a GGML y los cuantizo a Q8_0 con whisper.cpp, sin reentrenar ni alterar los pesos mas alla de la cuantizacion. Un detalle operativo relevante es que la configuracion de generacion del fine-tune fija `return_timestamps: false`, y la propia model card advierte de que la decodificacion con marcas de tiempo aproximadamente duplica la tasa de error, por lo que se recomienda decodificar sin timestamps.

## Capacidades

- Transcripcion de voz a texto en croata sobre audio de hasta 30 segundos por segmento.
- Ejecucion nativa en whisper.cpp, con soporte de CPU y aceleracion GPU segun la compilacion (CUDA, Metal, Vulkan, etc.).
- Inferencia sin dependencias de Python ni de frameworks de deep learning, a partir de un unico fichero binario.
- Segmentacion de audio largo mediante el propio pipeline de whisper.cpp (troceado en ventanas de 30 s).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada al croata; no se documenta traduccion a otros idiomas.

## Casos de uso

- Transcripcion de reuniones y entrevistas en croata: el modelo convierte audio en texto con un binario portable, adecuado para procesamiento por lotes en servidores sin GPU dedicada.
- Subtitulado sin marcas de tiempo: al decodificar con `return_timestamps: false` se evita el incremento de error documentado, util para generar transcripciones planas que luego se alinean con otra herramienta.
- Archivado y busqueda de contenido audiovisual: transcripcion de fondos de audio en croata para indexacion y busqueda textual en mediatecas o archivos institucionales.
- Asistentes de voz locales y privados: al ejecutarse en whisper.cpp sobre CPU, permite dictado o comandos de voz sin enviar audio a servicios en la nube.
- Investigacion en linguistica computacional: base reproducible para experimentos con ParlaSpeech-HR y para comparar variantes cuantizadas frente a los pesos originales en safetensors.
- Despliegue en dispositivos con recursos limitados: el fichero Q8_0 de 874 MB cabe en equipos de gama media y en entornos embebidos donde no es viable cargar el modelo completo en otro formato.
- Prototipado rapido de pipelines ASR: integracion en scripts o servicios en C/C++ mediante la API de whisper.cpp sin gestionar entornos de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente cuantifica el efecto de las marcas de tiempo (la decodificacion con timestamps aproximadamente duplica la tasa de error respecto a la decodificacion sin ellas), sin aportar cifras absolutas de WER.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q8_0 ocupa 874 MB; en ejecucion hay que sumar el estado de inferencia y el buffer de audio, por lo que conviene disponer de al menos 1,5-2 GB de memoria libre.
- GPU recomendadas: cualquier GPU con 2 GB o mas de memoria y backend whisper.cpp disponible (CUDA, Metal, Vulkan); no requiere A100 ni H100, que quedarian sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta moderna (RTX 3060, RTX 4060, RTX 4090, Apple Silicon con Metal, iGPU con Vulkan).
- Despliegue: whisper.cpp es la via prevista; tambien puede cargarse en herramientas compatibles con GGML. No se distribuyen pesos en safetensors ni GGUF en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware, del backend y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| memoshore-hr-parla (este) | variante turbo de large-v3 | 30 s por segmento | croata | Apache-2.0 (base MIT) | GGML Q8_0 |
| GoranS/whisper-large-v3-turbo-hr-parla | variante turbo de large-v3 | 30 s por segmento | croata | Apache-2.0 | safetensors (upstream) |
| OpenAI Whisper large-v3-turbo | variante turbo de large-v3 | 30 s por segmento | multilingue | MIT | safetensors, GGML, GGUF |
| OpenAI Whisper large-v3 | large-v3 completo | 30 s por segmento | multilingue | MIT | safetensors, GGML, GGUF |

Frente al fine-tune original de GoranS, este repositorio solo cambia el formato y la cuantizacion, por lo que la calidad deberia ser equivalente salvo el error introducido por Q8_0. Frente a Whisper large-v3-turbo de OpenAI, gana especializacion en croata a costa de renunciar al resto de idiomas. Frente a large-v3 completo, la variante turbo reduce coste de decodificacion con una perdida de precision que no se cuantifica en la informacion disponible.

## Limitaciones y advertencias

- Solo croata: no debe usarse para otros idiomas ni para traduccion.
- Decodificacion con marcas de tiempo: la model card advierte de que aproximadamente duplica la tasa de error; usar `return_timestamps: false`.
- Cuantizacion Q8_0: introduce una perdida de precision no medida respecto a los pesos originales en safetensors.
- Datos de entrenamiento parcialmente no publicados: el fine-tune upstream cita ParlaSpeech-HR (CC BY-SA 4.0) y datos no divulgados, lo que limita la trazabilidad y puede condicionar el uso comercial pese a la licencia Apache-2.0.
- Riesgo de alucinacion: como todo Whisper, puede generar texto plausible en tramos de silencio, ruido o audio musical.
- Sin benchmarks publicados: no hay cifras de WER que permitan evaluar la calidad frente a alternativas.
- Proyecto con nula traccion: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado; conviene validar el fichero y su SHA-256 antes de integrarlo en produccion.
- Atribucion: la licencia no implica respaldo de los autores originales del fine-tune ni de OpenAI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ivanmisic/memoshore-hr-parla
- Fine-tune de origen: https://huggingface.co/GoranS/whisper-large-v3-turbo-hr-parla
- OpenAI Whisper (codigo y pesos base): https://github.com/openai/whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
- ParlaSpeech-HR (CLARIN.SI): https://www.clarin.si/repository/xmlui/handle/11356/1494

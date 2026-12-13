# ggufvault/cohere-transcribe-2.0-GGUF

## Resumen

cohere-transcribe-2.0-GGUF es la distribucion cuantizada en formato GGUF del modelo CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp, generando cuatro variantes K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para despliegue local en Ollama, llama.cpp, LM Studio, Jan, KoboldCpp y Open WebUI.

El modelo base emplea la arquitectura CohereAsrV2ForConditionalGeneration (identificador cohere_asr_v2) y esta orientado a transcripcion de audio con marcas de tiempo a nivel de palabra y alineamiento forzado. Soporta ocho idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano y japones) y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que permite ejecutar transcripcion multilingue de forma totalmente local en hardware de consumo, sin depender de servicios en la nube.

Existe una discrepancia notable entre los metadatos: la model card del cuantizador declara 2,15B parametros para el modelo base, mientras que el campo safetensors del repositorio cuantizado registra 151.024.640 parametros (aproximadamente 151M). Esta ficha refleja ambos datos y advierte de la inconsistencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (cohere_asr_v2) |
| Parametros totales | 2,15B segun model card del cuantizador; 151.024.640 segun safetensors del repo (dato inconsistente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M; variantes iMatrix (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es CohereAsrV2ForConditionalGeneration, una variante especifica para generacion condicional orientada a tareas de reconocimiento del habla. El pipeline_tag del repositorio figura como text-generation, aunque las etiquetas y la model card lo describen como sistema ASR con soporte de marcas de tiempo por palabra y alineamiento forzado, lo que sugiere una formulacion encoder-decoder o similar que emite transcripciones token a token.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada. La cuantizacion se ha realizado mediante conversion estatica K-Quant en llama.cpp, con tamanos de archivo que van de 0,10 GB (Q4_K_M) a 0,16 GB (Q8_0), lo que resulta coherente con un modelo de aproximadamente 151M parametros y no con los 2,15B declarados en la model card.

## Capacidades

- Transcripcion automatica del habla (ASR) en ocho idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano y japones.
- Generacion de marcas de tiempo a nivel de palabra (word-timestamps).
- Alineamiento forzado (forced-alignment) para sincronizar transcripciones con audio.
- Generacion de texto condicionada por audio (formulacion conditional generation).
- Compatibilidad con endpoints OpenAI a traves de llama-server.
- Despliegue local en Ollama, llama.cpp, LM Studio, Jan, KoboldCpp y Open WebUI.
- Soporte de cuantizacion K-Quant e iMatrix para ajuste de calidad y memoria.
- No se documenta soporte explicito de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Transcripcion local de reuniones y entrevistas: el modelo puede convertir audio a texto en ingles, espanol, frances y otros idiomas soportados sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado automatico con marcas de tiempo: la capacidad de word-timestamps permite generar subtitulos SRT/VTT sincronizados para video, usando Q8_0 para maxima fidelidad o Q4_K_M para velocidad.
- Alineamiento forzado en corpus de audio: util para investigacion linguistica o para sincronizar transcripciones existentes con nuevas grabaciones, gracias a la funcion de forced-alignment.
- Asistentes de voz en aplicaciones de escritorio: integrable via Ollama o llama-server para dictado por voz en herramientas ofimaticas, con latencia baja por el reducido tamano de los archivos GGUF.
- Procesamiento por lotes en CPU: los tamanos de 0,10-0,16 GB permiten ejecutar transcripcion masiva en servidores sin GPU, usando llama.cpp con offload parcial o nulo.
- Atencion al cliente con analisis de llamadas: transcripcion de grabaciones multilingues para extraer texto y alimentar pipelines de analisis de sentimiento o busqueda, con despliegue en LM Studio o Jan para pruebas rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7-0,8 GB de RAM/VRAM minima segun la tabla de cuantizaciones de la model card (Q4_K_M a Q8_0).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6GB o superior, RTX 3060, RTX 4090) es suficiente por el reducido tamano de los pesos; tambien funciona en Apple Silicon via Metal.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 1 GB o mas de VRAM libre, e incluso en CPU pura.
- Opciones de despliegue: Ollama (`ollama run hf.co/ggufvault/cohere-transcribe-2.0-GGUF:Q4_K_M`), llama.cpp CLI y llama-server (endpoint compatible OpenAI), LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia muy rapida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-GGUF | 151M (safetensors) / 2,15B (model card) | no disponible | 8 | Apache 2.0 | GGUF |
| Whisper large-v3 (referencia) | ~1,55B | 30 s por ventana | ~99 | MIT | safetensors, GGUF, etc. |
| Whisper small (referencia) | ~244M | 30 s por ventana | ~99 | MIT | safetensors, GGUF, etc. |

La comparacion se ofrece solo como referencia de categoria ASR; no se dispone de datos de rendimiento comparativo del modelo cohere-transcribe-2.0 frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Inconsistencia de parametros: la model card declara 2,15B pero el campo safetensors del repositorio cuantizado indica 151M; conviene verificar el modelo base antes de dimensionar infraestructura.
- El pipeline_tag figura como text-generation aunque el modelo es ASR; algunas herramientas pueden clasificarlo de forma incorrecta.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; como todo sistema ASR, puede producir transcripciones erroneas en audio con ruido, acentos marcados o solapamiento de hablantes.
- La cobertura linguistica se limita a ocho idiomas; no se garantiza calidad fuera de ellos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base antes de despliegues en produccion.
- La cuantizacion Q4_K_M puede degradar ligeramente la precision en transcripcion respecto a Q8_0; para tareas de alineamiento fino se recomienda Q6_K o Q8_0.
- No hay informacion sobre longitud maxima de audio procesable ni sobre el contexto efectivo del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio iMatrix iQuants: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de caracteristicas de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Analisis de cuantizacion GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

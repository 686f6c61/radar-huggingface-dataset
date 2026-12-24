# milk-labs/one-percent_cohere-transcribe-2.0

## Resumen

One Percent es un modelo de reconocimiento automatico del habla (ASR) en ingles publicado por Milk Labs, consistente en una cuantizacion NF4 de cuatro bits con activaciones de 16 bits (W4A16) de Cohere Transcribe 2.0, el modelo base de CohereLabs. Incluye ademas un decodificador propio basado en riesgo bayesiano minimo (MBR) que combina una pasada voraz con 12 muestreos adicionales y selecciona el candidato con menor tasa de error de palabras. El objetivo es ofrecer transcripcion local de audio en una GPU NVIDIA compatible con BF16 con una huella de pesos muy reducida: 1,13 mil millones de parametros reportados por los metadatos del Hub y 2.147.146.103 parametros unicos en el checkpoint original.

La relevancia recae en dos frentes: la compresion agresiva de un modelo ASR de tipo FastConformer de 48 capas con decodificador Transformer de 8 capas, y la publicacion de todas las herramientas necesarias para reproducir la cuantizacion, verificar hashes y ejecutar el decodificador en lotes. El modelo solo soporta ingles, se distribuye bajo licencia Apache 2.0 y esta pensado para inferencia en Linux x86-64 con Python 3.12.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo Cohere Transcribe 2.0: encoder FastConformer de 48 capas y decoder Transformer de 8 capas |
| Parametros totales | 1.130.360.536 (pesos cuantizados); 2.147.146.103 parametros unicos en el checkpoint base, contando pesos atados una vez e incluyendo la cabeza de alineamiento |
| Parametros activos | No aplica, no es un modelo MoE |
| Longitud de contexto | No disponible como contexto de texto; audio troceado en ventanas de 35 segundos y generacion limitada a 448 tokens nuevos por trozo |
| Tipos de cuantizacion | NF4 con doble cuantizacion (W4A16 de 4 bits en pesos, 16 bits en activaciones) sobre 568 proyecciones lineales y 96 convoluciones punto a punto; resto de componentes en mayor precision |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con el checkpoint NF4 empaquetado (`model.safetensors`) y archivo comprimido sin perdida `mini-w4.mini` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Cohere Transcribe 2.0: un encoder de 48 capas FastConformer que procesa el audio y un decoder de 8 capas Transformer que genera el texto. Milk Labs no realizo entrenamiento adicional de pesos; unicamente aplico cuantizacion NF4 de doble nivel a 568 proyecciones lineales y 96 convoluciones punto a punto, dejando en mayor precision el subsampler, las convoluciones en profundidad y los embeddings de tokens atados.

El decodificador implementa un esquema de riesgo bayesiano minimo: una pasada voraz y, para los chunks con al menos cuatro palabras normalizadas y entropia media de tokens de 0,24940256178379058 o superior, 12 transcripciones extra con temperatura 0,8 a partir de la misma salida del encoder. Se elige el candidato con menor tasa media de error de palabras frente a los 13 (incluidos duplicados), con desempate a favor del voraz, despues por frecuencia y despues por orden de aparicion. La votacion usa palabras normalizadas en ingles, costes unitarios de edicion y no fusiona compuestos. La calibracion heredada del decodificador Mini uso 2.214 clips de AMI y 1.897 de LibriSpeech, aunque los registros archivados carecen de identificadores de enunciado, por lo que no se puede descartar solapamiento. La semilla de muestreo es 42 por llamada y el resultado depende de la composicion del lote, el dispositivo y las versiones de software.

## Capacidades

- Reconocimiento automatico del habla solo en ingles, con dos modos: verbatim (por defecto) y clean.
- Troceado automatico de audio largo en fronteras silenciosas dentro de ventanas de 35 segundos y union ordenada de los fragmentos.
- Preprocesado incluido: reduccion a mono y remuestreo a 16 kHz.
- Decodificacion MBR con votacion sobre 13 candidatos, sin texto de referencia ni modelo de lenguaje externo.
- Inferencia por lotes: acepta listas de arrays NumPy float32 de 16 kHz mono y devuelve los resultados agrupados y ordenados por entrada.
- Modo `--cache-weights` para reconstruir las matrices cuantizadas una sola vez en memoria de GPU en servicio por lotes.
- La interfaz devuelve unicamente texto; no hay salida de marcas de tiempo, diarizacion ni otras tareas.
- No dispone de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y llamadas en ingles: el modelo procesa audio largo troceandolo en ventanas de 35 segundos y concatena los fragmentos en orden, con el modo clean para eliminar muletillas y el verbatim para actas literales.
- Subtitulado de archivos de video y podcast en ingles: la entrada por lotes permite transcribir varios episodios en una sola carga del modelo y el decodificador MBR reduce errores en tramos con entropia alta.
- Dictado por voz en herramientas internas: el paquete de 1,13 mil millones de parametros en NF4 cabe en una GPU de gama media y ofrece reconocimiento local sin enviar audio a terceros.
- Analisis de grabaciones de atencion al cliente: la salida verbatim conserva el texto literal para auditoria y el troceado por silencios separa intervenciones sin necesidad de diarizacion.
- Servicio de transcripcion por API: el ejemplo de `decode(..., subbatch=64)` con reconstruccion cacheada de pesos esta pensado para servir lotes desde una H200, lo que permite desplegar el modelo como backend de un microservicio.
- Generacion de conjuntos de datos etiquetados en ingles: transcripcion masiva de clips para entrenar o evaluar modelos de reconocimiento del habla mediante la API por lotes y la salida JSON con campo `original` y traza `greedy`.
- Traduccion de audio a texto en entornos sin GPU: la alternativa hosting en navegador o API con clave de RapidAPI cubre pruebas y aplicaciones ligeras cuando no hay GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion sobre siete particiones publicas y advierte de que las puntuaciones deben tratarse como expuestas durante el desarrollo, pero no incluye numeros.

## Requisitos de hardware

- Requiere GPU NVIDIA compatible con BF16; el modelo no esta pensado para ejecucion en CPU en inferencia normal, aunque la restauracion del archivo comprimido `mini-w4.mini` se realiza en CPU.
- VRAM estimada para inferencia: no disponible en la documentacion proporcionada; el checkpoint pesa 1,22 GB en disco (`model.safetensors`) y el archivo comprimido 1,10 GB. El modo `--cache-weights` reconstruye las matrices cuantizadas en memoria de GPU y aumenta el consumo.
- Evaluacion de referencia mencionada: H200 con `subbatch=64` y `torch.backends.cuda.enable_cudnn_sdp(False)`.
- GPU recomendadas: no disponible en la documentacion; el requisito explicitado es BF16-supporting NVIDIA GPU.
- Encaje en GPU de consumo: no confirmado de forma explicita; con 1,13 mil millones de parametros en W4A16 y 1,22 GB de pesos en disco, el margen indica que podria encajar en GPU consumer con BF16, pero no hay lista de modelos soportados publicada.
- Despliegue: no requiere vLLM, llama.cpp, Ollama ni TGI; se usa el loader incluido (`recognize.py`, `mbr_decode.py`) con `huggingface_hub==2.7.0`, Python 3.12, Linux x86-64 y, para la restauracion del archivo comprimido, `g++` con soporte C++17 y `requirements-codec.txt`.
- Latencia y throughput: no disponibles; cada generacion esta limitada a 448 tokens nuevos por trozo y el decodificador realiza hasta 13 pasadas de generacion en chunks con entropia alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| One Percent (milk-labs) | 1,13 M cuantizados (2,15 M unicos en base) | ventanas de 35 s, 448 tokens por trozo | Ingles | Apache 2.0 | Hugging Face, demo web, API RapidAPI |
| Cohere Transcribe 2.0 (CohereLabs) | 2,15 M unicos | no disponible | Ingles | Apache 2.0 | Hugging Face |
| Whisper de OpenAI | no disponible | no disponible | Multilingue | Apache 2.0 en versiones abiertas | Hugging Face |
| Parakeet de NVIDIA | no disponible | no disponible | Ingles | no disponible | Hugging Face |

Nota: las cifras de los modelos alternativos no figuran en la informacion proporcionada; se listan solo como referencia de categoria y no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidad multilingue.
- Puede confundir nombres propios, numeros, codigo y habla con ruido; las transcripciones con consecuencias deben revisarse contra el audio.
- La conversion inicial de BF16 a W4A16 es con perdida; solo la restauracion del archivo comprimido es sin perdida.
- El decodificador usa un umbral de entropia heuristico y 12 muestreos con semilla fija 42; la composicion del lote, el dispositivo y las versiones de software pueden alterar el resultado.
- La votacion MBR esta calibrada con clips de AMI y LibriSpeech sin identificadores de enunciado, por lo que el solapamiento con datos de evaluacion no puede descartarse.
- No existe entrenamiento adicional de pesos por parte de Milk Labs; las limitaciones del modelo base se heredan.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del checkpoint base y la documentacion asociada.
- La version alojada en RapidAPI y la demo web pueden diferir del peso descargado; el plan gratuito cubre 30 minutos de audio mensuales.
- La interfaz devuelve solo texto: no hay marcas de tiempo ni diarizacion, lo que limita aplicaciones que necesiten alineamiento temporal.
- Requiere Linux x86-64 y Python 3.12 en entorno limpio; no se documentan otros sistemas operativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/milk-labs/one-percent_cohere-transcribe-2.0
- Modelo base Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revision base utilizada: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/48365bd792a8542f8a833ee468c261106a9dc80d
- Model card del base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/blob/48365bd792a8542f8a833ee468c261106a9dc80d/README.md
- Demo web: https://milklabs.dev/#try
- API RapidAPI: https://rapidapi.com/milk-labs-milk-labs-default/api/skim-transcription

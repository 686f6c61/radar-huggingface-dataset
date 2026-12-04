# boboo545/gocoran-modele

## Resumen

FastConformer-Quran (int8) en formato ORT es una conversion del modelo de reconocimiento automatico del habla (ASR) `saif96/itqan-fastconformer-quran-int8`, publicada por el usuario boboo545. El modelo realiza transcripcion de audio a texto especializada en recitacion coranica, empleando una arquitectura FastConformer cuantizada a int8. La conversion no altera los pesos originales: se limita a transformar el grafo ONNX al formato ORT que onnxruntime-web puede leer directamente, lo que reduce el consumo de memoria en dispositivos moviles.

El modelo forma parte de la aplicacion GoCoran, una app gratuita, sin publicidad ni funciones de pago, orientada a la recitacion del Coran. Su interes practico reside en que permite ejecutar ASR en el navegador o en dispositivos con recursos limitados (menciona explicitamente iPhone) mediante onnxruntime-web, sin necesidad de infraestructura de servidor.

Se distribuye bajo la licencia Quran-Lab No-Profit License 1.1, que restringe el uso a fines no lucrativos. El repositorio ocupa 0,2 GB e incluye el fichero `model_int8.ort` (174 871 968 bytes) y un `tokens.txt` con 1024 simbolos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (ASR), cuantizada a int8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible (orientado a recitacion coranica en arabe) |
| Licencia | Quran-Lab No-Profit License 1.1 (no lucrativa) |
| Formato de pesos | ORT (onnxruntime), fichero `model_int8.ort` de 174 871 968 bytes |

## Arquitectura y entrenamiento

El modelo base es un FastConformer, una variante de Conformer con atencion por bloques disenada para ASR, cuantizada a int8. La informacion proporcionada no detalla el numero de parametros, los datos de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de ajuste fino como RLHF o DPO. Tampoco se especifica la composicion del corpus de recitacion utilizado.

La innovacion relevante de esta publicacion no esta en el entrenamiento, sino en el empaquetado: la conversion a formato ORT mediante `onnxruntime.tools.convert_onnx_models_to_ort` con `--optimization_style Fixed` (onnxruntime 1.29) permite que onnxruntime-web lea los pesos directamente del fichero, reduciendo la memoria necesaria. El autor indica que los resultados son identicos a los del ONNX original y que la conversion se verifico.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio de recitacion coranica.
- Transcripcion a texto con un vocabulario de 1024 simbolos (`tokens.txt`).
- Ejecucion en navegador y en dispositivos moviles mediante onnxruntime-web, gracias al formato ORT.
- Inferencia en local sin servidor, adecuada para aplicaciones offline.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Transcripcion de recitacion coranica en movil: el formato ORT permite cargar el modelo en onnxruntime-web y procesar audio en el propio dispositivo, reduciendo la memoria necesaria en iPhone segun el autor.
- Aplicacion educativa de recitacion: GoCoran puede comparar la recitacion del usuario con la transcripcion generada para ofrecer retroalimentacion, sin coste de servidor.
- Funcionamiento offline: al ejecutarse en local, la app puede transcribir sin conexion, util en entornos con conectividad limitada.
- Prototipado de ASR especializado: investigadores pueden evaluar un modelo int8 de recitacion coranica con un footprint de 0,2 GB.
- Despliegue en navegador: integracion en aplicaciones web mediante onnxruntime-web sin backend de inferencia.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia de conversion ONNX a ORT verificada sin perdida de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo afirma que la conversion produce los mismos resultados que el fichero ONNX original, sin aportar metricas (WER, CER u otras).

## Requisitos de hardware

- El fichero `model_int8.ort` ocupa 174 871 968 bytes (aproximadamente 167 MiB), por lo que la VRAM/RAM necesaria para cargar los pesos es de ese orden, mas el overhead del runtime.
- Disenado para ejecucion en dispositivos moviles y navegador mediante onnxruntime-web; el autor menciona explicitamente iPhone.
- GPU dedicadas (A100, H100, RTX 4090): no se documenta soporte ni rendimiento especifico.
- Cabe en GPU de consumo y en dispositivos integrados por el tamano del fichero, aunque no se aportan cifras de latencia ni throughput.
- Opciones de despliegue: onnxruntime y onnxruntime-web; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR ONNX).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| FastConformer-Quran (int8) ORT | FastConformer int8 | no disponible | no disponible | No-Profit 1.1 | ORT |
| saif96/itqan-fastconformer-quran-int8 | FastConformer int8 | no disponible | no disponible | No-Profit 1.1 | ONNX |
| Whisper (variantes) | Transformer encoder-decoder | no disponible en esta ficha | no disponible | MIT (segun variante) | safetensors, GGUF, etc. |

La unica comparacion documentada es con el modelo ONNX de origen, del que esta publicacion es una conversion sin cambios de pesos. No se dispone de datos de rendimiento para comparar con alternativas ASR.

## Limitaciones y advertencias

- Licencia Quran-Lab No-Profit License 1.1: prohibido el uso lucrativo; revisar el fichero LICENSE antes de cualquier despliegue.
- Modelo especializado en recitacion coranica; su rendimiento fuera de ese dominio no esta documentado.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni errores de transcripcion (WER/CER).
- Idiomas soportados no documentados; el vocabulario de 1024 simbolos sugiere un alcance limitado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.
- La model card esta redactada en frances; la documentacion tecnica es escasa (sin parametros, contexto ni datos de entrenamiento).
- Al ser una conversion, hereda las limitaciones del modelo original `saif96/itqan-fastconformer-quran-int8`.

## Enlaces

- Hugging Face: https://huggingface.co/boboo545/gocoran-modele
- Modelo de origen: https://huggingface.co/saif96/itqan-fastconformer-quran-int8
- Revision del modelo de origen: `4cac7a113d87af91ead71065e1daf6c66c4666bd`
- onnxruntime (conversion a ORT): https://onnxruntime.ai/
- onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/

# cqwerity/chepr-multilang

## Resumen

`cqwerity/chepr-multilang` es un modelo de reconocimiento automatico del habla (ASR) multilingue en formato ONNX, publicado por el usuario cqwerity como redistribucion sin cambios del modelo base `ai-sage/GigaAM-Multilingual-v2` bajo licencia MIT. El modelo esta disenado para funcionar de forma totalmente offline en el dispositivo: la aplicacion de dictado Chepr lo descarga y lo ejecuta localmente sin conexion a internet.

Tecnicamente se trata de una arquitectura RNNT (Recurrent Neural Network Transducer) exportada a ONNX con pesos cuantizados en int8, distribuida en tres ficheros (encoder, decoder e2e y joint network) mas un vocabulario que incluye mayusculas y puntuacion. Cubre 23 idiomas, con especial foco en armenio, ruso e ingles, y un rango que se extiende a lenguas de Europa del Este, Asia Central, Caucaso y Europa Occidental.

Su relevancia radica en que ofrece una alternativa de ASR multilingue ejecutable en local con un footprint reducido (repositorio de 0,8 GB en int8), lo que permite integrar transcripcion en aplicaciones de escritorio o moviles sin depender de APIs en la nube ni de conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos ONNX cuantizados en int8) |
| Idiomas soportados | 23: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt y otros del listado de la model card |
| Licencia | MIT (Copyright (c) 2026 Giga) |
| Formato de pesos | ONNX int8 (encoder, decoder e2e y joint network en ficheros separados) |

Otros datos del repositorio: tamano de 0,8 GB, pipeline `automatic-speech-recognition`, creado el 24 de diciembre de 2026 y actualizado el 29 de diciembre de 2026; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo sigue el paradigma RNNT, un transductor que combina un encoder acustico, un decoder de prediccion y una red conjunta (joint network). En este repositorio los tres componentes se distribuyen por separado como ficheros ONNX cuantizados en int8 (`multilingual_v2_rnnt_encoder.int8.onnx`, `multilingual_v2_rnnt_e2e_decoder.int8.onnx` y `multilingual_v2_rnnt_e2e_joint.int8.onnx`), acompanados de un fichero de vocabulario (`multilingual_v2_rnnt_e2e_vocab.txt`) que incorpora mayusculas y signos de puntuacion, lo que permite generar transcripciones con formato sin postprocesado adicional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de tecnicas de alineacion o regularizacion, ni sobre el proceso de entrenamiento del modelo base `ai-sage/GigaAM-Multilingual-v2`. La model card indica explicitamente que Chepr no entreno ni creo el modelo, sino que redistribuye un modelo abierto de terceros sin modificaciones bajo su licencia MIT.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 23 idiomas, con foco principal en ruso, ingles y armenio.
- Funcionamiento completamente offline: inferencia local sin necesidad de conexion a internet.
- Salida con mayusculas y puntuacion gracias al vocabulario incluido (`multilingual_v2_rnnt_e2e_vocab.txt`).
- Ejecucion mediante runtime ONNX con pesos cuantizados en int8, orientada a dispositivos con recursos limitados.
- Cobertura multilingue amplia: ademas de los tres idiomas principales, incluye azerbaiyano, bashkirio, bielorruso, neerlandes, frances, georgiano, aleman, italiano, kazajo, kirguis, polaco, portugues, rumano, espanol, tayiko, tatar, turcomano y uzbeko.
- No se documentan capacidades de traduccion, diarizacion de hablantes, deteccion de idioma explicita, tool calling ni modo de razonamiento.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio y moviles: el caso principal declarado en la model card, ejecutando el RNNT en ONNX en el propio dispositivo con 0,8 GB de pesos int8 y sin enviar audio a servidores externos.
- Atencion al cliente en entornos sin conectividad o con requisitos de privacidad: transcripcion local de llamadas o notas de voz en ruso, ingles, espanol, frances o aleman, manteniendo el audio dentro del dispositivo.
- Subtitulado y transcripcion de reuniones multilingues: con 23 idiomas cubiertos, un mismo pipeline puede procesar grabaciones de equipos distribuidos en Europa del Este, Asia Central y Europa Occidental.
- Accesibilidad: integracion en sistemas operativos o aplicaciones de asistencia para convertir voz en texto en dispositivos de bajos recursos gracias a la cuantizacion int8.
- Procesamiento por lotes de archivos de audio en servidores: el formato ONNX permite desplegar el modelo con `onnxruntime` o `onnxruntime-genai` y procesar archivos offline sin dependencias de frameworks pesados.
- Investigacion y evaluacion de ASR multilingue: al ser un modelo MIT redistribuible en ONNX, sirve como linea base reproducible para estudios de transcripcion en las 23 lenguas cubiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 0,8 GB (pesos ONNX cuantizados en int8), lo que situa el requisito de almacenamiento en torno a ese valor mas el runtime.
- VRAM/RAM estimada para inferencia: no disponible de forma explicita; con 0,8 GB de pesos int8 la huella de memoria queda por debajo del gigabytes para el propio modelo, mas los buffers del runtime ONNX.
- GPU recomendadas: no disponible. Al tratarse de un modelo orientado a ejecucion en dispositivo, no se documentan GPU especificas.
- Compatibilidad con GPU de consumo: previsiblemente adecuado para CPU o GPU integrada dado el tamano, aunque no hay datos de rendimiento publicados.
- Opciones de despliegue: `onnxruntime` (ejecucion directa de los tres ficheros ONNX). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que son runtimes orientados a LLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| cqwerity/chepr-multilang | no disponible | no disponible | 23 | MIT | ONNX int8 | Hugging Face |
| ai-sage/GigaAM-Multilingual-v2 (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Whisper-large-v3 | no disponible en la informacion proporcionada | no disponible | 99 | MIT | safetensors / ONNX | Hugging Face |
| Whisper-small | no disponible en la informacion proporcionada | no disponible | 99 | MIT | safetensors / ONNX | Hugging Face |

Nota: los datos de Whisper se incluyen como referencia de categoria ASR multilingue; no se dispone de cifras comparativas de rendimiento ni de parametros de este modelo en la informacion proporcionada para esta ficha.

## Limitaciones y advertencias

- No se han publicado metricas de Exactitud (WER/CER) por idioma, por lo que el rendimiento real en cada una de las 23 lenguas no esta verificado en la informacion disponible.
- La model card indica que el modelo lo desarrollo Giga y que Chepr lo redistribuye sin cambios; las actualizaciones y soporte dependen del origen, no del repositorio redistribuidor.
- No se documentan sesgos conocidos, pero un modelo multilingue de 23 idiomas con estrella en lenguas de Europa del Este y Asia Central puede tener cobertura desigual entre idiomas mayoritarios y minoritarios.
- La cuantizacion int8 puede introducir una ligera degradacion respecto al modelo base en precision original; no hay datos que cuantifiquen esa perdida.
- No se documenta manejo de audio largo, segmentacion de hablantes ni robustez frente a ruido o acentos; son caveats habituales en ASR RNNT que conviene validar antes de produccion.
- La licencia MIT permite uso comercial, modificacion y redistribucion con atribucion (Copyright (c) 2026 Giga), pero cualquier redistribucion debe mantener el aviso de copyright y la licencia.
- El modelo no incluye capacidades de puntuacion semanticamente sofisticada mas alla de lo que aporta el vocabulario; no hay evidencia de restauracion de puntuacion o truecasing mas alla de ello.
- No se dispone de informacion sobre latencia, throughput ni consumo, parametros criticos para planificar despliegues en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cqwerity/chepr-multilang
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Licencia MIT en el repositorio: fichero `LICENSE.txt` dentro del propio repositorio de Hugging Face.

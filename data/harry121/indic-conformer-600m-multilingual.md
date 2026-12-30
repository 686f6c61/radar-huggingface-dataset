# harry121/indic-conformer-600m-multilingual

## Resumen

IndicConformer-600M-Multilingual es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por AI4Bharat (IIT Madrás) y redistribuido por el usuario harry121 como copia en formato ONNX. Su objetivo es transcribir voz a texto con precisión en las 22 lenguas oficiales de la India (conjunto IN-22), un ambito donde los modelos ASR multilingues abiertos convencionales tienen cobertura muy limitada o nula.

Tecnicamente es un Conformer multilingue de 600 millones de parametros con doble cabeza de decodificacion: CTC (Connectionist Temporal Classification) y RNNT (Recurrent Neural Network Transducer). Esta hibridacion permite elegir entre decodificacion rapida y sin modelo externo (CTC) o transcripcion de mayor calidad con estado interno (RNNT). El modelo trabaja sobre audio a 16 kHz, mono, y esta publicado bajo licencia MIT, lo que lo hace atractivo para integraciones empresariales en servicios publicos, teleasistencia y archivado de audio en lenguas indias.

Es relevante ahora porque es de los pocos ASR abiertos que cubren idiomas de bajos recursos como bodo, dogri, konkani, maithili, manipuri, santali o sindhi con un unico modelo, y porque el repositorio en formato ONNX (2,6 GB) permite despliegue con `onnxruntime` en CPU o GPU sin depender del codigo de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer multilingue con cabeza hibrida CTC + RNNT |
| Parametros totales | 600 millones (600M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo ASR: ventana de audio a 16 kHz, sin contexto textual especificado) |
| Tipos de cuantizacion | no disponible (el autor no documenta variantes cuantizadas) |
| Idiomas soportados | 22 lenguas oficiales de la India: as, bn, brx, doi, gu, hi, kn, kok, ks, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | MIT |
| Formato de pesos | ONNX (requiere `onnxruntime==1.20.1`, `onnx==1.20.1`, `onnxruntime-gpu==1.20.1`); carga via `AutoModel.from_pretrained(..., trust_remote_code=True)` |

## Arquitectura y entrenamiento

El modelo sigue la familia Conformer, que combina bloques de atencion por auto-atencion y bloques convolucionales para capturar dependencias locales y globales en la secuencia de audio. Sobre esa columna troncal se incorporan dos cabezas de decodificacion de salida: una cabeza CTC (emision por fotograma, sin dependencias autoregresivas) y una cabeza RNNT (prediccion autoregresiva mediante un transductor). Al invocar el modelo se selecciona el tipo de decodificacion pasando el argumento `"ctc"` o `"rnnt"` junto con el codigo de idioma, por ejemplo `model(wav, "hi", "rnnt")`.

Los datos de entrenamiento, el numero de tokens de audio, la composicion del conjunto de datos y el proceso de ajuste (si lo hubo) no estan detallados en la informacion disponible. El modelo emplea tokenizadores por idioma alojados en el repositorio `AI4Bharat/IndicVoices` (carpeta `artifacts/tokenizers`). Cabe senalar que la propia model card advierte que existe un sucesor, Indic-Transcribe (de bodhan-ai), con soporte para 25 lenguas indias y mejor calidad de transcripcion, y recomienda su uso frente a IndicConformer.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en 22 lenguas oficiales de la India.
- Dos estrategias de decodificacion intercambiables: CTC, rapida y ligera, y RNNT, con mejor modelado secuencial.
- Seleccion de idioma explicita mediante codigo ISO (`hi`, `ta`, `bn`, etc.) en la llamada de inferencia.
- Procesamiento de audio mono a 16000 Hz, con re-muestreo a cargo del usuario.
- Ejecucion via ONNX Runtime, lo que permite despliegue en CPU o GPU sin GPU obligatoria.
- No dispone de generacion de texto libre, razonamiento, codigo, vision, tool calling ni capacidades de agente: es exclusivamente un modelo ASR.
- No hay modo de razonamiento ni etiquetas think asociadas.

## Casos de uso

- Transcripcion de llamadas de atencion al ciudadano en lenguas regionales: usando el codigo de idioma local y la cabeza RNNT se obtienen transcripciones de mayor calidad que con CTC, lo que facilita generar actas o avisos de servicio publico en 22 lenguas sin contratar APIs cerradas.
- Archivo y busqueda de audio de radios o televisiones locales: al soportar las 22 lenguas oficiales en un solo modelo, se puede transcribir un lote heterogeneo de grabaciones sin desplegar un modelo distinto por idioma.
- Subtitulado de video en hindi, tamil, telugu o marathi: la decodificacion CTC permite procesar flujos en tiempo real con menor carga computacional, mientras que RNNT se puede usar para subtitulado offline de mayor calidad.
- Sistemas de dictado medico o legal en entornos con lengua regional: al ser MIT y ejecutarse en ONNX, se puede integrar en instalaciones on-premise para cumplir requisitos de residencia de datos sin enviar audio a la nube.
- Evaluacion de accesibilidad y analisis de calidad de servicio: transcripcion masiva de encuestas telefonicas de satisfaccion en lenguas como bodo, manipuri o santali, idiomas que habitualmente no cubren otros ASR abiertos.
- Investigacion en ASR de bajos recursos: el modelo sirve como linea base abierta para comparar respecto a Indic-Transcribe u otros sistemas en el conjunto IN-22, y su formato ONNX facilita la reproduccion en pipelines academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en los datos proporcionados para cuantizaciones concretas. Un Conformer de 600M en precision float32 ronda los 2,4 GB de pesos en memoria; en float16 o int8 se reduce aproximadamente a la mitad o a un cuarto, aunque el autor no documenta estas variantes.
- GPU recomendadas: no disponibles en la informacion. El repositorio incluye soporte para `onnxruntime-gpu==1.20.1`, por lo que cualquier GPU compatible con ONNX Runtime (NVIDIA con CUDA) es un candidato razonable, pero no se especifica hardware concreto.
- Cabe en GPU de consumo: si, el tamano de 600M parametros permite ejecucion en GPUs como RTX 4090 o superiores, segun el tamano de lote; el autor no confirma cifras exactas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `torchaudio`, `onnxruntime` y `onnxruntime-gpu` (version 1.20.1 fijada en la model card). Se puede servir tambien a traves de servicios de inferencia que consuman ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicConformer-600M-Multi (harry121, copia ONNX) | 600M | ASR sin longitud de contexto textual | 22 lenguas IN-22 | MIT | Hugging Face, formato ONNX |
| IndicConformer-600M-Multi (ai4bharat original) | 600M | ASR sin longitud de contexto textual | 22 lenguas IN-22 | MIT | Hugging Face, repo original |
| Indic-Transcribe (bodhan-ai) | no disponible | no disponible | 25 lenguas indias | no disponible | Hugging Face, recomendado por la model card como sucesor con mejor calidad |

Datos de rendimiento comparativo: no disponibles.

## Limitaciones y advertencias

- Modelo exclusivamente de transcripcion de voz; no genera respuestas, no razona y no ejecuta herramientas.
- La model card del autor original recomienda Indic-Transcribe por mejor calidad de transcripcion y mayor cobertura (25 frente a 22 lenguas), lo que sugiere que IndicConformer es ya un modelo heredado.
- No hay informacion sobre el conjunto de entrenamiento, por lo que no se puede evaluar el sesgo dialectal, de genero o de dominio del modelo.
- Riesgo de errores en idiomas muy poco representados (santali, mni, brx, doi) y en audio con ruido, acento fuerte o cambios de hablante.
- El modelo requiere pasar explicitamente el codigo de idioma en cada inferencia; no se documenta deteccion automatica de idioma.
- Input restringido a audio mono a 16 kHz; el usuario debe re-muestrear.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio y supone un riesgo de seguridad en entornos de produccion si no se audita.
- La copia es un repositorio de terceros (harry121) con 0 descargas y 0 likes; conviene verificar la integridad frente al modelo original de AI4Bharat.
- Licencia MIT: no restringe el uso comercial, pero el aviso de copyright de AI4Bharat debe conservarse.

## Enlaces

- Hugging Face (copia ONNX): https://huggingface.co/harry121/indic-conformer-600m-multilingual
- Modelo original de AI4Bharat: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Tokenizadores por idioma (IndicVoices): https://github.com/AI4Bharat/IndicVoices/tree/master/artifacts/tokenizers
- Sucesor recomendado (Indic-Transcribe): https://huggingface.co/bodhan-ai/indic-transcribe-core

# Gramjr/GigaAM-Multilingual-v2-sherpa-onnx

## Resumen

GigaAM-Multilingual-v2-sherpa-onnx es un paquete de conversion del modelo de reconocimiento automatico del habla (ASR) ai-sage/GigaAM-Multilingual-v2, desarrollado originalmente por SaluteDevices, preparado por el usuario Gramjr para su ejecucion con sherpa-onnx como un modelo offline de tipo nemo_transducer. El modelo base es un sistema RNN-T (transducer) con cabeza end-to-end que produce puntuacion y mayusculas, y cubre 21 idiomas.

La particularidad de este empaquetado es que sherpa-onnx no admite la etiqueta de idioma con la que se condiciona el modelo original, por lo que el idioma se ha fijado en el encoder en modo `auto`: el propio modelo detecta el idioma y una sola compilacion sirve para los 21 idiomas. El encoder se ha cuantizado dinamicamente a int8 (QUInt8) con onnxruntime, mientras que decoder y joiner permanecen en fp32.

Es relevante porque permite ejecutar un ASR multilingue de calidad en dispositivos moviles (validado en un Snapdragon 888 con sherpa-onnx 2.0.4) con un peso total de unos 0,8 GB, sin necesidad de API externa ni conexion de red, y bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo transducer (RNN-T) con cabeza e2e de puntuacion y mayusculas; factor de submuestreo 4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo offline por frase/segmento, no ventana de contexto textual) |
| Tipos de cuantizacion | Encoder en int8 dinamico (QUInt8); decoder y joiner en fp32 |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.onnx, joiner.onnx) mas tokens.txt |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento de voz RNN-T (transducer) de NeMo, con una cabeza end-to-end que anade puntuacion y mayusculas a la transcripcion. En este repositorio no se entrena ningun modelo nuevo: se redistribuye una conversion del modelo original ai-sage/GigaAM-Multilingual-v2, empaquetada con el script `export_v2.py` incluido en el propio repositorio.

La innovacion tecnica de este build es el mecanismo de idioma `auto` incrustado en el encoder: como sherpa-onnx no expone una entrada para la etiqueta de idioma, el modelo detecta el idioma de forma automatica y una unica compilacion cubre los 21 idiomas. El encoder se cuantiza dinamicamente a int8 con `onnxruntime.quantization.quantize_dynamic` (QUInt8), mientras que decoder y joiner se mantienen en fp32. El encoder lleva metadatos `is_giga_am=1` y factor de submuestreo 4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Reconocimiento automatico del habla offline (ASR) en 21 idiomas, con deteccion automatica del idioma.
- Transcripcion con puntuacion y mayusculas gracias a la cabeza e2e del modelo.
- Entrada de audio mono a 16 kHz en float32 mediante `accept_waveform`.
- Ejecucion en dispositivo (on-device), sin conexion, con sherpa-onnx (probado en Android AAR 2.0.4 y Python 1.13.8).
- Integracion con VAD (Silero VAD) para segmentar voz en la app de grabadora para la que se empaqueto.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Aplicacion de grabadora en movil: transcripcion offline de notas de voz en varios idiomas, con deteccion automatica del idioma y puntuacion; el paquete se descarga desde una revision fijada del repositorio y se ejecuta con sherpa-onnx en Android.
- Subtitulado y transcripcion de reuniones: procesado por segmentos con VAD, aprovechando el soporte multilingue (por ejemplo, reuniones con hablantes de ru, en, de, fr o es) sin depender de la nube.
- Atencion al cliente en dispositivos sin conectividad: transcripcion local de llamadas o mensajes de voz en kioscos y terminales, con privacidad de datos al no enviar audio a servidores externos.
- Investigacion en ASR multilingue: evaluacion rapida de un modelo RNN-T cuantizado en int8 sobre FLEURS u otros conjuntos, usando el pipeline de sherpa-onnx en Python.
- Accesibilidad: dictado y transcripcion en tiempo real en aplicaciones para personas con discapacidad auditiva o motora, con latencia baja (varias veces mas rapido que tiempo real en movil).
- Transcripcion de contenido audiovisual en lote: procesado offline de archivos de audio en servidor o PC con sherpa-onnx en Python, sin coste de API.
- Prototipado de asistentes de voz locales: combinacion con VAD y un modulo de intenciones para comandos de voz en dispositivos empotrados.

## Benchmarks y rendimiento

Medido en un Xiaomi 11T Pro (Snapdragon 888), sherpa-onnx 2.0.4, 4 hilos, split `dev` de FLEURS, volumen normalizado a -23 dB, con VAD de Silero y por frase:

| Idioma | Conjunto | WER con VAD | WER por frase | Mas rapido que tiempo real (con VAD) |
|---|---|---|---|---|
| Kazajo (kk) | 41 frases, 10,2 min, 609 palabras | 6,1 % | 4,9 % | 9,6x |
| Ingles (en) | 59 frases, 10,1 min, 1252 palabras | 5,4 % | 4,8 % | 8,4x |

Caveats indicados por el autor: una sola ejecucion por idioma (diferencias menores de 1-2 puntos no son significativas); FLEURS es habla leida, por lo que habla espontanea, ruido y distancia daran mas errores; parte de los "errores" son diferencias de escritura de numeros y abreviaturas en las referencias; la velocidad cae en ejecuciones largas (el movil paso de 34 a 40 C y las ejecuciones por frase fueron solo 3,8-4,1x mas rapidas que tiempo real); el resto de idiomas no se midio con este build.

## Requisitos de hardware

- VRAM/RAM estimada: el encoder int8 ocupa unos 778 MB, mas decoder (8,4 MB) y joiner (6,9 MB); en total el repo pesa 0,8 GB, por lo que cabe en memoria de movil y en GPUs consumer de gama baja.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU y ejecucion on-device (validado en Snapdragon 888). En PC puede ejecutarse en CPU con sherpa-onnx en Python.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~1-2 GB de memoria libre, aunque el caso de uso principal es CPU/movil.
- Opciones de despliegue: sherpa-onnx (Android AAR 2.0.4 y Python 1.13.8 probados), mediante `OfflineRecognizer.from_transducer` con `model_type="nemo_transducer"`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Latencia y throughput: en movil, 8,4-9,6x mas rapido que tiempo real con VAD en ejecuciones cortas; 3,8-4,1x por frase en ejecuciones largas con calentamiento del dispositivo.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la informacion disponible. Como referencia cualitativa, el propio modelo base ai-sage/GigaAM-Multilingual-v2 (SaluteDevices, 21 idiomas, RNN-T, licencia MIT) es la alternativa directa sin cuantizar ni empaquetar para sherpa-onnx; no se dispone de cifras comparativas de WER ni de parametros para otros sistemas ASR multilingues.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser un modelo entrenado por SaluteDevices sobre datos no especificados en esta ficha, no se puede evaluar su composicion.
- Riesgo de alucinacion: en ASR, riesgo de transcripcion erronea en habla espontanea, ruido y distancia; FLEURS es habla leida y los resultados no son extrapolables a condiciones reales.
- Limitaciones de contexto o idioma: la medicion solo cubre kazajo e ingles; el resto de los 21 idiomas no se ha medido con este build. La etiqueta de idioma esta fijada en `auto`, por lo que no se puede forzar un idioma concreto.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; los derechos del modelo pertenecen a sus autores y este repositorio solo redistribuye una copia convertida.
- Caveats para produccion: una sola ejecucion por idioma, diferencias menores de 1-2 puntos no significativas; la velocidad cae con el calentamiento del dispositivo; la revision del repositorio fuente no se registro en el momento del empaquetado (la rama `main` apuntaba a `c9d7aee4afe99fcc50064ac3ebab35d7db6fbc36`, ultimo cambio 2026-11-27); el paquete se descarga desde una revision fijada por la app, lo que exige gestionar actualizaciones manualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gramjr/GigaAM-Multilingual-v2-sherpa-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx

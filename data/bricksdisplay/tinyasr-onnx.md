# BricksDisplay/TinyASR-ONNX

## Resumen

TinyASR-ONNX es un repositorio de 38 modelos de reconocimiento automatico del habla (ASR) y un modelo de identificacion de idioma, convertidos a formato ONNX y empaquetados para la libreria transformers.cpp. Los modelos originales provienen de TelegramMessenger/TinyASR y esta conversion la mantiene el usuario BricksDisplay. Cada directorio del repositorio contiene un modelo independiente especializado en uno o varios idiomas, con soporte para puntuacion y mayusculas en la transcripcion.

La relevancia de este lanzamiento radica en que permite ejecutar ASR de alta calidad en entornos ligeros: Node.js, React Native y navegador web mediante WebAssembly, gracias a los paquetes oficiales de transformers.cpp. Los modelos tienen tamanos que van desde 40 MB hasta 137 MB en formato GTUF (fp16/q8/q4), lo que los hace aptos para dispositivos con recursos limitados. La arquitectura subyacente es Zipformer o Zapformer con decodificacion TDT o RNN-T, segun el idioma.

El repositorio cubre mas de 80 variantes linguisticas, incluyendo idiomas europeos, asiaticos, africanos y minoritarios, aunque cada modelo individual solo maneja uno o unos pocos idiomas. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer o Zapformer (segun idioma) con decodificacion TDT o RNN-T |
| Parametros totales | No disponible (los modelos pesan entre 40 MB y 137 MB en GTUF) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, q8, q4 (formato GTUF); algunos modelos fuente en float32 o 4 bits |
| Idiomas soportados | Mas de 80 variantes: af, am, ar (y dialectos), as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y GTUF (single-file con tokenizer y configuracion) |

## Arquitectura y entrenamiento

Los modelos base de TelegramMessenger/TinyASR emplean arquitecturas Zipformer y Zapformer, disenadas para ASR de bajo consumo computacional. La decodificacion se realiza mediante Transducer TDT (Token-and-Duration Transducer) o RNN-T, y en algunos casos incorporan una capa LSTM en el predictor. La conversion a ONNX y GTUF la realiza BricksDisplay para su uso con transformers.cpp, que soporta estas arquitecturas a partir de la version 0.0.3.

No se dispone de informacion detallada sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card original de TinyASR no esta incluida en la informacion proporcionada. Los modelos generan transcripciones con puntuacion y mayusculas, lo que sugiere un entrenamiento con datos etiquetados de forma consistente.

## Capacidades

- Reconocimiento automatico del habla en mas de 80 variantes linguisticas, con modelos especializados por idioma o grupo de idiomas.
- Generacion de texto con puntuacion y mayusculas en la transcripcion.
- Identificacion de idioma integrada en el repositorio (modelo LID).
- Soporte de decodificacion TDT y RNN-T, con LSTM opcional en algunos modelos.
- Ejecucion en Node.js, React Native y navegador web mediante transformers.cpp (WASM).
- Formato GTUF que empaqueta pesos, tokenizer y configuracion en un unico fichero.
- No se mencionan capacidades de vision, audio clasificacion general (aunque aparece el tag audio-classification) ni tool calling.

## Casos de uso

- Transcripcion en tiempo real en aplicaciones web: los modelos ONNX/GTUF pueden cargarse en el navegador con transformers.wasm, permitiendo dictado o subtitulado sin enviar audio a un servidor. El tamano reducido (40-137 MB) facilita la carga inicial.
- Aplicaciones moviles multiplataforma: con los paquetes de React Native, se puede integrar ASR offline en apps de notas de voz o asistentes personales, usando cuantizacion q4 para minimizar el espacio.
- Servicios de atencion al cliente en Node.js: el modelo en-ru-uk o en-es-it-pt permite transcribir llamadas o mensajes de voz en backend, con soporte multilingue para usuarios de diferentes regiones.
- Subtitulado de videos en produccion: los modelos con puntuacion y mayusculas generan subtitulos listos para publicar en plataformas, reduciendo la necesidad de postprocesado.
- Investigacion linguistica y documentacion de lenguas minoritarias: el repositorio incluye modelos para idiomas como am, ba, km, lo, my, tk, etc., que pueden usarse para transcribir grabaciones de campo en entornos sin conexion.
- Sistemas de dictado medico o legal en entornos con privacidad estricta: la ejecucion local en dispositivos evita el envio de datos sensibles a la nube, y la cuantizacion q8 mantiene un equilibrio entre precision y recursos.
- Identificacion de idioma en pipelines de audio: el modelo LID incluido puede enrutar grabaciones al modelo ASR especifico, automatizando el procesamiento de contenido multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los modelos en GTUF ocupan entre 40 MB (q4) y 137 MB (fp16), por lo que la memoria necesaria es proporcional a estos tamanos mas el overhead de la libreria.
- GPU recomendadas: no disponible. Al ser modelos ligeros, pueden ejecutarse en CPU; en GPU, cualquier tarjeta consumer moderna (RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU y dispositivos moviles.
- Opciones de despliegue: transformers.cpp (Node.js, React Native, WebAssembly), y potencialmente otros runtimes ONNX. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-ONNX (este) | No disponible (40-137 MB GTUF) | No disponible | No disponible | Apache 2.0 | Hugging Face, transformers.cpp |
| Whisper (OpenAI) | 39M-1.5B | 30 s de audio | No comparable en esta ficha | MIT | Hugging Face, multiples runtimes |
| Wav2Vec2 (Meta) | 95M-1.2B | No disponible | No comparable en esta ficha | MIT/Apache 2.0 | Hugging Face, transformers |
| Zipformer (k2-fsa) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face, sherpa-onnx |

No se dispone de datos de rendimiento para realizar una comparativa cuantitativa. La principal ventaja de TinyASR-ONNX es su empaquetado para transformers.cpp y su amplia cobertura linguistica con modelos pequenos.

## Limitaciones y advertencias

- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real en cada idioma es desconocido.
- Cada modelo cubre solo uno o unos pocos idiomas; es necesario seleccionar el directorio adecuado y, en su caso, el modelo LID para enrutar.
- La cuantizacion q4 puede degradar la precision en idiomas con alfabetos no latinos o con menos datos de entrenamiento.
- Riesgo de alucinacion en transcripciones de audio ruidoso o con acentos no representados en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia de los modelos base de TelegramMessenger/TinyASR (no incluida en la informacion).
- Requiere transformers.cpp version superior a 0.0.3; versiones anteriores no reconocen estas arquitecturas.
- El repositorio ocupa 7.6 GB en total; se recomienda descargar solo el directorio del idioma necesario.
- No se dispone de informacion sobre sesgos, limitaciones de contexto o comportamiento en dominios especificos.

## Enlaces

- Hugging Face: https://huggingface.co/BricksDisplay/TinyASR-ONNX
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- transformers.cpp: https://github.com/mybigday/transformers.cpp
- Paquete Node.js: https://www.npmjs.com/package/@fugood/transformers.node
- Paquete React Native: https://www.npmjs.com/package/transformers.rn
- Paquete web: https://www.npmjs.com/package/transformers.wasm
- Documentacion GTUF: https://github.com/mybigday/transformers.cpp/blob/main/docs/gtuf.md

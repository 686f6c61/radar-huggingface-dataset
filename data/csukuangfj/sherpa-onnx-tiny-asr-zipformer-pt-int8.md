# csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt-int8

## Resumen

TinyASR Zipformer (pt) es un modelo de reconocimiento automático del habla (ASR) en portugués, exportado a ONNX y cuantizado a int8 por el usuario csukuangfj a partir del checkpoint multilingüe (inglés, español, italiano y portugués) de TelegramMessenger/TinyASR. El modelo se distribuye como un conjunto de grafos ONNX (encoder, decoder y joiner) listos para su uso con sherpa-onnx, una librería de inferencia de k2-fsa orientada a despliegue en producción.

La relevancia de esta ficha radica en su carácter práctico: se trata de un modelo ASR compacto (el repositorio ocupa aproximadamente 0,1 GB) pensado para ejecución local y en dispositivos con recursos limitados, con cuantización dinámica int8 aplicada mediante ONNX Runtime. El modelo base proviene de TinyASR, un proyecto de Telegram enfocado en ASR ligero, y esta exportación concreta cubre únicamente el idioma portugués.

Al estar bajo licencia GPL-3.0 y con un pipeline de automatic-speech-recognition, su uso está orientado a transcripción de audio en portugués dentro de aplicaciones que puedan asumir las obligaciones de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder-decoder-joiner, tipo transducer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantizacion dinamica via ONNX Runtime) |
| Idiomas soportados | Portugues (pt); el checkpoint original cubre en, es, it y pt |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (encoder, decoder y joiner en ficheros `*.int8.onnx`) |
| Tamano del repositorio | ~0,1 GB |
| Modelo base | TelegramMessenger/TinyASR |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer, una variante de transducer (RNN-T) que emplea un encoder con estructura de downsampling en multiples escalas, un decoder predictivo y un joiner que combina ambas representaciones para emitir tokens. Esta familia de modelos esta disenada para ASR eficiente con buena relacion calidad/tamano, lo que explica su presencia en entornos de inferencia local.

Los grafos ONNX se generaron con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx a partir del checkpoint FP32 multilingüe de TinyASR (SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`). La cuantizacion a int8 se realizo con cuantizacion dinamica de ONNX Runtime sobre los grafos FP32. El vocabulario original `tokens.json` se convirtio a `tokens.txt`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en portugués a partir de audio convertido a PCM de 16 bits.
- Transcripcion de audio mediante el pipeline transducer (encoder + decoder + joiner) de sherpa-onnx.
- Inferencia local en CPU o GPU a traves de ONNX Runtime, sin dependencia de servicios en la nube.
- Ejecucion con builds de sherpa-onnx que incluyan soporte de TinyASR Zipformer (PR 4641).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de reuniones y notas de voz en portugués: el modelo procesa audio PCM 16-bit y genera texto mediante sherpa-onnx, adecuado para aplicaciones de escritorio o moviles que requieran privacidad y ejecucion offline.
- Subtitulado de video en portugués: integrado en un pipeline que extrae audio, lo convierte a PCM 16-bit y lo pasa por el modelo para generar subtitulos, con la ventaja de un tamano de repositorio de ~0,1 GB.
- Asistentes de voz embebidos: al ser un modelo compacto cuantizado a int8, puede desplegarse en dispositivos con recursos limitados (Raspberry Pi, moviles) usando sherpa-onnx como runtime.
- Atencion al cliente con transcripcion de llamadas: permite convertir grabaciones en portugués a texto para analisis posterior, sin enviar audio a terceros.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo casi real de conversaciones en portugués en aplicaciones de accesibilidad.
- Procesamiento por lotes de archivos de audio en servidores: mediante ONNX Runtime se pueden transcribir grandes volumenes de grabaciones en portugués con coste de inferencia bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa ~0,1 GB en int8, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; al ser un modelo ONNX int8 de ~0,1 GB, es viable en CPU y en GPUs consumer (RTX 4090, RTX 3060, etc.) mediante ONNX Runtime.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con soporte de ONNX Runtime; no se especifican requisitos minimos.
- Opciones de despliegue: sherpa-onnx (runtime principal, con soporte TinyASR Zipformer via PR 4641) y ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt-int8 | no disponible | no disponible | pt | GPL-3.0 | ONNX int8 |
| TelegramMessenger/TinyASR (checkpoint en-es-it-pt) | no disponible | no disponible | en, es, it, pt | no disponible en esta ficha | safetensors (FP32) |
| Whisper (variantes pequenas) | no disponible en esta ficha | no disponible | multilingue | no disponible en esta ficha | no disponible |

La comparativa se limita a los datos disponibles; no se dispone de cifras de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de productos derivados; es imprescindible revisar el fichero LICENSE del repositorio.
- El modelo esta orientado exclusivamente al portugues; no se garantiza un rendimiento adecuado en otros idiomas aunque el checkpoint base sea multilingue.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente con audio ruidoso o acentos no representados en el entrenamiento.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez.
- Requiere builds de sherpa-onnx con soporte especifico de TinyASR Zipformer; versiones antiguas de la libreria pueden no cargar los grafos.
- La cuantizacion int8 puede degradar ligeramente la precision respecto al checkpoint FP32 original.
- No se documentan requisitos de hardware ni metricas de latencia, por lo que el rendimiento en produccion debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-pt-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original (en-es-it-pt): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset Google FLEURS (audio de prueba): https://huggingface.co/datasets/google/fleurs

# csukuangfj/sherpa-onnx-tiny-asr-zipformer-es

## Resumen

TinyASR Zipformer (es) es un modelo de reconocimiento automático del habla (ASR) en formato ONNX, exportado por csukuangfj a partir del checkpoint multilingüe en-es-it-pt de TelegramMessenger/TinyASR. Está pensado para reconocimiento de voz en castellano con un tamaño muy reducido (el repositorio completo ocupa 0,2 GB), lo que lo hace apto para despliegue en dispositivos con recursos limitados o en el navegador mediante sherpa-onnx.

La arquitectura es de tipo Zipformer, un encoder basado en transformer con estructura en U que reduce la longitud de secuencia a lo largo de las capas, combinado con un decoder y un joiner propios de los modelos transducer (RNN-T). El modelo se distribuye en grafos ONNX en precisión FP32 y versiones cuantizadas dinámicamente a int8, generadas con ONNX Runtime.

Su relevancia actual radica en que permite ASR en castellano de forma local y sin dependencias de servicios en la nube, con un footprint mínimo y compatibilidad con el ecosistema sherpa-onnx (C++, Python, Android, iOS, etc.). La licencia es GPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer ASR: encoder + decoder + joiner) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (grafos ONNX originales) e int8 (cuantizacion dinamica con ONNX Runtime) |
| Idiomas soportados | es (derivado de un checkpoint multilingue en-es-it-pt) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (encoder, decoder y joiner en FP32 e int8), mas tokens.txt |

## Arquitectura y entrenamiento

El modelo es un transducer ASR de tipo Zipformer. El encoder Zipformer emplea un diseño en U con downsample y upsample de la secuencia temporal entre bloques, lo que reduce el coste computacional frente a un transformer convencional manteniendo capacidad de modelado. El decoder y el joiner completan el esquema RNN-T para decodificacion conjunta de emisiones y estados.

El checkpoint de origen es el multilingüe en-es-it-pt de TelegramMessenger/TinyASR (SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`). La exportación a ONNX se realiza con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, que convierte los grafos FP32 a int8 mediante cuantizacion dinamica de ONNX Runtime y transforma el `tokens.json` original en `tokens.txt`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en castellano a partir de audio convertido a PCM de 16 bits.
- Decodificacion transducer (encoder, decoder y joiner) mediante sherpa-onnx.
- Inferencia nativa con builds de sherpa-onnx que incluyan soporte de TinyASR Zipformer.
- Ejecucion local en CPU y en dispositivos embebidos gracias al formato ONNX y a las versiones int8.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado y transcripcion de audio en castellano en aplicaciones de escritorio o moviles: el modelo se integra con sherpa-onnx y procesa audio PCM de 16 bits de forma local, sin enviar datos a la nube.
- Asistentes de voz embebidos en dispositivos con poca memoria: el repo ocupa 0,2 GB y las variantes int8 reducen aun mas el consumo, lo que permite ejecutar ASR en Raspberry Pi o moviles.
- Dictado por voz en herramientas de productividad: transcripcion en tiempo real de notas o documentos en castellano en un cliente ligero.
- Transcripcion de reuniones y llamadas en entornos con requisitos de privacidad: al ejecutarse en local, el audio no sale del dispositivo.
- Pipeline de analisis de audio en servidores modestos: procesado por lotes de grabaciones en castellano con un modelo de bajo coste computacional.
- Prototipado de interfaces de voz para aplicaciones web o moviles: el formato ONNX y el ecosistema sherpa-onnx facilitan la integracion multiplataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,2 GB, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no disponibles; el modelo esta orientado a inferencia en CPU mediante ONNX Runtime.
- Cabe en GPU consumer y en dispositivos embebidos: si, dado el tamano reducido del repositorio.
- Opciones de despliegue: sherpa-onnx (con soporte de TinyASR Zipformer), ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-es | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face (ONNX) |
| TelegramMessenger/TinyASR (checkpoint original en-es-it-pt) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face (safetensors) |
| Otros modelos Zipformer de sherpa-onnx para es | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso en productos propietarios puede verse condicionado por obligaciones de copyleft; conviene revisar el LICENSE del modelo base.
- El modelo deriva de un checkpoint multilingüe (en-es-it-pt) y se ha etiquetado solo para es; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso o con acentos no representados en el entrenamiento; no se han publicado tasas de error (WER).
- No se documentan sesgos conocidos ni datos sobre la composicion del dataset de entrenamiento.
- Requiere una build de sherpa-onnx con soporte de TinyASR Zipformer (PR 4641) para inferencia nativa.
- No se dispone de informacion sobre longitud de contexto, parametros exactos ni requisitos de hardware detallados.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-es
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original en-es-it-pt: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset Google FLEURS (audio de prueba): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/es_419/audio/test.tar.gz

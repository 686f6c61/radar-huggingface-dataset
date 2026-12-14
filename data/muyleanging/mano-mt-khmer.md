# muyleanging/Mano-MT-Khmer

## Resumen

Mano-MT-Khmer es la ficha de un modelo de traduccion automatica en tiempo real disenado para formar parte de un sistema de subtitulado en directo con el jemer (khmer) como idioma central. Lo desarrolla el autor independiente muyleanging dentro de una familia de herramientas para el jemer que incluye ASR (Sota), OCR (Chakkhu), captioning (Tossana), teclado (Akkhara) y TTS (VoxPocket). El modelo se presenta como un Transformer de traduccion que, combinado con un VAD y un sistema ASR, convierte voz en texto traducido con una latencia objetivo de 1 a 2 segundos.

Es relevante ahora porque el repositorio es un diseno en progreso: la model card indica explicitamente que todavia no contiene pesos ("Work in progress: no model weights here yet"). La arquitectura plana es un Transformer encoder-decoder con 8 capas de encoder (unos 25M de parametros) y 4 capas de decoder (unos 17M), dimension 512, 8 cabezas, FFN de 2048 y un vocabulario SentencePiece compartido y atado de 48k (unos 25M), para un total estimado de 67M de parametros. El objetivo es soportar traduccion entre cualquier par de cinco idiomas (km, en, fr, zh, ja) en ambas direcciones y ejecutarse en CPU de portatil mediante ONNX int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (pre-LN), 8 capas encoder + 4 capas decoder, d=512, 8 cabezas, FFN 2048 |
| Parametros totales | ~67M (estimacion del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 ONNX (planificado) |
| Idiomas soportados | km, en, fr, zh, ja (pares bidireccionales) |
| Licencia | other (license_name: mano-tbd; pendiente de decidir con la primera release) |
| Formato de pesos | ONNX (planificado; sin pesos publicados) |

## Arquitectura y entrenamiento

El modelo es un Transformer encoder-decoder con normalizacion pre-LN, dimension de modelo 512, 8 cabezas de atencion y capas feed-forward de 2048. El vocabulario es un SentencePiece compartido y atado entre encoder y decoder de 48k tokens, con etiquetas de idioma destino al inicio de la secuencia (`<2km>`, `<2en>`, `<2fr>`, `<2zh>`, `<2ja>`) y decodificacion por beam search de tamano 4. El autor estima unos 67M de parametros totales.

El entrenamiento planificado utiliza una funcion de perdida combinada: 0,5 de cross-entropy con label smoothing de 0,1 mas 0,5 de destilacion desde MADLAD-400 (licencia Apache-2.0). Se contemplan unicamente pares de frases con licencia abierta y los conjuntos de test nunca se usarian para entrenamiento. En el sistema completo, la traduccion se integra en un bucle de streaming: un VAD (Silero) corta el audio en fragmentos de 0,5 s, el ASR transcribe cada fragmento (Sota para jemer, Whisper large-v3-turbo para el resto de idiomas) y Mano retraduce cuando el prefijo estable del texto crece; una palabra se considera estable cuando dos actualizaciones consecutivas coinciden.

## Capacidades

- Traduccion automatica de texto entre cualquier par de los cinco idiomas soportados (km, en, fr, zh, ja), en ambas direcciones, con un unico modelo.
- Integracion en un pipeline de traduccion de voz en tiempo real (VAD + ASR + MT + subtitulado).
- Subtitulado en directo con mecanismo de prefijo estable para evitar reescrituras continuas del texto mostrado.
- Ejecucion en dispositivo ("on-device") en CPU de portatil mediante ONNX int8.
- Salida solo de texto: no incluye sintesis de voz (TTS) en la version 1.
- No se documentan capacidades de tool calling, agentes, vision, audio nativo ni modo de razonamiento.

## Casos de uso

- Subtitulado en directo de conversaciones con hablantes de jemer: el sistema captura audio por microfono, transcribe con Sota y traduce con Mano hacia ingles, frances, chino o japones, mostrando subtitulos con 1-2 segundos de retraso.
- Atencion al publico en entornos bilingues jemer-ingles: un mostrador o ventanilla puede mostrar la traduccion en pantalla mientras el operador habla, sin conexion a internet gracias a la ejecucion ONNX en CPU.
- Herramienta de traduccion offline para portatiles: al estar pensado para CPU con cuantizacion int8, permite traducir texto entre los cinco idiomas en equipos sin GPU.
- Accesibilidad en eventos y formacion: transcripcion y traduccion simultanea de charlas para asistentes que no comparten idioma con el ponente.
- Integracion en aplicaciones de mensajeria o documentacion: el modelo de traduccion de texto puede usarse por separado para traducir mensajes o fragmentos entre jemer y los otros cuatro idiomas.
- Prototipado de asistentes de voz multilingues: combinado con VoxPocket (TTS) y Sota (ASR), sirve de base para un asistente conversacional completo en jemer.
- Investigacion en traduccion de bajos recursos: el enfoque de destilacion desde MADLAD-400 con datos de licencia abierta es un caso de estudio replicable para idiomas con pocos pares paralelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no habra numeros de velocidad ni calidad hasta que se midan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo de ~67M de parametros en ONNX int8, el autor lo orienta a CPU de portatil, sin GPU.
- GPU recomendadas: no disponible; el diseno no requiere GPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, aunque el objetivo declarado es la ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime (formato planificado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia objetivo del sistema completo de 1-2 segundos por detras del hablante; no hay cifras medidas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Mano-MT-Khmer | ~67M (estimado) | no disponible | km, en, fr, zh, ja | mano-tbd (pendiente) | Diseno, sin pesos |
| MADLAD-400 (referencia de destilacion) | no disponible en la informacion | no disponible | multilingue | Apache-2.0 | Publicado |
| Whisper large-v3-turbo (ASR del pipeline) | no disponible en la informacion | no disponible | multilingue | MIT | Publicado |

No se dispone de datos de rendimiento para comparar Mano-MT-Khmer con alternativas de traduccion de su misma categoria; la comparativa se limita a los componentes citados en la model card.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es unicamente una especificacion de diseno; no puede usarse en produccion.
- La licencia esta sin decidir ("mano-tbd"), por lo que no se garantiza el uso comercial hasta la primera release.
- El tamano de 67M de parametros es una estimacion del autor, no una medicion.
- La longitud de contexto no esta documentada.
- La calidad de traduccion en jemer dependera de la disponibilidad de pares paralelos con licencia abierta, que el autor indica que esta recopilando.
- El sistema depende de terceros para el ASR (Sota para jemer, Whisper large-v3-turbo para el resto) y de Silero VAD; los errores de transcripcion se propagan a la traduccion.
- No hay sintesis de voz en la version 1.
- No se han publicado evaluaciones de sesgos, alucinacion ni robustez.

## Enlaces

- Hugging Face: https://huggingface.co/muyleanging/Mano-MT-Khmer
- Sota-ASR-Khmer-ONNX: https://huggingface.co/muyleanging/Sota-ASR-Khmer-ONNX
- Chakkhu (OCR): https://muyleanging.github.io/chakkhu-web/
- Tossana-Caption-Khmer: https://huggingface.co/muyleanging/Tossana-Caption-Khmer
- Akkhara (teclado): https://muyleanging.github.io/akkhara-web/
- VoxPocket-TTS-Khmer: https://huggingface.co/muyleanging/VoxPocket-TTS-Khmer

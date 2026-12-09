# geniustree/pruksa-stream

## Resumen

Pruksa-Stream (geniustree/pruksa-stream) es un modelo de reconocimiento automatico del habla (ASR) en streaming desarrollado por Genius-Tree Co., Ltd. (Tailandia), especializado en tailandes y tailandes-ingles. Se construye sobre nectec/Pathumma-asr-streaming-th-0.6b y emplea una arquitectura FastConformer-RNNT con cache multi-chunk, lo que permite operar con distintos modos de latencia (160 ms, 560 ms, 1120 ms y modo offline) desde un unico checkpoint de 619 millones de parametros.

El modelo resuelve el problema de la transcripcion en tiempo real de tailandes con calidad competitiva y bajo coste computacional: incluye pesos ONNX INT8 dinamicos que alcanzan 69,7x tiempo real en CPU pura (71,7 ms por cada 5 s de audio), ademas de los pesos completos NeMo para GPU. Es relevante porque combina licencia CC-BY-SA-4.0 (uso comercial permitido con atribucion), entrenamiento con corpus 100% comercialmente abiertos y cero datos de GigaSpeech2, y un CER ponderado de 12,45% en el benchmark publico VISAI en modo streaming de 560 ms.

La ventana de contexto no aplica en el sentido de los LLM: se trata de un modelo de audio, con vocabulario SentencePiece de 2.048 piezas para tailandes e ingles. Su interes practico esta en despliegues de subtitulado, transcripcion de reuniones y asistentes de voz en tailandes sobre hardware modesto, incluido CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT con cache multi-chunk (Cache-Aware Multi-Chunk) |
| Parametros totales | 619 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; modos de latencia de 160 ms, 560 ms, 1120 ms y offline de 40 s) |
| Tipos de cuantizacion | INT8 dinamica (ONNX); pesos completos en NeMo |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | .nemo (NeMo, precision completa), ONNX INT8 (encoder 622,4 MB + decoder-joint 9,8 MB) |
| Vocabulario | SentencePiece de 2.048 piezas (tailandes + ingles) |
| Tamano del repositorio | 3,1 GB |
| Modelo base | nectec/Pathumma-asr-streaming-th-0.6b |

## Arquitectura y entrenamiento

El modelo es un FastConformer-RNNT con atencion cacheada multi-chunk, disenado para streaming. Un unico checkpoint soporta cuatro configuraciones de chunk y contexto: [70,1] (160 ms), [70,6] (560 ms, modo primario), [70,13] (1120 ms) y [70,512] (offline, hasta 40 s). El decodificador es RNN-T con beam search (beam=6 en la evaluacion) y decodificacion por lotes. La exportacion ONNX aplica cuantizacion dinamica INT8 al encoder y al decoder-joint para inferencia en CPU.

El entrenamiento se realizo exclusivamente con corpus 100% comercialmente abiertos y sin datos de GigaSpeech2 (condicion "Zero-GS2"), segun declara el autor. No se especifican en la informacion disponible el numero total de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado adicionales. El repositorio incluye utilidades complementarias: un diarizador (TitaNet-Large offline, Apache-2.0, y Nemotron-3-ONNX streaming, OpenMDW-1.1) con impacto declarado de 0,00% en el CER del ASR, y un formateador de subtitulos tailandeses con exportacion .srt/.vtt y modo karaoke.

## Capacidades

- Reconocimiento automatico del habla en streaming para tailandes y tailandes-ingles.
- Cuatro modos de latencia conmutables desde el mismo checkpoint: 160 ms, 560 ms, 1120 ms y offline (40 s).
- Inferencia en CPU mediante ONNX INT8 dinamico a 69,7x tiempo real (71,7 ms por 5 s de audio).
- Inferencia en GPU con NeMo a 424-481x tiempo real (p50 de 75 ms) en modo 560 ms.
- Diarizacion de hablantes integrada (numero ilimitado de hablantes en modo offline).
- Generacion de subtitulos con filtro de muletillas tailandesas y exportacion .srt/.vtt/karaoke.
- Manejo de dialecto isan (CER de 2,89% en el conjunto de prueba declarado).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Subtitulado en directo de television y retransmisiones: el modo de 560 ms permite generar subtitulos tailandeses con un retardo inferior al segundo, y el formateador incluido exporta .srt/.vtt con segmentacion por pausas.
- Transcripcion de reuniones con diarizacion: el diarizador offline TitaNet-Large identifica hablantes sin degradar el CER del ASR, adecuado para actas de reuniones en tailandes.
- Asistentes de voz y centros de llamadas: el modo de 160 ms reduce la latencia percibida en interacciones conversacionales, y el modo 560 ms equilibra precision y velocidad.
- Despliegue en hardware sin GPU: los pesos ONNX INT8 corren a 69,7x tiempo real en CPU, lo que permite transcripcion en tiempo real en servidores modestos o equipos de borde.
- Analisis de contenido audiovisual a gran escala: el modo offline (40 s) con CER de 12,14% en Pub6 sirve para transcribir archivos completos con mayor precision que el modo streaming.
- Investigacion sobre ASR tailandes: al estar entrenado con corpus comercialmente abiertos y sin GigaSpeech2, sirve como referencia reproducible para comparativas con modelos que si usan ese corpus.
- Aplicaciones de accesibilidad: transcripcion en vivo de clases o eventos para personas con discapacidad auditiva, con exportacion de subtitulos sincronizados.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER, normalizacion VISAI spoken-form, 0% LLM, beam=6):

| Conjunto | 560 ms [70,6] (primario) | Offline 40 s [70,512] |
|---|---|---|
| Pub6 ponderado (por defecto) | 12,45% | 12,14% |
| Pub5 sin isan | 13,93% | 13,57% |
| Far-Field Meeting | 42,21% | 40,95% |
| Close-Talk | 13,37% | 13,19% |
| TVSpeech | 6,75% | 6,76% |
| GigaSpeech2 Thai (Zero-GS2) | 11,40% (11,26% en las 8.823 completas) | 10,78% |
| FLEURS Thai | 6,52% | 6,39% |
| Isan (dialecto) | 2,89% | 2,83% |
| yodas_lec | 6,54% | 6,39% |
| Velocidad (RTFx) | 424-481x GPU (p50 75 ms); 69,7x CPU | 430x GPU |

El autor indica que este checkpoint supero a todos los candidatos v5-Stream v2 (12,49%-12,55% en [70,6]) tanto en Pub6 como en Pub5. Los resultados no estan verificados de forma independiente (verified: false).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 619 M de parametros, los pesos NeMo en precision completa ocupan aproximadamente 2,4 GB, por lo que caben en GPUs con 8 GB o mas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor reporta 424-481x tiempo real en GPU (p50 de 75 ms por fragmento).
- CPU: los pesos ONNX INT8 (632,2 MB en total) funcionan en CPU pura a 69,7x tiempo real.
- Cabe en GPU de consumo: si, dado el tamano de 619 M de parametros; no se especifican modelos concretos.
- Opciones de despliegue: NVIDIA NeMo (formato .nemo), ONNX Runtime (INT8) para CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a ASR).
- Latencia: modos de 160 ms, 560 ms y 1120 ms de chunk; 71,7 ms por 5 s de audio en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Enfoque | CER declarado |
|---|---|---|---|---|---|
| geniustree/pruksa-stream | 619 M | th, en | CC-BY-SA-4.0 | Streaming multi-chunk | 12,45% (Pub6, 560 ms) |
| geniustree/pruksa (compañero) | no disponible | th, en | no disponible | Offline | 11,82% (Pub6, offline) |
| nectec/Pathumma-asr-streaming-th-0.6b | 0,6 B (aprox.) | th | no disponible | Streaming (modelo base) | no disponible |

No se dispone de datos de benchmarks de terceros para una comparacion independiente con otros modelos ASR tailandeses.

## Limitaciones y advertencias

- El CER en Far-Field Meeting es muy alto (42,21% en streaming y 40,95% offline), por lo que el modelo no es fiable en audio de reunion con microfonos lejanos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false).
- El modo streaming de 560 ms pierde precision frente al offline en casi todos los conjuntos (por ejemplo, Pub6: 12,45% frente a 12,14%).
- Riesgo de alucinacion y errores en audio ruidoso, con acentos no tailandeses o con mezcla de codigo no contemplada.
- La licencia CC-BY-SA-4.0 permite uso comercial pero exige atribucion clara a Genius-Tree Co., Ltd. y compartir cualquier peso derivado bajo la misma licencia (ShareAlike), lo que puede condicionar productos propietarios.
- El modelo esta orientado a tailandes e ingles; no se documenta soporte para otros idiomas.
- No se especifican datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez mas alla de los conjuntos VISAI.
- El diarizador streaming usa Nemotron-3-ONNX bajo OpenMDW-1.1, licencia distinta de la del modelo principal.

## Enlaces

- Hugging Face: https://huggingface.co/geniustree/pruksa-stream
- Modelo companero offline: https://huggingface.co/geniustree/pruksa
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-streaming-th-0.6b
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Web de Genius-Tree Co., Ltd.: https://geniustree.co.th

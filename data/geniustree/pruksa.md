# geniustree/pruksa

## Resumen

Pruksa (พฤกษา) es un modelo de reconocimiento automatico del habla (ASR) para tailandes y tailandes-ingles desarrollado por Genius-Tree Co., Ltd. Se construye sobre `nectec/Pathumma-asr-rnnt-0.6b` y emplea una arquitectura Bidirectional FastConformer con decodificador RNNT (transducer). Con 618 millones de parametros, esta disenado para inferencia offline con acentos en precision y eficiencia en CPU.

La relevancia del modelo radica en su politica de datos: se entrena exclusivamente con corpus Commercial-Open y Zero-GigaSpeech2, lo que evita dependencias de licencias restrictivas y facilita su adopcion comercial. Se distribuye en dos formatos: pesos completos NeMo (`.nemo`) para GPU y pesos ONNX Dynamic INT8 de 632 MB que alcanzan 55,6x tiempo real en CPU pura (89,9 ms por cada 5 segundos de audio).

El modelo cubre tailandes estandar, dialecto isan y contenido audiovisual, con resultados CER competitivos (5,58% en FLEURS Thai, 3,72% en Isan, 11,82% en el benchmark agregado VISAI Pub6). Se libera bajo licencia CC-BY-SA-4.0, que permite uso comercial con atribucion y comparticion de derivados bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bidirectional FastConformer + RNNT (transducer) |
| Parametros totales | 618M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana por segmento) |
| Tipos de cuantizacion | Dynamic INT8 (ONNX); pesos completos en `.nemo` |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | NeMo `.nemo`, ONNX (encoder + decoder-joint INT8) |

## Arquitectura y entrenamiento

El modelo es un FastConformer bidireccional (atencion completa en ambas direcciones, `[-1, -1]`) acoplado a un decodificador RNNT. Los pesos publicados corresponden a un "WiSE-FT 50/50 soup", es decir, una interpolacion de pesos entre un modelo fine-tuneado y el modelo base para equilibrar rendimiento en dominio y robustez general. El vocabulario es un SentencePiece de 2048 piezas que cubre tailandes e ingles.

El entrenamiento se realizo sobre corpus 100% Commercial-Open y sin datos de GigaSpeech2 (condicion Zero-GS2), lo que constituye la innovacion principal del release: un modelo ASR tailandes con trazabilidad de licencias para uso comercial. La model card menciona un pipeline "Tier-2" que anade preprocesado (Auto-Gated MF2, WPE-28, Gate B3+ y una normalizacion de particula `อ่ะ→อะ`) sobre el modelo crudo, con impacto marginal en CER. No se detalla el numero exacto de horas de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Transcripcion de voz a texto en tailandes e ingles (y mezcla code-switching tailandes-ingles).
- Reconocimiento de dialecto isan con CER bajo (3,72% en el test set reportado).
- Procesamiento de audio de campo cercano (close-talk) y de campo lejano (reuniones a 3-10 m).
- Transcripcion de contenido audiovisual (TVSpeech) con CER del 6,62% en el pipeline Tier-2.
- Inferencia offline en CPU mediante ONNX Runtime INT8 a 55,6x tiempo real.
- Inferencia en GPU con NeMo a aproximadamente 480x tiempo real (segun la model card).
- Diarizacion de hablantes ilimitados incluida como script auxiliar (`pruksa_diarizer.py`, basado en TitaNet-Large y Nemotron-3-ONNX), con impacto declarado de 0,00% en CER.
- Generacion de subtitulos `.srt`, `.vtt` y karaoke con filtro de muletillas tailandesas y exportador Pause-DP (`thai_subtitle_formatter.py`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Subtitulado automatico de video en tailandes: el modelo transcribe audio y el exportador `thai_subtitle_formatter.py` genera `.srt`/`.vtt` con segmentacion por pausas, adecuado para plataformas de contenido y television.
- Transcripcion de reuniones de campo lejano: con CER del 39,17% en LOTUSDIS (3-10 m) es usable para actas asistidas, aunque requiere revision humana; el diarizador integrado separa hablantes.
- Atencion al cliente en call centers tailandeses: la inferencia CPU a 55,6x tiempo real permite desplegar en servidores sin GPU, procesando llamadas grabadas por lotes.
- Servicios de accesibilidad (subtitulado en directo diferido): el modelo offline admite procesamiento por segmentos de audio con baja latencia en CPU (89,9 ms por 5 s).
- Investigacion en ASR tailandes: al ser Zero-GS2 y Commercial-Open, sirve como baseline reproducible y con licencia limpia para comparaciones academicas.
- Procesamiento de archivos de audio historicos o de archivo: el pipeline Tier-2 con WPE-28 y Auto-Gated MF2 mejora la robustez en grabaciones con reverberacion.
- Integracion en productos SaaS de transcripcion: los pesos ONNX INT8 de 632 MB se empaquetan en contenedores sin dependencia de CUDA, reduciendo coste de infraestructura.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER, normalizacion VISAI spoken-form, 0% LLM):

| Modo (Pruksa 618M, 0% LLM) | Pub6 (default) | Pub5 (sin Isan) | Far-field (3-10 m) | Close-talk | TVSpeech | GigaSpeech2 (Zero-GS2) | FLEURS | Isan |
|---|---|---|---|---|---|---|---|---|
| `.nemo` crudo (beam=6) | 11,97% | 13,24% | 39,55% | 12,72% | 7,08% | 10,76% | 5,61% | 3,71% |
| Pipeline Tier-2 | 11,82% | 13,07% | 39,17% | 12,69% | 6,62% | 10,72% | 5,58% | 3,72% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- GPU: aproximadamente 2,4 GB de VRAM para los pesos `.nemo` completos (segun la model card); el pipeline Tier-2 requiere unos 3,5 GiB.
- CPU: los pesos ONNX INT8 suman 632 MB (622,2 MB encoder + 9,8 MB decoder-joint) y funcionan con ONNX Runtime en CPU pura a 55,6x tiempo real.
- GPU consumer: cabe holgadamente en cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.).
- Despliegue: NeMo (GPU), ONNX Runtime (CPU o GPU). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo ASR.
- Latencia: 89,9 ms por cada 5 s de audio en CPU INT8; en GPU, aproximadamente 480x tiempo real segun el autor.
- Para streaming en tiempo real (560 ms), el autor remite a un release complementario: `geniustree/pruksa-stream`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| geniustree/pruksa | 618M | th, en | CC-BY-SA-4.0 | NeMo, ONNX INT8 | Zero-GS2, Commercial-Open |
| nectec/Pathumma-asr-rnnt-0.6b | 618M (base) | th | no disponible | NeMo | Modelo base del que deriva Pruksa |
| geniustree/pruksa-stream | no disponible | th, en | no disponible | no disponible | Variante streaming 560 ms del mismo autor |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Rendimiento degradado en audio de campo lejano: CER del 39,17% en LOTUSDIS a 3-10 m, muy superior al de campo cercano; no es adecuado sin revision para reuniones largas.
- Riesgo de alucinacion y errores en nombres propios, numeros y terminologia tecnica, comun en modelos ASR; requiere postprocesado o verificacion en produccion.
- Cobertura limitada a tailandes e ingles; no soporta otros idiomas ni code-switching con lenguas distintas del par th-en.
- La licencia CC-BY-SA-4.0 obliga a atribucion explicita a Genius-Tree Co., Ltd. y a compartir cualquier peso derivado bajo la misma licencia, lo que puede ser incompatible con productos de pesos cerrados.
- El pipeline Tier-2 (11,82% CER) depende de scripts y preprocesado especificos del autor; el modelo crudo rinde ligeramente peor (11,97%).
- No se han publicado evaluaciones independientes ni verificacion de los benchmarks (todos marcados como `verified: false` en la model card).
- Modelo sin soporte de tool calling ni razonamiento; no debe emplearse fuera de tareas de transcripcion.
- Fecha de creacion del repositorio (2026-12-08) y ausencia de descargas/likes: ecosistema y validacion comunitaria practicamente inexistentes en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/geniustree/pruksa
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
- Variante streaming: https://huggingface.co/geniustree/pruksa-stream
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Web del autor: https://geniustree.co.th

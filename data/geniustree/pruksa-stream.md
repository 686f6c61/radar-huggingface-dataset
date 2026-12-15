# geniustree/pruksa-stream

## Resumen

Pruksa-Stream v3.0 (พฤกษา-สตรีม 3.0) es un modelo de reconocimiento automático del habla (ASR) en streaming para tailandés y tailandés-inglés, desarrollado por Genius-Tree Co., Ltd. y publicado en Hugging Face bajo licencia CC-BY-SA-4.0. Se trata de un FastConformer-RNNT con mecanismo cache-aware, de 619 millones de parámetros, afinado a partir de `nectec/Pathumma-asr-streaming-th-0.6b` sobre la implementación de NVIDIA NeMo (Apache-2.0).

Su relevancia radica en que ofrece un único checkpoint con cuatro modos de latencia conmutables (160 ms, 560 ms, 1120 ms y 40 s offline) y se distribuye tanto en pesos NeMo de precisión completa como en ONNX Dynamic INT8 de aproximadamente 632 MB, lo que permite inferencia en CPU a unas 70 veces el tiempo real. El modelo se ha entrenado con unas 3257 horas de audio 100 % comercial-abierto, sin datos de GigaSpeech2 ni de FLEURS en entrenamiento (Zero-GS2, Zero-FLEURS-Train), lo que refuerza la validez de sus métricas en conjuntos de test públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT cache-aware multi-chunk (NeMo) |
| Parametros totales | 619M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming; modos de chunk de 160 ms a 40 s offline) |
| Tipos de cuantizacion | Dynamic INT8 (ONNX CPU, ~632 MB); pesos NeMo de precisión completa |
| Idiomas soportados | Tailandés (th) y tailandés-inglés (th, en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | NeMo (.nemo) y ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cache-Aware Multi-Chunk FastConformer-RNNT de NVIDIA NeMo: un encoder FastConformer con estado de caché que se arrastra entre chunks y un decoder RNNT con búsqueda por haz (beam 6 en las evaluaciones publicadas). El mismo checkpoint soporta cuatro configuraciones de latencia: 160 ms con chunk `[70,1]`, 560 ms con `[70,6]` (modo principal), 1120 ms con `[70,13]` y 40 s offline con `[70,512]`.

El entrenamiento se realizó sobre aproximadamente 3257 horas de audio con la restricción explícita de ser 100 % comercial-abierto, 100 % Zero-GigaSpeech2 y 100 % Zero-FLEURS-Train. El proceso incluyó dos etapas de Noisy Student, un pulido posterior con datos "Ultra-Gold" y una mezcla de modelos (Tri-Soup 55/25/20). La versión v3.0 mejora sobre v1.0 y v2.0 en todos los conjuntos evaluados, con especial énfasis en la reducción de alucinaciones en silencio (HushBench-TH pasa de 41,5 % en v1.0 a 3,0 % en v3.0) y en la precisión en habla rápida de radiodifusión (TVSpeech de 7,35 % a 5,70 %).

## Capacidades

- Reconocimiento de voz en tiempo real en tailandés y tailandés-inglés con latencia configurable (160 ms, 560 ms, 1120 ms u offline de 40 s).
- Streaming cache-aware verdadero: el estado del encoder y de la búsqueda por haz se conserva entre chunks, sin reprocesar el audio previo.
- Transcripción de habla rápida de radiodifusión, reuniones cercanas (condenser, lapel, speakerphone) y reuniones a distancia (micrófonos a 3 m y 10 m).
- Manejo de dialectos regionales del tailandés, incluido el isan, con CER de 4,10 % en el conjunto de test de Isan.
- Robustez frente a silencios: tasa de alucinación en silencio del 3,0 % en HushBench-TH.
- Inferencia en CPU mediante ONNX Dynamic INT8 a unas 70 veces el tiempo real.
- No dispone de soporte de tool calling, razonamiento multi-paso ni capacidades de visión o audio más allá de ASR.

## Casos de uso

- Subtitulado en directo de retransmisiones televisivas: el modo de 560 ms y el CER de 5,70 % en TVSpeech permiten generar subtítulos con latencia inferior a un segundo en habla rápida de locutor.
- Transcripción de reuniones presenciales: el modelo maneja audio de micrófonos de mesa, solapa y altavoz con CER entre 12,55 % y 16,17 %, adecuado para actas automáticas con revisión humana.
- Atención al cliente telefónica en tailandés: el modo de 160 ms permite respuestas casi instantáneas en sistemas de IVR o agentes de voz, con la ventaja de ejecutarse en CPU sin GPU dedicada.
- Transcripción de clases y conferencias técnicas: el modo offline de 40 s con VAD de pausas alcanza un CER de 9,67 % en una conferencia técnica de 10 minutos, útil para apuntes y búsqueda posterior.
- Procesamiento masivo en servidores sin GPU: los pesos ONNX INT8 de 632 MB permiten desplegar ASR en contenedores CPU a 70 veces tiempo real, reduciendo costes de infraestructura.
- Sistemas de accesibilidad para contenido en tailandés: transcripción de audio a texto en aplicaciones móviles o web con la licencia CC-BY-SA-4.0, siempre que se atribuya a Genius-Tree y se comparta igual cualquier modelo derivado.
- Detección de actividad de voz y limpieza de grabaciones con pausas largas: la baja tasa de alucinación en silencio (3,0 %) evita transcripciones fantasma en segmentos sin habla.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con normalización VISAI spoken-form, streaming chunk-by-chunk real a 560 ms `[70,6]`, beam 6, conjuntos de test completos, 0 % LLM y sin datos de FLEURS ni GigaSpeech2 en entrenamiento:

| Conjunto | Metrica | Valor v3.0 | Valor v1.0 (referencia) |
|---|---|---|---|
| VISAI All6 Public (ponderado) | W-CER | 12,58 % | no disponible |
| FLEURS Thai Test | CER | 6,16 % | 6,97 % |
| Isan Dialect Test | CER | 4,10 % | no disponible |
| TVSpeech | CER | 5,70 % | 7,35 % |
| GigaSpeech2 Thai Test (Zero-GS2) | CER | 11,93 % | no disponible |
| Close-Talk Meeting (media 3 mic) | CER | 14,18 % | 14,86 % |
| Far-Field Meeting (media 2 mic) | CER | 41,05 % | 42,07 % |
| 10-Min Thai Technical Lecture (Pause-VAD 24 s) | CER | 9,67 % | 11,02 % |
| HushBench-TH | Tasa de alucinación en silencio | 3,0 % | 41,5 % |

Desglose del modo Close-Talk: condenser 12,55 %, lapel 13,80 %, speakerphone 16,17 %. Desglose del modo Far-Field: 10 m 39,08 %, 3 m 43,02 %.

## Requisitos de hardware

- Pesos NeMo de precisión completa: 619M parámetros, aproximadamente 2,5 GB en FP16/BF16; requiere GPU con al menos 4 GB de VRAM para inferencia en streaming.
- Pesos ONNX Dynamic INT8: unos 632 MB, ejecutables en CPU a aproximadamente 70 veces el tiempo real.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 4 GB de VRAM (RTX 3060, RTX 4090, A100, H100) para los pesos NeMo; no requiere GPU para la variante ONNX.
- Cabe en GPU de consumo: sí, en RTX 3060 o superiores; también en CPU.
- Opciones de despliegue: NeMo (`transcribe_nemo_cache_aware_streaming` del script `pruksa_stream_infer.py`), ONNX Runtime para CPU.
- Latencia y throughput: latencia configurable de 160 ms, 560 ms o 1120 ms según el modo; en CPU ONNX INT8, unas 70 veces tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pruksa-Stream v3.0 | 619M | Chunks de 160 ms a 40 s offline | VISAI All6 12,58 % W-CER; FLEURS 6,16 % | CC-BY-SA-4.0 | Hugging Face (NeMo + ONNX) |
| NECTEC Pathumma ASR Streaming 0.6b | ~600M | Streaming (modelo base) | no disponible en la informacion proporcionada | CC-BY-SA-4.0 | Hugging Face |
| geniustree/pruksa (offline) | no disponible | Offline | VISAI All6 12,34 %; FLEURS 5,36 %; Lec10m 8,97 % | CC-BY-SA-4.0 | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index; conviene reproducirlos antes de tomar decisiones de producción.
- El rendimiento en campo lejano es notablemente peor (41,05 % CER en Far-Field) que en campo cercano, por lo que no es adecuado para salas grandes sin micrófonos dedicados.
- El modelo está orientado a tailandés y tailandés-inglés; la cobertura de otros idiomas no está documentada.
- La licencia CC-BY-SA-4.0 permite uso comercial, pero obliga a atribuir a Genius-Tree Co., Ltd. y a compartir bajo la misma licencia cualquier peso derivado, lo que puede ser restrictivo en productos propietarios.
- Riesgo de alucinación en silencio reducido pero no nulo (3,0 % en HushBench-TH); se recomienda VAD en producción.
- El modelo no incluye puntuación ni normalización de texto más allá de la normalización spoken-form usada en evaluación; la salida puede requerir post-procesado.
- El repo ocupa 9,4 GB, lo que incluye pesos NeMo y ONNX; hay que seleccionar el formato adecuado para cada despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/geniustree/pruksa-stream
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-streaming-th-0.6b
- Versión offline companion: https://huggingface.co/geniustree/pruksa
- Repositorio NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Web de Genius-Tree: https://geniustree.co.th

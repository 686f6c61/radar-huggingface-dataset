# geniustree/pruksa-stream

## Resumen

Pruksa-Stream v3.0 es un modelo de reconocimiento automatico del habla (ASR) en streaming, de codigo abierto, desarrollado por Genius-Tree Co., Ltd. y publicado en Hugging Face bajo el identificador `geniustree/pruksa-stream`. Se trata de un FastConformer-RNNT con cache consciente de fragmentos (cache-aware multi-chunk) de 619 millones de parametros, afinado a partir de `nectec/Pathumma-asr-streaming-th-0.6b` sobre la infraestructura NeMo de NVIDIA.

El modelo resuelve la transcripcion en tiempo real de tailandes y tailandes-ingles con una latencia primaria de 560 ms, aunque el mismo checkpoint permite conmutar entre cuatro modos de latencia (160 ms, 560 ms, 1120 ms y 40 s offline). Su relevancia actual radica en que combina entrenamiento con corpus 100 % comerciales y libres (sin GigaSpeech2 ni FLEURS en entrenamiento), una tasa de alucinacion en silencio del 3,0 % y pesos ONNX INT8 de aproximadamente 632 MB que permiten inferencia en CPU a unas 70 veces el tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT con cache consciente de fragmentos (multi-chunk) |
| Parametros totales | 619 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming; modos de chunk de 160 ms a 40 s offline) |
| Tipos de cuantizacion | FP32/BF16 en `.nemo`; ONNX Dynamic INT8 |
| Idiomas soportados | Tailandes (th) y tailandes-ingles (th, en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | NeMo (`.nemo`) y ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cache-Aware FastConformer-RNNT de NVIDIA NeMo, un codificador convolucional-aumentado con atencion de cache por fragmentos y un decodificador RNNT con busqueda por haz. El checkpoint unico expone cuatro modos de latencia conmutables: `160 ms [70,1]`, `560 ms [70,6]` (modo primario), `1120 ms [70,13]` y `40 s Offline [70,512]`. El entrenamiento se realizo en dos etapas de Noisy Student seguidas de un pulido "Ultra-Gold" y un Tri-Soup con proporciones 55/25/20, sobre aproximadamente 3257 horas de audio 100 % comercial y abierto, sin datos de GigaSpeech2 ni del conjunto de entrenamiento de FLEURS.

La innovacion tecnica principal es el empaquetado dual: pesos NeMo de precision completa para GPU y pesos ONNX Dynamic INT8 de unos 632 MB para CPU, permitiendo despliegue en entornos sin acelerador. La evaluacion se realiza en streaming real fragmento a fragmento, manteniendo la cache del codificador y el estado de la busqueda por haz entre fragmentos, con un tail-flush EOS de 640 ms y sin LLM ni oraculos.

## Capacidades

- Reconocimiento automatico del habla en streaming con latencia configurable entre 160 ms y 40 s.
- Transcripcion de tailandes y de habla mixta tailandes-ingles.
- Robustez ante dialectos regionales (el conjunto Isan alcanza 4,10 % de CER).
- Manejo de audio de campo cercano y lejano, reuniones multiparticipante y conferencias tecnicas largas.
- Supresion de alucinaciones en silencio (3,0 % en HushBench-TH).
- Inferencia en CPU mediante ONNX INT8 a aproximadamente 70 veces el tiempo real.
- No soporta tool calling, agentes, vision ni audio generativo (es un modelo exclusivamente ASR).

## Casos de uso

- Subtitulacion en directo de television y emisiones: con 5,70 % de CER en TVSpeech y latencia de 560 ms, el modelo puede alimentar subtitulos casi instantaneos en retransmisiones de habla rapida.
- Transcripcion de reuniones de campo cercano: con 14,18 % de CER en promedio de tres microfonos, es adecuado para actas automaticas en salas con microfonos de solapa, condensador o altavoz.
- Atencion al cliente por voz en tailandes: el modo de 560 ms permite transcripcion continua de llamadas con un 3,0 % de alucinacion en silencios, reduciendo falsos positivos en deteccion de fin de turno.
- Asistentes de voz en dispositivos sin GPU: los pesos ONNX INT8 de 632 MB corren en CPU a unas 70 veces el tiempo real, habilitando transcripcion local en hardware modesto.
- Indexacion y busqueda de conferencias tecnicas: con 9,67 % de CER en una conferencia de 10 minutos y VAD de pausa de 24 s, permite generar transcripciones buscables de charlas largas.
- Transcripcion de contenido dialectal: el 4,10 % de CER en dialecto Isan lo hace util para medios regionales y servicios publicos en el noreste de Tailandia.
- Procesamiento de audio en campo lejano: aunque con 41,05 % de CER, puede emplearse en escenarios de sala con dos microfonos donde no se dispone de alternativas en tailandes.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card), en streaming real de 560 ms `[70,6]`, haz 6, conjuntos de test completos, 0 % LLM:

| Conjunto / metrica | CER / tasa | Notas |
|---|---|---|
| VISAI All6 Public W-CER | 12,58 % | Media ponderada de 6 conjuntos |
| FLEURS Thai Test | 6,16 % | Zero-FLEURS-Train |
| Isan Dialect Test | 4,10 % | Dialecto regional |
| TVSpeech | 5,70 % | Habla rapida de difusion |
| GigaSpeech2 Thai Test | 11,93 % | Zero-GS2 |
| Close-Talk Meeting | 14,18 % | Media de 3 microfonos |
| Far-Field Meeting | 41,05 % | Media de 2 microfonos |
| 10-Min Thai Technical Lecture | 9,67 % | Pause-VAD 24 s |
| HushBench-TH Silence Hallucination | 3,0 % | 6/200 clips |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 619 M de parametros, los pesos NeMo en precision completa ocupan del orden de 1,2-2,5 GB segun precision.
- GPU recomendadas: no disponible; el modelo usa NeMo y puede ejecutarse en GPU NVIDIA compatibles con CUDA.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas de VRAM en precision completa; en CPU mediante ONNX INT8 de 632 MB.
- Opciones de despliegue: NeMo (GPU) y ONNX Runtime (CPU, INT8); no se mencionan vLLM, llama.cpp ni Ollama (no aplicables a ASR).
- Latencia y throughput: latencia de chunk de 560 ms en modo primario; aproximadamente 70 veces el tiempo real en CPU con ONNX INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | CER relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pruksa-Stream v3.0 | 619 M | Streaming 160 ms-40 s | VISAI All6 12,58 %; FLEURS 6,16 % | CC-BY-SA-4.0 | Hugging Face (`geniustree/pruksa-stream`) |
| Pruksa (offline) | no disponible | Offline | VISAI All6 12,34 %; FLEURS 5,36 % | no disponible | Hugging Face (`geniustree/pruksa`) |
| Pathumma ASR Streaming th-0.6b | ~0,6 B | Streaming | no disponible | CC-BY-SA-4.0 | Hugging Face (`nectec/Pathumma-asr-streaming-th-0.6b`) |

## Limitaciones y advertencias

- El CER en campo lejano es alto (41,05 %), lo que limita su uso en salas grandes o con microfonos distantes.
- El modelo solo cubre tailandes y tailandes-ingles; no soporta otros idiomas.
- Riesgo de alucinacion reducido pero no nulo (3,0 % en silencios).
- La licencia CC-BY-SA-4.0 permite uso comercial pero exige atribucion a Genius-Tree Co., Ltd. y compartir pesos derivados bajo la misma licencia.
- La model card no detalla sesgos demograficos ni de acento especificos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- El repo ocupa 9,4 GB, por lo que el despliegue completo requiere espacio en disco considerable.

## Enlaces

- Hugging Face: https://huggingface.co/geniustree/pruksa-stream
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-streaming-th-0.6b
- Modelo offline companion: https://huggingface.co/geniustree/pruksa
- Repositorio NeMo: https://github.com/NVIDIA/NeMo
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Web de Genius-Tree: https://geniustree.co.th

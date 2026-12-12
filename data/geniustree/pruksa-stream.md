# geniustree/pruksa-stream

## Resumen

Pruksa-Stream v3.0 (พฤกษา-สตรีม 3.0) es un modelo de reconocimiento automatico del habla (ASR) en streaming desarrollado por Genius-Tree Co., Ltd. (Tailandia) y publicado con licencia CC-BY-SA-4.0. Se trata de un FastConformer-RNNT con cache consciente (cache-aware) de 619 millones de parametros, afinado a partir de NECTEC Pathumma ASR Streaming (`nectec/Pathumma-asr-streaming-th-0.6b`) sobre la base de NVIDIA NeMo. Su proposito es transcribir voz en tailandes y tailandes-ingles en tiempo real con baja latencia, un caso historicamente mal cubierto por modelos multilingues genericos.

La innovacion principal es que un unico checkpoint soporta cuatro modos de latencia conmutables: 160 ms [70,1], 560 ms [70,6] (modo primario), 1120 ms [70,13] y offline de 40 s [70,512]. Se entrena sobre aproximadamente 3.257 horas de corpus 100% comercial-abierto, sin datos de GigaSpeech2 ni del split de entrenamiento de FLEURS, lo que permite medir generalizacion real (Zero-GS2, Zero-FLEURS-Train).

El modelo se distribuye en dos formatos: pesos NeMo (`.nemo`) en precision completa para GPU y pesos ONNX Dynamic INT8 de unos 632 MB para CPU, que alcanzan aproximadamente 70x tiempo real en CPU pura. Es relevante ahora porque ofrece una alternativa abierta y comercialmente usable para ASR tailandes en produccion, con un indice de alucinacion en silencio del 2,5% (HushBench-TH), muy inferior al de versiones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT cache-aware multi-chunk (NeMo) |
| Parametros totales | 619 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de streaming por chunks; modos de latencia de 160 ms a 40 s) |
| Tipos de cuantizacion | ONNX Dynamic INT8 (CPU, ~632 MB); pesos NeMo en precision completa |
| Idiomas soportados | tailandes (th), tailandes-ingles (th, en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | NeMo (`.nemo`), ONNX (INT8 dinamico) |

## Arquitectura y entrenamiento

El modelo es un FastConformer-RNNT con atencion cache-aware y entrenamiento multi-chunk, lo que permite reutilizar el mismo conjunto de pesos para distintos regimenes de latencia variando el tamano de chunk y el numero de chunks de contexto: [70,1] para 160 ms, [70,6] para 560 ms, [70,13] para 1120 ms y [70,512] para modo offline de 40 s. El decodificador es RNNT (transducer), lo que evita dependencia de un modelo de lenguaje externo en la decodificacion y mantiene el coste computacional acotado en streaming.

El entrenamiento se realizo sobre aproximadamente 3.257 horas de audio con una estrategia en dos etapas de Noisy Student, seguida de un pulido "Ultra-Gold" y una mezcla Tri-Soup con proporciones 55/25/20. El autor declara explicitamente que el corpus es 100% comercial-abierto, 100% Zero-GigaSpeech2 y 100% Zero-FLEURS-Train, de modo que los resultados en esos conjuntos miden generalizacion fuera de dominio. La decodificacion de referencia usa beam=6 con `malsd_batch` y un tail-flush de EOS de 640 ms.

## Capacidades

- Transcripcion de voz en streaming en tailandes y tailandes-ingles con latencia conmutable (160 ms, 560 ms, 1120 ms) y modo offline.
- Reconocimiento en tiempo real sobre audio de microfono unico o multiple (hasta 5 microfonos en la evaluacion LOTUSDIS).
- Manejo de dialectos regionales: resultados especificos en dialecto isan (CER 4,15%).
- Robustez ante audio de reunion close-talk (3 microfonos) y far-field (2 microfonos, distancias de 3 m y 10 m).
- Transcripcion de discurso tecnico de larga duracion (10 minutos) con VAD de pausas.
- Baja tasa de alucinacion en silencio (2,5% en HushBench-TH), relevante para despliegues continuos.
- Inferencia en CPU pura mediante ONNX INT8 a aproximadamente 70x tiempo real.
- No dispone de tool calling, function calling, capacidades de agente ni vision; es exclusivamente ASR.

## Casos de uso

- Subtitulado en directo de retransmisiones tailandesas: el modo de 560 ms permite generar subtitulos con retardo inferior a un segundo, y el resultado en TVSpeech (CER 5,67%) supera al modelo offline de referencia de NECTEC en ese dominio.
- Transcripcion de reuniones close-talk: con 3 microfonos (lapel, condenser, speakerphone) el CER medio es del 14,00%, adecuado para actas automaticas y busqueda posterior en el texto.
- Reuniones en sala grande o far-field: con 2 microfonos a 3 m y 10 m el CER es del 40,97%, util para diarizacion y resumen aproximado aunque no para transcripcion literal.
- Asistentes de voz para atencion al cliente en tailandes: el modo de 160 ms reduce la latencia percibida y el modelo puede ejecutarse en CPU con ONNX INT8, abaratando el coste por minuto en produccion.
- Transcripcion de clases y ponencias tecnicas: el CER del 9,47% en una lecture de 10 minutos con VAD de pausas de 24 s permite generar apuntes indexables.
- Procesamiento por lotes en servidores sin GPU: los pesos ONNX INT8 de 632 MB y el rendimiento de 70x tiempo real permiten transcribir horas de audio en una sola maquina CPU.
- Investigacion en ASR de bajos recursos: el modelo sirve como baseline abierto para tailandes e isan, con protocolo de evaluacion Zero-GS2 y Zero-FLEURS-Train reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados), normalizacion VISAI spoken-form, 0% LLM, modo 560 ms [70,6]:

| Conjunto | Metrica | Valor |
|---|---|---|
| VISAI All6 Public (ponderado) | W-CER | 12,54% |
| FLEURS Thai Test | CER | 6,10% |
| Isan Dialect Test | CER | 4,15% |
| TVSpeech | CER | 5,67% |
| GigaSpeech2 Thai Test (Zero-GS2) | CER | 12,04% |
| Close-Talk Meeting (3 mic, media) | CER | 14,00% |
| Far-Field Meeting (2 mic, media) | CER | 40,97% |
| Lecture tecnica 10 min (Pause-VAD 24 s) | CER | 9,47% |
| HushBench-TH | tasa de alucinacion en silencio | 2,5% |

Desgloses adicionales aportados por el autor: close-talk condenser 12,44%, lapel 13,69%; far-field 10 m 38,96%, 3 m 42,98%. Comparado con la version v1.0 del mismo modelo, TVSpeech mejora 1,68 puntos (7,35% a 5,67%), FLEURS 0,87 puntos (6,97% a 6,10%) y la tasa de alucinacion en silencio cae de 41,5% a 2,5% (16,6x menor).

## Requisitos de hardware

- Pesos NeMo en precision completa: el repositorio ocupa 9,4 GB, aunque el checkpoint de 619 M en fp32 ronda los 2,5 GB; se recomienda GPU con al menos 8 GB de VRAM para inferencia en streaming con beam=6.
- Pesos ONNX Dynamic INT8: aproximadamente 632 MB, ejecutables en CPU sin GPU, con rendimiento declarado de aproximadamente 70x tiempo real.
- GPU recomendadas: cualquier GPU moderna con 8 GB o mas (RTX 3060/4060, RTX 4090, A100, H100); el modelo es pequeno y no requiere tensor parallelism.
- Cabe en GPU de consumo: si, en todas las RTX con 8 GB o mas de VRAM.
- Despliegue: NeMo (nativo), ONNX Runtime para CPU, y contenedores propios de NeMo para servido; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a ASR.
- Latencia y throughput: modos de 160 ms, 560 ms y 1120 ms de latencia algorritmica; 70x tiempo real en CPU con ONNX INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / latencia | CER tailandes (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pruksa-Stream v3.0 | 619 M | 160 ms a 40 s (4 modos) | TVSpeech 5,67%, FLEURS 6,10%, All6 12,54% | CC-BY-SA-4.0 | Hugging Face |
| NECTEC Pathumma ASR Streaming th-0.6b | 0,6 B | streaming | modelo base; sin cifras propias en la informacion | CC-BY-SA-4.0 | Hugging Face |
| NECTEC Pathumma ASR Offline | no disponible | offline | TVSpeech 6,00% (citado por el autor) | no disponible | Hugging Face |
| geniustree/pruksa (offline, mismo autor) | no disponible | offline | All6 12,34%, FLEURS 5,36%, Lec10m 8,97% | CC-BY-SA-4.0 | Hugging Face |

## Limitaciones y advertencias

- El rendimiento en far-field es debil: CER del 40,97% con 2 microfonos, insuficiente para transcripcion literal en salas grandes.
- El CER en GigaSpeech2 (12,04%) y en el agregado VISAI All6 (12,54%) indica margen de mejora en audio espontaneo y de dominio abierto.
- Los benchmarks estan declarados por el autor y marcados como no verificados; no hay evaluacion independiente en la informacion disponible.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribucion clara a Genius-Tree Co., Ltd. y compartir cualquier peso derivado bajo la misma licencia, lo que puede ser incompatible con productos de pesos cerrados.
- El modelo esta especializado en tailandes e ingles; el soporte de otros idiomas no esta declarado.
- Riesgo de alucinacion residual del 2,5% en silencio segun HushBench-TH; conviene aplicar VAD y filtros posteriores en produccion.
- No dispone de capacidades de vision, audio-vision, tool calling ni razonamiento multi-paso.
- La decodificacion de referencia usa beam=6 y tail-flush de 640 ms; configuraciones distintas pueden alterar los CER reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geniustree/pruksa-stream
- Version offline del mismo autor: https://huggingface.co/geniustree/pruksa
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-streaming-th-0.6b
- NeMo (NVIDIA): https://github.com/NVIDIA/NeMo
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Web de Genius-Tree: https://geniustree.co.th

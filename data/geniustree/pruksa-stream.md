# geniustree/pruksa-stream

## Resumen
Pruksa-Stream v3.0 es un modelo de reconocimiento automático del habla (ASR) en streaming en tiempo real para tailandés e inglés, desarrollado por Genius-Tree Co., Ltd. y publicado en Hugging Face (`geniustree/pruksa-stream`). Es un fine-tuning del modelo NECTEC Pathumma ASR Streaming (`nectec/Pathumma-asr-streaming-th-0.6b`), construido sobre la arquitectura Cache-Aware Multi-Chunk FastConformer-RNNT de NVIDIA NeMo.

El modelo tiene 619 millones de parámetros y ofrece un único checkpoint con cuatro modos de latencia conmutables: 160 ms (`[70,1]`), **560 ms (`[70,6]`, modo principal)**, 1120 ms (`[70,13]`) y 40 s offline (`[70,512]`). Se entrenó con ~3.257 horas de corpus 100 % comercial-abierto, 100 % Zero-GigaSpeech2 y 100 % Zero-FLEURS-Train, mediante un proceso en dos etapas de Noisy Student, pulido Ultra-Gold y un Tri-Soup 55/25/20.

Su relevancia radica en combinar streaming real con un modelo de tamaño medio que, en formato ONNX Dynamic INT8 (~632 MB), alcanza ~70× tiempo real en CPU pura, lo que facilita el despliegue en entornos sin GPU. Además, reduce drásticamente las alucinaciones sobre silencio (3,0 % frente a 41,5 % en v1.0) y mantiene licencias que permiten uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cache-Aware Multi-Chunk FastConformer-RNNT (NeMo) |
| Parametros totales | 619M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Streaming por chunks; ventana efectiva configurable: 160 ms `[70,1]`, 560 ms `[70,6]`, 1120 ms `[70,13]`, 40 s offline `[70,512]` |
| Tipos de cuantizacion | FP32/FP16 en NeMo (`.nemo`), ONNX Dynamic INT8 (~632 MB) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | NVIDIA Open Model License (modelo base) + CC-BY-SA-4.0 (contribuciones de Genius-Tree) |
| Formato de pesos | NeMo (`.nemo`) y ONNX |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura Cache-Aware Multi-Chunk FastConformer con decodificador RNNT (Recurrent Neural Network Transducer), implementada en NVIDIA NeMo. El mecanismo cache-aware permite procesar el audio por chunks con solapamiento y reutilizar estado entre ventanas, de modo que el mismo checkpoint puede operar en cuatro modos de latencia distintos sin reentrenamiento: desde 160 ms hasta offline de 40 s.

El entrenamiento se realizó sobre ~3.257 horas de audio con una política estricta de datos: 100 % comercial-abierto, sin GigaSpeech2 (Zero-GS2) y sin FLEURS en entrenamiento (Zero-FLEURS-Train). El procedimiento incluye dos etapas de Noisy Student (autoentrenamiento con datos pseudo-etiquetados), una fase de pulido Ultra-Gold con datos de alta calidad y una fusión final tipo Tri-Soup con pesos 55/25/20. Esta combinación busca reducir el CER en streaming y, especialmente, mitigar las alucinaciones en segmentos de silencio, problema común en decodificadores RNNT.

## Capacidades
- Reconocimiento de voz en tailandés e inglés en modo streaming true chunk-by-chunk (procesamiento incremental sin esperar al final del audio).
- Cuatro modos de latencia conmutables desde el mismo checkpoint: 160 ms, 560 ms, 1120 ms y 40 s offline.
- Decodificación con beam search (beam 6 en los benchmarks publicados).
- Robustez a habla rápida y retransmisiones (TVSpeech), reuniones cercanas (close-talk) y reuniones de campo lejano (far-field).
- Manejo de dialecto isan y de conferencias técnicas largas (prueba de 10 minutos con Pause-VAD de 24 s).
- Baja tasa de alucinación en silencio (HushBench-TH: 3,0 %).
- Inferencia en CPU pura con ONNX Dynamic INT8 a ~70× tiempo real.
- No dispone de soporte de tool calling, agentes, visión ni audio generativo; es un modelo puramente ASR.

## Casos de uso
- Transcripción en tiempo real de atención al cliente: con el modo de 560 ms se pueden generar subtítulos o transcripciones casi instantáneas en llamadas telefónicas tailandesas, integrándolo en plataformas VoIP o centros de contacto.
- Subtitulado en directo de retransmisiones y televisión: el CER de 5,70 % en TVSpeech (habla rápida) lo hace adecuado para subtitulado de emisiones en tailandés con latencia controlada.
- Actas automáticas de reuniones: el modo close-talk (CER 14,18 % con tres micrófonos) permite generar minutos de reuniones de sala con micrófonos de condensador o lavalier.
- Asistentes de voz en dispositivos sin GPU: el formato ONNX Dynamic INT8 (~632 MB) y la inferencia a ~70× tiempo real en CPU permiten desplegarlo en PCs, servidores modestos o dispositivos edge.
- Dictado y transcripción técnica: la prueba de 10 minutos de conferencia técnica con CER 9,67 % valida su uso en entornos académicos y de formación para transcribir largas exposiciones.
- Preetiquetado de datos para entrenamiento ASR: la tasa de alucinación de 3,0 % en silencio reduce la contaminación de datos cuando se usa para generar pseudoetiquetas a escala.
- Análisis de audio en campo lejano: aunque con CER más alto (41,05 % a 3–10 m), sirve para indexación aproximada o detección de palabras clave en reuniones con micrófonos de campo lejano.

## Benchmarks y rendimiento
Resultados declarados por el autor (VISAI Thai ASR Public Benchmark, 560 ms `[70,6]`, decodificación true chunk-by-chunk, beam 6, test sets completos, Exact 5-Mic LOTUSDIS, 0 % LLM):

| Benchmark | Metrica | Valor |
|---|---|---|
| VISAI All6 Public W-CER | CER | 12,58 % |
| FLEURS Thai Test | CER | 6,16 % |
| Isan Dialect Test | CER | 4,10 % |
| TVSpeech | CER | 5,70 % |
| GigaSpeech2 Thai Test (Zero-GS2) | CER | 11,93 % |
| Close-Talk Meeting (3-Mic Equal Avg) | CER | 14,18 % |
| Far-Field Meeting (2-Mic Equal Avg) | CER | 41,05 % |
| 10-Min Thai Technical Lecture (Pause-VAD 24s) | CER | 9,67 % |
| HushBench-TH Silence | Tasa de alucinacion | 3,0 % |

Comparativa con versiones anteriores (v1.0, misma configuración de streaming):

| Benchmark | v1.0 | v3.0 |
|---|---|---|
| TVSpeech | 7,35 % | 5,70 % |
| Close-Talk Meeting | 14,86 % | 14,18 % |
| Far-Field Meeting | 42,07 % | 41,05 % |
| FLEURS Thai Test | 6,97 % | 6,16 % |
| Lecture 10 min | 11,02 % | 9,67 % |
| HushBench-TH | 41,5 % | 3,0 % |

El autor indica que todos los resultados están sin verificar (`verified: false`) y proceden de la model card.

## Requisitos de hardware
- Modelo de 619M parámetros: en FP16 ocupa ~1,2 GB de pesos; en ONNX Dynamic INT8, ~632 MB.
- En GPU: cabe en tarjetas consumer como RTX 4090, RTX 3090 o incluso RTX 4060 Ti (8–16 GB) con amplio margen, ya que el peso del modelo es inferior a 2 GB más overhead de runtime.
- En CPU: el paquete ONNX Dynamic INT8 alcanza ~70× tiempo real en CPU pura, según el autor, lo que permite despliegue en servidores sin GPU.
- Despliegue: NeMo (`.nemo`) para GPU, ONNX Runtime para CPU/edge; compatible con servicios basados en NVIDIA NeMo y exportaciones ONNX.
- Latencia: configurable entre 160 ms y 1120 ms en streaming, o 40 s offline; los benchmarks del autor usan 560 ms.
- Throughput: no disponible más allá de la cifra ~70× tiempo real en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Idiomas | Licencia | Contexto/latencia |
|---|---|---|---|---|---|
| Pruksa-Stream v3.0 | 619M | FastConformer-RNNT streaming, NeMo/ONNX | th, en | NVIDIA OML + CC-BY-SA-4.0 | 160 ms–40 s (conmutable) |
| `geniustree/pruksa` (compañero offline) | no disponible | ASR offline | th, en | no disponible | offline (CER All6 12,34 %) |
| `nectec/Pathumma-asr-streaming-th-0.6b` | ~0,6B | FastConformer-RNNT streaming | th | NVIDIA OML | streaming (modelo base) |
| Whisper large-v3 | ~1,55B | Encoder-decoder ASR | multilingüe | MIT (pesos) | offline/ventanas de 30 s |

La comparativa se basa únicamente en los datos disponibles en la información proporcionada; no hay resultados de Whisper u otros modelos de terceros en dicha información para comparar CER.

## Limitaciones y advertencias
- Rendimiento notablemente inferior en reuniones de campo lejano (CER 41,05 % a 3–10 m), por lo que no es adecuado para transcripción precisa a distancia sin micrófonos cercanos.
- El modelo solo cubre tailandés e inglés; no es multilingüe generalista.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor.
- Riesgo de alucinación reducido pero no nulo: 3,0 % en clips de silencio (6/200) según HushBench-TH.
- Licencia dual: el modelo base está bajo NVIDIA Open Model License, con requisitos de redistribución del archivo `NOTICE` y `LICENSE-NVIDIA-OPEN-MODEL.pdf`, y las contribuciones de Genius-Tree bajo CC-BY-SA-4.0. El uso comercial está permitido, pero cualquier versión adaptada debe compartirse con la misma licencia y atribución.
- Se requiere atribución a Genius-Tree Co., Ltd. y enlace a la licencia al redistribuir pesos; el autor pide además una mención "Powered by Pruksa-Stream Thai ASR" (solicitud, no condición de licencia).
- No dispone de funcionalidades de LLM (tool calling, razonamiento, generación de texto), por lo que no sustituye a un modelo de lenguaje en pipelines que requieran postprocesado semántico.
- El tamaño del repositorio (9,4 GB) incluye múltiples artefactos (NeMo, ONNX, assets), lo que puede complicar la descarga en entornos con ancho de banda limitado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/geniustree/pruksa-stream
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-streaming-th-0.6b
- Modelo offline compañero: https://huggingface.co/geniustree/pruksa
- Repositorio NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Términos de IA fiable de NVIDIA: https://www.nvidia.com/en-us/agreements/trustworthy-ai/terms/
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Archivo NOTICE: https://huggingface.co/geniustree/pruksa-stream/blob/main/NOTICE
- Sitio de Genius-Tree: https://geniustree.co.th

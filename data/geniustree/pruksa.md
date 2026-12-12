# geniustree/pruksa

## Resumen

Pruksa v3.0 (พฤกษา 3.0) es un modelo de reconocimiento automático del habla (ASR) para tailandés y tailandés-inglés desarrollado por Genius-Tree Co., Ltd. Se trata de un ajuste fino del modelo NECTEC Pathumma ASR de 0,6B de parámetros, construido sobre la arquitectura NVIDIA NeMo FastConformer-RNNT. El modelo resuelve el problema del reconocimiento de voz offline de alta precisión en tailandés, incluyendo dialectos regionales como el isan, con un enfoque explícito en datos de entrenamiento comercialmente abiertos y sin contaminación de benchmarks públicos.

La relevancia de esta versión radica en su empaquetado triple: pesos NeMo de precisión completa para GPU, pesos ONNX Dynamic INT8 de aproximadamente 632 MB para inferencia en CPU pura a unas 80 veces tiempo real, y un script de chunking basado en VAD de pausas de 24 segundos para audio de formato largo (conferencias y reuniones de 10 a 15 minutos). El modelo declara 618M de parámetros y está entrenado sobre aproximadamente 3.257 horas de audio con licencia comercial abierta.

La licencia CC-BY-SA-4.0 permite uso comercial con atribución y obligación de compartir obras derivadas bajo la misma licencia, lo que lo hace apto para productos, aunque con implicaciones de copyleft sobre los pesos derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer bidireccional con decodificador RNNT (NeMo) |
| Parámetros totales | 618M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; soporta audio largo mediante chunking Pause-VAD de 24 s) |
| Tipos de cuantización | Precisión completa (NeMo `.nemo`) y ONNX Dynamic INT8 |
| Idiomas soportados | Tailandés (th) y tailandés-inglés (th, en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | NeMo (`.nemo`), ONNX (INT8 dinámico) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer bidireccional con decodificador RNNT (Recurrent Neural Network Transducer), implementada en el framework NVIDIA NeMo. Se parte del checkpoint Pathumma-0.6B de NECTEC y se reentrena con aproximadamente 3.257 horas de audio de corpus 100 % comercialmente abiertos, sin datos de GigaSpeech2 ni del conjunto de entrenamiento de FLEURS. El proceso de entrenamiento consta de dos etapas de Noisy Student, seguidas de un pulido "Ultra-Gold" con muestras de CER ≤ 2,5 % y una fusión de pesos WiSE-FT con proporción 70/30.

Como innovaciones destacables, el modelo incluye un chunker propio (`pruksa_longform.py`) basado en detección de pausas (Pause-VAD) con ventanas de 24 segundos para el procesamiento de audio de formato largo, y una variante ONNX Dynamic INT8 optimizada para CPU. La decodificación se realiza con beam search de tamaño 6 (`malsd_batch`). No se menciona el uso de RLHF ni DPO, dado que se trata de una tarea ASR supervisada.

## Capacidades

- Reconocimiento de voz en tailandés y en habla mixta tailandés-inglés.
- Transcripción de audio de formato largo (conferencias técnicas de 10 minutos, reuniones) mediante chunking Pause-VAD de 24 segundos.
- Reconocimiento de dialecto isan.
- Robustez ante audio de radiodifusión con música de fondo y habla rápida (TVSpeech).
- Manejo de audio de micrófono cercano (solapa, condensador, altavoz) y de campo lejano (reuniones a 3 m y 10 m).
- Inferencia en CPU pura a aproximadamente 80 veces tiempo real con los pesos ONNX INT8.
- No se menciona soporte de tool calling, agentes ni otras capacidades multimodales; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones corporativas: el modelo puede procesar audio de reuniones de campo cercano y lejano (CER del 14,13 % y 40,84 % respectivamente) usando el chunker Pause-VAD para dividir el audio en segmentos manejables.
- Subtitulado de programas de televisión y radiodifusión: su CER del 6,15 % en TVSpeech, con música de fondo y habla rápida, lo hace adecuado para generar subtítulos automáticos de contenido broadcast tailandés.
- Digitalización de clases magistrales y conferencias técnicas: con un CER del 8,97 % en conferencias de 10 minutos mediante Pause-VAD, es apto para transcribir material educativo de formato largo.
- Atención al cliente por voz: permite transcribir llamadas en tailandés para su análisis posterior, con la ventaja de poder desplegarse en CPU mediante ONNX INT8 sin necesidad de GPU.
- Procesamiento de dialectos regionales: el CER del 3,73 % en isan lo hace útil para servicios dirigidos al noreste de Tailandia, donde otros modelos suelen degradarse.
- Despliegue en dispositivos sin GPU: los pesos ONNX INT8 de 632 MB y las 80 veces tiempo real en CPU permiten integrar transcripción en servidores modestos o entornos edge.
- Investigación en ASR de bajo recurso: al estar entrenado sin GigaSpeech2 ni FLEURS-Train, sirve como referencia para evaluar la generalización zero-shot en tailandés.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER, normalización VISAI spoken-form, beam=6, 0 % LLM, pesos `.nemo` de 618M):

| Modelo | VISAI All6 | FLEURS | Isan | TVSpeech | GigaSpeech2 (zero-GS2) | Close (3 mic) | Far (2 mic) | Lec10m |
|---|---|---|---|---|---|---|---|---|
| Pruksa v3.0 | 12,34 % | 5,36 % | 3,73 % | 6,15 % | 11,13 % | 14,13 % | 40,84 % | 8,97 % |
| Pruksa v2.0 (interno) | 12,54 % | 5,39 % | 4,46 % | 6,65 % | 10,85 % | 14,12 % | 41,46 % | 8,91 % |
| Pruksa v1.0 (baseline VISAI) | 12,51 % | 5,86 % | 3,58 % | 7,01 % | 10,66 % | 14,24 % | 41,14 % | no disponible |

El autor indica además que la variante en streaming (`geniustree/pruksa-stream`) alcanza TVSpeech 5,67 %, Close 14,00 %, Far 40,97 %, Lec10m 9,47 % y HushBench 2,5 %. Estos resultados no están verificados de forma independiente (`verified: false`).

## Requisitos de hardware

- Pesos NeMo de precisión completa: requieren GPU para inferencia razonable; el tamaño del repositorio es de 9,4 GB.
- Pesos ONNX Dynamic INT8: aproximadamente 632 MB, aptos para CPU pura a unas 80 veces tiempo real.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño de 618M, cualquier GPU con suficiente VRAM para los pesos completos debería bastar, pero el autor no especifica modelos concretos.
- Cabe en GPU de consumo: probable por el tamaño del modelo, aunque no se confirma en la información disponible.
- Opciones de despliegue: NVIDIA NeMo (formato `.nemo`) y ONNX Runtime (INT8); el script `pruksa_longform.py` para chunking de audio largo.
- Latencia y throughput: aproximadamente 80 veces tiempo real en CPU con ONNX INT8; para GPU no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto/audio largo | Disponibilidad |
|---|---|---|---|---|---|
| Pruksa v3.0 | 618M | th, en | CC-BY-SA-4.0 | Chunking Pause-VAD 24 s | Hugging Face |
| NECTEC Pathumma ASR 0.6B (base) | 0,6B | th | CC-BY-SA-4.0 | no disponible | Hugging Face |
| Pruksa v1.0 / v2.0 | 618M | th, en | CC-BY-SA-4.0 | no disponible | Checkpoints internos/citados |
| Pruksa-stream | no disponible | th, en | no disponible | Streaming 560 ms | Hugging Face |

El modelo base Pathumma presenta un CER VISAI All6 del 14,82 % según el autor, frente al 12,34 % de Pruksa v3.0. No se dispone de datos de otros modelos ASR tailandeses comparables en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en reuniones de campo lejano es notablemente peor (CER del 40,84 %), lo que limita su uso en salas grandes o micrófonos distantes.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- La licencia CC-BY-SA-4.0 impone atribución obligatoria a Genius-Tree Co., Ltd. y obliga a compartir los pesos derivados bajo la misma licencia, lo que puede ser incompatible con productos propietarios que no quieran liberar sus modelos ajustados.
- Riesgo de alucinación y errores en habla con ruido, acentos no cubiertos o mezcla de idiomas más allá de tailandés-inglés.
- El soporte multilingüe se limita a tailandés e inglés; no se declaran otros idiomas.
- El chunking Pause-VAD de 24 segundos puede introducir errores en audio sin pausas claras o con habla continua.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de los conjuntos citados.
- La información sobre requisitos de GPU y latencia en GPU no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geniustree/pruksa
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
- Variante streaming: https://huggingface.co/geniustree/pruksa-stream
- Framework NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Web de Genius-Tree: https://geniustree.co.th

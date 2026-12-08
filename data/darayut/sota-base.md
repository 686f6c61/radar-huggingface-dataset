# Darayut/sota-base

## Resumen

karna-base es un modelo de reconocimiento automático del habla (ASR) de 71 millones de parámetros desarrollado por Darayut bajo la marca Netra Lab. Se trata de un modelo CTC especializado en jemer (khmer) e inglés que destaca por su naturaleza streaming: codifica cada fragmento de audio una sola vez contra una caché acotada, de modo que el texto se estabiliza aproximadamente medio segundo después de ser pronunciado y nunca se reescribe. Con un mismo conjunto de pesos ofrece tanto reconocimiento offline de alta precisión como streaming de baja latencia.

El modelo deriva de facebook/omniASR-CTC-300M mediante poda estructural del encoder (en torno al 80% de dispersión), lo que reduce el tamaño hasta los 71 millones de parámetros conservando la arquitectura transformer CTC original. Se entrenó con chunk training dinámico sobre aproximadamente 2.200 horas de audio en jemer e inglés con aumentación de ruido, reverberación y telefonía. Es relevante porque cubre una lengua de bajos recursos como el jemer con un modelo pequeño, desplegable en CPU mediante ONNX Runtime sin necesidad de PyTorch.

La distribución se realiza a través del paquete `netra-karna` y del runtime ONNX, con licencia Apache 2.0, aunque el propio autor advierte de que dos de los corpus de entrenamiento tienen términos legales sin resolver.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC (encoder podado estructuralmente de omniASR-CTC-300M) |
| Parametros totales | 71.261.424 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | chunk de 160 ms a 1,28 s (640 ms por defecto) con contexto izquierdo de hasta 5,12 s en cache |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

karna-base es un modelo CTC basado en transformer cuyo encoder procede de omniASR-CTC-300M, sometido a poda estructural con una dispersión aproximada del 80%, lo que explica la reducción de 300M a 71M de parámetros. La innovación central es el entrenamiento con chunk training dinámico: cada lote se presenta bien con contexto completo, bien fragmentado con chunks de entre 160 ms y 1,28 s y un contexto izquierdo aleatorio de ninguno, 1,28, 2,56 o 5,12 s. En los lotes fragmentados, la atención, la convolución posicional y la normalización dejan de usar audio posterior al chunk, de forma que el modelo aprende a operar sin ver el final del clip.

Ambos tipos de lote entrenan los mismos pesos con pérdida CTC. Para mantener estable el rendimiento en inglés se añade un término KL hacia el modelo de partida congelado sobre clips limpios de contexto completo. Los datos de entrenamiento suman unas 2.200 horas de jemer e inglés con aumentación de ruido, reverberación y telefonía, procedentes de corpus como DDD, FLEURS, LibriSpeech, km-speech-corpus, khm-asr-open, grkpp, iany y nxkmer. En streaming, el modelo atiende cada chunk contra una caché acotada, de modo que el coste por chunk se mantiene constante independientemente de la duración de la secuencia.

## Capacidades

- Reconocimiento de voz en jemer e inglés con un único conjunto de pesos.
- Modo offline de contexto completo para transcripción de ficheros completos.
- Modo streaming nativo con chunks de 160 ms a 1,28 s (640 ms por defecto) y latencia de estabilización de aproximadamente medio segundo.
- Texto incremental que nunca se reescribe en modo streaming nativo.
- Modo de rescoring opcional (`final="rescore"`) que redecodifica cada utterance cerrada en contexto completo para mayor precisión.
- Adaptación de la normalización de entrada a cambios de nivel mediante `norm_tau_s`.
- Inferencia en CPU mediante ONNX Runtime sin dependencia de PyTorch.
- Despliegue como servicio mediante `karna serve` con endpoint `/v1/stream`.
- No dispone de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado en directo de contenido en jemer: el modo streaming con chunks de 640 ms permite generar subtítulos que se estabilizan medio segundo después de cada frase, adecuado para retransmisiones y vídeos.
- Transcripción de archivos de audio completos: en modo offline alcanza 1,7% CER en DDD y 10,7% CER en FLEURS-km, útil para digitalización de archivos y corpus.
- Asistentes de voz embebidos en CPU: al ejecutarse sobre ONNX Runtime sin PyTorch y con 71M de parámetros, puede integrarse en dispositivos sin GPU para comandos y dictado en jemer.
- Atención al cliente telefónica en jemer: la aumentación con ruido y reverberación de telefonía del entrenamiento favorece su uso en grabaciones de call center.
- Investigación lingüística sobre jemer: la disponibilidad de métricas por conjunto de test (DDD, FLEURS-km, km-speech-corpus) facilita la evaluación comparativa en una lengua de bajos recursos.
- Pipelines bilingües jemer-inglés: un solo modelo cubre ambos idiomas, simplificando despliegues que antes requerían dos sistemas separados.
- Prototipado rápido de aplicaciones ASR: el paquete `netra-karna` con `pip install "netra-karna[cpu]"` permite poner en marcha la transcripción en pocas líneas.

## Benchmarks y rendimiento

Resultados en CTC greedy sin modelo de lenguaje, en porcentaje (menor es mejor). Contexto completo corresponde a modo offline; el resto son modos chunk con contexto izquierdo ilimitado.

| Test set | Enunciados | Metrica | Contexto completo | 1.280 ms | 640 ms | 320 ms | 160 ms |
|---|---:|---|---:|---:|---:|---:|---:|
| DDD | 1.993 | CER | 1,7 | 1,8 | 2,0 | 2,4 | 3,0 |
| FLEURS-km | 771 | CER | 10,7 | 12,2 | 13,2 | 14,9 | 17,4 |
| km-speech-corpus | 581 | CER | 18,3 | 18,9 | 18,4 | 19,3 | 22,4 |
| iany | 166 | CER | 9,0 | 8,9 | 11,1 | 12,8 | 15,6 |
| OpenSLR 42 | 224 | CER | 6,6 | 5,9 | 7,1 | 8,8 | 10,5 |
| khm-asr-open | 753 | CER | 11,2 | 12,8 | 13,9 | 15,3 | 17,8 |
| grkpp | 40 | CER | 5,7 | 6,2 | 7,5 | 8,1 | 9,4 |
| nxkmer | 187 | CER | 6,3 | 4,7 | 5,0 | 5,7 | 7,2 |
| FLEURS-en | 647 | WER | 26,7 | 31,2 | 34,4 | 38,6 | 44,8 |
| LibriSpeech test-clean | 2.620 | WER | 10,0 | 11,8 | 13,0 (dato truncado en la model card) | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 71M de parámetros (unos 285 MB en fp32), la inferencia puede ejecutarse íntegramente en CPU; no requiere GPU.
- GPU recomendadas: no necesarias; cualquier GPU con suficiente memoria para el runtime ONNX serviría, pero el diseño apunta a CPU.
- Cabe en cualquier equipo consumer: el despliegue previsto es CPU mediante ONNX Runtime.
- Opciones de despliegue: paquete `netra-karna` (con extra `[cpu]`), runtime ONNX, servicio `karna serve` con endpoint `/v1/stream`, imagen Docker de `ghcr.io/netra-ai-lab/karna` (que, según la model card, aún no incluye streaming nativo).
- Latencia: estabilización del texto en torno a medio segundo con chunks de 640 ms; el coste por chunk es constante independientemente de la duración del stream.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karna-base (Darayut) | 71M | jemer, ingles | streaming nativo con chunks de 160 ms a 1,28 s | Apache 2.0 (con caveats de corpus) | Hugging Face, PyPI, Docker |
| facebook/omniASR-CTC-300M | 300M | multilingue (segun modelo base) | offline de contexto completo | no disponible en la informacion | Hugging Face |
| Netra-Lab/karna-large | no disponible | jemer, ingles | streaming (misma familia) | no disponible en la informacion | Hugging Face |

La comparación con otros ASR específicos de jemer no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en inglés es notablemente inferior al de jemer: 26,7% WER en FLEURS-en en contexto completo y hasta 44,8% con chunks de 160 ms.
- El CER en jemer varía mucho según el dominio: 1,7% en DDD frente a 18,3% en km-speech-corpus, lo que refleja sensibilidad a la calidad y dominio del audio.
- Dos corpus de entrenamiento tienen términos legales sin resolver: khm-asr-open no declara licencia y grkpp es solo para investigación; el autor advierte de que se usaron bajo riesgo de los mantenedores y recomienda comprobar antes de uso comercial.
- El modo streaming nativo nunca reescribe texto, lo que implica que los errores tempranos persisten; el modo `rescore` mejora la precisión a costa de reescribir líneas al cerrar cada utterance.
- La imagen Docker no incluye todavía streaming nativo.
- No se han documentado sesgos específicos ni tasas de alucinación en la información disponible.
- El modelo solo cubre jemer e inglés; no es multilingüe general.
- La model card trunca algunos datos de la tabla de resultados (por ejemplo, LibriSpeech a 640 ms y los modos de 320 y 160 ms), por lo que esos valores no están disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Darayut/sota-base
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
- GitHub: https://github.com/netra-ai-lab/Karna
- PyPI: https://pypi.org/project/netra-karna/
- Imagen Docker: https://github.com/netra-ai-lab/Karna/pkgs/container/karna
- Modelo karna-large: https://huggingface.co/Netra-Lab/karna-large

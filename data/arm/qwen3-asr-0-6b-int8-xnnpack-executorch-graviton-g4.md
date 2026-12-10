# Arm/qwen3-asr-0-6b-int8-xnnpack-executorch-graviton-g4

## Resumen

Esta ficha describe `Arm/qwen3-asr-0-6b-int8-xnnpack-executorch-graviton-g4`, una version optimizada del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B desarrollado originalmente por Qwen (Alibaba Cloud). La optimizacion la ha realizado Nota AI utilizando el Arm AI Model Optimizer, y la publica Arm. El resultado es un programa ExecuTorch (`.pte`) con pesos cuantizados a INT8 y backend XNNPACK, disenado especificamente para ejecutarse en CPUs Arm de clase cloud, con AWS Graviton4 como plataforma de referencia.

El modelo resuelve el problema de desplegar ASR de calidad en infraestructura CPU sin GPU, algo relevante para servicios cloud con muchas instancias Arm (Graviton, Neoverse) donde el coste por hora es menor que en instancias aceleradas. Frente al modelo original, la version optimizada reduce el tamano de 4.370,13 MB a 2.031,84 MB (2,15x mas pequeno), el pico de memoria de 4.058,66 MB a 1.728,44 MB (2,35x menos) y la latencia p50 extremo a extremo de 4.012,95 ms a 3.113,55 ms (1,29x mas rapido) para un audio de 30 segundos a 16 kHz, con un coste de precision de solo +0,05 puntos porcentuales en WER normalizado sobre LibriSpeech test.

Es relevante ahora porque la inferencia de audio en CPU Arm es una alternativa economicamente viable a las GPUs para transcripcion a gran escala, y porque demuestra un flujo completo de exportacion PyTorch a ExecuTorch con cuantizacion INT8 y validacion de precision y rendimiento. El modelo base tiene 0,6 mil millones de parametros; el contexto maximo, la composicion exacta del dataset y los detalles de cuantizacion no estan recogidos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (heredada de Qwen3-ASR-0.6B); exportada a ExecuTorch con backend XNNPACK |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 en pesos (detalles de cuantizacion no registrados en metadatos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (encoder, prefill y decode separados); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-0.6B es un sistema de reconocimiento del habla de tipo encoder-decoder transformer de 0,6 mil millones de parametros desarrollado por Qwen (Alibaba Cloud). Esta version no ha sido reentrenada ni ajustada: la model card indica explicitamente que no hubo retraining ni fine-tuning durante la conversion. El proceso consistio en exportar el modelo PyTorch a formato ExecuTorch (`.pte`), aplicar cuantizacion INT8 a los pesos y seleccionar el backend XNNPACK para ejecucion en CPU.

La exportacion se descompone en tres programas estaticos: encoder (`qwen3_asr_0_6b_encoder_s3000_static.pte`), prefill del decoder (`qwen3_asr_0_6b_decoder_prefill_s512_static.pte`) y decode (`qwen3_asr_0_6b_decoder_decode_s512_static.pte`). Los sufijos s3000 y s512 sugieren longitudes de secuencia estaticas de 3000 y 512 respectivamente, aunque la informacion disponible no lo confirma. La validacion de precision se hizo sobre 100 muestras de LibriSpeech test con el runtime ExecuTorch, y la de rendimiento sobre AWS Graviton4 (EC2 r8g.8xlarge, Neoverse-V2, 32 vCPU, hasta 2,8 GHz) con ExecuTorch 1.1.0, batch size 1 y audio de 30 segundos a 16 kHz. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (audio a texto) en ingles sobre LibriSpeech, con WER normalizado del 2,45 % y CER del 2,35 % en la evaluacion publicada.
- Procesamiento de audio de hasta 30 segundos por inferencia en la configuracion de referencia, a 16 kHz y mono.
- Generacion autoregresiva con prefill y decode separados, lo que permite cache de decoder y decodificacion incremental.
- Ejecucion en CPU Arm sin GPU, con pico de memoria de 1.728,44 MB.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio de entrada adicional ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada; la evaluacion publicada es solo en ingles.

## Casos de uso

- Transcripcion por lotes en instancias cloud Arm: desplegar el `.pte` en flotas Graviton para convertir grandes volumenes de audio a texto sin coste de GPU, aprovechando los 1.728,44 MB de pico de memoria y la latencia p50 de ~3,1 s por clip de 30 s.
- Servicio de subtitulado con requisitos de latencia moderada: segmentar audio en clips de hasta 30 s y encadenar inferencias en paralelo entre los 32 vCPU de una instancia r8g.8xlarge para obtener transcripciones casi en tiempo real.
- Prototipado y evaluacion de ASR en entornos edge-to-cloud Arm: usar el modelo como referencia para comparar latencia y precision entre distintas instancias Neoverse antes de comprometer una arquitectura de despliegue.
- Integracion en pipelines de procesado de voz para analitica: transcripcion de llamadas o reuniones en backend CPU para alimentar busquedas, resumenes o clasificacion posterior, con la ventaja de que el modelo cabe en memoria de una instancia pequena.
- Benchmarking interno de runtimes: servir como caso de prueba reproducible para medir el impacto de versiones de ExecuTorch, XNNPACK o del sistema operativo en latencia y memoria, gracias a los registros de benchmarks incluidos en el repositorio.
- Despliegue en entornos con restricciones de GPU: escenarios donde no hay aceleradores disponibles o donde el coste de GPU no se justifica, como oficinas regionales o clusters CPU-only, usando el backend XNNPACK sobre Arm.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en AWS Graviton4 (EC2 r8g.8xlarge), ExecuTorch 1.1.0, batch 1, audio de 30 s a 16 kHz, 30 ejecuciones:

| Metrica | Baseline (original) | Optimizado | Mejora |
|---|---:|---:|---:|
| Latencia p50 extremo a extremo | 4.012,95 ms | 3.113,55 ms | 1,29x |
| Pico de memoria | 4.058,66 MB | 1.728,44 MB | 2,35x menos |
| Tamano del modelo | 4.370,13 MB | 2.031,84 MB | 2,15x mas pequeno |
| WER normalizado (LibriSpeech test, 100 muestras) | 2,40 % | 2,45 % | +0,05 pp |
| CER (LibriSpeech test, 100 muestras) | 2,32 % | 2,35 % | +0,03 pp |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. Pico de memoria medido de 1.728,44 MB en la configuracion de referencia.
- GPU recomendadas: no aplica; el artefacto esta compilado para el backend XNNPACK sobre CPU Arm.
- CPU de referencia: AWS Graviton4 (Neoverse-V2), 32 vCPU, hasta 2,8 GHz, Ubuntu 26.04 LTS. No se garantiza el mismo rendimiento en otras CPUs Arm.
- Cabe en hardware consumer: no hay datos sobre CPUs consumer Arm (por ejemplo, Apple Silicon o Snapdragon); la validacion se limita a cloud CPU Arm.
- Opciones de despliegue: runtime ExecuTorch 1.1.0 con backend XNNPACK. No se soportan vLLM, llama.cpp, Ollama ni TGI con este artefacto.
- Latencia y throughput: p50 de 3.113,55 ms por clip de 30 s con batch 1 en la configuracion de referencia; el throughput agregado depende del numero de instancias y del paralelismo entre vCPU, no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (LibriSpeech test) | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Arm/qwen3-asr-0-6b-int8-xnnpack-executorch-graviton-g4 | 0,6 B | no disponible | 2,45 % (100 muestras) | Apache-2.0 | ExecuTorch `.pte`, CPU Arm |
| Qwen/Qwen3-ASR-0.6B (original) | 0,6 B | no disponible | 2,40 % (100 muestras) | Apache-2.0 | PyTorch, GPU/CPU |
| Whisper large-v3 | 1,55 B | 30 s de audio | no disponible en esta informacion | MIT | safetensors, GPU/CPU |
| Whisper small | 244 M | 30 s de audio | no disponible en esta informacion | MIT | safetensors, GPU/CPU |

La comparacion con Whisper se ofrece solo como referencia de categoria (ASR encoder-decoder); no se dispone de resultados de WER de Whisper en la informacion proporcionada, por lo que no se pueden establecer comparaciones de precision directas.

## Limitaciones y advertencias

- La evaluacion de precision se limita a 100 muestras de LibriSpeech test en ingles; no hay datos sobre otros idiomas, acentos, ruido de fondo ni audio telefónico. Es imprescindible reevaluar con datos propios antes de produccion.
- El rendimiento depende del dispositivo, la version del runtime, el soporte del backend, la configuracion de memoria y la carga del sistema; los resultados en Graviton4 no garantizan los mismos numeros en otras CPUs Arm.
- Los detalles de cuantizacion no estan registrados en los metadatos, lo que dificulta reproducir el proceso o auditar posibles perdidas de precision en dominios distintos de LibriSpeech.
- El modelo esta limitado a clips de audio de 30 segundos en la configuracion de referencia; audios mas largos requieren segmentacion externa.
- Riesgo de alucinacion y de errores en nombres propios, terminologia tecnica y audio con solapamiento de hablantes, inherente a los sistemas ASR; no se documentan mitigaciones especificas.
- No se documentan sesgos demograficos o de acento; al ser una evaluacion unicamente en ingles, el comportamiento en castellano u otros idiomas es desconocido.
- Licencia Apache-2.0 permite uso comercial, pero el repositorio no sustituye la documentacion del modelo original; deben consultarse los terminos del modelo base Qwen3-ASR-0.6B.
- El artefacto es especifico de ExecuTorch y XNNPACK; no es portable a otros runtimes sin reconversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Arm/qwen3-asr-0-6b-int8-xnnpack-executorch-graviton-g4
- Model card en Arm AI Portal: https://developer.arm.com/ai/models/hugging-face/Arm/qwen3-asr-0-6b-int8-xnnpack-executorch-graviton-g4/qwen3-asr-0.6b-int8-pte
- Arm AI Model Optimizer: https://developer.arm.com/dev-docs/ai-model-optimizer/
- Modelo original Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

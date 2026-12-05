# murphy01242/Drama-3-EXL3-4.14bpw

## Resumen

Drama-3-EXL3-4.14bpw es una cuantizacion nativa en ExLlamaV3 del modelo de sintesis de voz Fish Audio Drama 3, publicada por el usuario murphy01242. El modelo base es un `FishOmniModel` de tipo MoE hibrido con 9.579.469.824 parametros totales (segun los safetensors), un audio tower de 13 capas con Codebook-MTP y un vocoder Causal DAC a 44,1 kHz. Esta version cuantizada a 4,14 bits por peso esta disenada especificamente para sintesis de voz en streaming de baja latencia sobre una unica GPU de 24-32 GB.

El objetivo declarado del autor es habilitar sistemas de interaccion por voz full-duplex completamente locales. Frente al checkpoint oficial de alta precision, esta version reduce el coste de VRAM y la latencia hasta la primera muestra de audio (TTFA), con una media medida de 113 ms y un factor de tiempo real de 2,07x sobre una NVIDIA GB10. Incluye ademas un motor de inferencia con CUDA Graphs (`drama3_exl3_engine.py`) listo para ejecutar.

La relevancia actual reside en que combina clonacion de voz multilingue (zh, en, ja, de, ko, fr, es) con latencias compatibles con conversacion natural e interrumpible, algo poco habitual en modelos TTS de codigo abierto de este tamano. La licencia es la Fish Audio Community License 1.0, que impone condiciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FishOmniModel: MoE hibrido (30 GatedDeltaNet + 10 capas Full-Attention) + audio tower de 13 capas Codebook-MTP + vocoder Causal DAC 44,1 kHz |
| Parametros totales | 9.579.469.824 |
| Parametros activos | no disponible (el autor describe el backbone como 35B-A3B en la model card, dato no verificable con los safetensors publicados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4,14 bpw (backbone); audio tower en EXL3 K=6 y BF16 nativo; cabeza semantica en BF16 |
| Idiomas soportados | zh, en, ja, de, ko, fr, es, multilingue |
| Licencia | fish-audio-community-license-1.0 |
| Formato de pesos | safetensors (ExLlamaV3 / exl3), mas `codec.pth` para el vocoder |

## Arquitectura y entrenamiento

El modelo base Fish Audio Drama 3 emplea una arquitectura hibrida que combina capas GatedDeltaNet (atencion lineal con estado recurrente) y capas de atencion completa, lo que reduce el coste computacional en secuencias largas de audio. Sobre ese backbone se situa un audio tower de 13 capas con prediccion multi-token sobre codebooks (Codebook-MTP) y una cabeza semantica que proyecta a un vocabulario de 4097 tokens (4096 semanticos mas EOS). La sintesis final la realiza un vocoder Causal DAC a 44,1 kHz, adecuado para streaming porque genera muestras de forma causal sin look-ahead.

Esta version cuantizada aplica EXL3 a 4,14 bits por peso sobre el backbone con calibracion orientada a semantica de voz, y ofrece dos variantes del audio tower: EXL3 K=6 (5,3x mas rapido en decodificacion, con coseno >= 0,999 respecto a BF16) y BF16 nativo para maxima fidelidad. La cabeza semantica se mantiene en BF16 troceado, con un coste de 0,12 ms por paso. El motor incluido usa CUDA Graphs multi-bucket (512/1024/2048/4096) y snapshots de estado de hablante en GPU para restaurar voces en 2,3-9,3 ms sin re-prefijar el audio de referencia. No se dispone de informacion sobre el volumen o composicion del dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz multilingue en zh, en, ja, de, ko, fr y es con una misma voz de referencia.
- Clonacion de voz zero-shot a partir de audio de referencia, con restauracion de estado de hablante en menos de 10 ms.
- Streaming de audio PCM a 44,1 kHz con generacion por chunks y TTFA medio de 113 ms.
- Soporte multi-hablante mediante snapshots de estado cacheados en GPU.
- Generacion en tiempo real (RTF 0,4829, aproximadamente 2,07x mas rapido que tiempo real).
- Integracion en pipelines full-duplex: el autor la documenta junto a ASR (Qwen3-ASR-1.7B-EXL3) y LLMs de baja TTFT para conversacion local extremo a extremo.
- No se documentan capacidades de tool calling, agentes ni vision; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Asistentes de voz conversacionales locales: con 113 ms de TTFA y restauracion de hablante en menos de 5 ms, permite turnos de conversacion naturales e interrumpibles sin salir a la nube, encadenado a un ASR y un LLM locales.
- Atencion al cliente automatizada: la clonacion de voz multilingue permite ofrecer la misma identidad de marca en espanol, ingles, aleman o japones desde una unica referencia de audio.
- Sistemas de lectura de documentos en tiempo real: el streaming a 2,07x tiempo real permite narrar texto generado por un LLM a medida que se produce, sin esperar a la sintesis completa.
- Doblaje y locucion multilingue: una misma voz de referencia puede generar el mismo guion en siete idiomas, util para prototipado rapido de contenido localizado.
- Interfaces de voz para aplicaciones de accesibilidad: la baja latencia y el funcionamiento en una sola GPU de 24-32 GB facilitan el despliegue en estaciones de trabajo o equipos de borde con GPU dedicada.
- Agentes telefonicos o de call center autoalojados: la licencia y el despliegue local permiten mantener los datos de voz dentro de la infraestructura propia, con latencias compatibles con conversacion telefonica.
- Investigacion en interaccion humano-maquina full-duplex: el motor con CUDA Graphs y los snapshots de estado facilitan experimentos de barge-in y cambio de voz en caliente.

## Benchmarks y rendimiento

Rendimiento de latencia y fidelidad medido por el autor sobre una NVIDIA GB10 con streaming PCM a 44,1 kHz:

| Metrica | Resultado |
|---|---|
| TTFA medio (8 ejecuciones, zh/ja/en/de) | 113,0 ms (rango 107,4-118,3 ms) |
| Restauracion de estado de hablante | 2,3-9,3 ms (media 4,57 ms) |
| Prefill de texto | 68,5-78,6 ms (media 73,3 ms) |
| Paso GEMV del audio tower (EXL3 K=6) | 3,9 ms (frente a 20,8 ms en BF16, 5,3x) |
| Paso de la cabeza semantica | 0,12 ms |
| RTF medio | 0,4829 (2,07x tiempo real, pico 2,12x) |
| VRAM total del motor | 22,98 GiB |

El autor declara una evaluacion de fidelidad frente al checkpoint oficial FP8 sobre 609 frames multilingues (zh/ja/en/de), con divergencia KL, acuerdo top-1/top-5 y perplejidad semantica; los valores numericos de esa tabla no estan completos en la informacion disponible. No se han publicado resultados de benchmarks estandar (tipo MMLU o HumanEval, no aplicables a TTS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22,98 GiB con el motor completo y el audio tower EXL3 K=6; algo mas con el tower en BF16.
- GPU recomendadas: NVIDIA GB10 (plataforma DGX Spark, hardware de las mediciones), asi como GPUs de 24-32 GB como RTX 4090, RTX 5090, L40S, A6000 o A100 40 GB.
- Cabe en GPU de consumo de 24 GB (RTX 4090) segun la VRAM medida, aunque sin margen amplio para otros componentes del pipeline.
- Despliegue: ExLlamaV3 con el motor incluido `drama3_exl3_engine.py` (CUDA Graphs multi-bucket); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA de 113 ms y RTF de 0,4829 en GB10; en GPUs consumer el rendimiento puede variar y no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Latencia / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3-EXL3-4.14bpw (esta ficha) | 9,58 B (safetensors) | no disponible | TTFA 113 ms, RTF 0,4829 en GB10 | Fish Audio Community 1.0 | Hugging Face |
| fishaudio/drama-3 (FP8 oficial) | no disponible | no disponible | referencia de fidelidad, mayor VRAM y latencia que la version EXL3 | Fish Audio Community 1.0 | Hugging Face |
| Qwen3-ASR-1.7B-EXL3-4.25bpw | 1,7 B | no disponible | 123-148 ms, 2,13 GiB VRAM (es ASR, no TTS) | no disponible | Hugging Face (mismo autor) |
| MOSS Live | no disponible | no disponible | front-end full-duplex citado por el autor | no disponible | no disponible |

La comparacion directa con otros modelos TTS de la misma categoria (por ejemplo, variantes de Fish Speech, XTTS o Kokoro) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion a 4,14 bpw: aunque el autor reporta coseno >= 0,999 en el audio tower, puede existir degradacion sutil de fidelidad frente al checkpoint FP8/BF16 original.
- Los benchmarks de latencia proceden de una unica plataforma (NVIDIA GB10) y de 8 ejecuciones; el rendimiento en otras GPUs no esta verificado.
- El dato de "35B-A3B" de la model card no concuerda con los 9,58 B parametros de los safetensors; conviene tratar la cifra de parametros activos con cautela.
- La licencia Fish Audio Community License 1.0 impone condiciones especificas para uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- La clonacion de voz conlleva riesgos de suplantacion y uso indebido; se requiere consentimiento explicito de la persona cuya voz se clona y cumplimiento normativo (por ejemplo, RGPD en la UE).
- No se documentan sesgos concretos ni tasas de alucinacion; en TTS, los fallos tipicos son prosodia incorrecta, artefactos o pronunciacion erronea en idiomas distintos del de la referencia.
- El soporte esta limitado a ExLlamaV3; no hay pesos GGUF ni integracion con otros runtimes, lo que restringe las opciones de despliegue.
- El repositorio no tiene descargas ni likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/murphy01242/Drama-3-EXL3-4.14bpw
- Modelo base: https://huggingface.co/fishaudio/drama-3
- ASR complementario del mismo autor: https://huggingface.co/murphy01242/Qwen3-ASR-1.7B-EXL3-4.25bpw
- LLM de baja TTFT del mismo autor: https://huggingface.co/murphy01242/Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6
- LLM alternativo del mismo autor: https://huggingface.co/murphy01242/Nex-N2.5-mini-EXL3-4.14bpw

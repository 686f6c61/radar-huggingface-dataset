# fihriaLab/fihrIA-ASR-0.6B-GGUF

## Resumen

fihrIA-ASR-0.6B-GGUF es la distribucion en formato GGUF del modelo de reconocimiento automatico del habla (ASR) fihrIA-ASR-0.6B, desarrollado por fihriaLab. Se trata de un modelo especializado en dariya (arabe marroqui) construido sobre la arquitectura Qwen3-ASR, con 531.603.456 parametros totales y entrenado con un tokenizador compartido de dariya de 89.000 tokens. Su proposito es ofrecer transcripcion robusta de habla marroqui real, incluyendo code-switching natural con palabras en frances e ingles embebidas en frases en dariya.

La relevancia del modelo radica en su perfil de rendimiento: con solo 0,6B parametros alcanza un SER medio del 7,1% en el conjunto held-out, superando a Mistral Voxtral Mini 4B (8,4%) con una huella mucho menor. Esta version GGUF esta empaquetada para llama.cpp mediante su pila multimodal (mtmd), lo que permite ejecucion en CPU de portatil a velocidad superior al tiempo real (5,98x a 4 bits) y despliegue en GPU con un throughput de 255x tiempo real.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado como la ruta de CPU de la familia fihrIA-ASR; para GPU el autor recomienda los repositorios de safetensors en BF16. La salida se genera de forma nativa en escritura arabe, optimizada para las estructuras linguisticas locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (multimodal: modelo de lenguaje + proyector de audio) |
| Parametros totales | 531.603.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card muestra configuracion de llama.cpp con `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M y BF16 |
| Idiomas soportados | ar, ary (dariya marroqui), con code-switching a frances e ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / mtmd) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR, un diseno multimodal que combina un modelo de lenguaje con un proyector de audio (mmproj). En el despliegue con llama.cpp se requieren dos componentes: el modelo de lenguaje cuantizado y su proyector de audio correspondiente, que no es intercambiable entre las variantes de 0,6B y 1,7B. El modelo fue entrenado con un tokenizador compartido de dariya de 89.000 tokens y evaluado bajo un protocolo unificado para toda la familia.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni menciona explicitamente si se aplicaron tecnicas de RLHF o DPO. La innovacion principal declarada es el manejo robusto de code-switching (frases mixtas dariya-frances-ingles) y la salida nativa en escritura arabe. El modelo base es fihriaLab/fihrIA-ASR-0.6B, del que esta version es una cuantizacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) especializado en dariya marroqui.
- Manejo robusto de code-switching: transcribe frases que mezclan dariya con palabras en frances e ingles.
- Salida nativa en escritura arabe, formateada para estructuras linguisticas locales.
- Procesamiento de audio mediante la pila multimodal mtmd de llama.cpp (modelo de lenguaje + proyector de audio).
- Ejecucion en CPU de portatil en tiempo real (5,98x tiempo real a 4 bits).
- Despliegue en GPU con alto throughput (255x tiempo real en la variante 0,6B).
- Integracion con `llama-server` mediante un cliente Python de referencia (`transcribe.py`, solo stdlib).

## Casos de uso

- Transcripcion de reuniones y conversaciones en dariya: el modelo transcribe audio de habla marroqui real con code-switching frecuente a frances, habitual en contextos profesionales y educativos, generando texto en escritura arabe directamente.
- Subtitulado automatico de contenido audiovisual marroqui: con 5,98x tiempo real en CPU de portatil, permite generar subtitulos de videos o podcasts sin necesidad de GPU dedicada.
- Atencion al cliente en centros de llamadas: transcripcion en tiempo real de conversaciones telefonicas en dariya para analitica, cumplimiento o generacion de resumentes posteriores, aprovechando el bajo consumo de RAM (~1,6 GB a contexto 8192).
- Despliegue en dispositivos edge: la huella de 721 MB en Q4 y ~1,6 GB de RAM permite ejecutar el modelo en portatiles estandar o dispositivos con recursos limitados, sin infraestructura de GPU.
- Investigacion linguistica sobre dariya: transcripcion de corpus orales para estudios de code-switching, variacion dialectal o analisis morfologico, con salida en escritura arabe normalizada.
- Procesamiento por lotes de alto rendimiento en GPU: junto con los safetensors BF16 y vLLM, el modelo alcanza 255x tiempo real, adecuado para transcribir grandes volumenes de audio en pipelines de datos.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido en dariya, donde los sistemas ASR genericos tienen un rendimiento deficiente.

## Benchmarks y rendimiento

Resultados publicados en la model card para las builds Q4_K_M:

| Metrica | fihrIA-ASR 0.6B | fihrIA-ASR 1.7B | Mistral Voxtral Mini 4B | MoulSot 1.7B |
|---|---|---|---|---|
| SER medio held-out (menor es mejor) | 7,1% | 6,1% | 8,4% | 11,2% |
| DarijaCS CER Prism / Probe (Q4) | 7,98 / 9,84% | 6,54 / 9,23% | 6,68 / 9,69% | 10,27 / 14,93% |
| Throughput GPU (mayor es mejor) | 255x tiempo real | 243x tiempo real | 34x | 147x |
| CPU de portatil, Q4 | 5,98x | no disponible | no disponible | 3,06x |
| Huella BF16 / Q4 | 1.447 / 721 MB | 3.830 / 1.642 MB | no disponible | no disponible |

Los repositorios de safetensors reportan CER en BF16 (0,6B: 7,98 / 9,80%; 1,7B: 6,24 / 8,71%). Los numeros held-out son la media de cuatro jueces LLM independientes sobre 508 clips. Las cifras de DarijaCS de Voxtral son las publicadas por el propio autor; el resto son re-ejecuciones sobre los mismos clips.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,6 GB de RAM para Q4_K_M a `-c 8192` (incluye ~900 MB de cache KV); ~2,4 GB para BF16 GGUF. Reducir `-c` disminuye el consumo.
- GPU recomendadas: el autor remite a los safetensors BF16 para GPU (NVIDIA), con soporte de batching via vLLM. No se especifican modelos concretos de GPU.
- CPU: ejecucion en tiempo real en portatiles estandar (5,98x tiempo real a 4 bits); el modelo esta disenado para despliegue en CPU y edge.
- Opciones de despliegue: llama.cpp (build 9199 `39cf5d619` del 2026-05-17 o posterior) mediante `llama-server` y `llama-mtmd-cli`; para GPU, backend transformers (`qwen-asr`) o vLLM.
- Latencia y throughput: 255x tiempo real en GPU (0,6B Q4) y 5,98x tiempo real en CPU de portatil (Q4).
- Advertencia de build: versiones anteriores de llama.cpp cargan los ficheros sin error pero producen palabras silenciosamente incorrectas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SER held-out | Throughput GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fihrIA-ASR 0.6B | 0,6B | no disponible | 7,1% | 255x | Apache 2.0 | HF (GGUF y safetensors) |
| fihrIA-ASR 1.7B | 1,7B | no disponible | 6,1% | 243x | Apache 2.0 | HF (GGUF y safetensors) |
| Mistral Voxtral Mini 4B | 4B | no disponible | 8,4% | 34x | no disponible en la informacion | HF |
| MoulSot 1.7B | 1,7B | no disponible | 11,2% | 147x | no disponible en la informacion | HF |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en dariya (ary) y arabe; no es un ASR multilingue general.
- Los sesgos conocidos no estan documentados en la model card.
- Riesgo de alucinacion: no evaluado explicitamente; como modelo generativo de transcripcion, puede producir palabras fluidas pero incorrectas, especialmente con builds antiguas de llama.cpp.
- El proyector de audio debe mantenerse en BF16; su cuantizacion no ha sido validada para este modelo.
- El mmproj de 0,6B y 1,7B no son intercambiables; emparejar el modelo con el proyector equivocado produce resultados invalidos.
- Requiere llama.cpp build 9199 o posterior; versiones anteriores fallan silenciosamente.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- No se especifica la longitud de contexto nativa del modelo; la configuracion de referencia usa `-c 8192`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B-GGUF
- Modelo base (safetensors 0.6B): https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B
- Variante 1.7B (safetensors): https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B
- Variante 1.7B (GGUF): https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp

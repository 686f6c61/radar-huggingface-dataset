# higurashi-ai/Haru-122B-A10B-Preview-GGUF

## Resumen

Haru-122B-A10B-Preview-GGUF es la version cuantizada en formato GGUF del modelo de dialogo hablado full-duplex Haru-122B-A10B-Preview, desarrollado por higurashi-ai. Se trata de la parte de modelo de lenguaje de un sistema speech-to-speech que procesa audio de entrada y genera audio de salida en tiempo real, con un frame de 133 ms por ciclo. El modelo parte de Qwen/Qwen3.5-122B-A10B, un transformer de mezcla de expertos (MoE) de 122.000 millones de parametros totales y 10.000 millones activos por token, sobre el que se anaden proyecciones de audio, una cabeza MeanFlow y un codec de audio, seguido de preentrenamiento continuado sobre dialogo hablado.

Esta publicacion GGUF existe para hacer viable la inferencia en maquinas cuya GPU no puede alojar los aproximadamente 80 GB del modelo completo: los expertos MoE permanecen en memoria host y se ejecutan en CPU, mientras el resto del modelo corre en GPU. Se ofrecen dos builds: una NVFP4 (72,3 GiB, recomendada) y una mas agresiva IQ2_S + IQ4_XS (48,5 GiB), ambas probadas en una RTX 4090 de 24 GB con 64 GB de RAM.

Es relevante porque demuestra un patron de despliegue hibrido GPU/CPU para modelos MoE de gran tamano con cuantizacion consciente del entrenamiento (QAT) sobre los expertos, y porque aplica ese esquema a un modelo de dialogo hablado full-duplex, una categoria poco representada en el ecosistema abierto. Es una version preview, liberada para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen3.5-122B-A10B) con proyecciones de audio, cabeza MeanFlow y codec de audio; dialogo full-duplex con frame de 133 ms |
| Parametros totales | 122.111.539.200 |
| Parametros activos | 10.000 millones por token (10B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos a 4,5 bits por peso); IQ2_S + IQ4_XS (proyecciones gate/up de expertos a 2,56 bits por peso) |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp), con builds NVFP4 e IQ2_S + IQ4_XS |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de Qwen3.5-122B-A10B (122B totales, 10B activos). Sobre esa base se anaden las partes de audio de Haru: proyecciones de audio, una cabeza MeanFlow que predice el siguiente latente de audio y un codec de audio. En cada frame de 133 ms, el latente de voz del usuario, el token de texto previo del modelo y su latente de voz previo se suman en una unica posicion del modelo de lenguaje, cuya salida predice el siguiente token de texto y, mediante la cabeza MeanFlow, el siguiente latente de audio. El modelo usa el mismo esquema de frames que Haru-4B.

El entrenamiento sigue esta secuencia: (1) base Qwen3.5-122B-A10B; (2) preentrenamiento continuado sobre dialogo hablado con el esquema de frames de Haru-4B; (3) ajuste fino supervisado para estabilidad conversacional sobre 300 horas de dialogo full-duplex sintetico (generado por un LLM full-duplex interno y voiced por un TTS full-duplex interno) junto con grabaciones reales de conversacion a dos canales; (4) cuantizacion mediante quantization-aware training, con expertos en NVFP4 y, para el build pequeno, en IQ2_S + IQ4_XS; (5) exportacion a GGUF para llama.cpp. La innovacion destacable es la QAT aplicada a los expertos MoE para permitir el reparto GPU/CPU sin degradar en exceso la perdida frente al modelo bfloat16.

## Capacidades

- Dialogo hablado full-duplex: procesa audio del usuario y genera audio propio de forma simultanea, con frames de 133 ms.
- Speech-to-speech: pipeline audio-to-audio, no solo transcripcion o TTS.
- Generacion de texto acoplada al audio: predice el siguiente token de texto y el siguiente latente de audio en cada frame.
- Multilingue en nueve idiomas: en, es, pt, de, fr, zh, ja, ru, ko.
- Conversacion multi-turno con estabilidad mejorada mediante el ajuste fino supervisado.
- Ejecucion hibrida GPU/CPU: expertos en memoria host, resto en GPU, con reparto configurable.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo puede mantener dialogo hablado full-duplex con frames de 133 ms, adecuado para interfaces conversacionales donde la latencia perceptible importa.
- Investigacion en modelos speech-to-speech: sirve como base reproducible para estudiar dialogo full-duplex a gran escala con pesos abiertos y licencia Apache 2.0.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias al reparto GPU/CPU, puede ejecutarse en una RTX 4090 de 24 GB con 64 GB de RAM, lo que facilita prototipado fuera de clusters.
- Evaluacion de cuantizacion QAT en MoE: los dos builds (NVFP4 e IQ2_S + IQ4_XS) permiten comparar el impacto de la cuantizacion de expertos en la calidad del dialogo hablado.
- Sistemas de atencion al cliente por voz: el soporte de nueve idiomas y el dialogo multi-turno lo hacen apto para probar flujos de soporte hablado, siempre en fase de investigacion.
- Benchmarking de pipelines llama.cpp con modelos MoE grandes: util para medir throughput y latencia de configuraciones hibridas GPU/CPU con `--gpu-expert-layers` ajustable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Build NVFP4 (recomendado): 72,3 GiB de fichero; aproximadamente 57 GiB de expertos en memoria host (45 capas, 1,3 GiB por capa) y unos 20 GiB de VRAM; total GPU + host de aproximadamente 77 GiB. Probado en RTX 4090 (24 GB) con 64 GB de RAM.
- Build IQ2_S + IQ4_XS: 48,5 GiB de fichero; aproximadamente 40 GiB de expertos en host (45 capas, 0,9 GiB por capa) y unos 14 GiB de VRAM; total de aproximadamente 54 GiB. Probado en RTX 4090 (24 GB) con 64 GB de RAM.
- El reparto por defecto de `haru_llama` coloca los expertos de las 3 primeras capas en GPU y las otras 45 en host; cada capa de expertos movida a GPU resta esa cantidad de RAM y la suma a VRAM, por lo que el total se mantiene.
- El parametro `--gpu-expert-layers` permite ajustar el reparto: subirlo si sobra VRAM (mas rapido, menos RAM), bajarlo si la GPU se queda sin memoria.
- Las cifras de RAM son solo para el modelo, sin contar sistema operativo ni otros programas.
- Opciones de despliegue: `haru_llama` (version 0.2.0 o superior, que compila llama.cpp con un parche) sobre llama.cpp. Para el modelo completo en bfloat16 o NVFP4 se usa `haru_vllm`; el modelo completo en bfloat16 requiere aproximadamente 250 GB en una o varias GPU.
- GPU objetivo para NVFP4 completo (sin GGUF): RTX PRO 6000, B200, B300 o DGX Spark (GB10), todas Blackwell.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|---|
| Haru-122B-A10B-Preview-GGUF | 122B | 10B | no disponible | GGUF, llama.cpp hibrido GPU/CPU | apache-2.0 | Preview para investigacion; speech-to-speech full-duplex |
| Haru-122B-A10B-Preview | 122B | 10B | no disponible | bfloat16, `haru_vllm` (~250 GB) | apache-2.0 | Version completa sin cuantizar |
| Haru-122B-A10B-Preview-NVFP4 | 122B | 10B | no disponible | NVFP4, `haru_vllm` en una GPU Blackwell | apache-2.0 | Requiere GPU Blackwell |
| Haru-4B | 4B | denso | no disponible | `haru`, `haru_mlx`, `haru_vllm` | no disponible | Base densa de 4B, mismo esquema de frames |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es una version preview, liberada para investigacion; no se garantiza estabilidad ni calidad para produccion.
- El build IQ2_S + IQ4_XS tiene mayor error de cuantizacion y mayor distancia respecto al modelo bfloat16; solo deberia usarse si la maquina no puede alojar el build NVFP4.
- El rendimiento depende criticamente del reparto GPU/CPU: una configuracion mal ajustada de `--gpu-expert-layers` puede provocar falta de memoria en GPU o en host.
- Las cifras de RAM indicadas excluyen sistema operativo y otros programas; hay que dejar margen adicional.
- No se documentan sesgos conocidos, tasas de alucinacion ni limites de contexto en la informacion disponible.
- El soporte de idiomas se limita a los nueve declarados (en, es, pt, de, fr, zh, ja, ru, ko); el comportamiento fuera de ellos no esta documentado.
- Aunque la licencia es Apache 2.0, el estado de preview y la dependencia de un parche especifico de llama.cpp (`haru_llama`) condicionan su uso en produccion.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview-GGUF
- Modelo base bfloat16: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview
- Version NVFP4: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview-NVFP4
- Haru-4B: https://huggingface.co/higurashi-ai/Haru-4B
- Repositorio de codigo: https://github.com/higurashi-ai/Haru
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog de Haru-4B: https://blog.higurashi.ai/melte/haru4b/
- Blog de Haru-4B (japones): https://blog.higurashi.ai/melte/haru4b-ja/
- Qwen3.5-122B-A10B: https://huggingface.co/Qwen/Qwen3.5-122B-A10B

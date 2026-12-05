# keptn/hy4-flash-exl3

## Resumen

keptn/hy4-flash-exl3 es una cuantizacion de precision mixta en formato EXL3-V3 del modelo multimodal tencent/Hy4-flash, publicada por el usuario keptn para su uso con el motor de inferencia radiance sobre GPUs AMD RDNA4. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 41 capas enrutadas y 512 expertos por capa, y una torre de vision y video que lo habilita para tareas image-text-to-text. Esta version distribuye los pesos en cuatro ficheros `.rad` de entre 120,89 y 146,84 GiB, con medias de 3,00 a 4,50 bits por peso en los expertos enrutados.

El problema que resuelve esta publicacion es practico: permitir ejecutar un modelo MoE de gran tamano en hardware AMD de consumo profesional (Radeon AI PRO R9700 de 32 GB) mediante cuantizacion trellis EXL3-V3, perfilado de expertos y decodificacion especulativa con un drafter DFly2 mas busqueda N-gram. Frente a la cuantizacion IQR previa del mismo autor, la version `m350` reduce el KL medio un 28% con un tamano similar, y la `m450` alcanza un top-1 del 97,86% respecto a la referencia BF16.

La relevancia actual radica en que demuestra un pipeline completo de inferencia de un MoE multimodal de 262.144 tokens de contexto sobre ROCm y RDNA4, con metricas de calidad (KL, perplejidad) y velocidad (hasta ~212 tok/s en decodificacion con 4 tarjetas) publicadas y reproducibles. No obstante, el modelo esta atado a un motor concreto (radiance 2.4.1 o superior) y a un plugin externo, y su licencia deriva de la licencia propietaria de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 41 capas enrutadas (512 expertos enrutados por capa) y torre de vision/video; cuantizacion EXL3-V3 trellis |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3-V3 trellis, precision mixta de 2,0 a 6,0 bpw por capa; medias de 3,00, 3,50, 4,10 y 4,50 bpw segun fichero; tronco compartido en `u5` trellis con atencion y expertos compartidos en `i8`; tablas Engram nativas en `E4M3`; torre de vision y video en BF16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia `other` en Hugging Face) |
| Formato de pesos | `.rad` (formato propietario de radiance), cuatro ficheros de 120,89 a 146,84 GiB, mas `expert-profile.json` y `config.json` |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos con 41 capas MoE y 512 expertos enrutados por capa, complementado por un tronco compartido y una torre multimodal para imagen y video. Esta publicacion no entrena el modelo: convierte los pesos originales a un esquema de cuantizacion por capas con codebook `mad` y precision mixta entre 2,0 y 6,0 bits por peso, con las primeras capas (`L01-L05`) fijadas en un minimo de 2,5 a 3,0 bpw para preservar calidad. El tronco compartido ocupa 68,6 GiB y se mantiene en `u5` trellis para atencion y expertos compartidos, con las tablas Engram en `E4M3` nativo y la torre de vision y video en BF16.

El pipeline de inferencia incorpora decodificacion especulativa con un drafter `DFly2` en `IQ8R` y busqueda N-gram sobre el prompt, con 5 tokens de borrador, acoplamiento de borrador activado y ventana adaptativa. El autor valida el resultado midiendo la distancia KL frente a la referencia BF16 sobre 160 documentos y 40.443 posiciones puntuadas, con perplejidad de referencia 1,9761. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal con contexto de hasta 262.144 tokens.
- Procesamiento de imagen y video (3 fotogramas en las pruebas del autor) mediante la torre de vision en BF16.
- Soporte de tool calling y function calling, verificado por el autor en el fichero `m350` con TP2.
- Soporte de modo thinking activado y desactivado, segun las pruebas del autor.
- Razonamiento multi-turno con rol de sistema y plantilla de chat personalizada (`hy4-chat-template.jinja`).
- Recuperacion en contexto largo: prueba de aguja en pajar de 27k tokens superada.
- Decodificacion especulativa integrada con drafter DFly2 y busqueda N-gram para acelerar la generacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia multimodal en atencion al cliente: el modelo puede procesar texto e imagenes en una misma conversacion y mantener contexto de hasta 262.144 tokens, lo que permite adjuntar historiales largos y capturas de pantalla sin truncar.
- Analisis de documentos extensos con soporte visual: con 262k de contexto y torre de vision, se puede ingerir un informe con graficos y tablas y formular preguntas sobre el contenido en una sola pasada.
- Generacion de codigo asistida con tool calling: el soporte verificado de llamadas a herramientas permite integrarlo en pipelines de CI/CD o en asistentes de IDE que consultan APIs externas y ejecutan comandos.
- Procesamiento de video corto: la capacidad de procesar secuencias de video (probada con 3 fotogramas) sirve para tareas de descripcion, moderacion o extraccion de informacion de clips breves.
- Despliegue en laboratorios con hardware AMD: al funcionar sobre ROCm y RDNA4 con 2 o 4 tarjetas de 32 GB, encaja en entornos que no disponen de GPUs NVIDIA y quieren evitar la dependencia de CUDA.
- Experimentacion con cuantizacion de precision mixta: los cuatro ficheros con distintos bpw permiten estudiar el compromiso calidad/velocidad en un mismo modelo, util para investigacion sobre compresion de MoE.
- Servicio de inferencia multi-stream: con 4 tarjetas y `m410` el autor reporta ~352 tok/s agregados en 4 streams, adecuado para servir a varios usuarios concurrentes en un entorno interno.

## Benchmarks y rendimiento

Calidad frente a la referencia BF16 medida con `radiance --kld-ref` en 2x Radeon AI PRO R9700 (TP2, KV en BF16, 160 documentos, 40.443 posiciones, perplejidad de referencia 1,9761):

| Fichero | bpw expertos | Tamano | KL medio | Mediana | p99 | p99.9 | Max | Top-1 | Ratio PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `hy4-flash-exl3-v3-m300.rad` | 3,00 | 120,89 GiB | 0,02393 | 0,000757 | 0,3309 | 0,8980 | 3,47 | 95,60% | 1,0071 |
| `hy4-flash-exl3-v3-m350.rad` | 3,50 | 129,54 GiB | 0,01278 | 0,000390 | 0,1783 | 0,5327 | 2,70 | 96,67% | 1,0050 |
| `hy4-flash-exl3-v3-m410.rad` | 4,10 | 139,88 GiB | 0,00730 | 0,000223 | 0,1011 | 0,3030 | 3,85 | 97,55% | 1,0020 |
| `hy4-flash-exl3-v3-m450.rad` | 4,50 | 146,84 GiB | 0,00589 | 0,000175 | 0,0804 | 0,2581 | 3,55 | 97,86% | 1,0020 |
| `hy4-flash-iqr-v4-u3` (base IQR previa) | 3,39 | 128,61 GiB | 0,01777 | 0,000491 | 0,2608 | 0,7967 | 5,14 | 96,37% | 1,0049 |

Velocidad en Radeon AI PRO R9700 a 300 W con radiance 2.4.1 y DFly2 profundidad 5 (mediana de tokens por segundo, thinking desactivado):

| Metrica | 2 tarjetas (`m350`) | 4 tarjetas (`m410`) |
|---|---:|---:|
| Decodificacion, un stream | ~108 tok/s | ~212 tok/s |
| Prefill a 32k tokens | ~3.170 tok/s | ~4.660 tok/s |
| 4 streams, total | ~127 tok/s | ~352 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2 tarjetas de 32 GB para `m300` y `m350` con `expert-profile.json`; 4 tarjetas de 32 GB para `m410` y `m450` con `placement: all_vram`.
- GPU probadas por el autor: Radeon AI PRO R9700 (RDNA4) en configuraciones de 2 y 4 tarjetas.
- No cabe en GPUs de consumo de 16 GB ni en una unica tarjeta de 24 GB; requiere al menos 2x32 GB.
- Opciones de despliegue: exclusivamente el motor radiance 2.4.1 o superior con el plugin `radiance-exl3-oot` (`exl3-2.4.1-r3` o posterior). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- RAM de host: recomendado un pool de 22.500 MiB en configuracion TP2; con `ngram-placement: disk` se puede reducir en ~59 GiB a costa de menor velocidad de decodificacion.
- Latencia y throughput: ~108 tok/s por stream con 2 tarjetas y ~212 tok/s con 4; prefill de ~3.170 tok/s y ~4.660 tok/s respectivamente a 32k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| keptn/hy4-flash-exl3 (`m350`) | no disponible | 262.144 | tencent-hy-license | `.rad` / radiance | Hugging Face, 553 descargas |
| keptn/hy4-flash-iqr-v4-u3 | no disponible | no disponible | tencent-hy-license | `.rad` / radiance | Referencia IQR previa del mismo autor, 128,61 GiB |
| tencent/Hy4-flash (base) | no disponible | 262.144 (heredado) | tencent-hy-license | safetensors (BF16) | Hugging Face, modelo original |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del motor radiance 2.4.1 o superior y del plugin `radiance-exl3-oot`; no es portable a otros runners.
- En configuracion de 2 tarjetas es obligatorio pasar `expert-profile.json`; sin el, `expert-pin-top` fija 0 expertos y la decodificacion se degrada por derrames por PCIe.
- Es necesario definir `RADIANCE_HY4_ENGRAM_EPS=f32` para coincidir con la referencia FP32/BF16.
- En radiance 2.4.1 sin modificar hay que mantener `mm-max-patches: 0` y usar la plantilla de chat personalizada hasta que se integre el procesador de vision de Hy4; esto limita la entrada multimodal en esa version.
- La licencia `tencent-hy-license` es distinta de las licencias open source estandar; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no documentados en esta publicacion.
- Las cifras de velocidad son aproximadas y varian fuertemente con la carga y la tasa de aceptacion del borrador especulativo.
- El repositorio ocupa 1.016,3 GB en total, lo que exige planificacion de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/hy4-flash-exl3
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-exl3-oot: https://codeberg.org/keptn42/radiance-exl3-oot/releases

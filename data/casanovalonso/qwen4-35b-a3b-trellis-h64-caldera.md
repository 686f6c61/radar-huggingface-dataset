# casanovalonso/Qwen4-35B-A3B-Trellis-H64-Caldera

## Resumen

Qwen4-35B-A3B-Trellis-H64-Caldera es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B (arquitectura Mixture of Experts, 35.000 millones de parametros totales y 3.000 millones activos) realizada por el usuario casanovalonso. El paquete emplea el formato propietario Trellis H64, con una tasa de compresion de 2.25 bits por peso (bpw) y un diseno uniforme H64, orientado a su ejecucion en GPUs AMD mediante el runtime Caldera, derivado de HIP 7.2.1.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en hardware de consumo AMD con VRAM limitada: el fichero Uniform H64 ocupa 25,32 GB, un 11,19 % menos que la variante STQ (28,51 GB), y en una RX 9070 XT de 16 GiB con 32 GiB de RAM del sistema alcanza 92,58 tokens/s en decodificacion frente a los 75,27 tokens/s de STQ. La relevancia actual reside en que demuestra una via practica de cuantizacion sub-3 bits para MoE sobre ROCm/HIP, un ecosistema tradicionalmente menos cubierto que CUDA.

El repositorio mantiene los nombres de fichero y URLs originales bajo la nueva denominacion "Pumita", e incluye dos paquetes: Uniform H64 (2.25 bpw) y D275 mixed (2.75 bpw), ambos con los mismos bytes validados que sus versiones previas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis H64 uniforme a 2.25 bpw; D275 mixed a 2.75 bpw; comparador STQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (formato propietario de Caldera) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture of Experts: 35B de parametros totales con 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Sobre ese base, el autor aplica una cuantizacion Trellis con tablas de codigos de 64 entradas (H64) y una asignacion uniforme de bits por capa, o bien una mezcla D275 de 2.75 bpw con distribucion no uniforme de bits.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas del entrenamiento. La innovacion del paquete publicado reside exclusivamente en la cuantizacion y en el runtime: el fork Caldera ejecuta los ficheros .basalt mediante HIP 7.2.1 en GPUs AMD, con lecturas directas de la tabla de embeddings por capa para reducir el consumo de RAM. El paquete D275 incorpora un lector fusionado (fused reader) que no ha sido evaluado en perplejidad; las metricas de tareas se obtuvieron con el lector fusionado de H64.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy (los experimentos publicados usan decodificacion greedy sin decodificacion especulativa).
- Razonamiento y conocimiento general evaluado en subconjuntos zero-shot de MMLU (8 preguntas por asignatura) y ARC-Challenge (4 opciones).
- Capacidad de ejecucion en GPUs AMD de consumo mediante Caldera e HIP 7.2.1.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU AMD de consumo: el paquete H64 ocupa 25,32 GB y funciona en una RX 9070 XT de 16 GiB con 32 GiB de RAM del sistema, lo que permite ejecutar un MoE de 35B en un equipo de escritorio con ROCm/HIP en lugar de requerir aceleradores de datacenter.
- Generacion de texto de longitud media en Windows: el flujo documentado en el repositorio (guia de instalacion y chat para Windows con Caldera y HIP 7.2.1) esta pensado para uso interactivo local con prompts de 128 tokens y continuaciones de 512 tokens.
- Experimentacion con cuantizacion sub-3 bits en MoE: el repositorio incluye comparativas controladas entre STQ, H64 y D275 con perplejidad, KL frente a BF16 y subconjuntos de MMLU, utiles como referencia para investigadores que disenen esquemas de cuantizacion similares.
- Evaluacion de runtimes HIP/ROCm: los datos de prefill (101,41 tokens/s) y decode (92,58 tokens/s) sobre RX 9070 XT sirven como linea base para medir el efecto de cambios en el runtime Caldera, en la colocacion de expertos o en el lector de embeddings.
- Pruebas de integracion con el fork Caldera: el repositorio mantiene los nombres de fichero y URLs originales, de modo que instalaciones existentes pueden seguir usando los mismos paths sin volver a descargar los pesos.
- Comparacion de disenos de mezcla de bits: el paquete D275 mixed (2,75 bpw) reduce el KL frente a BF16 de 0,16817 a 0,10889 nats respecto a H64 uniforme, lo que permite estudiar el compromiso entre tamano de fichero y fidelidad numerica en un MoE real de 35B.

## Benchmarks y rendimiento

Los datos publicados son mediciones de desarrollo sobre subconjuntos zero-shot, no benchmarks oficiales completos.

| Paquete | MMLU (subconjunto) | ARC-Challenge | Perplejidad | KL frente a BF16 (nats) |
|---|---:|---:|---:|---:|
| Uniform H64 (este release) | 369/456 (80,92 %) | 243/256 (94,92 %) | 4,99997 | 0,16817 |
| D275 mixed | 372/456 | no disponible | 4,97541 | 0,10889 |
| STQ | 373/456 (81,80 %) | 243/256 (94,92 %) | 4,94361 | 0,07902 |
| H64 + Q4_K | 368/456 (80,70 %) | 243/256 (94,92 %) | no disponible | no disponible |
| BF16 (referencia) | no disponible | no disponible | 4,9980 | 0 |

Mediciones de velocidad en RX 9070 XT (16 GiB VRAM, 32 GiB RAM del sistema, Windows, HIP 7.2.1):

| Paquete | Tamano de fichero | Prefill (tokens/s) | Decode (tokens/s) | Decode (ms/token) |
|---|---:|---:|---:|---:|
| Caldera STQ | 28,51 GB | 109,56 | 75,27 | 13,29 |
| Uniform H64 | 25,32 GB | 101,41 | 92,58 | 10,80 |

Para D275 mixed, con lecturas directas de la tabla de embeddings por capa, la decodificacion promedio fue de 93,39 tokens/s y el rendimiento total incluyendo procesamiento de prompt fue de 76,00 tokens/s de salida. Con la tabla bloqueada en RAM se obtuvieron 92,88 tokens/s en ejecuciones completadas.

Notas metodologicas declaradas por el autor: la perplejidad y el KL usan 8.128 posiciones forzadas de 64 ventanas de desarrollo; MMLU usa 8 preguntas zero-shot por asignatura; el panel final contiene 712 preguntas (8 por asignatura de MMLU y 256 preguntas de 4 opciones de ARC). En una ejecucion congelada de 1.472 ventanas (186.944 predicciones), la perplejidad BF16 fue 4,9980, STQ 5,0526 y H64 5,0945; el KL medio frente a BF16 fue 0,08205 nats para STQ y 0,16855 para H64. H64 gano 20 respuestas correctas de MMLU y perdio 24 frente a STQ (diferencia de -0,88 puntos porcentuales). El autor indica que estas muestras reutilizadas no establecen equivalencia ni generalizacion, y que no se ha demostrado una ventaja general de calidad.

## Requisitos de hardware

- VRAM: el fichero Uniform H64 ocupa 25,32 GB, por lo que no cabe completo en GPUs consumer de 16 GiB; los experimentos publicados reparten pesos entre la RX 9070 XT (16 GiB VRAM) y 32 GiB de RAM del sistema.
- El paquete D275 tiene un tamano de fichero no especificado en la informacion disponible, pero se ejecuto en la misma configuracion de 16 GiB VRAM y 32 GiB de RAM.
- GPU recomendada (probada): AMD RX 9070 XT con 16 GiB de VRAM bajo Windows, Caldera (fork) e HIP 7.2.1.
- GPUs NVIDIA: no disponible. El runtime documentado es Caldera con HIP, orientado a AMD.
- Opciones de despliegue: fork Caldera (https://github.com/casanovaalonso/caldera) con HIP 7.2.1. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada; el formato .basalt es propietario de Caldera.
- Throughput medido (RX 9070 XT): 101,41 tokens/s de prefill y 92,58 tokens/s de decode para H64; 109,56 y 75,27 tokens/s para STQ; 93,39 tokens/s de decode en D275 con lecturas directas.
- Latencia: 10,80 ms/token en H64 frente a 13,29 ms/token en STQ (decodificacion).
- Consideraciones de memoria: el autor recomienda lecturas directas de la tabla de embeddings en sistemas similares; en sus pruebas, bloquear la tabla en RAM dio 92,88 tokens/s y otras pruebas fueron canceladas por presion de memoria.
- La colocacion de expertos modifica la latencia sin alterar los tokens generados; el autor observo que un solo prompt concentro el 61 % del tiempo de decode ahorrado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (subconjunto) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Qwen4-35B-A3B Trellis H64 (este release) | 35B totales / 3B activos | no disponible | 369/456 | Apache 2.0 | Fichero .basalt 25,32 GB, solo Caldera/HIP |
| Qwen4-35B-A3B Pumita D275 (2,75 bpw) | 35B totales / 3B activos | no disponible | 372/456 | Apache 2.0 | Fichero .basalt, solo Caldera/HIP |
| Qwen4-35B-A3B STQ | 35B totales / 3B activos | no disponible | 373/456 | Apache 2.0 | Fichero .basalt 28,51 GB, solo Caldera/HIP |
| Qwen/Qwen4-35B-A3B (BF16, base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Pesos originales del modelo base |
| H64 + Q4_K (variante no publicada como fichero) | 35B totales / 3B activos | no disponible | 368/456 | Apache 2.0 | no disponible |

Otras alternativas de la misma categoria (MoE de ~30-35B) no aparecen en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion ni de fidelidad factual; el modelo base Qwen4-35B-A3B no tiene metricas de calidad en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados; las evaluaciones publicadas son en ingles (MMLU, ARC-Challenge).
- Calidad numerica: H64 presenta un KL frente a BF16 de 0,16817 nats, aproximadamente el doble que STQ (0,07902 nats), y una perplejidad ligeramente superior (4,99997 frente a 4,94361). En la ejecucion congelada de 186.944 predicciones, H64 fue 5,0945 frente a 5,0526 de STQ.
- Diferencia de MMLU: H64 pierde 0,88 puntos porcentuales respecto a STQ (369 frente a 373 de 456). El autor califica las diferencias como exploratorias y advierte que las muestras reutilizadas no establecen equivalencia.
- Lector fusionado: el lector fusionado de D275 no tiene medicion de perplejidad; no se ha establecido que aporte ventaja general de calidad.
- Metodologia: los subconjuntos son de desarrollo, zero-shot, con seleccion de la respuesta de mayor probabilidad entre cuatro letras; algunas preguntas de ARC aparecieron en estudios previos. No son benchmarks oficiales completos.
- Timing sensible a la carga del sistema: las ejecuciones fueron secuenciales en una maquina Windows compartida, con fallos de carga y reinicios antes del primer checkpoint; la ultima ejecucion de H64 se solapo con una subida de modelo.
- Presion de memoria: algunas pruebas fueron canceladas por presion de RAM, incluida una ejecucion de chat independiente; se recomienda usar lecturas directas en sistemas similares.
- Compatibilidad de runtime: los ficheros .basalt requieren el fork Caldera con HIP 7.2.1; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue a entornos AMD + Windows segun la guia publicada.
- Contexto: la longitud de contexto del modelo no esta documentada en el repositorio; los experimentos usan prompts de 128 tokens y continuaciones de 64 o 512 tokens.
- Licencia: Apache 2.0, sin restricciones adicionales declaradas para uso comercial; el codigo de Caldera se distribuye en un repositorio independiente cuya licencia no se especifica en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: la adopcion es practicamente nula y las mediciones provienen de un unico entorno de desarrollo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Trellis-H64-Caldera
- Paquete Pumita 2.25 bpw: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw
- Paquete Pumita 2.75 bpw: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw
- Fichero Uniform H64: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Trellis-H64-Caldera/resolve/main/Qwen4-35B-A3B-Trellis-H64.basalt
- Fichero D275 mixed: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Trellis-H64-Caldera/resolve/main/Qwen4-H64-Mixed-3x275.basalt
- Guia de instalacion y chat en Windows: https://github.com/casanovaalonso/pumita/blob/main/docs/qwen4-amd-windows.md
- Fork Caldera: https://github.com/casanovaalonso/caldera
- Mediciones y limitaciones de D275: https://github.com/casanovaalonso/pumita/blob/5c732d86d736f26b71c625899eb64ed039f1b047/results/qwen4-caldera/d275.json
- Resultados por prompt y perfiles de GPU: https://github.com/casanovaalonso/pumita/blob/55d368f6e6aa590433643f16fa94633f33016879/experiments/trellis_hip/QWEN_DECODE_512.md
- Datos de temporizacion: https://github.com/casanovaalonso/pumita/blob/55d368f6e6aa590433643f16fa94633f33016879/results/qwen4-caldera/decode-512.json
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

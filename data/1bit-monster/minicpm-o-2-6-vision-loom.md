# 1bit-MONSTER/minicpm-o-2.6-vision-loom

## Resumen

MiniCPM-o-2_6 es un modelo multimodal de la familia MiniCPM desarrollada por OpenBMB (Tsinghua University), disenado para tareas de vision-lenguaje, audio y generacion de texto. Este repositorio concreto, publicado por 1bit-MONSTER, no contiene el modelo original sino un paquete Loom: un conjunto de programas `.loom` y un fichero `model.json` que permiten servir el checkpoint GGUF original `OpenBMB/MiniCPM-o-2_6-gguf` (variante Q4_K_M, 7.6B parametros) sobre GPUs AMD mediante el runtime Loom (hrx-system), optimizado para el chip AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

La relevancia de este paquete radica en que ofrece una alternativa de despliegue para hardware AMD consumer con memoria unificada, con mejoras medidas frente a llama.cpp ROCm: hasta un +60 % en decodificacion con contexto de 32k tokens y hasta un +110 % en prefill de documentos de 16k tokens. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta tool calling y concurrencia de 4 peticiones, con una ventana de contexto de 32.768 tokens por peticion.

Es importante senalar que, aunque el modelo base MiniCPM-o-2_6 soporta entrada de imagen y audio, esta implementacion Loom no soporta actualmente ni vision ni audio: solo texto. El paquete esta bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM-o-2_6; empaquetado como runtime Loom sobre GGUF) |
| Parametros totales | 7.6B (checkpoint Q4_K_M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o-2_6 es un transformer multimodal de 7.6B parametros desarrollado por OpenBMB, entrenado para tareas de vision-lenguaje y audio. El checkpoint utilizado en este paquete es la variante cuantizada Q4_K_M en formato GGUF, que reduce el peso del modelo a aproximadamente 4-5 GB en disco.

Este repositorio no redistribuye los pesos en un formato nuevo, sino que genera un paquete Loom (programas `.loom` y un `model.json`) a partir del GGUF original mediante el flujo de trabajo `loom-skills`. Loom es un runtime de inferencia para GPUs AMD (ROCm) que compila kernels especificos para la arquitectura objetivo (en este caso gfx1151, Strix Halo). El paquete incluye un preset de configuracion con `max_tokens` de 4096, 4 slots de concurrencia y 32.768 tokens de contexto. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en modo chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling / function calling con formato OpenAI (`tools` y `tool_calls`).
- Concurrencia de hasta 4 peticiones simultaneas.
- Ventana de contexto de 32.768 tokens por peticion.
- Limite de salida de 4.096 tokens (preset `max_tokens`).
- Modo de razonamiento / thinking: no aplicable en esta implementacion.
- Entrada de imagen: no soportada por Loom (el modelo base si la soporta).
- Entrada/salida de audio: no soportada por Loom (el modelo base si la soporta).
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter para este modelo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat de texto en hardware AMD consumer: el paquete permite desplegar un modelo de 7.6B en un Ryzen AI Max+ 395 con memoria unificada, sirviendo una API OpenAI-compatible en localhost:8080 sin necesidad de GPU NVIDIA.
- Agentes con tool calling en local: el soporte de `tools` y `tool_calls` permite integrar el modelo en flujos agenticos multi-turno (por ejemplo, consulta a bases de datos o APIs externas) ejecutados integramente en local.
- Procesamiento de documentos largos: con 32.768 tokens de contexto y un prefill de 1.133 tok/s en documentos de 32k, el modelo es adecuado para resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola pasada.
- Atencion al cliente automatizada: la concurrencia de 4 peticiones y el contexto de 32k permiten gestionar conversaciones multi-turno con historial largo en un unico nodo.
- Prototipado y evaluacion de modelos en Strix Halo: el paquete incluye mediciones comparativas frente a llama.cpp ROCm, lo que facilita la evaluacion del rendimiento real antes de comprometerse con un stack de inferencia.
- Pipelines de CI/CD con verificacion de salida: el limite de 4.096 tokens de salida y la API estandar permiten integrar el modelo en pruebas automatizadas de generacion de texto o validacion de respuestas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local sobre hardware AMD, los datos no salen del equipo, lo que resulta adecuado para entornos con restricciones de confidencialidad.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), comparando Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 46.3 | 46.9 | +1 % | 52.2 | 90 % |
| Decode tok/s, contexto 2k | 36.8 | 44.1 | +20 % | 50.8 | 87 % |
| Decode tok/s, contexto 32k | 20.8 | 33.2 | +60 % | 36.7 | 90 % |
| Prefill tok/s, documento 1k | 1176.0 | 1925.9 | +64 % | 3305.3 | 58 % |
| Prefill tok/s, documento 2k | 1078.2 | 1923.4 | +78 % | 3256.0 | 59 % |
| Prefill tok/s, documento 8k | 963.0 | 1801.1 | +87 % | 2988.5 | 60 % |
| Prefill tok/s, documento 16k | 765.4 | 1607.1 | +110 % | 2693.4 | 60 % |
| Prefill tok/s, documento 32k | 558.0 | 1133.0 | +103 % | 2249.3 | 50 % |
| 4 streams, decode agregado tok/s | 141.0 | 176.8 | +25 % | 206.2 | 86 % |

Notas metodologicas: las mediciones se realizaron el 2026-12-02 en una maquina AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04. Loom se sirvio con espera activa (`completion_spin_ns=4294967295`); llama.cpp con sus valores por defecto mas los argumentos de servidor (no registrados). Los valores son la mediana de 1 sesion (4 streams: mediana de 1). El roofline se calcula a 228 GB/s y 44 TFLOP/s sostenidos a 85 W. No se realizo barrido de ajuste en ninguno de los dos motores.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint Q4_K_M de 7.6B ocupa aproximadamente 4-5 GB; con contexto de 32k y 4 slots, el consumo de memoria KV cache aumenta considerablemente. En Strix Halo se utiliza memoria unificada (hasta 128 GB compartidos).
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) es el objetivo principal; el paquete esta generado especificamente para esa arquitectura. No se indica compatibilidad con otras GPUs AMD ni NVIDIA.
- Cabe en GPU consumer: si, en el chip Strix Halo mencionado. No hay datos sobre otras GPUs consumer.
- Opciones de despliegue: `hrx-loom` (version 0.3.0) con `loom-fetch` y `loom-serve`, usando `--device=amdgpu://` y `--pool_backing=fixed`. La alternativa comparada es llama.cpp ROCm.
- Latencia y throughput: decode de 46.9 tok/s con prompt corto, 44.1 tok/s a 2k y 33.2 tok/s a 32k; prefill de 1.925,9 tok/s en documentos de 1k y 1.133,0 tok/s en documentos de 32k; 176.8 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Strix Halo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-2_6 Q4_K_M (Loom) | 7.6B | 32.768 | 46.9 tok/s decode corto; 33.2 tok/s a 32k | Apache 2.0 | Paquete Loom en HF |
| MiniCPM-o-2_6 Q4_K_M (llama.cpp ROCm) | 7.6B | 32.768 | 46.3 tok/s decode corto; 20.8 tok/s a 32k | Apache 2.0 | GGUF original en HF |
| MiniCPM-o-2_6 (modelo base, sin cuantizar) | 7.6B | no disponible | no disponible | Apache 2.0 | OpenBMB/MiniCPM-o-2_6 |

La comparativa se limita al mismo modelo base en dos motores de inferencia (Loom y llama.cpp ROCm) y a la variante sin cuantizar del modelo original. No se dispone de datos de benchmarks frente a otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Vision y audio no soportados: aunque el modelo base MiniCPM-o-2_6 es multimodal, esta implementacion Loom solo procesa texto. No se puede usar para tareas de imagen o audio.
- Sin evidencia de correccion: las puertas de validacion (`kernel_tests`, `golden`, `compare`, `consistency`, `agent`) figuran como "no evidence" en la model card, lo que indica que no se ha verificado la equivalencia de salida frente a llama.cpp ni la consistencia bajo concurrencia.
- Muestreo no determinado: el comportamiento de temperature, top_k y seed no esta verificado.
- Hardware especifico: el paquete esta generado para AMD Ryzen AI Max+ 395 (gfx1151); no hay garantia de funcionamiento en otras GPUs.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter para este modelo, por lo que no se puede acelerar la decodificacion con drafting.
- Limite de salida de 4.096 tokens: puede ser insuficiente para tareas que requieran respuestas muy largas.
- Concurrencia limitada a 4 peticiones: no apto para cargas de alta concurrencia sin escalado horizontal.
- Sesgos y alucinaciones: no se dispone de informacion especifica sobre sesgos del modelo base ni sobre tasas de alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base OpenBMB/MiniCPM-o-2_6 y del runtime Loom.
- Mediciones con una sola sesion: los benchmarks son la mediana de 1 sesion, lo que limita la significancia estadistica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-o-2.6-vision-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM-o-2_6-gguf
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/

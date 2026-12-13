# lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-Unbound-GSQ-RCO-GGUF es una cuantizacion GGUF de precision mixta por tensor del checkpoint `nokeepai/Inkling-2-Mini-Unbound` v2, un modelo derivado del original `thinkingmachines/Inkling-2-Mini` mediante un proceso de "abliteration" (ablacion direccional de tensores de atencion) seguido de autodestilacion. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) "looped": 24 capas fisicas, de las cuales las 12 centrales se ejecutan tres veces compartiendo pesos, y cada capa enruta cada token a 8 de 128 expertos. El checkpoint original pesa 26.070.385.152 parametros.

Esta publicacion, obra de Lavender Computing, aplica una busqueda GSQ-RCO (seleccion categorica de tipo de cuantizacion por tensor optimizada contra la divergencia KL profesor-alumno) para producir un unico archivo GGUF de 8,358 GiB con 2,75 bits por peso. El resultado es un modelo de ~26B parametros que cabe en GPU de consumo, pensado para ejecutarse en llama.cpp con builds compatibles con la arquitectura Inkling.

La relevancia actual es doble: por un lado, demuestra tecnicas de cuantizacion mixta guiada por KLD que preservan la fidelidad del profesor mejor que las cuantizaciones uniformes; por otro, el modelo base es una variante "abliterated" que elimina los mecanismos de rechazo, lo que tiene implicaciones directas para despliegues en produccion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas "looped" (24 capas fisicas, 12 centrales repetidas 3 veces con pesos compartidos); 8 de 128 expertos activos por token y capa |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (el numero de expertos activos es 8 de 128, pero no se publica el recuento exacto de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precision mixta por tensor; tier etiquetado IQ2_S (solo 18 de 704 tensores usan IQ2_S); expertos enrutados a ~2,637 bpw, embedding IQ3_S (3,4375 bpw), salida IQ4_XS (4,25 bpw), resto de tensores 5,319 bpw; 2,75 bpw globales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), un unico archivo de 8.358 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una innovacion estructural: de sus 24 capas fisicas, las 12 intermedias se ejecutan tres veces reutilizando los mismos pesos (arquitectura "looped"), lo que incrementa la profundidad efectiva sin aumentar el numero de parametros almacenados. Cada capa enruta cada token a 8 de 128 expertos. El checkpoint original de Thinking Machines fue modificado por Nokeepai en dos fases: primero una ablacion direccional de 20 tensores de salida de atencion (stock a v1), y despues una autodestilacion sobre v1 que produjo la version v2 publicada como Unbound. Nokeepai fusiono la actualizacion v2 en 120 tensores de atencion en BF16 y reporta que los pesos de expertos empaquetados en NVFP4/MXFP8 y sus escalas no cambiaron.

La cuantizacion de Lavender Computing parte de una conversion local a GGUF F32 (que expande los pesos NVFP4/MXFP8 originales sin recuperar la precision perdida). Sobre esa referencia se ejecuta una busqueda GSQ-RCO: se preparan alternativas empaquetadas por tensor para cada tipo GGML permitido y se optimiza una eleccion categorica de tipo por tensor contra la KLD profesor-alumno sobre los 64 tokens top del profesor mas un bucket de cola. La calibracion usa 128 filas de 2.048 tokens, dos filas por actualizacion, y el archivo final se exporta en la actualizacion 575 (u575), deteniendose manualmente con 11 tensores aun por debajo del umbral de confianza 0,9.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, sin evaluacion especifica publicada en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta relleno).
- Capacidades especiales: el modelo es "abliterated", es decir, se han eliminado direccionalmente los mecanismos de rechazo; no se ha re-ejecutado la evaluacion de rechazo en esta cuantizacion.
- Modalidad: solo texto; el repositorio no incluye proyector de vision.

## Casos de uso

- Inferencia local en GPU de consumo: con 8,358 GiB en disco y 2,75 bpw, el modelo puede cargarse en GPUs con 12-16 GB de VRAM usando llama.cpp, lo que permite desplegar un MoE de 26B en hardware de escritorio.
- Experimentacion con cuantizacion mixta: util como caso de estudio reproducible de GSQ-RCO frente a cuantizaciones uniformes, comparando KLD y acuerdo top-1 contra la referencia F32.
- Prototipado de asistentes conversacionales sin filtros: el caracter abliterated lo hace adecuado para investigacion sobre comportamiento de modelos sin rechazo, siempre con las cautelas de la seccion de limitaciones.
- Evaluacion de fidelidad de cuantizaciones: las metricas profesor-alumno publicadas (KLD 0,1864 en ocho filas held-out, acuerdo top-1 del 88,46%) permiten usarlo como banco de pruebas de pipelines de cuantizacion.
- Despliegue en entornos con restricciones de memoria: al ser un unico archivo GGUF, se integra en flujos de llama-cli, llama-server o bindings de llama.cpp en Python.
- Investigacion sobre arquitecturas MoE "looped": permite estudiar el comportamiento de capas repetidas con pesos compartidos en tareas de generacion, comparando contra el checkpoint BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de cuantizacion profesor-alumno contra la referencia F32:

| Conjunto de evaluacion | Filas | Posiciones | KLD media (nats) | PPL alumno | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| Ocho filas held-out de Unbound vs F32 | 8 | 16.376 | 0,1864316 | 5,22284 | 88,4648% |
| Dos extractos del corpus Bartowski vs F32 | 2 | 766 | 0,3215005 | 9,635735 | 82,6371% |

Comparativa de snapshots de la busqueda (mismas ocho filas):

| Snapshot | KLD media (nats) | PPL alumno | Acuerdo top-1 |
|---|---:|---:|---:|
| u575 (este archivo) | 0,1864316 | 5,22284 | 88,4648% |
| u639 | 0,1928880 | 5,21577 | 87,9946% |
| u658 | 0,1898136 | 5,13704 | 88,0435% |

Estas metricas son teacher-forced contra F32 y no miden rendimiento en tareas generativas.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 8,358 GiB; con cache KV en F32 y overhead de llama.cpp, se estima un uso de 10-12 GB de VRAM para contexto moderado (estimacion propia, no publicada por el autor).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para inferencia comoda; A100/H100 no son necesarias para este tamano, pero permiten mayor contexto y throughput.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con un build compatible con la arquitectura Inkling y los tipos GGML del archivo; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; la evaluacion publicada se ejecuto en CPU con llama.cpp y cache KV F32, sin cifras de velocidad.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento en tareas que permitan una comparacion significativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El archivo supera el limite estricto de 2,75 bpw: 2,75394 bpw globales, 12.850.960 bytes por encima del limite.
- La busqueda se detuvo manualmente en la actualizacion 575, antes de que se disparara la regla de convergencia, con 11 tensores por debajo del umbral de confianza 0,9.
- El modelo es "abliterated": se han eliminado los mecanismos de rechazo, lo que implica riesgo de generar contenido que el modelo original rechazaria. No se ha re-ejecutado la evaluacion de rechazo en esta cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no cuantificado en la informacion disponible.
- La cuantizacion a 2,75 bpw introduce degradacion respecto al checkpoint original (KLD 0,1864 nats, acuerdo top-1 del 88,46% en la evaluacion publicada); el rendimiento en tareas generativas puede diferir del modelo BF16.
- La conversion a F32 de los pesos NVFP4/MXFP8 no recupera la precision perdida en la cuantizacion original.
- Solo texto: no hay proyector de vision.
- Requiere un build de llama.cpp especifico compatible con la arquitectura Inkling; los builds estandar pueden no cargar el archivo.
- Licencia Apache 2.0: permite uso comercial, pero el caracter abliterated puede chocar con politicas de moderacion de plataformas de despliegue.
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF
- Modelo base (Unbound v2): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Revision concreta del checkpoint base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/6b7f194d5f020d0508e9dccb4ade56f71dd94a1d
- Metodo de Nokeepai: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/blob/6b7f194d5f020d0508e9dccb4ade56f71dd94a1d/README.md#method-technical
- Evaluacion de Nokeepai: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/blob/6b7f194d5f020d0508e9dccb4ade56f71dd94a1d/README.md#evaluation
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini

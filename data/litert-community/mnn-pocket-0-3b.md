# litert-community/MNN-Pocket-0.3B

## Resumen

MNN-Pocket-0.3B es un modelo de lenguaje instructivo de aproximadamente 300 millones de parametros disenado por el equipo MNN (taobao-mnn) para ejecucion en dispositivo (on-device). La version aqui descrita es una conversion realizada por litert-community al formato LiteRT-LM de Google AI Edge, empaquetada como ficheros `.litertlm` listos para desplegar en moviles Android y macOS con el runtime LiteRT-LM 0.19.1. Resuelve el problema de disponer de un asistente conversacional ligero, con soporte de tool calling y sin dependencia de red, en hardware de consumo.

Arquitectonicamente es un transformer denso de 28 capas, tamano oculto 896 y 14 cabezas de atencion con atencion de grupo (GQA) de 2 cabezas clave-valor, con embeddings de entrada y salida compartidos. Su vocabulario bilingue (chino e ingles) de 65.536 tokens y una ventana de contexto de hasta 4.096 tokens lo situan en la gama de asistentes embebidos, no en la de modelos de razonamiento. La relevancia actual radica en que demuestra inferencia acelerada por NPU en telefonos Snapdragon de gama alta (SM8850) con velocidades de decodificacion cercanas a 150-158 tokens/s.

La ficha cubre tanto la variante int8 para CPU/GPU como las variantes compiladas para NPU Qualcomm, incluyendo una precompilada para el chip SM8850 que evita la compilacion en el dispositivo al crear el motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (28 capas, hidden 896, 14 cabezas de atencion, GQA con 2 cabezas KV) |
| Parametros totales | ~300M (0,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (variante `_int8`) / 2.048 tokens (variantes `_ekv2048` y NPU) |
| Tipos de cuantizacion | int8 (una escala por canal de salida) con activaciones float; fp16 en GPU; activaciones int16 en NPU |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); existen tambien builds int4 MNN, GGUF y pesos originales en el repo base |
| Vocabulario | 65.536 tokens (bilingue en/zh) |
| Embeddings | Entrada y salida compartidos (tied) |
| Formato de chat | ChatML con definiciones de herramientas (tool definitions) |
| Modo thinking | No declarado; control "never" (sin bloque de razonamiento separado) |
| Vision / audio | No soportado |
| Runtime minimo | LiteRT-LM 0.19.1 |
| Backends | CPU, GPU, NPU (Qualcomm) |
| Tamano del repo | 2,4 GB |
| Ficheros principales | int8 (320.045.056 B), int8 ekv2048 (320.045.056 B), NPU (374.213.768 B), NPU SM8850 AOT (380.374.152 B) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 28 capas con tamano oculto 896 y 14 cabezas de atencion que comparten 2 cabezas clave-valor (atencion de grupo, GQA), lo que reduce el coste de memoria de la cache KV. Emplea embeddings de entrada y salida compartidos y un vocabulario bilingue de 65.536 tokens. La conversion a LiteRT-LM mantiene los pesos en int8 con una escala por canal de salida y activaciones en coma flotante; en el backend GPU se usan pesos fp16 y en el NPU de Qualcomm las activaciones pasan a enteros de 16 bits, con rangos calibrados sobre 48 prompts (32 preguntas del split de entrenamiento de GSM8K en formato de 4 ejemplos y las 16 primeras prompts de calibracion de litert-torch).

El modelo base es la version instructiva de proposito general del equipo MNN para uso en dispositivo, ajustada para conversacion en formato ChatML con soporte de definiciones de herramientas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card del autor original califica el modelo como adecuado para asistentes en dispositivo, extraccion de datos y pipelines agenticos ligeros, y lo desaconseja para tareas con alta carga de razonamiento (matematicas avanzadas o generacion de codigo de horizonte largo). Existe un informe tecnico en arXiv (2611.12311) que no se ha podido consultar en detalle.

La innovacion practica de esta conversion es el empaquetado para LiteRT-LM con firmas de prefill de 128 y 1.024 tokens, y la variante compilada por adelantado (AOT) para el SoC SM8850 con QAIRT 2.47.0.260601, que elimina la compilacion en el telefono al crear el motor.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Soporte de tool calling / function calling mediante definiciones de herramientas en formato ChatML.
- Capacidad para pipelines agenticos ligeros y extraccion de datos estructurados.
- Inferencia en dispositivo sin conexion de red (on-device, edge).
- Ejecucion en CPU, GPU y NPU segun la variante de fichero elegida.
- No dispone de vision ni audio.
- No dispone de modo thinking ni bloque de razonamiento separado (etiquetas think no declaradas).
- No recomendado para matematicas avanzadas ni generacion de codigo de horizonte largo.

## Casos de uso

- Asistentes conversacionales embebidos en aplicaciones moviles: el modelo gestiona dialogos multi-turno con hasta 2.048 o 4.096 tokens de contexto (prompt y respuesta juntos) sin salir del dispositivo, lo que preserva la privacidad del usuario y elimina la latencia de red.
- Extraccion de datos estructurados en el telefono: a partir de texto libre (correos, mensajes, formularios) el modelo puede devolver campos en JSON mediante tool calling, aprovechando su formato ChatML con definiciones de herramientas.
- Automatizacion de tareas del sistema operativo: como agente ligero que invoca funciones expuestas por la app (calendario, contactos, ajustes) mediante function calling, con respuestas rapidas gracias a la decodificacion por NPU.
- Clasificacion y enrutado de intenciones en local: para decidir si una consulta debe resolverse con reglas, con el modelo local o derivarse a un modelo mayor en la nube, reduciendo costes de inferencia remota.
- Asistencia en aplicaciones de productividad sin conexion: resumen de notas, reescritura de frases o generacion de borradores breves en escenarios sin cobertura, con contexto limitado a 2.048 tokens en la variante NPU.
- Prototipado de pipelines agenticos en macOS: la variante int8 con backend GPU permite probar flujos de varios pasos en un Mac antes de desplegarlos en Android.
- Demos y evaluaciones de LiteRT-LM: sirve como modelo de referencia para medir latencia y throughput en hardware movil con las distintas variantes (CPU, GPU, NPU).

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad de inferencia del autor de la conversion, no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.), que no se han publicado en la informacion disponible.

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion, fichero SM8850 (NPU AOT) | ~158 tokens/s | Galaxy S26, tras prefill de 1.024 tokens, 2026-11-07 |
| Creacion del motor, fichero SM8850 | ~0,27 s | Galaxy S26 |
| Decodificacion, fichero NPU generico | ~147 tokens/s | Galaxy S26, 2026-11-07 |
| Decodificacion, fichero 4.096 (GPU) | ~105 tokens/s | 2026-11-18 |
| Penalizacion del fichero 4.096 en CPU | 2 % (Galaxy S26) y 7 % (Pixel 11 Pro) mas lento | Respecto a la primera subida, en la misma serie de ejecuciones |
| Memoria pico del fichero 4.096 | ~0,76 GB mas | Respecto al fichero de 2.048 tokens |

## Requisitos de hardware

- VRAM / memoria estimada: los ficheros int8 ocupan 320 MB y los NPU entre 374 y 380 MB; la cache KV adicional depende de la longitud de contexto (2.048 o 4.096 tokens).
- GPU recomendadas: no aplica para servidor; en movil se recomienda GPU Adreno en Galaxy S26 (SM8850) y backend CPU en Pixel 11 Pro (PowerVR).
- NPU: Qualcomm Snapdragon SM8850 (Galaxy S26); el fichero generico NPU requiere compilacion en el dispositivo al crear el motor, mientras que el fichero SM8850 ya viene compilado por adelantado.
- macOS: backend GPU soportado para la variante int8.
- Cabe en hardware de consumo: si, esta disenado para telefonos de gama alta y Mac; no requiere GPU de escritorio.
- Opciones de despliegue: runtime LiteRT-LM 0.19.1 o superior; para otras plataformas existen builds int4 para MNN y ficheros GGUF en los repos del autor original.
- Latencia y throughput: ver tabla de benchmarks (hasta ~158 tokens/s en NPU SM8850 y ~105 tokens/s en GPU con contexto de 4.096).
- Nota: el backend CPU de LiteRT-LM 0.19.1 no abre el fichero NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B (esta ficha) | ~300M | 2.048-4.096 | en, zh | Apache 2.0 | LiteRT-LM, MNN int4, GGUF |
| Qwen3 (variantes pequenas, familia base) | no disponible en la informacion | no disponible | multilingue | no disponible | safetensors, GGUF |
| MNN-Pocket-0.3B-MNN (build int4) | ~300M | no disponible | en, zh | Apache 2.0 | MNN |
| MNN-Pocket-0.3B-GGUF | ~300M | no disponible | en, zh | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento frente a alternativas de la misma categoria; la comparativa se limita a parametros, contexto, licencia y formatos de despliegue.

## Limitaciones y advertencias

- Modelo de 300M de parametros: no recomendado por el propio autor para razonamiento matematico avanzado ni generacion de codigo de horizonte largo.
- Riesgo de alucinacion inherente a modelos pequenos; conviene validar salidas en produccion y no usarlo como fuente de verdad.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto maximo de 4.096 tokens en la mejor variante y de 2.048 en las variantes NPU y `ekv2048`; conversaciones largas requieren truncado o resumen.
- Sin vision, audio ni modo thinking; no apto para tareas multimodales ni de razonamiento explicito por etapas.
- El fichero SM8850 esta compilado solo para ese SoC; en otros Snapdragon debe usarse el fichero NPU generico, que compila en el dispositivo al crear el motor.
- El backend CPU de LiteRT-LM 0.19.1 no puede abrir el fichero NPU.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los pesos originales antes de redistribuir.
- El estado `checked: []` en el manifiesto indica que las variantes no han pasado verificaciones adicionales declaradas; conviene validar en el dispositivo objetivo.
- El modelo es una conversion de terceros (litert-community); los cambios de calidad o comportamiento respecto al original dependen del proceso de conversion y cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/MNN-Pocket-0.3B
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Build int4 para MNN: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-MNN
- Ficheros GGUF: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-GGUF
- Informe tecnico: https://arxiv.org/abs/2611.12311
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM

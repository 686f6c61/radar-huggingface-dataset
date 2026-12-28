# Alex-CT/Qwen4-35B-A3B-Pascal-IQ4_XS-dv64k-GGUF

## Resumen

Qwen4-35B-A3B-Pascal-IQ4_XS-dv64k-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen4-35B-A3B, realizada por el usuario Alex-CT y orientada especificamente a GPU NVIDIA de arquitectura Pascal (Quadro P-series, GTX 10-series y Tesla P-series). El modelo base es un Mixture of Experts (MoE) con 35B parametros totales y 3B activos, y mantiene capacidad multimodal de tipo image-text-to-text gracias a un proyector de imagenes incluido en el repositorio.

La cuantizacion no es un GGUF convencional: los pesos de expertos estan en IQ4_XS cuantizados con GPTQ, los tensores densos y la cabeza de salida en Q8_0, y el router en F32, de forma que los pesos se ejecutan sobre la unidad de enteros de 8 bits (DP4A) de las tarjetas Pascal. Ademas, la cabeza de borrador (draft head) esta integrada en el propio archivo del modelo, lo que permite decodificacion especulativa mediante MTP sin un archivo auxiliar.

Es relevante porque recupera hardware que normalmente queda fuera del ecosistema de inferencia moderna: requiere el fork llama.cpp-pascal, no el llama.cpp original, y esta pensado para desplegar un MoE de 35B en dos tarjetas de 16 GB con unos 22 GB de memoria principal adicional para la tabla de palabras por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (trasformer con mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 35B (56.510.908.288 parametros en los metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 0`, contexto gestionado por el servidor) |
| Tipos de cuantizacion | IQ4_XS (expertos, GPTQ), Q8_0 (tensores densos, cabeza de salida y proyector), F32 (router) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-Pascal-IQ4_XS.gguf` 42,5 GB; `mmproj-Qwen4-35B-A3B-Pascal-Q8_0.gguf` 0,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35B parametros totales con 3B activos por token. Esta cuantizacion conserva esa estructura y la adapta a Pascal mediante una mezcla de precisiones: los pesos de expertos se cuantizan a IQ4_XS con GPTQ, los tensores densos y la cabeza de salida a Q8_0, y el router se mantiene en F32 para no degradar la seleccion de expertos. Los pesos estan en un formato que aprovecha la unidad entera de 8 bits (DP4A) de las tarjetas Pascal.

La innovacion principal del empaquetado es que la cabeza de borrador (draft head, MTP) va dentro del archivo del modelo, lo que habilita decodificacion especulativa con `--spec-type draft-mtp` en el fork llama.cpp-pascal. El proyector de imagenes se distribuye como archivo `mmproj` separado en Q8_0. Segun la model card, unos 22 GB del archivo corresponden a la tabla de palabras por capa, que permanece en memoria principal. No hay informacion disponible sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline tag `image-text-to-text`, tag `conversational`).
- Comprension de imagenes mediante el proyector `mmproj` en Q8_0.
- Razonamiento de varios pasos y conversaciones multi-turno, con soporte de `-np 4` para cuatro peticiones concurrentes en el ejemplo de servidor.
- Decodificacion especulativa mediante la cabeza de borrador MTP integrada.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU Pascal heredadas: despliega un MoE de 35B (3B activos) en dos Quadro P5000 de 16 GB o dos P6000 de 24 GB, con ~22 GB de RAM principal, reutilizando hardware que la mayoria de stacks actuales descartan.
- Atencion al cliente automatizada en local: conversaciones multi-turno servidas con `llama-server` y cuatro ranuras concurrentes (`-np 4`), con la ventaja de coste marginal cero frente a APIs en la nube.
- Analisis de documentos con imagenes: el proyector `mmproj` permite alimentar capturas, diagramas o escaneos junto al texto, util para clasificacion de tickets o extraccion de datos en flujos internos.
- Asistentes de codigo en puesto de trabajo: los 96.0 % de coincidencia en la primera eleccion sobre datos de codigo (ver seccion de benchmarks) indican que la cuantizacion IQ4_XS degrada poco la prediccion en codigo, por lo que es viable para autocompletado y revision local.
- Prototipado de agentes offline: el servidor expone una API compatible con endpoints y dispone de decodificacion especulativa, apto para ciclos de prompt cortos en bancos de pruebas sin conexion.
- Investigacion en cuantizacion: el repositorio publica tablas de KLD contra BF16 sobre chats reales, codigo y Wikipedia, lo que permite usar el modelo como referencia reproducible para medir el efecto de IQ4_XS en MoE.
- Despliegue en equipos de laboratorio con presupuesto de VRAM limitado: repartiendo capas con `-sm tensor` entre dos tarjetas, se obtiene un modelo de 35B con vision que no cabria en una sola tarjeta de 16 GB.

## Benchmarks y rendimiento

Calidad de la cuantizacion (divergencia KL frente al modelo BF16 sin cuantizar; menor es mejor; contexto 8192, cache K y V en IQ4_NL):

| Texto | Tokens | Archivo antiguo, media | Este archivo, media | Cambio | Mediana | Primera eleccion igual |
|---|---|---|---|---|---|---|
| Chats reales | 24570 | 0.0373 | 0.0321 | -14 % | 0.0034 | 94.3 % |
| Codigo | 24570 | 0.0272 | 0.0254 | -6 % | 0.0008 | 96.0 % |
| Wikipedia | 8190 | 0.0485 | 0.0427 | -12 % | 0.0130 | 92.4 % |

Rendimiento medido (un chat, prompt de ~7.650 tokens, 400 tokens generados con la cabeza de borrador, mediana de tres respuestas tras arranque limpio):

| Tarjetas | Lectura | Escritura |
|---|---|---|
| 2 x Quadro P6000 (24 GB, overclock) | 2.060 tokens/s | 109,3 tokens/s |
| 2 x Quadro P5000 (16 GB, overclock) | 1.717 tokens/s | 91,2 tokens/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo del modelo ocupa 42,5 GB; la model card indica que cabe en dos tarjetas de 16 GB, dejando unos 22 GB del archivo (la tabla de palabras por capa) en memoria principal.
- Memoria principal: ~22 GB de RAM por encima de la VRAM.
- GPU soportadas: Quadro P-series (P5000 16 GB, P6000 24 GB), GTX 10-series y Tesla P-series, es decir, arquitectura Pascal con DP4A.
- Configuracion de referencia: 2 x Quadro P5000 con reparto por capas (`-sm tensor`, `-ngl 99`); con una sola tarjeta se omite `-sm tensor`.
- Software obligatorio: fork `llama.cpp-pascal` (no probado ni pensado para el llama.cpp original).
- Proyector de imagenes: archivo `mmproj` de 0,5 GB en Q8_0.
- Latencia y throughput: 2.060 tokens/s de lectura y 109,3 tokens/s de escritura con 2 x P6000; 1.717 tokens/s y 91,2 tokens/s con 2 x P5000, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pascal-IQ4_XS (este) | 35B totales / 3B activos | no disponible | KLD 0.0321 en chats, 0.0254 en codigo; 109,3 tokens/s en 2 x P6000 | apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen4-35B-A3B (BF16 base) | 35B totales / 3B activos | no disponible | Referencia de la KLD (0 por definicion) | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Pascal-GGUF (archivo allint de diciembre 8) | 35B totales / 3B activos | no disponible | KLD 0.0373 en chats, 0.0272 en codigo | apache-2.0 | Hugging Face |
| GGUF estandar para llama.cpp | no disponible | no disponible | no disponible | apache-2.0 (hereda del base) | Hugging Face |

La comparativa se limita a variantes del propio modelo base porque la informacion disponible no incluye otros modelos de la misma categoria. La diferencia clave frente al archivo allint anterior es una reduccion de KLD del 14 % en chats, 6 % en codigo y 12 % en Wikipedia.

## Limitaciones y advertencias

- Solo funciona con el fork `llama.cpp-pascal`; la model card indica explicitamente que no esta pensado ni probado con el llama.cpp original.
- Requiere hardware Pascal (DP4A) para el formato de pesos; en otras arquitecturas no hay garantia de compatibilidad.
- Necesita ~22 GB de RAM principal adicionales a la VRAM, lo que descarta equipos con memoria del sistema ajustada.
- La cuantizacion IQ4_XS introduce divergencia respecto a BF16: la mediana de KLD en Wikipedia es 0.0130 y solo el 92,4 % de las primeras elecciones coinciden con el modelo original.
- La longitud de contexto no esta declarada en la informacion disponible y el ejemplo de arranque usa `-c 0`; debe fijarse explicitamente.
- Los datos de velocidad se midieron con tarjetas overclockeadas y un prompt concreto; la propia model card advierte de que la velocidad de escritura depende del texto.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion medido para esta variante.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero las condiciones del modelo base Qwen4-35B-A3B deben verificarse por separado.
- El repositorio tiene 958 descargas y 2 likes, con ultima actualizacion el 2026-12-27: es una cuantizacion reciente y con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alex-CT/Qwen4-35B-A3B-Pascal-IQ4_XS-dv64k-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork requerido de llama.cpp: https://github.com/AlexSkellington/llama.cpp-pascal

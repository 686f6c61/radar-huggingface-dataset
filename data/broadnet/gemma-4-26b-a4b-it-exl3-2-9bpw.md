# Broadnet/gemma-4-26B-A4B-it-exl3-2.9bpw

## Resumen

`Broadnet/gemma-4-26B-A4B-it-exl3-2.9bpw` es una cuantizacion EXL3 de 2,9 bits por peso del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, publicada por el usuario Broadnet. Se trata de un modelo de mezcla de expertos (MoE) con capacidad de vision (pipeline `image-text-to-text`), disenado para ejecutarse en GPU de consumo con un peso total de 11,45 GiB, unos 4,5 GiB menos que una cuantizacion AWQ de 4 bits del mismo modelo.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE multimodal de 26.000 millones de parametros totales (con 4.000 millones activos, segun la nomenclatura A4B) en una unica RTX 3090 manteniendo, segun el autor, un rendimiento igual o superior al de la version AWQ de 4 bits en pruebas de codigo, matematicas, JSON estricto, documentos largos, juicio ciego y traduccion. La cuantizacion emplea 6 bits para la capa de salida y la torre de vision, y 16 bits para los embeddings, con calibracion sobre 500 filas de 2.048 tokens en 100 idiomas.

El modelo se distribuye bajo licencia Apache 2.0 y requiere ExLlamaV3 1.7.5 o superior, o TabbyAPI para exponer un servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), base `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26.000 millones (segun nomenclatura del modelo base); 6.118.073.806 parametros en los pesos del Hub |
| Parametros activos | 4.000 millones (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | Hasta 131.072 tokens de cache configurados en TabbyAPI (`cache_size: 131072`); `max_seq_len` de ejemplo 65.536 |
| Tipos de cuantizacion | EXL3 2,9 bits por peso de media; capa de salida y torre de vision a 6 bits; embeddings en 16 bits |
| Idiomas soportados | Calibrado con texto en 100 idiomas; traduccion evaluada a 12 idiomas y dialectos; lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (EXL3), compatible con ExLlamaV3 y TabbyAPI |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de Google con 26.000 millones de parametros totales y 4.000 millones activos, capaz de procesar texto e imagenes. Esta version concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento EXL3 a 2,9 bits por peso de media, manteniendo la capa de salida y la torre de vision a 6 bits y los embeddings en 16 bits para preservar calidad en las partes mas sensibles.

La calibracion se realizo sobre 500 filas de 2.048 tokens con una mezcla de chat, codigo, razonamiento, llamadas a herramientas, documentos largos, paginas web y texto en 100 idiomas. Se conservan sin cambios el tokenizador y la plantilla de chat de Google. La version 2 (30 de diciembre de 2026) recalibro con mas filas al mismo tamano y velocidad, mejorando la copia exacta de marcas inusuales como `⟦#12⟧` alrededor de citas. No se dispone de informacion sobre el proceso de entrenamiento original (tokens, RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multimodal (texto e imagen).
- Generacion de codigo: 561 de 582 problemas de programacion resueltos en las pruebas del autor.
- Matematicas de nivel escolar: 240 de 250 problemas resueltos.
- Salida en JSON estricto con esquema: 240 de 240 instrucciones cumplidas.
- Razonamiento sobre documentos largos: 234 de 280 preguntas sobre documentos de 20.000 y 49.000 tokens.
- Traduccion a 12 idiomas y dialectos (COMET-22 de 82,87 sobre 2.400 pasajes).
- Soporte de tool calling / function calling (`tool_format: auto` en TabbyAPI).
- Modo de razonamiento (`reasoning: true` en TabbyAPI).
- Capacidad de vision activada (`vision: true`).
- Multi-turno conversacional con contexto largo (hasta 131.072 tokens de cache).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 131.072 tokens, lo que permite mantener el historial completo de una sesion larga y consultar documentacion adjunta sin truncar.
- Generacion de codigo en produccion: con 561 de 582 problemas resueltos y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion automatica de errores.
- Extraccion estructurada de datos: la tasa de 240 de 240 en JSON estricto con esquema lo hace adecuado para convertir documentos o imagenes en registros estructurados para bases de datos.
- Analisis de documentos largos: con 234 de 280 aciertos en documentos de 20.000 y 49.000 tokens, sirve para resumen y preguntas sobre contratos, informes o expedientes extensos.
- Traduccion multilingue: con COMET-22 de 82,87 en 12 idiomas y dialectos, es util para localizacion de contenido o atencion multilingue en soporte.
- Procesamiento de imagenes con texto asociado: al ser `image-text-to-text`, permite describir imagenes, extraer texto de capturas o responder preguntas sobre graficos en un flujo conversacional.
- Asistentes con razonamiento multi-paso: el modo `reasoning` y el tool calling permiten construir agentes que planifican y ejecutan acciones encadenadas.

## Benchmarks y rendimiento

Resultados publicados por el autor en una RTX 3090, con el muestreo recomendado por Google (temperatura 1.0, top_p 0.95, top_k 64):

| Prueba | Este archivo (11,45 GiB) | AWQ 4 bits (16,01 GiB) |
|---|---:|---:|
| Problemas de codigo resueltos (de 582) | 561 | 560 |
| Matematicas escolares (de 250) | 240 | 238 |
| Instrucciones con JSON estricto (de 240) | 240 | 240 |
| Preguntas sobre documentos de 20.000 y 49.000 tokens (de 280) | 234 | 205 |
| Respuestas juzgadas a ciegas, 72 tareas (0 a 100) | 80,0 | 78,6 |
| Traduccion a 12 idiomas y dialectos, COMET-22 (2.400 pasajes) | 82,87 | 82,59 |

Rendimiento en una RTX 3090 (350 W), 2.048 tokens de entrada y 256 de salida: 123 tokens por segundo para una peticion, 538 tokens por segundo para ocho simultaneas y 5.130 tokens por segundo leyendo el prompt. Con 131.072 tokens de cache compartida entre usuarios, el servidor ocupo 15,5 GiB de la memoria de la GPU.

## Requisitos de hardware

- VRAM para inferencia: el archivo pesa 11,45 GiB; con 131.072 tokens de cache el servidor ocupa 15,5 GiB en una RTX 3090.
- GPU recomendadas: RTX 3090 (medido por el autor); por tamano, cabe en GPUs de 16 GB o mas (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en RTX 3090 y superiores con al menos 16 GB de VRAM.
- Despliegue: ExLlamaV3 1.7.5 o superior y TabbyAPI (servidor compatible con OpenAI). No se menciona soporte para vLLM, llama.cpp ni Ollama.
- Latencia y throughput medidos: 123 tokens/s (una peticion), 538 tokens/s (ocho simultaneas), 5.130 tokens/s de lectura de prompt en RTX 3090 a 350 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (EXL3 2,9 bpw) | 26B totales / 4B activos | Hasta 131.072 tokens de cache | EXL3 safetensors | Apache 2.0 | Hugging Face (41 descargas) |
| AWQ 4 bits del mismo base | 26B totales / 4B activos | No disponible | AWQ | Apache 2.0 | Referenciado en la model card |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / 4B activos | No disponible en la informacion | Safetensors | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de terceros ni de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 2,9 bits: aunque el autor reporta rendimiento igual o superior al AWQ de 4 bits, la cuantizacion agresiva puede degradar tareas no evaluadas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Lista oficial de idiomas soportados no disponible; solo se indica calibracion en 100 idiomas y evaluacion en 12.
- Los benchmarks son autoinformados por el autor (Broadnet) y no han sido verificados por terceros.
- Requiere ExLlamaV3 1.7.5 o superior; no hay soporte documentado para otros motores de inferencia.
- El modelo tiene solo 41 descargas y 0 likes en el momento de la ficha, lo que supone poca validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base de Google.
- La fecha de creacion (diciembre de 2026) y el nombre del modelo base deben verificarse contra el repositorio oficial de Google.

## Enlaces

- Hugging Face: https://huggingface.co/Broadnet/gemma-4-26B-A4B-it-exl3-2.9bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Resultados de busqueda web sobre "Broadnet": no relacionados con el autor del modelo (sitios de telecomunicaciones y radioaficion: broadnet.me, broadnet.com, broadnet.club, broadnet.systems)

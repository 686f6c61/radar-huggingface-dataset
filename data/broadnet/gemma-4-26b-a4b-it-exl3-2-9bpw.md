# Broadnet/gemma-4-26B-A4B-it-exl3-2.9bpw

## Resumen

Gemma 4 26B-A4B IT es un modelo multimodal de tipo Mixture of Experts (MoE) desarrollado por Google, con 26.000 millones de parametros totales y 4.000 millones activos por token, capacitado para tareas de texto e imagen (pipeline image-text-to-text). La versión aquí descrita no es el modelo original, sino una cuantización de 2.9 bits por peso realizada por el usuario Broadnet mediante el formato EXL3 de ExLlamaV3, que incluye la torre de visión completa.

Esta cuantización reduce el peso total a 11,45 GiB, unos 4,5 GiB menos que un AWQ de 4 bits del mismo modelo, manteniendo un rendimiento prácticamente idéntico en las pruebas realizadas por el autor (mismos problemas de programación resueltos, mejor resultado en documentos largos y en matemáticas). Es relevante para desarrolladores e investigadores que quieran desplegar un modelo MoE multimodal de gama alta en una GPU de consumo como la RTX 3090, con soporte de tool calling, razonamiento y contexto largo.

El autor indica compatibilidad con ExLlamaV3 1.7.5 o superior y con TabbyAPI (servidor compatible con la API de OpenAI), y conserva el tokenizador y la plantilla de chat originales de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (datos de arquitectura interna no detallados en la model card) |
| Parametros totales | 26B (modelo base); según metadatos del Hub, el checkpoint cuantizado contiene 6.118.073.806 parametros |
| Parametros activos | 4B (denominación A4B) |
| Longitud de contexto | 131.072 tokens de cache configurados en el ejemplo de TabbyAPI; longitud máxima del modelo base no disponible |
| Tipos de cuantizacion | EXL3 a 2.9 bits por peso promedio (capa de salida y torre de visión a 6 bits; embeddings en 16 bits) |
| Idiomas soportados | No detallado explícitamente; la calibración incluye texto en 100 idiomas y pruebas de traducción a 12 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (EXL3) |

## Arquitectura y entrenamiento

El modelo base, Google Gemma 4 26B-A4B IT, es un Mixture of Experts de 26.000 millones de parametros totales con 4.000 millones activos por token, entrenado para instrucciones (IT) y con capacidades multimodales (texto e imagen). La model card del modelo cuantizado no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se empleó RLHF o DPO; esa información debe consultarse en la ficha oficial de `google/gemma-4-26B-A4B-it`.

La innovación técnica de esta ficha reside en la cuantización: EXL3 a 2.9 bits por peso promedio, con la capa de salida y la torre de visión a 6 bits y los embeddings en 16 bits. La calibración se hizo con 250 filas de 2.048 tokens procedentes de chat, código, razonamiento, llamadas a herramientas, documentos largos y texto en 100 idiomas. Se mantienen sin cambios el tokenizador y la plantilla de chat de Google. Google recomienda para Gemma 4 temperatura 1.0, top_p 0.95 y top_k 64.

## Capacidades

- Generacion de texto conversacional y de instrucciones (modelo IT).
- Razonamiento de varios pasos (el ejemplo de TabbyAPI habilita `reasoning: true`).
- Generacion y resolucion de problemas de codigo: 560 de 582 problemas resueltos en las pruebas del autor.
- Matematicas de nivel escolar: 241 de 250 problemas resueltos.
- Salida estricta en JSON cuando se envia un esquema en la peticion (240 de 240 casos).
- Comprension de documentos largos: 12 de 12 preguntas correctas sobre documentos de 49.000 tokens.
- Tool calling / function calling (`tool_format: auto` en TabbyAPI).
- Traduccion a 12 idiomas y dialectos (COMET-22 de 82,67 sobre 2.400 pasajes).
- Vision: procesamiento de imagen y texto (pipeline image-text-to-text, torre de visión incluida en la cuantización).
- Multilingue: calibracion y evaluacion sobre texto en 100 idiomas.

## Casos de uso

- Atencion al cliente automatizada: con 131.072 tokens de cache configurados y plantilla de chat oficial, el modelo puede mantener conversaciones multi-turno extensas sin perder contexto, desplegado en TabbyAPI como servidor compatible con OpenAI.
- Generacion de codigo asistida: el modelo resuelve 560 de 582 problemas de programacion en las pruebas del autor; puede integrarse en IDE o pipelines de CI mediante la API compatible con OpenAI de TabbyAPI.
- Extraccion de datos estructurados: con salida JSON estricta y soporte de esquemas, es adecuado para convertir texto libre en registros validados (el modelo acierta 240 de 240 instrucciones JSON en las pruebas).
- Analisis de documentos extensos: responde correctamente 12 de 12 preguntas sobre documentos de 49.000 tokens, útil para revision de contratos, informes o documentacion tecnica.
- Traduccion multilingue: evaluado en 12 idiomas y dialectos con COMET-22 de 82,67, sobre 2.400 pasajes; aplicable a localizacion de contenido en produccion.
- Asistentes multimodales: al incluir la torre de visión a 6 bits, puede procesar imagenes y texto (por ejemplo, leer capturas o documentos escaneados y responder preguntas sobre ellos).
- Razonamiento matematico y tutoría: 241 de 250 problemas escolares resueltos, adecuado para plataformas educativas.
- Agentes con llamadas a herramientas: el soporte de tool calling y de razonamiento de varios pasos permite construir agentes que consultan APIs o ejecutan acciones encadenadas.

## Benchmarks y rendimiento

Pruebas realizadas por el autor de la cuantización sobre RTX 3090, con el muestreo recomendado por Google para Gemma 4, comparando este archivo con un AWQ de 4 bits del mismo modelo:

| Prueba | Este archivo (11,45 GiB) | AWQ 4 bits (16,01 GiB) |
|---|---:|---:|
| Problemas de codigo resueltos, de 582 | 560 | 560 |
| Matematicas escolares, de 250 | 241 | 238 |
| Instrucciones con JSON estricto, de 240 | 240 | 240 |
| Preguntas sobre documentos de 49.000 tokens, de 12 | 12 | 9 |
| Respuestas juzgadas a ciegas, 72 tareas, 0 a 100 | 78,0 | 78,5 |
| Traduccion a 12 idiomas y dialectos, COMET-22, 2.400 pasajes | 82,67 | 82,59 |

En la prueba de documentos largos, repetida seis veces, las 72 respuestas terminaron por si solas y 63 fueron correctas.

Throughput medido en una RTX 3090 (350 W), con 2.048 tokens de entrada y 256 de salida: 123 tokens por segundo con una peticion, 538 tokens por segundo con ocho peticiones simultaneas y 5.130 tokens por segundo de lectura de prompt.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 11,45 GiB. Con 131.072 tokens de cache compartida entre usuarios, el servidor ocupó 15,5 GiB de la tarjeta.
- GPU recomendadas: RTX 3090 (las mediciones del autor se hicieron en esta tarjeta); por tamaño, debería entrar en otras GPU consumer de 24 GB como RTX 4090. GPU de datacenter (A100, H100) naturalmente compatibles, aunque no se aportan mediciones.
- Cabe en GPU consumer: sí, en tarjetas de 16 GB o mas según el tamaño de cache; con los 15,5 GiB medidos en el ejemplo, conviene una GPU de 24 GB para margen.
- Opciones de despliegue: ExLlamaV3 (1.7.5 o superior) y TabbyAPI (servidor compatible con OpenAI). No se menciona soporte para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 123 tokens/s con una peticion, 538 tokens/s con ocho peticiones y 5.130 tokens/s de lectura de prompt en RTX 3090 a 350 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Broadnet gemma-4-26B-A4B-it-exl3-2.9bpw | 26B totales / 4B activos | 131.072 tokens de cache configurados | 78,0 en juicio ciego (72 tareas); 11,45 GiB | Apache 2.0 | Hugging Face (0 descargas) |
| Gemma 4 26B-A4B IT AWQ 4 bits | 26B totales / 4B activos | No disponible en la informacion | 78,5 en juicio ciego; 16,01 GiB | Apache 2.0 | No disponible en la informacion |
| google/gemma-4-26B-A4B-it (modelo base) | 26B totales / 4B activos | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 2.9 bits puede introducir degradaciones no capturadas por las pruebas del autor; los resultados son mediciones propias en una unica tarjeta (RTX 3090), no un benchmark oficial.
- La model card no detalla sesgos conocidos, composicion del dataset ni riesgos de alucinacion; deben consultarse en la ficha del modelo base de Google.
- No se especifica la longitud máxima de contexto real del modelo base, solo el valor de cache usado en el ejemplo de TabbyAPI (131.072 tokens).
- La model card no detalla la lista exacta de idiomas soportados; solo menciona calibracion en 100 idiomas y pruebas en 12.
- La compatibilidad de software esta limitada a ExLlamaV3 y TabbyAPI según el autor; no se documenta soporte para otros motores.
- Licencia Apache 2.0, segun el autor la misma que la publicacion de Google; conviene verificar los terminos del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, lo que indica una cuantizacion recien publicada y sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Broadnet/gemma-4-26B-A4B-it-exl3-2.9bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it

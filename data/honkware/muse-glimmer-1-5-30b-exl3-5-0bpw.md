# Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-5.0bpw es una cuantizacion en formato EXL3 de 5,0 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario Honkware. El modelo base lo desarrolla meta-models y esta orientado a tareas de imagen-texto-a-texto (vision y lenguaje), con una arquitectura densa de 52 capas y una torre de vision cuantizada a 6 bits. El repositorio ocupa aproximadamente 20,2 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30.000 millones de parametros con capacidades de vision en hardware de consumo de gama alta, gracias a la compresion a 5,0 bpw mediante ExLlamaV3. El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base, y esta pensado para despliegue local con TabbyAPI, text-generation-webui o la API Python de ExLlamaV3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, con torre de vision |
| Parametros totales | 30B (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 5,0 bpw (cabezas a 6 bits, torre de vision a 6 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B emplea una arquitectura transformer densa de 52 capas con una torre de vision integrada, lo que habilita el pipeline image-text-to-text. La cuantizacion EXL3 reduce los pesos a 5,0 bits por peso con cabezas de atencion a 6 bits y la torre de vision a 6 bits, usando un codebook `mul1` y 128 filas de calibracion sobre una mezcla de datos que incluye c4, codigo, multilingue, tecnico, tiny y wiki, con 2048 columnas de calibracion y modo paralelo activado.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas del modelo base mas alla de la propia cuantizacion EXL3.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto (pipeline image-text-to-text).
- Comprension de imagenes mediante la torre de vision integrada.
- Generacion de codigo y matematicas: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Asistente visual local: el modelo puede describir imagenes, responder preguntas sobre capturas de pantalla o fotografias y mantener conversaciones multimodales en un entorno local sin enviar datos a la nube, gracias a su pipeline image-text-to-text.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, recibos o formularios escaneados combinando la torre de vision con la generacion de texto.
- Atencion al cliente con soporte visual: gestion de conversaciones donde el usuario adjunta imagenes (productos defectuosos, errores de pantalla) y el modelo responde con contexto visual.
- Generacion de descripciones y alt-text: produccion automatica de texto alternativo para imagenes en pipelines de accesibilidad o catalogos de producto.
- Prototipado de agentes multimodales: integracion mediante la API Python de ExLlamaV3 o TabbyAPI (compatible con OpenAI) en pipelines propios de investigacion.
- Evaluacion de modelos en local: uso como banco de pruebas para comparar el rendimiento de cuantizaciones EXL3 a 5,0 bpw frente a otras precisiones de la misma coleccion (2,5 a 6,0 bpw).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,2 GB de pesos, mas overhead de contexto y cache KV; se recomienda al menos 24 GB de VRAM para margen operativo.
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) para uso en consumer; A100 40/80 GB, H100 o L40S para servidor.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con 24 GB, aunque el margen es ajustado y dependera de la longitud de contexto.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), API Python directa de ExLlamaV3. No es compatible con llama.cpp, Ollama ni TGI, que no soportan el formato EXL3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-5.0bpw | 30B | no disponible | EXL3 5,0 bpw | Apache 2.0 | Cuantizacion de Honkware, ~20,2 GB |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | safetensors | Apache 2.0 | Modelo original de meta-models |
| Muse-Glimmer-1.5-30B-exl3-4.0bpw | 30B | no disponible | EXL3 4,0 bpw | Apache 2.0 | Variante en cola, ~16 GB |
| Muse-Glimmer-1.5-30B-exl3-6.0bpw | 30B | no disponible | EXL3 6,0 bpw | Apache 2.0 | Variante en cola, ~24 GB |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; se remite al repositorio del modelo base para la documentacion de seguridad.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, heredada del modelo base; la cuantizacion no anade restricciones adicionales.
- Caveat importante: el formato EXL3 solo es compatible con ExLlamaV3 y sus loaders (TabbyAPI, text-generation-webui); no funciona con llama.cpp, Ollama ni TGI. La cuantizacion a 5,0 bpw puede degradar ligeramente la calidad respecto al modelo base en tareas sensibles, aunque no se han publicado mediciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant

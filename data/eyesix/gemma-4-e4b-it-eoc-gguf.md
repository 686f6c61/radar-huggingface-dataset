# Eyesix/gemma-4-E4B-it-eoc-GGUF

## Resumen
`gemma-4-E4B-it-eoc-GGUF` es una cuantización GGUF publicada por Eyesix a partir del modelo instructivo `google/gemma-4-E4B-it` de Google. El objetivo de la serie EoC ("EoC") es reducir el peso en memoria de modelos abiertos con capacidad práctica para que funcionen en hardware de consumo cotidiano, como un equipo con 16 GB de memoria unificada, sin sacrificar las tareas del día a día. El repositorio contiene un único archivo `gemma-4-E4B-it-eoc.gguf` de 3,40 GB (3.401,5 MB), lo que indica una compresión notable respecto a los aproximadamente 7.463 millones de parámetros que reflejan los metadatos del Hub para el modelo base. La ficha del modelo declara `library_name: gguf`, `pipeline_tag: text-generation` y licencia Apache-2.0, y está pensada para su uso con llama.cpp y Ollama. Su relevancia actual reside en que facilita ejecutar un modelo familiar de 7,46B nominales en portátiles y equipos sin GPU dedicada de gran VRAM, con un coste de descarga de 3,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-4-E4B-it`); detalles de capas y atención no disponibles |
| Parametros totales | 7.463.013.674 (según metadatos del Hub para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado en un único archivo de 3,40 GB (3.401,5 MB); nivel exacto de cuantización no especificado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (metadatos del repo); el autor indica que deriva de `google/gemma-4-E4B-it` y se redistribuye bajo la licencia original de Gemma 4 |
| Formato de pesos | GGUF (`library_name: gguf`) |

## Arquitectura y entrenamiento
El artefacto es una conversión a GGUF del modelo instructivo `google/gemma-4-E4B-it`, con 7.463.013.674 parámetros según los metadatos del Hub. La model card no describe la arquitectura interna del modelo base ni el proceso de cuantización aplicado, más allá de indicar que se trata de un build compacto de la serie EoC orientado a reducir la huella de memoria. No se proporcionan datos sobre corpus de entrenamiento, número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas específicas del modelo base. Tampoco se detalla si el proceso de compresión emplea cuantización de precisión mixta, poda o una combinación de ambas; el único dato verificable es el tamaño final del archivo (3,40 GB) frente a los parámetros del modelo base.

## Capacidades
- Generación de texto conversacional: la model card lo etiqueta como `conversational` y con pipeline `text-generation`.
- Uso en formato instructivo (`-it` en el nombre del modelo base), orientado a seguir instrucciones del usuario.
- Ejecución mediante llama.cpp (`llama-cli`) y Ollama (`ollama run hf.co/Eyesix/gemma-4-E4B-it-eoc-GGUF`).
- Compatible con endpoints del Hub (`endpoints_compatible` en los tags).
- Capacidades de razonamiento, código, matemáticas, visión, audio, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (el modelo no declara idiomas).
- Modos especiales (thinking mode, etiquetas think, visión): no disponibles.

## Casos de uso
- Asistente conversacional local en portátiles: con un archivo de 3,40 GB y ejecución vía Ollama o llama.cpp, el modelo puede cargarse en equipos de 16 GB de memoria unificada para responder consultas y mantener conversaciones multi-turno sin depender de la nube.
- Prototipado de aplicaciones de texto en local: desarrolladores que quieren integrar un modelo familiar de ~7,46B en scripts y pruebas de concepto pueden usar `llama-cli -m gemma-4-E4B-it-eoc.gguf -ngl 99 -fa on` para iterar rápidamente sin costes de API.
- Demo de chat en estaciones de trabajo sin GPU: al ser un GGUF compacto, permite servir respuestas de texto en CPU o con offload parcial, útil para demos internas y presentaciones.
- Generación de borradores y resúmenes de texto: tareas de redacción asistida de baja latencia donde la reducción de memoria es prioritaria frente al máximo rendimiento por token.
- Evaluación comparativa de cuantizaciones: investigadores interesados en medir el impacto de la compresión EoC frente al modelo base `google/gemma-4-E4B-it` pueden usar este build como punto de partida junto con la versión `-min-GGUF`.
- Inferencia embebida en herramientas de escritorio: integración en clientes de línea de comandos o aplicaciones de escritorio mediante llama.cpp, aprovechando el único archivo GGUF y el soporte de `-ngl 99 -fa on` para aceleración por GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Tamaño del archivo de pesos: 3,40 GB, por lo que la memoria necesaria para los pesos parte de esa cifra más el overhead de la ventana de contexto (no especificada).
- Objetivo declarado por el autor: sistemas con 16 GB de memoria unificada.
- GPU dedicadas recomendadas: no disponibles (no se documentan modelos probados). El uso de `-ngl 99` y `-fa on` sugiere que puede volcarse la totalidad de las capas a GPU y activar attention flash cuando la memoria lo permita.
- GPU de consumo: no hay datos concretos sobre RTX 4090, RTX 30xx/40xx u otras; la ausencia de VRAM exacta impide confirmarlo, aunque los 3,40 GB de pesos son compatibles con tarjetas de gama media-alta.
- Opciones de despliegue documentadas: llama.cpp (CLI con `-m gemma-4-E4B-it-eoc.gguf -ngl 99 -fa on -p "Hello!"`) y Ollama (`ollama run hf.co/Eyesix/gemma-4-E4B-it-eoc-GGUF`). Otras opciones como vLLM o TGI no están documentadas para este artefacto GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Eyesix/gemma-4-E4B-it-eoc-GGUF` | 7.463.013.674 (base) | no disponible | GGUF, llama.cpp, Ollama | Apache-2.0 en metadatos; licencia original Gemma 4 según el autor | 0 descargas, 0 likes; ficha creada en diciembre de 2026 |
| `google/gemma-4-E4B-it` | 7.463.013.674 según la ficha | no disponible | Safetensors / pesos originales | Gemma 4 License | Modelo oficial de Google, disponible en el Hub |
| `Eyesix/gemma-4-E4B-it-eoc-min-GGUF` | Deriva del mismo base | no disponible | GGUF de menor huella | Apache-2.0 en metadatos; licencia original Gemma 4 según el autor | Repositorio hermano del mismo autor |
| `gemma-4-E4B-it-eoc-min-GGUF` (variante mínima) | no disponible | no disponible | GGUF | no disponible | No disponible |

## Limitaciones y advertencias
- La cuantización GGUF de 3,40 GB implica pérdida potencial de precisión frente al modelo base; no se aportan mediciones que cuantifiquen ese impacto.
- El repositorio tiene 0 descargas y 0 likes, y las fechas de creación y actualización son del 2026-12-28, por lo que no existe validación comunitaria documentada.
- La licencia presenta ambigüedad: los metadatos del repo indican Apache-2.0, pero el autor especifica que deriva de `google/gemma-4-E4B-it` y se redistribuye bajo la licencia original Gemma 4. Conviene revisar las condiciones de uso comercial de la licencia Gemma 4 antes de desplegarlo en producción.
- La model card no documenta idiomas soportados, longitud de contexto, riesgos de sesgo ni probabilidad de alucinación.
- Al tratarse de un derivado no oficial, no hay garantías de mantenimiento ni de correspondencia exacta con la model card de Google; el nombre del autor (Eyesix) no está avalado por Google.
- No se especifica el tipo exacto de cuantización, lo que dificulta predecir degradación de calidad o compatibilidad con versiones concretas de llama.cpp.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Eyesix/gemma-4-E4B-it-eoc-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio hermano (versión mínima): https://huggingface.co/Eyesix/gemma-4-E4B-it-eoc-min-GGUF
- Licencia original Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

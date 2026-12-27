# litert-community/MiniCPM5-2B

## Resumen

MiniCPM5-2B es un modelo de lenguaje de 2.000 millones de parametros desarrollado originalmente por OpenBMB, orientado a generacion de texto en ingles y chino. Esta ficha corresponde a la variante publicada por la comunidad litert-community, que distribuye una version cuantizada del modelo convertida al formato LiteRT-LM (antes TensorFlow Lite) para inferencia completamente en dispositivo.

El modelo resuelve el problema de ejecutar un modelo conversacional con capacidad de razonamiento en hardware movil y de borde (smartphones Android e iOS, CPUs y GPUs de portatiles) sin depender de la nube. La relevancia actual radica en que el repositorio ofrece cinco artefactos con cuantizacion int8 dinamica e int4 (incluida una variante calibrada con GPTQ) a partir del modelo base `openbmb/MiniCPM5-2B`, con tamanos de entre 1,55 GB y 2,56 GB, lo que permite despliegues privados y sin conectividad.

La arquitectura del modelo base no se detalla en la informacion disponible; la model card de esta variante se centra en los procesos de conversion, cuantizacion y compatibilidad de runtime LiteRT-LM. La licencia es Apache 2.0, que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM5; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 2.000 millones (indicado por el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los grafos de las variantes `_v0200` se exportan con longitudes de prefill de 1.024 y 128 tokens) |
| Tipos de cuantizacion | int8 dinamica canal a canal (`dynamic_wi8_afp32`) e int4 blockwise-32 con OCTAV y GPTQ; embedding en int8 en ambas variantes |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, antes TensorFlow Lite) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base MiniCPM5-2B ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card de esta variante documenta unicamente el proceso de conversion y optimizacion para LiteRT-LM.

Las innovaciones tecnicas destacables documentadas son de inferencia y cuantizacion. La variante int4 emplea cuantizacion blockwise-32 sobre las capas lineales con OCTAV y embedding en int8, y la variante GPTQ ajusta esos pesos int4 mediante GPTQ sobre prompts y las respuestas del propio modelo base en lugar de redondearlos uno a uno. Los grafos de las versiones `_v0200` fusionan query, key y value en una sola operacion, aplican la rotary embedding en un composite de LiteRT y combinan las proyecciones gate y up del MLP en una operacion seguida de un segundo composite. Ademas, existe un canal de pensamiento ("thought channel") controlado mediante `ThinkingConfig` en LiteRT-LM 0.16 o superior.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Modo de razonamiento (thinking) con canal de pensamiento controlable mediante `ThinkingConfig`; con thinking activado la variante GPTQ cierra el razonamiento y responde correctamente con mas frecuencia en GSM8K segun el autor.
- Razonamiento matematico basico: se reportan evaluaciones en GSM8K con thinking activado y desactivado.
- Ejecucion en dispositivo en CPU y GPU de smartphones Android (Galaxy S26, Pixel 11 Pro), iPhone 18 Pro, GPU de Mac y CPU de Linux.
- Inferencia local sin conexion a la nube.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en aplicaciones moviles sin conexion: el modelo cabe en 1,55 GB en int4 y funciona en la GPU o CPU de un smartphone, lo que permite un asistente de texto privado que no envia datos a la nube.
- Razonamiento matematico en dispositivo: el canal de pensamiento y las pruebas en GSM8K lo hacen adecuado para resolver problemas aritmeticos basicos en apps educativas o de finanzas personales locales.
- Procesamiento de texto en apps de traduccion o composicion entre chino e ingles: el modelo cubre ambos idiomas y puede generar borradores o reescrituras localmente.
- Automatizacion de tareas en Linux o portatiles con CPU: las variantes int8 e int4 se ejecutaron en CPU de Linux con LiteRT-LM 0.19 a 0.21, por lo que pueden usarse para tareas batch de resumen o clasificacion sin GPU.
- Resumen y generacion de texto en entornos de borde con restricciones de memoria: la comparativa del autor indica que `MiniCPM5-2B_int4_v0200.litertlm` reduce el pico de memoria frente a la version anterior en iPhone y CPU de Linux.
- Prototipado de aplicaciones Litert-LM en Android: el repositorio documenta la compatibilidad exacta entre versiones de runtime (0.16 a 0.21) y cada archivo, lo que facilita integrar el modelo en apps edge-ai con requisitos de version controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. La model card menciona evaluaciones en GSM8K (con thinking activado y desactivado) que comparan `MiniCPM5-2B_int4_gptq_v0200.litertlm` con `MiniCPM5-2B_int4_v0200.litertlm`, pero las cifras numericas quedan truncadas en el texto proporcionado. Tampoco se aportan valores de MMLU, HumanEval ni otros.

## Requisitos de hardware

- VRAM/memoria de almacenamiento: 1,55 GB para las variantes int4 (`MiniCPM5-2B_int4.litertlm`, `_v0200` y `_gptq_v0200`) y entre 2,55 y 2,56 GB para las variantes int8.
- Smartphones probados por el autor: GPU y CPU de Galaxy S26 (Snapdragon) y Pixel 11 Pro con LiteRT-LM 0.20.2 y 0.21.0; GPU de iPhone 18 Pro con 0.20.1 (int4 `_v0200`) e iPhone 17 Pro con 0.20.1 (int4 sin sufijo).
- Portatiles y escritorios: GPU de Mac con LiteRT-LM 0.19.0, 0.20.1 y 0.21.0; CPU de Linux con 0.19.0 a 0.21.0.
- No se reportan pruebas en GPU de Windows o Linux PC para las variantes `_v0200`.
- Opciones de despliegue: exclusivamente LiteRT-LM (no se documenta ejecucion con vLLM, llama.cpp, Ollama ni TGI).
- Compatibilidad minimas: `MiniCPM5-2B_int4.litertlm` y el primer int8 requieren 0.18.0 y 0.16 respectivamente (el int8 usa el tipo de modelo minicpm5); las tres variantes `_v0200` declaran LiteRT-LM 0.19.0 como minimo.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que en GPU de Mac, Galaxy S26, Pixel 11 Pro e iPhone 18 Pro la variante int4 `_v0200` lee un prompt de 1.024 tokens mas rapido y responde mas rapido que la int4 original, y que la GPTQ responde mas rapido que la `_v0200` en GPU de Mac, Pixel 11 Pro y Galaxy S26 (en este ultimo, solo ligeramente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B (litert-community) | 2.000 M | No disponible | Apache 2.0 | LiteRT-LM (.litertlm) | Cuantizado para movil y borde; en y zh |
| openbmb/MiniCPM5-2B | 2.000 M | No disponible | Apache 2.0 | No disponible | Modelo base del que deriva esta variante; contexto y resto de especificaciones no disponibles |
| Alternativas de ~2B en dispositivo | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos; al ser un modelo base de OpenBMB restringido a ingles y chino, no hay garantia de comportamiento neutral ni de calidad fuera de esos idiomas.
- Alucinacion: no se aportan evaluaciones de tasas de alucinacion; como cualquier modelo generativo de 2B, puede producir afirmaciones incorrectas, especialmente con thinking desactivado.
- Limitaciones de idioma: solo ingles y chino; el castellano no esta soportado oficialmente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base `openbmb/MiniCPM5-2B`.
- Dependencia de runtime: el formato `.litertlm` exige versiones concretas de LiteRT-LM (0.16 a 0.21 segun archivo); versiones de runtime incorrectas pueden impedir crear la conversacion con el modelo.
- Cobertura verificada limitada: las comprobaciones mencionadas en la model card son correctas basicas (capital de Francia) y GSM8K; no hay evaluaciones exhaustivas de calidad.
- Datos incompletos: el repositorio ocupa 23,9 GB aunque cada archivo individual pesa entre 1,55 y 2,56 GB; las metricas de rendimiento detalladas y la especificacion del modelo base no estan disponibles.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/litert-community/MiniCPM5-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- LiteRT-LM (documentacion): https://ai.google.dev/edge/litert-lm
- LiteRT-LM modelos minicpm5 (conversion): https://github.com/google-ai-edge/LiteRT-LM/blob/main/models/minicpm5/README.md
- LiteRT-LM repositorio: https://github.com/google-ai-edge/LiteRT-LM/tree/4a363c07/models/minicpm5
- Variante LiteRT de terceros: mlboydaisuke/MiniCPM5-2B-LiteRT
- Paper referenciado en los tags: arXiv:2506.07900

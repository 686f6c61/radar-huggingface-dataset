# Animateus/gemma-4-E2B-pt-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-pt-en-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus. Su particularidad no es la cuantizacion en si (Q6_K con importance matrix, generada con llama.cpp build b11115), sino que el vocabulario original de 262.144 tokens se ha recortado a 89.669 entradas, conservando solo los tokens relevantes para portugues y ingles americano. El resultado es un fichero de 2,35 GB frente a los 3,85 GB de la version completa, con una reduccion de memoria pico de 376 MB a 259 MB en las pruebas del autor.

El modelo esta pensado para un caso de uso muy concreto: la generacion de sugerencias de texto en dispositivo (on-device) dentro de la aplicacion TypeSeer. Alrededor de la mitad de los parametros de Gemma 4 E2B son tablas de embeddings con una fila por token, de modo que recortar el vocabulario es la palanca mas eficiente para reducir huella de memoria y latencia en CPU. El autor reporta que en portugues el recorte incluso mejora ligeramente la calidad (1,57 a 1,61 caracteres ahorrados por posicion; 40,3% a 41,0% de acierto en la primera palabra), mientras que en ingles practicamente no cambia.

Se trata de un checkpoint base, no ajustado por instrucciones, por lo que debe usarse con texto crudo para continuacion, no con formato de chat. La licencia declarada es Apache 2.0, aunque Google mantiene restricciones de uso adicionales sobre la familia Gemma que no quedan anuladas por esa etiqueta. El modelo no incluye los codificadores de vision ni de audio del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B), checkpoint base; pesos convertidos a GGUF |
| Parametros totales | 2.837.152.547 (2,84 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (unico fichero publicado) |
| Idiomas soportados | Portugues e ingles americano (vocabulario recortado para ellos); otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, con Terminos de Uso, Politica de Uso Prohibido y Declaracion de Uso Previsto de Gemma aplicables |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 89.669 tokens (frente a 262.144 del original) |
| Tamano del fichero | 2,35 GB |
| SHA-256 | c92d0039d7955c3c71f566d71f07d8b43dd73a53843ce28e1781a4a35722953e |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un transformer de aproximadamente 2,84 mil millones de parametros del que la model card no detalla la composicion exacta de capas, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Lo que si se documenta es una caracteristica estructural relevante: cerca de la mitad de los parametros del modelo son tablas de embeddings con una fila por token (`token_embd` y `per_layer_token_embd`), lo que explica que el recorte de vocabulario tenga un impacto tan grande en el tamano del fichero.

El proceso de construccion fue el siguiente: conversion del checkpoint original a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorte del vocabulario con scripts propios de TypeSeer y cuantizacion a Q6_K usando la misma importance matrix que la version completa de Animateus. El criterio de conservacion de tokens fue: todos los que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los necesarios para que los merges del tokenizer construyan esos tokens, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminaron las filas restantes de ambas tablas de embeddings, las entradas y merges correspondientes del tokenizer, y se renumeraron los ids de token, remapeando los ids de tokens especiales. Las capas y el resto de pesos quedan intactos.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin ajuste por instrucciones): completa frases y parrafos a partir de texto crudo.
- Sugerencia de texto predictiva en dispositivo: el caso de uso declarado, con metricas de caracteres ahorrados por posicion y acierto en la primera palabra.
- Razonamiento, codigo y matematicas: capacidades heredadas de Gemma 4 E2B, aunque no cuantificadas en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: optimizado para portugues e ingles americano; otros idiomas siguen funcionando mediante tokens mas cortos o bytes, con degradacion notable.
- Vision y audio: no incluidos (los codificadores correspondientes no forman parte de este fichero).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado y sugerencias de texto en aplicaciones de escritorio o moviles: es el proposito original del modelo. Con 2,35 GB y 259 MB de memoria pico en CPU durante 120 pulsaciones, encaja en equipos sin GPU dedicada y permite inferencia local sin enviar texto del usuario a un servidor.
- Teclados predictivos y correctores para portugues e ingles: el vocabulario recortado mantiene el 100% de coincidencia de tokens en portugues y el 97,6% en ingles respecto al modelo completo, por lo que la calidad de tokenizacion se preserva para estos dos idiomas.
- Continuacion de texto en herramientas de escritura: al ser un checkpoint base, puede usarse para completar parrafos en editores de texto o generadores de documentacion a partir de un prefijo.
- Prototipado rapido en llama.cpp: el fichero unico Q6_K se carga directamente con `llama-cli -hf`, lo que facilita pruebas locales sin infraestructura de servido.
- Aplicaciones de bajo consumo en CPU: la reduccion de 376 MB a 259 MB de memoria pico y de 0,9 s a 0,5 s de CPU en la prueba de 120 pulsaciones lo hacen adecuado para entornos con recursos limitados.
- Filtrado o generacion de texto en portugues en pipelines ligeros: para tareas donde el idioma principal sea el portugues y no se requiera un modelo ajustado por instrucciones.
- Base para fine-tuning posterior: al conservar la arquitectura y los pesos de Gemma 4 E2B, puede servir como punto de partida para ajustes especificos, aunque el vocabulario reducido limita la cobertura fuera de portugues e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones propias de la tarea de continuacion de texto de TypeSeer, comparando el modelo completo con el recortado:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pt | si | 100,0% | 91,3% | 1,57 → 1,61 | 40,3% → 41,0% |
| en | si | 97,6% | 72,0% | 2,36 → 2,37 | 56,0% → 55,8% |
| pl | no | 0,0% | 12,8% | 1,75 → 0,27 | 40,4% → 11,6% |

Mediciones de eficiencia sobre 120 pulsaciones: modelo completo 2,4 s de tiempo total, 0,9 s de CPU y 376 MB de memoria pico; modelo recortado 2,0 s, 0,5 s de CPU y 259 MB de memoria pico.

## Requisitos de hardware

- VRAM estimada: el fichero Q6_K ocupa 2,35 GB en disco; en inferencia con llama.cpp se necesita espacio para los pesos mas el contexto, aunque la model card no publica cifras de VRAM. La memoria pico medida en CPU fue de 259 MB durante la prueba de continuacion, lo que sugiere un consumo contenido.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabe en GPUs de consumo con 4 GB o mas de VRAM, aunque no se confirma con datos del autor.
- GPU de consumo: si, por tamano del fichero (2,35 GB) cabe en tarjetas como RTX 3060, RTX 4060 o superiores; no hay medicion oficial de rendimiento en GPU.
- Despliegue: llama.cpp (probado con build b11115), con comando `llama-cli -hf Animateus/gemma-4-E2B-pt-en-GGUF:Q6_K`. Compatible con endpoints segun los tags del repositorio. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 2,0 s totales y 0,5 s de CPU para 120 pulsaciones en la prueba del autor; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Tamano |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-pt-en-GGUF | 2,84 mil millones | no disponible | pt, en (vocabulario recortado) | Apache 2.0 + restricciones Gemma | GGUF Q6_K | 2,35 GB |
| Animateus/gemma-4-E2B-GGUF | 2,84 mil millones | no disponible | no disponible (vocabulario completo) | Apache 2.0 + restricciones Gemma | GGUF | 3,85 GB |
| google/gemma-4-E2B | 2,84 mil millones | no disponible | no disponible | Apache 2.0 + restricciones Gemma | safetensors (original) | no disponible |

La comparacion principal es con la version sin recortar del mismo autor: el modelo recortado reduce el tamano un 39% (3,85 a 2,35 GB) y la memoria pico un 31% (376 a 259 MB), manteniendo o mejorando ligeramente la calidad en portugues y practicamente igual en ingles, a costa de degradar idiomas no contemplados (en polaco, los caracteres ahorrados caen de 1,75 a 0,27 y el acierto en la primera palabra de 40,4% a 11,6%). No se dispone de datos para comparar con otros modelos de tamano similar fuera de la familia Gemma.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse con formato de chat; hay que alimentarlo con texto crudo para continuacion.
- Vocabulario recortado: fuera de portugues e ingles americano la calidad cae de forma acusada, como demuestran los datos en polaco (0% de coincidencia de tokens, 12,8% de misma sugerencia).
- Sin vision ni audio: los codificadores correspondientes no estan incluidos en el fichero.
- Restricciones de licencia: aunque la etiqueta es Apache 2.0, los Terminos de Uso, la Politica de Uso Prohibido y la Declaracion de Uso Previsto de Gemma siguen aplicandose a estos pesos. Es necesario revisarlos antes de uso comercial.
- No es una release oficial de Google: "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de un modelo entrenado con texto web (FineWeb y FineWeb-2 en el recorte), es previsible que herede sesgos de esos corpus.
- Sin datos de benchmarks estandar: las unicas metricas publicadas son las de la tarea de continuacion de texto de TypeSeer, no comparables con MMLU, HumanEval o GSM8K.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Repositorio creado y actualizado el mismo dia (2026-12-12), sin historial de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-pt-en-GGUF
- Version completa sin recortar: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de Uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de Uso Prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de Uso Previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement

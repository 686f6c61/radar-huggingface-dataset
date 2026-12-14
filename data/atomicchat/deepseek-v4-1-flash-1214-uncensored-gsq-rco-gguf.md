# AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF en precision mixta del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por AtomicChat. Se trata de un modelo de arquitectura MoE (mixture of experts) con 748.494.643.824 parametros totales segun los metadatos del Hub, disenado para generacion de texto conversacional y ejecutable con llama.cpp. La cuantizacion emplea las tecnicas GSQ (group-wise static quantization) y RCO (rotation-calibrated quantization) con calibracion mediante imatrix, orientadas a reducir el tamano de un modelo de gran escala manteniendo la fidelidad de distribucion de tokens.

El aspecto mas relevante de esta publicacion es que, pese al nombre "Uncensored", la propia model card advierte de que los pesos sin censura estan todavia en preparacion: los tres GGUF disponibles son identicos a las builds originales GSQ-RCO de AtomicChat y conservan el comportamiento de rechazo del modelo original. Es decir, el repositorio publica actualmente una cuantizacion del modelo base sin modificaciones de alineacion, lo que conviene tener en cuenta antes de evaluarlo.

La relevancia practica esta en que permite ejecutar un modelo MoE de casi 750.000 millones de parametros en hardware de 80 GB mediante cuantizaciones agresivas (desde 231,47 GB en IQ1_M hasta 303,70 GB en Q2_K-Fast), con metricas de fidelidad publicadas frente al modelo de referencia y soporte opcional de vision y decodificacion especulativa DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles de capas no disponibles |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa -c 8192 |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, Q2_K-Fast (precision mixta GSQ-RCO con imatrix) |
| Idiomas soportados | no disponible (la calibracion se hizo con texto multilingue) |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build), mas mmproj BF16 opcional para vision y GGUF DSpark para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con 748.494.643.824 parametros totales. La model card no detalla el numero de expertos, la dimension de las capas, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

Lo que si documenta el autor es el proceso de cuantizacion. Las builds GSQ-RCO aplican cuantizacion en precision mixta con calibracion imatrix y se evaluan frente al modelo de referencia Flash 1214 sobre 12 ventanas de 4.096 tokens de texto multilingue, midiendo top-1 agreement (coincidencia del siguiente token predicho) y mean KL (divergencia entre distribuciones de tokens). Los resultados publicados son: IQ1_M con 81,957 % de top-1 y 0,308283 de KL medio; IQ2_XXS con 85,202 % y 0,213498; y Q2_K-Fast con 89,611 % y 0,101363. Ademas se ofrecen dos artefactos opcionales: un proyector multimodal mmproj en BF16 para vision y un GGUF DSpark para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214, aunque no se detallan en la model card.
- Vision: soportada mediante el proyector multimodal opcional mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf.
- Decodificacion especulativa: soportada mediante el GGUF opcional DeepSeek-V4.1-Flash-1214-DSpark.gguf.
- Multilingue: la evaluacion de cuantizacion uso texto multilingue, pero no se lista el conjunto de idiomas soportados.
- Compatibilidad con llama.cpp y endpoints compatibles (tag endpoints_compatible).
- Comportamiento de rechazo: los pesos publicados conservan el comportamiento de rechazo del modelo original; la version sin censura aun no esta disponible.

## Casos de uso

- Despliegue local de un MoE de gran escala: con la build IQ1_M (231,47 GB) o IQ2_XXS (248,99 GB) se puede servir el modelo en un nodo de 8 GPU de 80 GB usando llama-server con -ngl 99 y flash attention, tal como documenta el autor.
- Evaluacion de tecnicas de cuantizacion: las metricas de top-1 agreement y mean KL publicadas permiten comparar el impacto de IQ1_M, IQ2_XXS y Q2_K-Fast frente al modelo de referencia en tareas de generacion de texto multilingue.
- Generacion de texto conversacional en produccion: el modelo se expone con llama-server en un endpoint local compatible con la API de OpenAI (--jinja, puerto configurable), adecuado para integrarse en aplicaciones de chat.
- Aceleracion de inferencia con decodificacion especulativa: cargando el GGUF DSpark opcional se puede reducir la latencia de generacion en escenarios de servidor con GPU de 80 GB.
- Procesamiento multimodal: con el proyector mmproj BF16 se habilita el analisis de imagenes junto con texto, util en tareas de descripcion o extraccion de informacion de documentos.
- Investigacion sobre alineacion y rechazo: al conservar el comportamiento de rechazo del modelo original, esta build sirve como linea base para comparar frente a futuras versiones sin censura del mismo modelo.
- Validacion de integridad de artefactos: el repositorio incluye SHA256SUMS para verificar los siete shards antes de desplegar, un paso util en pipelines de aprovisionamiento automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son las de fidelidad de cuantizacion frente al modelo de referencia:

| Build | Tamano (7 shards) | Top-1 agreement | Mean KL |
|---|---:|---:|---:|
| IQ1_M | 231,47 GB | 81,957 % | 0,308283 |
| IQ2_XXS | 248,99 GB | 85,202 % | 0,213498 |
| Q2_K-Fast | 303,70 GB | 89,611 % | 0,101363 |

Las mediciones se realizaron sobre 12 ventanas de 4.096 tokens de texto multilingue y cubren unicamente las builds originales.

## Requisitos de hardware

- VRAM estimada: aproximadamente 232 GB para IQ1_M, 249 GB para IQ2_XXS y 304 GB para Q2_K-Fast, mas el espacio de cache KV y el proyector mmproj si se usa vision.
- GPU recomendadas: el autor indica que la build original se probo en ocho GPU A100 de 80 GB (640 GB agregados). No hay datos de rendimiento en otras GPU.
- GPU de consumo: no cabe en ninguna GPU consumer; el modelo requiere un nodo multi-GPU de centro de datos.
- Opciones de despliegue: llama.cpp (llama-server), con los siete shards en la misma carpeta y apuntando al primer shard; flags de ejemplo -ngl 99 -fa on -c 8192 -np 1 --jinja.
- Latencia y throughput: no disponibles. La model card senala que el soporte de Strata y los requisitos de memoria de Flash 1214 aun no estan verificados.
- Descarga: hf download con --include 'IQ2_XXS/*.gguf' 'SHA256SUMS' y verificacion con sha256sum -c.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros activos, ni contexto, ni benchmarks de tareas del modelo base). La unica referencia directa es la build original de AtomicChat (DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF), de la que estos GGUF son identicos segun la model card, y la build Flash 1017 Uncensored del mismo autor. No disponible para el resto.

## Limitaciones y advertencias

- El nombre del repositorio indica "Uncensored", pero la model card advierte de que los pesos sin censura estan en preparacion y que los GGUF publicados conservan el comportamiento de rechazo del modelo original.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de benchmarks de tareas para esta cuantizacion.
- La cuantizacion IQ1_M reduce el top-1 agreement al 81,957 % frente al modelo de referencia, con un mean KL de 0,308283; para tareas sensibles a la precision conviene usar Q2_K-Fast (89,611 % de top-1).
- Requisitos de hardware muy elevados: minimo 8 GPU de 80 GB segun las pruebas del autor; no es desplegable en GPU consumer.
- El soporte de Strata y los requisitos de memoria de Flash 1214 no estan verificados segun la propia model card.
- No se especifican los idiomas soportados ni la longitud de contexto oficial del modelo.
- Licencia MIT: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214.
- Las metricas de fidelidad publicadas cubren solo las builds originales, no las versiones sin censura en preparacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build original GSQ-RCO: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Build Flash 1017 Uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Metricas de cuantizacion: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/ba936ab8c9ed1702ff31a9425c25d002c1fb5de1/metrics.json
- Layouts RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-flash-locally
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq

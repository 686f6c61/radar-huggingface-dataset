# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_gptq-int8-gs64-asym

## Resumen

Esta ficha describe una cuantización INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-DPO, publicada por el usuario fbaldassarri. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos del checkpoint original de Ai2 (Allen Institute for AI) para reducir su huella de memoria mediante cuantización de solo pesos (weight-only quantization, WoQ) con el algoritmo GPTQ implementado en Intel AutoRound v0.16.1. El modelo base pertenece a la familia Tulu 3, el ajuste fino de instrucciones y preferencias de Ai2 sobre Llama 3.1 8B.

El interés practico de esta publicacion es la disponibilidad de una version INT8 con grupo de 64 y cuantizacion asimetrica, pensada explicitamente para inferencia en CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU de la serie Core Ultra a traves de OpenVINO. Esto permite desplegar un modelo conversacional de 8B en hardware sin GPU dedicada, un escenario relevante para entornos de escritorio, portatiles y servidores sin acelerador.

La cuantizacion se realizo con 128 muestras de calibracion, 200 iteraciones de ajuste SignSGD, secuencia de 512 tokens y batch de 4, con un tiempo total de ejecucion de aproximadamente 576 minutos en CPU. El artefacto resultante se distribuye bajo licencia Llama 3.1 y esta orientado a generacion de texto conversacional en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados a INT8 |
| Parametros totales | 2.933.395.456 segun safetensors del repo cuantizado; el modelo base se denomina 8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128k tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | INT8, group size 64, asimetrica, WoQ GPTQ (AutoGPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors con configuracion GPTQ (auto_gptq) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 Tulu 3 8B DPO, un transformer decoder-only de la familia Llama 3.1 ajustado por Ai2 mediante un pipeline de post-entrenamiento que incluye supervised fine-tuning y optimizacion de preferencias (DPO). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de RLHF empleadas en el modelo original.

La innovacion tecnica de esta publicacion concreta es el proceso de cuantizacion. Se aplico Intel AutoRound v0.16.1 con carga en bfloat16, calibracion en CPU con 128 muestras, 200 iteraciones de tuning SignSGD, secuencia de 512 tokens y batch de 4, generando pesos INT8 con grupo de 64 y esquema asimetrico en formato auto_gptq. La telemetria de reconstruccion por bloque reporta 31 bloques procesados, con un factor de mejora medio de 1.31x y mediana de 1.25x respecto a la linea base round-to-nearest, y un maximo de 1.43x en el bloque 31 (el peor bloque segun la model card). El proceso completo tardo 34.589,8 segundos (576,5 minutos) y finalizo el 10 de diciembre de 2026.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con plantilla de chat integrada (chat template) que debe usarse en lugar de prompts de texto plano.
- Razonamiento de instrucciones y respuesta a preguntas, heredado del ajuste DPO del modelo Tulu 3.
- Generacion de codigo y matematicas: capacidad esperable del modelo base Llama 3.1 8B, aunque no se documenta de forma especifica en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Multilingue: limitado a ingles segun la etiqueta de idioma del repo.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente conversacional en CPU: al estar cuantizado a INT8 y calibrado en CPU, puede ejecutarse en servidores sin GPU para atencion al cliente o chatbots internos en ingles, con menor consumo de memoria que el checkpoint en bfloat16.
- Despliegue en portatiles con Intel Core Ultra: la model card indica soporte para NPU (AI Boost) via OpenVINO, lo que permite un asistente local en equipos de oficina sin GPU dedicada.
- Inferencia en iGPU Intel Arc: mediante intel-extension-for-pytorch se puede aprovechar la grafica integrada de equipos como el Core Ultra 185H para generacion de texto interactiva.
- Prototipado de pipelines de cuantizacion: el repo documenta la receta completa de reproduccion con auto-round-pipeline, util para equipos que quieran replicar el proceso con otros modelos o configuraciones.
- Evaluacion de calidad de cuantizacion INT8: los indicadores de perdida por bloque permiten comparar el impacto de la cuantizacion frente al modelo original en tareas de generacion.
- Generacion de texto por lotes en entornos con restricciones de memoria: el formato GPTQ con group size 64 reduce el espacio de pesos respecto al checkpoint bfloat16, facilitando el despliegue en maquinas con RAM limitada.
- Educacion e investigacion: como ejemplo practico de cuantizacion WoQ con AutoRound y de las diferencias entre esquemas simetricos y asimetricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria de perdida de reconstruccion por bloque durante la cuantizacion (factores de mejora de 1.25x a 1.43x), no metricas de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 11,5 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos en INT8, mas el overhead de activaciones y cache KV.
- GPU recomendadas: no se especifican en la model card; el artefacto esta orientado a CPU Intel, iGPU Arc y NPU Core Ultra.
- Cabe en GPU de consumo: no confirmado; el enfasis del autor es la inferencia en hardware Intel sin GPU dedicada.
- Opciones de despliegue: transformers con AutoGPTQ, intel-extension-for-pytorch (CPU e iGPU Arc), OpenVINO (NPU Core Ultra) y text-generation-inference segun las etiquetas del repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_gptq-int8-gs64-asym | 2.933.395.456 (repo cuantizado) | no disponible | INT8 GPTQ, gs64, asimetrica | llama3.1 | Hugging Face, 45 descargas |
| allenai/Llama-3.1-Tulu-3-8B-DPO (modelo base) | no disponible en la informacion | no disponible | bfloat16 original | llama3.1 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | llama3.1 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La cuantizacion INT8 introduce perdida de calidad respecto al modelo en bfloat16; la model card reporta factores de mejora de reconstruccion, pero no una evaluacion de tareas downstream.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base Llama 3.1 y del ajuste Tulu 3; no documentados en esta ficha.
- Licencia Llama 3.1: el uso comercial esta sujeto a los terminos de Meta, incluida la politica de uso aceptable y los requisitos de atribucion.
- El campo `inference: false` en la model card sugiere que el autor no garantiza la inferencia directa con todas las herramientas; conviene validar el soporte de AutoGPTQ en el stack elegido.
- El modelo esta pensado para hardware Intel; el rendimiento en GPU NVIDIA o AMD no esta documentado.
- La fecha de creacion del repo (diciembre de 2026) y el numero de descargas (45) indican que es un artefacto reciente y con poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-DPO
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de reproduccion: https://git.epicdynamic.com/auto-round-pipeline

# ChironCourseworks/Qwen4-35B-A3B-Hybrid-NVFP4-FP8

## Resumen

Qwen4-35B-A3B-GB10Hybrid es una cuantizacion post-entrenamiento de Qwen4-35B-A3B, el modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. La publica ChironCourseworks bajo licencia Apache-2.0 y esta optimizada especificamente para ejecutarse en una unica GPU NVIDIA GB10 (plataforma DGX Spark), combinando precisiones mixtas para minimizar el uso de memoria sin renunciar a la ventana de contexto.

El modelo almacena los expertos enrutados en NVFP4, las capas densas en FP8, una tabla de embeddings n-gram en BF16 (38,2 GiB) que se lee desde disco mediante page cache, y un bloque de prediccion multi-token (MTP) en BF16 (1,6 GiB) que actua como decodificador especulativo. La configuracion recomendada por el autor sirve el modelo con vLLM a 262.144 tokens de contexto por secuencia, 12 secuencias concurrentes y cache KV en FP8.

Su relevancia radica en que permite desplegar un MoE de 35B con contexto de 256K en hardware de consumo profesional (GB10), algo que con pesos en BF16 requeriria varias GPUs. Es una ficha de interes para desarrolladores que quieran evaluar cuantizaciones agresivas (NVFP4) sobre hardware Blackwell y para quienes necesiten inferencia de contexto largo en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, base Qwen4-35B-A3B con bloque MTP |
| Parametros totales | 56.823.261.843 (segun safetensors; el autor declara 35B nominales) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 262.144 tokens por secuencia (configuracion recomendada) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (capas densas), FP8 KV cache, BF16 (embeddings n-gram y MTP); MTP draft output layer cuantizado a NVFP4 en carga |
| Idiomas soportados | Ingles (segun model card; el modelo base puede tener mas, no confirmado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, servido con vLLM (imagen `vllm/vllm-openai:qwen4`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con enrutamiento disperso: de los aproximadamente 35.000 millones de parametros nominales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo. Incluye un bloque de prediccion multi-token (MTP) que permite decodificacion especulativa con hasta dos tokens borrador por paso.

Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento con NVIDIA Model Optimizer sobre la revision `c06f0c19` del modelo original. La innovacion principal es la asignacion de precision por tipo de capa (expertos en NVFP4, capas densas en FP8) combinada con una tabla de embeddings n-gram en BF16 que se descarga a disco (`--engram-config '{"disk_offload": true}'`), lo que libera VRAM a costa de depender de almacenamiento local rapido. El tokenizer, la plantilla de chat, la torre de vision y la configuracion se mantienen sin cambios respecto al modelo base. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredadas del modelo base Qwen4-35B-A3B.
- Modo de razonamiento (thinking) configurable; puede desactivarse con `--default-chat-template-kwargs '{"reasoning_effort":"off"}'`.
- Soporte de tool calling / function calling nativo, con parser `qwen4` en vLLM (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Razonamiento multi-paso y uso en agentes, con parser de razonamiento dedicado (`--reasoning-parser qwen4`).
- Decodificacion especulativa mediante MTP con dos tokens borrador y capa de salida NVFP4.
- Contexto largo de 262.144 tokens por secuencia, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues: la model card solo declara ingles; el resto no disponible.
- La torre de vision se conserva del modelo base pero la configuracion recomendada usa `--language-model-only`, por lo que el modo texto es el soportado en este despliegue.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto por secuencia y 12 secuencias concurrentes, el modelo puede mantener historiales de conversacion muy largos y multiples sesiones simultaneas en una sola GB10, con tool calling para consultar sistemas internos.
- Analisis de documentos extensos: resumen y extraccion de informacion de contratos, informes o expedientes de cientos de miles de tokens en una sola pasada, gracias a la ventana de 256K y a la cache KV en FP8 que reduce el coste de memoria.
- Asistentes de codigo en local: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD o IDE para generacion y revision de codigo, sin depender de servicios en la nube.
- Agentes autonomos multi-paso: la combinacion de razonamiento configurable, function calling y contexto largo lo hace adecuado para tareas que requieren planificacion y acumulacion de estado a lo largo de muchas iteraciones.
- Procesamiento por lotes en hardware de consumo profesional: con 12 workers concurrentes y prefix caching, se pueden servir cargas de trabajo de generacion de texto en una unica DGX Spark sin infraestructura de centro de datos.
- Despliegue de bajo consumo energetico: al ejecutarse en una GB10 con NVFP4 y FP8, encaja en escenarios donde el consumo y el espacio fisico son limitados, como laboratorios o entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a una hoja de datos externa (stat sheet) del autor para puntuaciones, velocidad, memoria y mediciones de arranque, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- GPU objetivo: una unica NVIDIA GB10 (plataforma DGX Spark, arquitectura Blackwell). El checkpoint esta pensado para esa GPU y no se documenta soporte para otras.
- VRAM: no se indica una cifra exacta; la configuracion usa `--gpu-memory-utilization 0.60`, lo que sugiere que el modelo ocupa aproximadamente el 60 % de la memoria disponible en la GB10. El repo pesa 66,0 GB, pero parte de los pesos (tabla n-gram de 38,2 GiB) se lee desde disco.
- Almacenamiento: el directorio del checkpoint debe estar en almacenamiento local, ya que la tabla de embeddings n-gram se lee mediante page cache del sistema de ficheros.
- Consumer GPU: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; el formato NVFP4 requiere soporte de arquitectura Blackwell.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4`, en contenedor Docker con `--gpus all --ipc=host`. Se proporciona un script `launch-hybrid.sh` con variables de entorno para workers, contexto, tokens borrador, utilizacion de GPU y puerto.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con dos tokens MTP esta pensada para mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GB10Hybrid (este) | 56.823 M totales, ~3.000 M activos | 262.144 | NVFP4 + FP8 + BF16 | Apache-2.0 | 1x NVIDIA GB10 |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | BF16 | Apache-2.0 | Multiples GPU |
| Otras cuantizaciones del base | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

No se dispone de datos de rendimiento comparado ni de otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 en los expertos y FP8 en las capas densas puede degradar la calidad respecto al modelo base en BF16; no se aportan metricas de esa perdida en la informacion disponible.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Dependencia de almacenamiento local para la tabla n-gram: si el checkpoint no esta en disco local, el rendimiento se degrada o el arranque falla.
- Requiere hardware Blackwell (GB10); no es portable a GPU Ampere o Ada sin reconversion.
- La configuracion recomendada usa `--language-model-only`, por lo que la torre de vision del modelo base no se aprovecha en este despliegue.
- Licencia Apache-2.0 permite uso comercial, pero al ser un derivado cuantizado conviene verificar los terminos del modelo base y las condiciones de redistribucion del checkpoint.
- El numero de parametros reportado por safetensors (56.823 M) difiere del nominal de 35B; conviene tenerlo en cuenta al planificar memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChironCourseworks/Qwen4-35B-A3B-Hybrid-NVFP4-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Hoja de datos del autor (stat sheet): https://chironcourseworks.com/models/qwen4-35b-a3b-hybrid
- Imagen de vLLM para Qwen4: `vllm/vllm-openai:qwen4` (no se proporciona URL directa en la informacion disponible)

# ChironCourseworks/Qwen4-35B-A3B-GB10Hybrid

## Resumen

Qwen4-35B-A3B-GB10Hybrid es una cuantizacion post-entrenamiento del modelo Qwen4-35B-A3B de Alibaba (equipo Qwen), un transformer de tipo mixture-of-experts con 35 000 millones de parametros nominales y aproximadamente 3000 millones de parametros activos por token. La publica ChironCourseworks bajo licencia Apache-2.0 como derivado cuantizado del original, con el objetivo de servir el modelo completo en una unica GPU NVIDIA GB10 (plataforma DGX Spark) sin renunciar a una ventana de contexto de 262 144 tokens.

La innovacion principal es su mapa de precision hibrido: los expertos enrutados se almacenan en NVFP4, las capas densas en FP8, la cache KV en FP8 y la tabla de embeddings n-gram en BF16 (38,2 GiB) leida desde disco mediante offload. Ademas incluye un bloque de prediccion multi-token (MTP) en BF16 (1,6 GiB) que se usa para decodificacion especulativa con dos tokens borrador y la capa de salida del borrador cuantizada a NVFP4.

Es relevante porque demuestra una ruta practica para desplegar un MoE de 35B con contexto de 256K en hardware de escritorio con 128 GB de memoria unificada, usando herramientas estandar del ecosistema NVIDIA (Model Optimizer, vLLM) y manteniendo la licencia permisiva del modelo base. El checkpoint real en safetensors suma 56 823 261 843 parametros almacenados (incluyendo tabla de embeddings y bloque MTP), y el repositorio ocupa 66 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con prediccion multi-token (MTP) y tabla de embeddings n-gram |
| Parametros totales | 35B nominales (56 823 261 843 parametros almacenados en safetensors, incluye embeddings y MTP) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 262 144 tokens (configurado en el script de lanzamiento) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y capa de salida del borrador MTP), FP8 (capas densas y cache KV), BF16 (tabla de embeddings n-gram y bloque MTP) |
| Idiomas soportados | Ingles (segun la model card y los tags del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (8-bit), servido con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con unos 35 000 millones de parametros totales y aproximadamente 3000 millones activos por token. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento con NVIDIA Model Optimizer sobre la revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb` del checkpoint original. El tokenizador, la plantilla de chat, la torre de vision y la configuracion se mantienen sin cambios respecto al original; solo se modifican los pesos.

La particularidad tecnica es el reparto de precision por componente: los expertos enrutados (la mayor parte del peso) van en NVFP4, las capas densas en FP8, la cache KV en FP8 y la tabla de embeddings n-gram en BF16 con offload a disco (38,2 GiB). El bloque MTP se mantiene en BF16 (1,6 GiB) y su capa de salida se cuantiza a NVFP4 en tiempo de carga. El servidor recomendado usa decodificacion especulativa MTP con dos tokens borrador, prefix caching, chunked prefill y un limite de 12 secuencias concurrentes con 0,60 de utilizacion de memoria GPU. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en ingles, heredados del modelo base Qwen4-35B-A3B.
- Modo de razonamiento (thinking) con control mediante `reasoning_effort`; se puede desactivar con `{"reasoning_effort":"off"}`.
- Soporte de tool calling / function calling mediante `--enable-auto-tool-choice` y el parser `qwen4`.
- Soporte de agentes y razonamiento multi-paso a traves del parser de razonamiento `qwen4`.
- Ventana de contexto muy larga (262 144 tokens) apta para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingues limitadas: la model card solo declara ingles.
- La torre de vision del modelo base se conserva en el checkpoint, aunque el lanzamiento recomendado usa `--language-model-only` (modo solo texto).
- Decodificacion especulativa MTP integrada para acelerar la generacion.

## Casos de uso

- Analisis de documentos largos: con 262 144 tokens de contexto se pueden procesar contratos, informes o bases de codigo completas en una sola pasada sin trocear, manteniendo coherencia entre secciones.
- Asistentes de codigo en local: el modelo cabe en una GB10 y puede servir autocompletado y explicacion de codigo en un entorno de desarrollo sin depender de la nube.
- Atencion al cliente multi-turno: el contexto largo y el soporte de tool calling permiten mantener historiales extensos y consultar sistemas externos (pedidos, cuentas) mediante function calling.
- Agentes autonomos con razonamiento multi-paso: el parser de razonamiento y la decodificacion especulativa permiten cadenas de pasos con latencia reducida en hardware de una sola GPU.
- Procesamiento por lotes en estaciones de trabajo: 12 secuencias concurrentes con prefix caching y chunked prefill encajan en cargas de resumen y clasificacion de documentos en una DGX Spark.
- Prototipado e investigacion: al ser Apache-2.0 y ejecutable en hardware de escritorio, sirve para experimentar con tecnicas de cuantizacion hibrida y decodificacion especulativa sin clústeres dedicados.
- Despliegue de solo texto de alto rendimiento: con `--language-model-only` se maximiza la memoria disponible para cache KV y contexto en entornos donde la vision no es necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a una hoja de estadisticas externa (stat sheet) para puntuaciones de benchmark, velocidad, memoria y tiempos de arranque, pero esos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- GPU objetivo: una unica NVIDIA GB10 (plataforma DGX Spark) con memoria unificada; el script de lanzamiento esta disenado para este hardware.
- VRAM estimada: el checkpoint ocupa 66 GB en disco; la tabla de embeddings (38,2 GiB) se lee desde disco via page cache, por lo que el directorio debe estar en almacenamiento local. La utilizacion de memoria GPU recomendada es 0,60.
- GPU recomendadas: NVIDIA GB10. No se documenta compatibilidad con A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: no confirmado; el diseno apunta a memoria unificada de 128 GB de la GB10, no a GPUs de consumo con VRAM discreta.
- Despliegue: imagen `vllm/vllm-openai:qwen4` de vLLM, en contenedor Docker con `--gpus all` e `--ipc=host`. No se mencionan llama.cpp, Ollama ni TGI.
- Configuracion de servicio: 12 secuencias concurrentes, 262 144 tokens de contexto, cache KV en FP8, dos tokens borrador MTP, prefix caching y chunked prefill con 8192 tokens por lote.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GB10Hybrid | 35B totales / ~3B activos | 262 144 | NVFP4 + FP8 + BF16 hibrida | Apache-2.0 | Hugging Face (vLLM) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | BF16 original | Apache-2.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La cuantizacion NVFP4/FP8 puede degradar la calidad respecto al modelo base en tareas sensibles a la precision numerica; no se aportan metricas de degradacion en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- El offload de la tabla de embeddings a disco exige almacenamiento local rapido; en almacenamiento en red el rendimiento puede caer drasticamente.
- La configuracion recomendada limita a 12 secuencias concurrentes y 0,60 de utilizacion de memoria, lo que restringe el throughput en cargas de alta concurrencia.
- El modo recomendado es solo texto (`--language-model-only`); el uso de vision no esta validado en esta configuracion.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar los terminos del modelo base y de la imagen de vLLM utilizada.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- Las etiquetas think del modelo base deben gestionarse con el parser de razonamiento `qwen4`; un parseo incorrecto puede romper las respuestas en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ChironCourseworks/Qwen4-35B-A3B-GB10Hybrid
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Hoja de estadisticas del autor: https://chironcourseworks.com/models/qwen4-35b-a3b-hybrid

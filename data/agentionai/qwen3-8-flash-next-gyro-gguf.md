# agentionai/Qwen3.8-Flash-Next-Gyro-GGUF

## Resumen

Qwen3.8-Flash-Next Gyro es una familia de cuantizaciones GGUF del modelo Qwen3.8-Flash-Next de Qwen (Alibaba), publicada por agentionai bajo el identificador `agentionai/Qwen3.8-Flash-Next-Gyro-GGUF`. El modelo base es un transformer disperso (MoE) de 125.743.653.760 parametros (unos 126B) con capacidad multimodal image-text-to-text. El objetivo declarado del autor es hacer que un modelo MoE de 126B quepa y funcione integramente en una sola GPU de consumo o de gama profesional: 32 GB (Gyro-S), 48 GB (Gyro-M) y 64 GB (Gyro-L).

La relevancia de esta publicacion no esta en el modelo base, sino en la tecnica de cuantizacion propia del autor, denominada Agention Precision Rotor (APR). Los expertos enrutados se almacenan en una base rotada con codecs trellis (TQK6/TQK7, TQ2_T, TQP5-7), y los nombres `TQ1_0`, `TQ2_0` y `TQ3_0` son solo clases de tamano para el Hub. Segun la model card, Gyro-M v2 usa un 20 % menos de memoria de GPU que ISTA IQ3_XXS y deriva un 20 % menos (KLD 0.249 frente a 0.311).

Un detalle critico para produccion: el llama.cpp upstream todavia no puede cargar estos ficheros. Hace falta Strata 0.2.0 o superior, halo-box/strix-llama.cpp master o agentionai/llama.cpp. El repo ocupa 924,4 GB e incluye variantes `-noPLE` mas pequenas, un draft MTP y un proyector de vision. La licencia es `qwen-community-1.0`, que no es una licencia open source estandar y conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (modelo base Qwen3.8-Flash-Next), multimodal image-text-to-text |
| Parametros totales | 125.743.653.760 (~126B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128k (segun la model card de Gyro-S) |
| Tipos de cuantizacion | APR con codecs trellis; clases TQ1_0 (Gyro-S), TQ2_0 (Gyro-M), TQ3_0 (Gyro-L); variantes `-noPLE` |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | GGUF |
| Tamano del repo | 924,4 GB |
| Memoria de GPU (pesos) | Gyro-S: 27,64 GiB; Gyro-M: 34,98 GiB; Gyro-L: 50,21 GiB |
| Draft especulativo | MTP draft incluido en el repo (soportado por agentionai/llama.cpp) |
| Vision | proyector de vision incluido (pipeline image-text-to-text) |
| Descargas | 3.214.759 |
| Likes | 270 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de aproximadamente 126B parametros totales. La model card no detalla el numero de parametros activos por token, el numero de expertos ni la composicion del dataset de entrenamiento, por lo que esos datos figuran como no disponibles. Tampoco se documenta si hubo RLHF, DPO u otras fases de alineamiento posteriores al preentrenamiento.

La innovacion tecnica de esta publicacion es la cuantizacion APR (Agention Precision Rotor): los expertos enrutados se almacenan en una base rotada y se codifican con tipos trellis propios (TQK6/TQK7, TQ2_T, TQP5-7), lo que permite reducir el peso a 27,64 GiB sin sacar los expertos de la GPU. La tabla n-gram del decodificador especulativo permanece en disco, no en VRAM. El repo incluye ademas un draft MTP para decodificacion especulativa y un proyector de vision. Las versiones v2 de Gyro-S y Gyro-M mantienen el mismo tamano y los mismos tipos de tensor que v1, pero reducen un 27 % la deriva en transcripciones de tool calls, con rendimiento en codificacion agentica equivalente.

## Capacidades

- Generacion de texto conversacional multi-turno, con contexto de hasta 128k tokens.
- Razonamiento y codificacion agentica: la model card menciona un "coding-agent gate" y variantes especificas (Signal 2, Gyro-Coder) orientadas a agentes de codigo.
- Tool calling / function calling: las v2 de Gyro-S y Gyro-M reducen un 27 % la deriva en transcripciones de tool calls respecto a v1.
- Capacidades multimodales image-text-to-text mediante el proyector de vision incluido en el repo.
- Decodificacion especulativa con draft MTP, soportada por agentionai/llama.cpp.
- Ejecucion en una sola GPU: 32 GB (Gyro-S), 48 GB (Gyro-M), 64 GB (Gyro-L).
- Soporte de cache de expertos (expert cache) de Strata para tarjetas de 16-24 GB.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Agente de codificacion en local: desplegando Gyro-S o Signal 2 en una RTX 5090 (32 GB) se obtiene un agente que ejecuta tool calls y edita codigo sin salir del equipo; Signal 2 completa las mismas tareas con un 27 % menos de tokens de salida, lo que acorta cada ejecucion.
- Asistente de programacion en estaciones de trabajo con 48 GB: Gyro-M v2 (34,98 GiB) permite mantener el modelo entero en una sola GPU o en 2x24 GB, con mas calidad que Gyro-S a costa de mas VRAM.
- Procesamiento de documentos largos con vision: al ser image-text-to-text con contexto de 128k, sirve para extraer informacion de PDFs escaneados, capturas o diagramas y responder preguntas sobre ellos en una sola pasada.
- Atencion al cliente automatizada multi-turno: el contexto de 128k permite arrastrar historiales largos y documentacion de producto sin truncar; el tool calling habilita consultas a sistemas internos (pedidos, stock) desde la conversacion.
- Automatizacion de pipelines de CI/CD con agentes: integrado via API compatible con endpoints (tag `endpoints_compatible`), el modelo puede revisar diffs, proponer parches y ejecutar herramientas de build dentro de un flujo automatizado.
- Despliegue en hardware AMD o unificado: con strix-llama.cpp o Strata en una Strix Halo con 64 GB de memoria unificada se puede correr Gyro-M o Gyro-L sin GPU dedicada, util para prototipado y demos.
- Analisis de imagenes en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo, lo que encaja en sectores regulados.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la model card son de deriva (KLD) y de velocidad, no de benchmarks academicos estandar:

| Metrica | Gyro-S v2 | Gyro-M v2 | Referencia |
|---|---|---|---|
| Deriva en tool calls vs v1 | -27 % | -27 % | misma clase de tamano |
| KLD | no disponible | 0,249 | ISTA IQ3_XXS: 0,311 |
| Memoria de GPU (pesos) | 27,64 GiB | 34,98 GiB | ISTA IQ3_XXS: ~20 % mas |
| Throughput (RTX 5090, Strata) | 221 tok/s (JSON), 140 tok/s (prosa), 209 tok/s (codigo) | no disponible | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos: 27,64 GiB (Gyro-S), 34,98 GiB (Gyro-M), 50,21 GiB (Gyro-L). La tabla n-gram del decodificador especulativo se queda en disco.
- GPU de 32 GB: RTX 5090 o Radeon R9700 con Gyro-S.
- GPU de 48 GB (una tarjeta o 2x24 GB) o 64 GB de memoria unificada: Gyro-M.
- 64 GB de memoria unificada (Strix Halo): Gyro-L para mas calidad.
- Tarjetas de 16-24 GB: Gyro-S con la cache de expertos de Strata, o Gyro-Coder (19,92 GiB, 256 expertos de codigo por capa).
- Motores de inferencia compatibles: Strata 0.2.0 o superior (NVIDIA y AMD RX 7000 / RX 9000 / R9700), halo-box/strix-llama.cpp master (CPU, Vulkan, HIP) y agentionai/llama.cpp con su contenedor (CPU, Vulkan, CUDA, y draft MTP). El llama.cpp upstream no carga estos ficheros.
- Throughput medido: 221 tok/s con salida JSON, 140 tok/s en prosa y 209 tok/s en codigo sobre una RTX 5090 con Strata y Gyro-S.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria de GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next Gyro-S (esta ficha) | ~126B MoE | hasta 128k | 27,64 GiB | qwen-community-1.0 | GGUF, motores propios |
| Qwen3.8-Flash-Next Gyro-M (esta ficha) | ~126B MoE | hasta 128k | 34,98 GiB | qwen-community-1.0 | GGUF, motores propios |
| ISTA IQ3_XXS (cuantizacion alternativa del mismo base) | ~126B MoE | no disponible | ~20 % mas que Gyro-M | segun distribuidor | GGUF; KLD 0,311 frente a 0,249 de Gyro-M |
| Qwen3.8-Flash-Next original (Qwen/Qwen3.8-Flash-Next) | ~126B MoE | no disponible | no disponible | qwen-community-1.0 | pesos originales en safetensors |

No se dispone de datos de benchmarks que permitan comparar la calidad frente a modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- Compatibilidad restringida: el llama.cpp upstream no puede cargar estos ficheros; hay que usar Strata, strix-llama.cpp o agentionai/llama.cpp, lo que limita la portabilidad y ata el despliegue a forks concretos.
- Licencia `qwen-community-1.0`: no es una licencia open source estandar; revisar condiciones de uso comercial antes de desplegar en produccion.
- Deriva de cuantizacion: aunque las v2 reducen la deriva un 27 %, sigue existiendo una divergencia medible respecto al modelo original (KLD 0,249 en Gyro-M), relevante en tareas de tool calling y agentes.
- Riesgo de alucinacion: no documentado en la model card; aplicable el riesgo habitual de los modelos generativos, especialmente en modo agente con ejecucion de herramientas.
- Idiomas soportados y sesgos: no documentados en la informacion disponible.
- Parametros activos, numero de expertos y composicion del entrenamiento: no disponibles, lo que dificulta estimar coste por token y comportamiento en dominios especificos.
- Repo de 924,4 GB: la descarga completa es costosa; conviene bajar solo el fichero necesario y, si aplica, la variante `-noPLE`.
- Las versiones v2 sustituyen a v1 bajo el mismo nombre de fichero; la descarga integrada de Strata todavia entrega v1, por lo que hay que fijar la revision manualmente (`bdd06693` para Gyro-S v1, `cd23c647` para Gyro-M v1).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Web de AgentionAI: https://www.agention.ai/
- Guia del modelo: https://agention.ai/models/qwen3.8-flash-next/
- Agente de codificacion Marshall: https://marshall.agention.ai
- Signal 2 (Gyro-S afinado para codificacion agentica): https://huggingface.co/agentionai/Signal-2-Flash-Next-Gyro-GGUF
- Gyro-Coder: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-Coder-GGUF
- Variante abliterated: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF
- Fieldwork Ledger: https://www.fieldworkledger.com
- Strata: https://github.com/Niko1221/Strata
- strix-llama.cpp: https://github.com/halo-box/strix-llama.cpp
- agentionai/llama.cpp: https://gitlab.com/agentionai-group/llama.cpp

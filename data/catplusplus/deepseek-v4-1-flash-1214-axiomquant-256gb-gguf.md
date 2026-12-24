# catplusplus/DeepSeek-V4.1-Flash-1214-AxiomQuant-256GB-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-AxiomQuant-256GB-GGUF es una cuantización mixta en formato GGUF del checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (763,2B parámetros totales), publicada por el usuario `catplusplus` el 16 de diciembre de 2026. El paquete está diseñado para ejecutarse íntegramente en hardware doméstico con 256 GB de memoria unificada, concretamente en un clúster formado por un MacBook Pro M4 Max de 128 GB (546 GB/s) y un Jetson AGX Thor de 128 GB (273 GB/s) conectados por Thunderbolt 5.

El modelo es un transformer MoE multimodal (pipeline `image-text-to-text`) con atención MLA y expertos enrutados nativos en MXFP4. La cuantización, denominada AxiomQuant, asigna precisión por capa mediante un solver MCKP verificado formalmente en Lean 4 y 140 sondas empíricas, reduciendo el peso activo a 186,53 GiB y manteniendo la tabla N-gram Engram en BF16 (366,22 GiB) de forma perezosa en NVMe.

Su relevancia radica en demostrar que un modelo de más de 700B parámetros puede servirse con contexto de 256K y decodificación especulativa lossless (DSpark MTP en MXFP4) sobre hardware de consumo, con licencia MIT y un LoRA opcional de 5,3 MiB para mitigar rechazos solo en las etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención MLA, mHC×4 y tablas N-gram Engram |
| Parametros totales | 763,2B (8,30B en el spine + 543,58B en expertos enrutados + tablas Engram) |
| Parametros activos | no disponible (top-k = 6 expertos por token, 384 expertos por capa en 40 capas) |
| Longitud de contexto | 256K (contexto unificado) |
| Tipos de cuantizacion | Mixta: Q8_0, Q5_K, MXFP4, IQ3_S, Q2_K, IQ2_S; BF16 para proyector de visión y tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), más LoRA opcional y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 763,2B parámetros con atención MLA (Multi-head Latent Attention) y un spine de 8,30B parámetros que incluye routers, expertos compartidos, embeddings y `lm_head`. Los 40 bloques MoE contienen 384 expertos cada uno con activación top-k = 6, y los expertos enrutados suman 543,58B parámetros. Se añaden tablas N-gram Engram en las capas 1 y 14 (768M entradas) que actúan como memoria asociativa externa en BF16.

La cuantización AxiomQuant reparte precisiones por capa: el spine usa Q8_0 en los grupos G0, G1, G2 y G4 y Q5_K en G3; los expertos enrutados mantienen 6 expertos en MXFP4 sin pérdida, 7 en IQ3_S, 3 en Q2_K y 24 en IQ2_S, conservando los 384/384 expertos. La asignación se obtiene con un solver MCKP (Multiple-Choice Knapsack Problem) verificado en Lean 4 y validado con 140 sondas empíricas, con una KLD de held-out de 0,08100 frente a 0,08952 de la versión anterior. No se dispone de datos sobre el corpus de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO).

## Capacidades

- Generación de texto conversacional con contexto de hasta 256K tokens.
- Razonamiento y modo de pensamiento mediante etiquetas think, con ajustes de muestreo anti-sobrepensamiento incluidos por defecto.
- Generación de código y razonamiento técnico, con etiquetas que indican soporte de tool calling.
- Capacidades multimodales de imagen a texto mediante el proyector de visión BF16 (`--mmproj`, 928 MiB).
- Decodificación especulativa lossless con el drafter DSpark MTP de 3 capas en MXFP4 (7,4 GiB).
- Soporte de LoRA opcional (`DERISKED`, 5,3 MiB) que actúa solo sobre atención y solo dentro de las etiquetas think, desactivado por defecto.
- Compatibilidad con llama.cpp y con despliegue en clúster RPC (Jetson Thor + Apple Silicon).

## Casos de uso

- Asistente de programación local: el modelo puede mantener conversaciones largas sobre repositorios completos gracias a los 256K tokens de contexto y generar parches de código con razonamiento explícito en las etiquetas think.
- Análisis de documentación multimodal: con el proyector de visión de 928 MiB, permite extraer información de capturas, diagramas y documentos escaneados junto con texto.
- Servidor de inferencia doméstico para investigación: el clúster de 256 GB permite ejecutar un modelo de 763B parámetros con prefill de 162,7 tok/s y decodificación especulativa de 17,34 tok/s, suficiente para experimentación y prototipado sin costes de nube.
- Evaluación de cuantizaciones: el paquete incluye scripts de calibración, captura y benchmark en `extras/`, útil para reproducir la asignación MCKP o adaptarla a otro hardware.
- Agentes multi-paso con tool calling: la ventana de 256K y el soporte de llamadas a herramientas permiten orquestar pipelines de varios pasos sobre documentación y APIs locales.
- Reducción de rechazos en entornos controlados: el LoRA `DERISKED` opcional permite experimentar con la mitigación de rechazos únicamente en el razonamiento interno sin alterar las respuestas finales.
- Despliegue en Jetson Thor o Apple Silicon: los tags `jetson-thor`, `apple-silicon`, `m4-max` y `rpc-cluster` indican que el autor ha validado el empaquetado para estos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento proporcionados por el autor son métricas internas de cuantización e inferencia:

| Metrica | Valor |
|---|---|
| Teacher KLD en held-out estricto | 0,08100 (frente a 0,08952 de la build 1017) |
| Peso activo | 186,53 GiB (5,79 GiB menos que la build anterior) |
| Prefill con `-b 2048 -ub 2048` | 162,7 tok/s sin swap |
| Decodificación especulativa DSpark | 17,34 tok/s (+3,52 % frente a la build anterior) |
| Latencia por paso (Blackwell) | 1,66 ms menor que la build anterior |

## Requisitos de hardware

- VRAM/RAM activa estimada: 186,53 GiB de pesos activos, más 928 MiB del proyector de visión y 7,4 GiB del drafter DSpark; las tablas Engram BF16 (366,22 GiB) se mantienen perezosas en NVMe con 0 GiB fijados en VRAM.
- Hardware validado por el autor: MacBook Pro M4 Max de 128 GB (546 GB/s) y Jetson AGX Thor de 128 GB (273 GB/s), unidos por Thunderbolt 5 con enlace 10Gbase-T.
- GPU de consumo: el modelo no cabe en una GPU consumer aislada; requiere configuración de memoria unificada o clúster RPC.
- Despliegue: llama.cpp con soporte RPC, parche incluido en `extras/`, `--mmproj`, drafter DSpark MTP y LoRA opcional mediante `--lora-scaled`.
- Prefill: 162,7 tok/s con batch 2048 y microbatch 2048 en el clúster citado.
- Decodificación: 17,34 tok/s con decodificación especulativa DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-AxiomQuant-256GB | 763,2B totales | 256K | GGUF mixto | MIT | Hugging Face (2.231 descargas, 1 like) |
| DeepSeek-V4.1-Flash-1214 (base) | 763,2B totales | no disponible | safetensors | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-BestQuant-256GB-GGUF (build 1017) | 763,2B totales | 256K | GGUF mixto | MIT | Hugging Face |
| GLM-5.3-Flash-AxiomQuant-128GB-GGUF | no disponible | no disponible | GGUF mixto | no disponible | Hugging Face (autor catplusplus) |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por Hugging Face y el tamaño del repositorio (602,4 GB) supera el peso activo, por lo que el almacenamiento necesario es muy superior a la memoria de inferencia.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe fiable.
- No hay benchmarks públicos estandarizados que permitan comparar calidad con modelos de referencia; solo métricas internas de KLD y velocidad.
- La licencia MIT del paquete GGUF no aclara la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, que no se indica; conviene verificar antes de uso comercial.
- El LoRA `DERISKED` está desactivado por defecto y modifica el comportamiento solo en las etiquetas think; usarlo requiere el parche de llama.cpp incluido en `extras/`.
- Riesgo de alucinación intrínseco a modelos de razonamiento de gran tamaño; no se aportan evaluaciones de fidelidad.
- La asignación de cuantizaciones por capa es específica de este checkpoint y del hardware validado; cambiar de hardware puede requerir recalibrar con los scripts incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/catplusplus/DeepSeek-V4.1-Flash-1214-AxiomQuant-256GB-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior: https://huggingface.co/catplusplus/DeepSeek-V4.1-Flash-BestQuant-256GB-GGUF
- Documentación de Project MindControl: extras/mindcontrol/MINDCONTROL.md (en el repositorio)
- Otros modelos del autor: https://huggingface.co/catplusplus/GLM-5.3-Flash-AxiomQuant-128GB-GGUF, https://huggingface.co/catplusplus/Qwen3.8-Flash-Next-uncensored-NVFP4-mixed
- No se han encontrado papers, blogs ni demos externos en la información disponible.

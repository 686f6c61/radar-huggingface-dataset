# LogicBombaklot/Deepseek-V4.1-Flash-1214-PIMP-Q

## Resumen

Deepseek-V4.1-Flash-1214-PIMP-Q es una cuantización GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario LogicBombaklot. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 748.494.643.824 parámetros totales según los metadatos del Hub, de los cuales 551,9B corresponden al backbone MoE con 384 expertos enrutados y 196,6B a una tabla Per-Layer Engram de conocimiento estático. El modelo activa 16B parámetros por token en decodificación y 8B en prefill.

La relevancia de esta ficha radica en que la cuantización reduce el backbone activo del checkpoint oficial (501,53 GB en MXFP8/MXFP4) a 140,0 GB (130,36 GiB) con 2,03 bits por peso, manteniendo el 100% de los 384 expertos y una fidelidad de perplejidad del 96,88% frente al modelo original. Además, incorpora la plantilla de chat y ajustes de peso WSP/Concept-Country directamente en el GGUF, sin necesidad de LoRAs externas. Está pensada para ejecutarse en llama.cpp con streaming perezoso del Engram desde NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 384 expertos enrutados, 6 activos por token; atención CSA2 Cross-Layer Latent Attention; mezclador de hiperconexiones mHC de 4 flujos con Sinkhorn; tabla Per-Layer Engram de conocimiento estático |
| Parametros totales | 748.494.643.824 (551,9B backbone MoE + 196,6B Per-Layer Engram) |
| Parametros activos | 16B por token en decodificación, 8B en prefill |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra publicada) |
| Tipos de cuantizacion | GGUF mixto: F32, Q8_0 y Q6_K en tronco activo; IQ3_XXS, IQ2_XXS e IQ2_XS en 24 matrices expertas promovidas; IQ1_M en bancos expertos tolerantes; IQ4_NL (4,50 bpw) en la tabla Engram; media de 1,94 bpw en expertos y 2,03 bpw en backbone activo |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF en 4 shards (repo de 260,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 384 expertos enrutados con 6 activos por token. La arquitectura incorpora atención CSA2 (Cross-Layer Latent Attention), un mezclador de hiperconexiones mHC de 4 flujos con normalización Sinkhorn, un experto compartido siempre activo y una tabla Per-Layer Engram de 196,61B parámetros que almacena conocimiento estático en forma de 4-gramas. El checkpoint oficial emplea cuantización MXFP8/MXFP4 y ocupa 501,53 GB en disco.

El proceso de cuantización PIMP-Q (Procrustean Isomorphic Manifold Programming) aplica tres técnicas: protección asimétrica del tronco activo (matrices de atención, routers, mezcladores, embeddings y head en F32/Q8_0/Q6_K), bancos de expertos por niveles de sensibilidad (con 24 matrices promovidas a IQ3_XXS/IQ2_XXS/IQ2_XS y el resto a IQ1_M) y calibración en bucle cerrado contra el flujo de activaciones ya cuantizado para conservar la coalición de expertos top-6/384 (83,6% de solapamiento medio en 40 capas, hasta 96,9% en bloques tempranos). El Engram se aísla en el shard 00001 a IQ4_NL y se carga de forma perezosa desde NVMe con `-lzm on`, con 0 GB de VRAM fija. La model card menciona además refinamiento en espacio de pesos WSP, GEPA-WSP y Concept-Country, y la plantilla de chat 1214 va fusionada en el GGUF. No se detallan datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think), con calibración WSP/Concept-Country para reducir bucles de sobrepensamiento.
- Contexto largo (etiqueta "long-context" en el repo, sin longitud numérica publicada).
- Razonamiento matemático y generación de código, según la model card (menciona síntesis de código como caso sensible a la cuantización).
- Routing MoE con 384 expertos y 6 activos por token.
- Tabla Engram de conocimiento estático de 196,61B parámetros consultable por n-gramas.
- Compatible con endpoints de Inferencia (etiqueta "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes en la información disponible.

## Casos de uso

- Razonamiento matemático y verificación algebraica: el modo de pensamiento con etiquetas think y la calibración WSP están orientados a evitar re-verificaciones redundantes; útil en pipelines de resolución de problemas con trazabilidad del razonamiento.
- Generación de código en producción: la model card señala la síntesis de código como capacidad sensible a la cuantización y PIMP-Q la preserva mediante la protección del tronco activo y la conservación de la coalición de expertos; encaja en asistentes de código con llama.cpp.
- Asistente conversacional bilingüe inglés-chino: la plantilla de chat 1214 fusionada en el GGUF permite despliegue directo sin plantillas externas ni LoRAs.
- Despliegue en hardware con VRAM limitada: con 140 GB de memoria activa y streaming perezoso del Engram desde NVMe, es viable en estaciones con 2-4 GPUs de 48-80 GB o en configuraciones con offload a disco, donde el checkpoint oficial de 501 GB no cabría.
- Evaluación de cuantizaciones y reproducibilidad: útil para investigadores que comparan fidelidad de cuantización (98,60% de acuerdo top-5, PPL 3,889 frente a 3,768 del profesor) en modelos MoE de gran escala.
- Procesamiento de documentos largos en inglés o chino: la etiqueta long-context y la tabla Engram de conocimiento estático permiten tareas de recuperación y resumen sobre entradas extensas.
- Servicio de inferencia local con llama.cpp: compatible con endpoints y con el ecosistema GGUF, adecuado para entornos sin acceso a GPUs de centro de datos.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al profesor oficial, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K):

| Metrica | Oficial 1214 (MXFP8/MXFP4) | GGUF 4-bit estándar | PIMP-Q (140 GB) |
|---|---|---|---|
| Parámetros retenidos | 748,49B (384 expertos) | 748,49B | 748,49B (100% de los 384 expertos) |
| Memoria del backbone MoE activo | 298,77 GB / 278,25 GiB (4,33 bpw) | ~334 GB (~4,84 bpw) | 139,97 GB / 130,36 GiB (2,03 bpw) |
| Tabla Engram (196,61B params) | 202,76 GB / 188,83 GiB (MXFP8) | ~111 GB RAM/disco | 0 GB VRAM fija (103,0 GiB en NVMe con `-lzm on`) |
| Acuerdo top-5 en held-out | 100,0% (profesor) | ~98,4% | 98,60% (KL = 0,1046 nats/token) |
| Coincidencia exacta top-1 argmax | 100,0% | ~89% | 89,75% |
| Perplejidad held-out | 3,768 | ~3,89 | 3,889 (96,88% de fidelidad) |
| Sidecars externos | — | plantilla .jinja externa habitual | 0 (plantilla y ediciones WSP fusionadas) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 140,0 GB (130,36 GiB) de memoria activa para el backbone MoE; la tabla Engram (103,01 GiB) se transmite de forma perezosa desde NVMe con `-lzm on` y 0 GB de VRAM fija.
- GPU recomendadas: no se especifican modelos concretos; por volumen de memoria, el backbone activo requiere configuraciones multi-GPU de gama alta (por ejemplo, varias A100/H100 de 80 GB) o un único nodo con suficiente memoria agregada.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs consumer individuales; requeriría offload masivo a RAM/disco con caída de rendimiento.
- Opciones de despliegue: llama.cpp (soporte GGUF y flag `-lzm on` para streaming perezoso); la model card no menciona vLLM, TGI, Ollama ni otros servidores.
- Almacenamiento: repo de 260,1 GB en 4 shards; se necesita NVMe con al menos 103 GiB libres para el streaming del Engram.
- Latencia y throughput: no disponibles; el streaming desde NVMe introduce dependencia del ancho de banda de disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Memoria activa | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Deepseek-V4.1-Flash-1214 (oficial) | 748,49B (384 expertos) | 298,77 GB (MXFP8/MXFP4) | no disponible | MIT (según este repo) | Profesor de referencia; checkpoint de 501,53 GB |
| Deepseek-V4.1-Flash-1214-PIMP-Q (este) | 748,49B (100% de expertos) | 139,97 GB (2,03 bpw) + Engram en NVMe | no disponible | MIT | Fidelidad PPL 96,88%; plantilla fusionada |
| GGUF 4-bit estándar del mismo base | 748,49B | ~334 GB (~4,84 bpw) | no disponible | MIT | Fidelidad top-5 ~98,4%, PPL ~3,89; requiere plantilla externa |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evaluación de otros idiomas.
- La cuantización a 2,03 bpw media en el backbone y 1,75 bpw en bancos expertos introduce divergencia medible: 89,75% de coincidencia exacta top-1 y PPL 3,889 frente a 3,768 del profesor.
- El streaming perezoso del Engram desde NVMe depende del ancho de banda de disco; en almacenamiento lento la latencia puede degradarse de forma significativa.
- La model card no documenta sesgos, tasas de alucinación ni evaluaciones de seguridad.
- No se documenta soporte de tool calling, agentes, visión ni audio; no asumir estas capacidades en producción.
- La longitud de contexto no está cuantificada, solo etiquetada como "long-context".
- Licencia MIT declarada, permisiva para uso comercial, pero conviene verificar la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 de forma independiente.
- El repositorio tiene 703 descargas y 0 likes; es una cuantización de terceros sin validación externa publicada.
- La fecha de creación del repo (2026-12-15) y el nombre del modelo base no se han podido contrastar con fuentes independientes en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/LogicBombaklot/Deepseek-V4.1-Flash-1214-PIMP-Q
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Imagen de retención de compresión: ./assets/pimpq_1214_compression_retention.png (relativa al repo)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.

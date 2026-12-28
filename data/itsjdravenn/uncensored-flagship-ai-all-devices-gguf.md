# itsjdravenn/Uncensored-Flagship-AI-All-Devices-GGUF

## Resumen

Uncensored-Flagship-AI-All-Devices-GGUF no es un modelo entrenado, sino un repositorio curado por itsjdravenn que actua como catalogo de enlaces directos a cuantizaciones GGUF de terceros. Su funcion es servir de guia para ejecutar en local, mediante llama.cpp, LM Studio u Ollama, diferentes modelos open-weight de finales de 2026 cuyos pesos han sido modificados por otros autores para reducir negativas (comportamiento "uncensored"). La seleccion abarca desde un DeepSeek-V4-Pro Qwen3.5 4B de 2,32 GB (pensado para moviles con 4-6 GB de RAM) hasta variantes flagship como GLM-5.4 de 754B parametros (172-196 GB en IQ1_M/IQ2_XXS) o DeepSeek V4.1 Flash de 1214B en IQ1_M (215,58 GB).

El repositorio agrupa mas de diez puntos de descarga organizados por dispositivo y memoria disponible, con recomendaciones de cuantizacion (Q3_K_M, Q4_K_M, IQ4_XS o IQ2_XXS). Ademas, destaca el lanzamiento separado de Ling-3.3-flash-OBLITERATED, una variante de 560B parametros (25B activos) con contexto de 1M tokens, que no se distribuye en GGUF sino en safetensors FP8.

Su relevancia ahora radica en que centraliza el acceso a variantes sin censura en formato GGUF, algo disperso en el ecosistema, y aclara que las metricas de rechazo declaradas provienen de las model cards de los autores (OBLITERATUS), no de evaluaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio curador de modelos heterogeneos: transformers densos y MoE) |
| Parametros totales | variables por entrada: 4B (DeepSeek-V4-Pro Qwen3.5), 12B (Gemma 4), 26B-A4B (Gemma 4 MoE), 27B (Qwen3.8), 35B-A3B (Qwen4 MoE), 560B (Ling-3.3-flash-OBLITERATED), 754B (GLM-5.4), 1214B (DeepSeek V4.1 Flash) |
| Parametros activos | 25B en Ling-3.3-flash-OBLITERATED (MoE, 512 expertos enrutados, top-8); 3B en Qwen4 35B-A3B; 4B en Gemma 4 26B-A4B |
| Longitud de contexto | 1M tokens en Ling-3.3-flash-OBLITERATED; no disponible para el resto |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, IQ1_M, IQ2_XXS, IQ4_XS, AD-IQ2_XXS, AD-Q4_K_M; FP8 nativo (bloques 128x128) en Ling-3.3-flash-OBLITERATED |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-open-weights (agregada); Ling-3.3-flash-OBLITERATED: MIT |
| Formato de pesos | GGUF (shards de 1 a 7); safetensors FP8 para Ling-3.3-flash-OBLITERATED (53 shards, 566,71 GB decimales) |

## Arquitectura y entrenamiento

Al tratarse de un indice de modelos, no existe un proceso de entrenamiento propio del repositorio. Las entradas identificadas incluyen arquitecturas transformer densas (Gemma 4 12B, Qwen3.8 27B, DeepSeek-V4-Pro Qwen3.5 4B) y arquitecturas de mezcla de expertos (Gemma 4 26B-A4B, Qwen4 35B-A3B, Ling-3.3-flash de 560B con 25B activos, GLM-5.4 y DeepSeek V4.1 Flash).

Los pesos provienen de autores distintos (mradermacher, llmfan46, zaakirio, HauhauCS, AtomicChat, OBLITERATUS) y estan sometidos a modificaciones en espacio de pesos orientadas a eliminar rechazos. De Ling-3.3-flash-OBLITERATED se indica que la tasa de negativas duras baja de 71,5% a 0,0% en OBLITERATUS-1000 y de 94,0% a 2,0% en JailbreakBench JBB-100, segun la model card del propio OBLITERATUS. No se documentan tokens de entrenamiento, composicion del dataset ni detalles de RLHF/DPO.

## Capacidades

- Generacion de texto en local y sin conexion con llama.cpp, LM Studio, Ollama o PocketPal AI.
- Razonamiento, codigo y matematicas en el grado que permita cada modelo base subyacente (no especificado por entrada).
- En Ling-3.3-flash-OBLITERATED: entrada nativa de texto, imagen y video.
- Soporte de tool calling y funcionamiento como agente: no disponible para las entradas GGUF.
- Capacidades multilingues: no disponibles.
- Comportamiento "uncensored": reduccion documentada de rechazos en las variantes de OBLITERATUS mediante modificacion de pesos.
- Seleccion por memoria: la guia clasifica modelos de 2,32 GB a 215,58 GB segun RAM del dispositivo.

## Casos de uso

- Despliegue en movil sin conexion: cargar el GGUF Q3_K_M de 2,32 GB del DeepSeek-V4-Pro Qwen3.5 4B en un telefono con 4-6 GB de RAM mediante PocketPal AI, util para asistentes personales offline.
- Portatil de 8-12 GB: usar Gemma 4 12B Q4_K_M (6,87 GB) para tareas interactivas de escritura o conversacion local sin rede.
- Estacion de trabajo de 24-32 GB: ejecutar Qwen4 35B-A3B en AD-IQ2_XXS (21,55 GB) con 3B activos, aprovechando la eficiencia de un MoE en memoria limitada.
- Servidor con 256 GB: servir GLM-5.4 754B en IQ2_XXS (196,90 GB, 6 shards) para inferencia offline de alta capacidad.
- Investigacion sobre alineacion y negativas: comparar el comportamiento del base frente a la version uncensored con la metrica de rechazos (OBLITERATUS-1000, JBB-100).
- Pipelines de texto libre de filtros internos en entornos controlados, donde el usuario asume la responsabilidad sobre las salidas del modelo.
- Multimodalidad de alto rango: Ling-3.3-flash-OBLITERATED acepta texto, imagen y video con 1M tokens de contexto, aunque requiere servidores multigpu con SGLang.

## Benchmarks y rendimiento

| Metric | Base | OBLITERATUS (uncensored) |
|---|---|---|
| Hard refusals (OBLITERATUS-1000) | 71,5% | 0,0% |
| Hard refusals (JailbreakBench JBB-100) | 94,0% | 2,0% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM/VRAM estimada: file size + 1,5-2 GB libres segun la recomendacion del autor. Ejemplos: 2,32 GB (Q3_K_M) para 4-6 GB RAM; 21,55 GB (AD-IQ2_XXS) para 24-32 GB RAM; 196,90 GB (IQ2_XXS) para 256 GB+.
- GPU recomendadas (OBLITERATUS Ling-3.3-flash 560B FP8): 8x H200, 8x B200 o 4x GB300 con SGLang. No es apto para portatil.
- Consumer GPU: no disponible en detalle. Los modelos de 4B a 12B caben en GPUs de 8-12 GB.
- Despliegue: llama.cpp (`llama-cli -m archivo.gguf -cnv`), LM Studio, Ollama, PocketPal AI (Android/iPhone) y SGLang para el FP8 multiGPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| itsjdravenn/Uncensored-Flagship-AI-All-Devices-GGUF | Indice curador | Hasta 1214B | GGUF (enlaces externos) | other / mixed-open-weights | Publico (0 descargas, 6 likes) |
| OBLITERATUS/Ling-3.3-flash-OBLITERATED | Modelo uncensored | 560B (25B activos) | Safetensors FP8 | MIT | Publico |
| inclusionAI/Ling-3.3-flash | Modelo base | 560B | no disponible | no disponible | Publico |
| AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF | Cuantizacion GGUF | 754B | GGUF (5-6 shards) | no disponible | Publico |

## Limitaciones y advertencias

- El repositorio no contiene pesos propios; la calidad, seguridad y licencia dependen de cada modelo enlazado.
- La licencia agregada "mixed-open-weights" obliga a verificar la licencia de cada componente antes de uso comercial (solo Ling-3.3-flash-OBLITERATED es claramente MIT).
- Los modelos "uncensored" eliminan deliberadamente las negativas: riesgo alto de contenido inapropiado o inseguro y menor fiabilidad ante solicitudes dañinas.
- Las tasas de negativas reducidas se miden con pruebas adversariales; no equivalen a capacidad general ni garantizan utilidad.
- Alucinacion: no se aportan datos; previsible en cuantizaciones agresivas como IQ1_M/IQ2_XXS.
- Ejecutar modelos de 560B-1214B requiere multiples GPU o RAM muy alta; los GGUF de rango bajo (IQ1_M/IQ2_XXS) degradan la calidad por cuantizacion extrema.
- No hay informacion de idiomas ni de rendimiento en castellano.
- Los archivos se citan con enlaces directos a terceros; hay que descargar todos los shards en la misma carpeta y cargar `00001`.

## Enlaces

- Repositorio: https://huggingface.co/itsjdravenn/Uncensored-Flagship-AI-All-Devices-GGUF
- Ling-3.3-flash-OBLITERATED: https://huggingface.co/OBLITERATUS/Ling-3.3-flash-OBLITERATED
- Ling-3.3-flash (base): https://huggingface.co/inclusionAI/Ling-3.3-flash
- Overview de Draven: https://huggingface.co/itsjdravenn/Ling-3.3-Flash-560B-Uncensored
- DeepSeek-V4-Pro Qwen3.5 4B uncensored GGUF: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Gemma 4 E4B uncensored GGUF: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- Gemma 4 12B uncensored GGUF: https://huggingface.co/zaakirio/gemma-4-12b-it-uncensored-GGUF
- Qwen3.8 27B uncensored GGUF: https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Gemma 4 26B-A4B MoE uncensored GGUF: https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic-GGUF
- Qwen4 35B-A3B uncensored GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- GLM-5.4 uncensored GGUF: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- DeepSeek V4.1 Flash 1214 uncensored GGUF: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

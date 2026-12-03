# IsValorum/Flint-v1.1-APEX-I-NanoPlus-V2.1-GGUF

## Resumen

Flint-v1.1-APEX-I-NanoPlus-V2.1-GGUF es una cuantizacion GGUF del modelo base RecursiveSI/flint-v1.1, publicada por el usuario IsValorum dentro de su serie de cuantizaciones APEX. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 39.785.287.456 parametros totales, orientado a generacion de texto, codigo, razonamiento y flujos agenticos. Esta version concreta, denominada NanoPlus, ocupa 12,58 GiB y emplea una mezcla de precisiones por tensor (Q4_K, Q6_K, IQ2_S, IQ3_XXS y F32) calculada con imatrix y auditada tensor a tensor.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de casi 40.000 millones de parametros en hardware de consumo gracias a la cuantizacion agresiva de los expertos enrutados (IQ2_S e IQ3_XXS) mientras se preservan en mayor precision las proyecciones de atencion (Q4_K/Q6_K) y los tensores globales. El autor publica el mapa completo de cuantizacion por tensor, lo que facilita la reproducibilidad y la auditoria tecnica.

La licencia es Apache 2.0 y el formato es exclusivamente GGUF para llama.cpp. No se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con expertos compartidos y enrutados; atencion con attention sinks |
| Parametros totales | 39.785.287.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: Q4_K, Q6_K, IQ2_S, IQ3_XXS, F32 (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 49 bloques (blk.0 a blk.48). Los dos primeros bloques emplean FFN densa (ffn_down, ffn_gate, ffn_up), mientras que desde el bloque 2 hasta el 48 se usan expertos compartidos (ffn_*_shexp) y expertos enrutados (ffn_*_exps). La atencion incorpora tensores attn_sinks en F32 en los 49 bloques, lo que sugiere un mecanismo de attention sinks para estabilizar el comportamiento en contextos largos o streaming. Los tensores globales output.weight y token_embd.weight se cuantizan a Q6_K y Q4_K respectivamente.

La cuantizacion APEX-I NanoPlus aplica una estrategia quirurgica: las proyecciones de atencion (attn_q, attn_k, attn_v) van en Q4_K y attn_output en Q6_K; los expertos compartidos en Q4_K; y los expertos enrutados en IQ3_XXS para los bloques 2-7 y 43-48 (12 tensores por componente) e IQ2_S para los bloques 8-42 (35 tensores por componente), con ffn_up_exps de estos ultimos en IQ2_XXS. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation, tag conversational).
- Razonamiento (tag reasoning) y modo de pensamiento extendido segun los tags del autor.
- Generacion de codigo (tag coding).
- Flujos agenticos y multi-step reasoning (tag agentic), con soporte para integracion en V-Agent.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y revisar codigo en un equipo de consumo gracias a su huella de 12,58 GiB, integrandose en editores o CLI mediante llama.cpp.
- Agente autonomo de escritorio: a traves de V-Agent, el modelo puede orquestar herramientas MCP (ficheros, busqueda web, navegador, descargas) en flujos multi-paso, aprovechando su orientacion agentica.
- Razonamiento multi-paso con contexto largo: la presencia de attention sinks en los 49 bloques sugiere estabilidad en conversaciones largas, adecuada para analisis de documentos extensos.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto mantenido, desplegado en servidores modestos o estaciones de trabajo.
- Prototipado e investigacion de MoE: el mapa de cuantizacion por tensor permite estudiar el impacto de la precision diferencial en expertos enrutados frente a compartidos.
- Pipelines de CI/CD con verificacion de codigo: el modelo puede integrarse en llama.cpp server para revisiones automatizadas de parches y generacion de tests.
- Despliegue en entornos con privacidad estricta: inferencia 100% local sin telemetria obligatoria cuando se usa con V-Agent o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,58 GiB para el archivo GGUF completo; se recomienda reservar entre 1 y 3 GiB adicionales para contexto KV y overhead, situando el objetivo practico en torno a 14-16 GiB de VRAM.
- GPU recomendadas: RTX 4080/4090 (16-24 GB), RTX 3090 (24 GB), A100 (40/80 GB) y H100 para mayor throughput; tambien cabe en GPUs de 16 GB con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090). En 12 GB requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (incluye motores llama.cpp, Strata/PolyStrata, Strata Rust y Project Maya opcional), y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-v1.1-APEX-I-NanoPlus-V2.1 | 39.785.287.456 | no disponible | GGUF mixta (12,58 GiB) | Apache 2.0 | Hugging Face |
| Flint-v1.1-APEX-I-MiniPlus-V2.1 | no disponible | no disponible | GGUF (15,37 GiB) | Apache 2.0 | Hugging Face |
| RecursiveSI/flint-v1.1 (base) | no disponible | no disponible | Pesos originales | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ2_S e IQ2_XXS en los expertos enrutados de los bloques 8-42 puede degradar la calidad en tareas que dependan intensamente de esos expertos; la precision diferencial es un compromiso explicito.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se dispone de evaluaciones de fidelidad.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (presumiblemente principal) no esta verificado.
- Longitud de contexto no documentada; el uso con contextos largos debe validarse empiricamente pese a los attention sinks.
- Soporte de tool calling no confirmado explicitamente; verificar antes de usarlo en produccion agentica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base RecursiveSI/flint-v1.1 debe verificarse por separado para confirmar compatibilidad de licencias.
- El repositorio tiene muy pocas descargas (407) y likes (1); no hay validacion comunitaria extensa.
- El modelo se distribuye solo en GGUF; no hay pesos safetensors en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Flint-v1.1-APEX-I-NanoPlus-V2.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Version MiniPlus: https://huggingface.co/IsValorum/Flint-v1.1-APEX-I-MiniPlus-V2.1-GGUF
- Mapa de tensores: https://huggingface.co/IsValorum/Flint-v1.1-APEX-I-NanoPlus-V2.1-GGUF/blob/main/tensor-map.tsv
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (releases): https://github.com/IsValorum/V-Agent/releases/latest
- V-Agent (arquitectura): https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum

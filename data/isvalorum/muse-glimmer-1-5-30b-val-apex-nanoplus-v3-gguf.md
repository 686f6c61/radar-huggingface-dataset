# IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-GGUF

## Resumen

Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-GGUF es una cuantizacion GGUF del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado originalmente por meta-models y cuantizado por IsValorum dentro de su serie APEX. El modelo base es un transformer de 27.854.794.240 parametros (aproximadamente 27,85 mil millones) con pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La cuantizacion NanoPlus reduce el peso a 11,39 GiB, lo que permite ejecutar un modelo de casi 28B en hardware de consumo.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo multimodal de ~28B en local mediante llama.cpp, con cuantizacion quirurgica por tensor (imatrix) que preserva las capas de atencion en Q8_0 y Q5_K mientras comprime el resto. La licencia Apache 2.0 facilita el uso comercial. La model card no documenta la longitud de contexto, los idiomas soportados ni datos de entrenamiento del modelo base, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion mixta por tensor: Q8_0, Q6_K, Q5_K (segun mapa de tensores auditado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la cuantizacion, no al entrenamiento del modelo base. El mapa de tensores auditado del GGUF revela una arquitectura de 52 bloques (`blk.0` a `blk.51`) con proyecciones de atencion (`attn_q`, `attn_k`, `attn_output`, `attn_gate`) y tensores globales (`token_embd.weight`, `output.weight`). La presencia de `attn_gate` sugiere mecanismos de atencion con compuertas, pero la model card no detalla el tipo exacto de atencion ni si emplea atencion lineal o estandar.

La cuantizacion NanoPlus aplica precision diferenciada: `attn_k` y `attn_output` se mantienen en Q8_0, mientras que `attn_q`, `attn_gate` y `token_embd.weight` usan Q5_K, y `output.weight` usa Q6_K. Este esquema busca preservar la fidelidad de las proyecciones criticas de atencion a costa de mayor compresion en otras capas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Procesamiento de imagenes y texto como entrada (pipeline `image-text-to-text`), con generacion de texto como salida.
- Compatible con endpoints (tag `endpoints_compatible`).
- Ejecucion local mediante llama.cpp (CUDA, Vulkan, CPU) y a traves de V-Agent.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas o codigo: no documentadas en la informacion disponible.
- Capacidades multilingues: no documentadas.
- Modo thinking, vision avanzada o audio: no documentados.

## Casos de uso

- Descripcion de imagenes en local: el modelo acepta imagen y texto y genera una descripcion textual; al caber en 11,39 GiB, puede ejecutarse en una GPU de consumo sin depender de APIs externas.
- Asistente multimodal de escritorio: integrado en V-Agent (agente de escritorio open source del mismo autor), el modelo puede gestionar conversaciones con entrada de imagenes y texto en flujos de trabajo locales con servidores MCP.
- Prototipado de pipelines image-text-to-text: investigadores pueden validar hipotesis sobre modelos multimodales de ~28B antes de escalar a infraestructura mayor, gracias a la licencia Apache 2.0 y al formato GGUF.
- Evaluacion de cuantizaciones: la serie APEX ofrece cuatro niveles (MiniPlus 13,66 GiB, NanoPlus 11,39 GiB, MicroPlus 9,91 GiB, PicoPlus 9,17 GiB) que permiten comparar el impacto de la compresion en la calidad de salida para un mismo modelo base.
- Despliegue en entornos con VRAM limitada: con 11,39 GiB de pesos, el modelo puede cargarse en GPUs de 16 GB o 24 GB dejando margen para el contexto y el procesamiento de imagenes.
- Uso comercial en productos propios: la licencia Apache 2.0 permite redistribucion y uso comercial sin restricciones de atribucion mas alla de las estandar, siempre que se respete el aviso de licencia.
- Integracion en flujos de agente local: mediante llama.cpp y los servidores MCP de V-Agent (ficheros, comandos, busqueda web, navegador, descargas), el modelo puede operar como cerebro de un agente de escritorio con acceso a herramientas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,39 GiB solo para los pesos en la variante NanoPlus; hay que anadir el espacio del contexto KV y el procesador de vision, por lo que se recomienda al menos 16 GB de VRAM para uso comodo.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB). En GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) cabe con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores; en 12 GB seria ajustado y requeriria contexto muy corto o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (que integra llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B VAL-APEX NanoPlus V3 (este) | ~27,85B | no disponible | Apache 2.0 | GGUF (11,39 GiB) | Multimodal image-text-to-text, cuantizacion mixta por tensor |
| Muse-Glimmer-1.5-30B VAL-APEX MiniPlus V3 | ~27,85B | no disponible | Apache 2.0 | GGUF (13,66 GiB) | Misma familia, mayor footprint, presumiblemente mayor fidelidad |
| Muse-Glimmer-1.5-30B VAL-APEX MicroPlus V3 | ~27,85B | no disponible | Apache 2.0 | GGUF (9,91 GiB) | Misma familia, menor footprint |
| Muse-Glimmer-1.5-30B VAL-APEX PicoPlus V3 | ~27,85B | no disponible | Apache 2.0 | GGUF (9,17 GiB) | Misma familia, menor footprint |
| Muse-Glimmer-1.5-30B (base) | ~27,85B | no disponible | no disponible | safetensors (presumible) | Modelo original de meta-models |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser una cuantizacion de un modelo base de terceros, hereda los sesgos del modelo original.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo de ~28B, puede producir contenido plausible pero incorrecto, especialmente en tareas de vision o con contexto limitado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar un rendimiento multilingue o contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B`, que no se indica en la informacion disponible.
- Caveats para produccion: la cuantizacion mixta puede degradar la calidad respecto al modelo base en tareas sensibles; se recomienda evaluar la variante NanoPlus frente a MiniPlus antes de desplegar en produccion.
- La model card incluye enlaces de donacion (Ko-fi) y promocion de V-Agent; no constituyen informacion tecnica del modelo.
- El repositorio tiene 650 descargas y 2 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante MiniPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-GGUF
- Variante PicoPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-GGUF
- Variante NanoPlus Abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (releases): https://github.com/IsValorum/V-Agent/releases/latest
- V-Agent (arquitectura): https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum

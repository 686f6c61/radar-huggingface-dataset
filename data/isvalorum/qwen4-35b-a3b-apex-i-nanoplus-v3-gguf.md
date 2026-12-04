# IsValorum/Qwen4-35B-A3B-APEX-I-NanoPlus-V3-GGUF

## Resumen

Qwen4-35B-A3B-APEX-I-NanoPlus-V3-GGUF es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario independiente IsValorum bajo la serie "APEX Quantization". No se trata de un modelo entrenado desde cero, sino de una conversion a formato GGUF optimizada para inferencia local con llama.cpp y motores compatibles, con una asignacion quirurgica de precision por tensor (mezcla de Q4_K, Q6_K, BF16 y F32) orientada a preservar los parametros sensibles del modelo original.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros nominales y aproximadamente 3 mil millones activos por token, segun se deduce de su nomenclatura. La model card del repositorio cuantizado no documenta la arquitectura completa del modelo original, pero el mapa de tensores auditado revela componentes propios de arquitecturas hibridas con caminos recurrentes tipo SSM (tensores `ssm_*`, `ple_*`) combinados con atencion tradicional y expertos enrutados y compartidos.

La relevancia de esta publicacion es practica: ofrece una version de 22,13 GiB que cabe en GPUs de consumo de gama alta (24 GB de VRAM) y en sistemas con memoria unificada, manteniendo en alta precision los tensores mas criticos. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card esta incompleta (el mapa de tensores se corta en la seccion de expertos enrutados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con caminos recurrentes SSM y atencion (deducido del mapa de tensores); detalles completos no disponibles |
| Parametros totales | 55.518.065.792 (dato real de safetensors del modelo base); 35B nominales segun nomenclatura |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mezcla por tensor: Q4_K, Q6_K, BF16 y F32; tamano final 22,13 GiB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con componentes hibridos. El mapa de tensores auditado del GGUF revela 40 bloques (`blk.0` a `blk.39`) con tres tipos de subcomponentes: proyecciones de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_output` y una proyeccion combinada `attn_qkv_gate`), parametros de camino recurrente tipo SSM (`ssm_a`, `ssm_beta_alpha`, `ssm_conv1d`, `ssm_dt`, `ssm_out`) y un bloque `ple_*` (probablemente "parallel linear experts" o similar) en BF16, ademas de expertos compartidos (`ffn_*_shexp`) y expertos enrutados (`ffn_*_exps`) en todos los bloques. Esta combinacion sugiere una arquitectura hibrida atencion-SSM con enrutamiento MoE, aunque la model card no proporciona la documentacion arquitectonica oficial del modelo base.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de datos ni las etapas de alineacion (RLHF, DPO u otras) del modelo original. La cuantizacion APEX-I NanoPlus V3 aplica una estrategia de precision mixta: los tensores de atencion y expertos compartidos usan Q4_K (con `attn_output` en Q6_K), los parametros recurrentes SSM criticos se mantienen en F32 o BF16 para preservar la estabilidad numerica del camino recurrente, y la matriz de salida (`output.weight`) se conserva en Q6_K. La model card menciona el uso de imatrix (calibracion con matriz de importancia) y tecnicas etiquetadas como "ngram" y "ple".

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno (pipeline declarado como image-text-to-text, lo que implica capacidad multimodal de entrada imagen-texto en el modelo base).
- Procesamiento de imagenes junto con texto, segun el pipeline_tag del repositorio.
- Capacidades de codigo y matematicas: no documentadas explicitamente en la model card, pero esperables en un modelo Qwen de esta generacion.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: la model card promociona el agente V-Agent del mismo autor como entorno de ejecucion, pero no detalla capacidades agenticas nativas del modelo.
- Capacidades multilingues: no disponibles.
- Modo thinking: no documentado.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue en infraestructura de inferencia gestionada.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de 24 GB: la cuantizacion NanoPlus de 22,13 GiB permite cargar el modelo completo en una RTX 4090 o similar, habilitando asistentes conversacionales privados sin dependencia de la nube.
- Procesamiento de documentos con imagenes: gracias al pipeline image-text-to-text del modelo base, puede usarse para extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en flujos locales.
- Agente de escritorio con herramientas: integrado en V-Agent (el agente Windows del autor), el modelo puede ejecutar tareas sobre ficheros, busqueda web y comandos a traves de servidores MCP, aprovechando el soporte de llama.cpp con CUDA o Vulkan.
- Prototipado de aplicaciones MoE eficientes: con aproximadamente 3B parametros activos por token, es adecuado para experimentar con arquitecturas MoE hibridas en hardware modesto y medir el equilibrio entre calidad y coste computacional.
- Despliegue en servidores sin GPU dedicada: la version GGUF puede ejecutarse en CPU mediante llama.cpp, util para entornos de CI o servidores de validacion donde no hay acelerador disponible.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden contrastar la NanoPlus V3 (22,13 GiB) con la MiniPlus V3 (24,90 GiB) del mismo autor para medir el impacto de la precision mixta en tareas concretas.
- Chat multiusuario autoalojado: con licencia Apache 2.0, puede integrarse en servicios internos de atencion o documentacion sin restricciones de uso comercial derivadas de la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22,13 GiB solo para los pesos en la cuantizacion NanoPlus; anadir entre 2 y 8 GiB adicionales para la cache KV y buffers segun la longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB; en GPUs de 16 GB no cabe la version completa y requeriria offload parcial a RAM.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas de VRAM; tambien en sistemas con memoria unificada (Apple Silicon de 32 GB o superior, aunque el rendimiento dependera del ancho de banda).
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (agente del autor), y cualquier runtime compatible con GGUF; compatibilidad con vLLM u Ollama no documentada para esta arquitectura hibrida.
- Latencia y throughput: no disponibles; al ser un MoE con aproximadamente 3B parametros activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-APEX-I-NanoPlus-V3 (este) | 35B nominales, ~3B activos | No disponible | GGUF 22,13 GiB | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-APEX-I-MiniPlus-V3 | 35B nominales, ~3B activos | No disponible | GGUF 24,90 GiB | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen4-35B-A3B (base) | 55.518.065.792 reales | No disponible | Safetensors | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros desarrolladores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta incompleta: el mapa de tensores se corta en la fila de expertos enrutados y no se documentan contexto, idiomas ni datos de entrenamiento.
- El repositorio registra 0 descargas y 0 likes, y fue creado el 2026-12-04; no hay evidencia de uso comunitario ni validacion independiente de la calidad de la cuantizacion.
- Al ser una cuantizacion de un modelo base no documentado en detalle, la degradacion respecto al original en tareas de razonamiento largo o matematicas no esta medida.
- El pipeline declarado (image-text-to-text) implica procesamiento de imagenes, pero la cuantizacion GGUF puede no soportar el codificador visual completo segun el runtime; verificar antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados para este modelo ni para su base.
- La licencia Apache 2.0 se hereda del modelo base, pero el autor de la cuantizacion no ofrece garantias adicionales; el uso comercial esta permitido por licencia, aunque conviene revisar los terminos del modelo Qwen original.
- La promocion del agente V-Agent y del enlace de donaciones en la model card no constituye una evaluacion tecnica independiente.
- Compatibilidad con motores distintos de llama.cpp no verificada; las arquitecturas hibridas SSM-atencion pueden requerir versiones recientes del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-APEX-I-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version MiniPlus V3 del mismo autor: https://huggingface.co/IsValorum/Qwen4-35B-A3B-APEX-I-MiniPlus-V3-GGUF
- Agente V-Agent (GitHub): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
- Mapa de tensores completo: ./tensor-map.tsv (relativo al repositorio)

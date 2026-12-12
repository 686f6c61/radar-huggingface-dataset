# IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF

## Resumen

Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF es una cuantizacion GGUF del modelo base ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario IsValorum dentro de su serie de cuantizaciones APEX. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) derivado de la familia Qwen4, con un total de 55.518.065.792 parametros y aproximadamente 35B activos por token (segun la nomenclatura A3B del nombre), y esta orientado a tareas de razonamiento conversacional y procesamiento image-text-to-text.

La variante MiniPlus emplea una cuantizacion mixta quirurgica (mezcla de Q4_K, Q5_K, Q6_K, Q8_0 y BF16 por tensor) auditada directamente sobre el GGUF fisico, con un footprint de aproximadamente 14,39 GiB. La etiqueta "Abliterated" indica que se ha aplicado una modificacion de tipo abliteration (eliminacion de direcciones de rechazo) sobre el modelo base, lo que altera su comportamiento ante ciertas peticiones.

Es relevante ahora por su enfoque de cuantizacion selectiva: en lugar de aplicar una precision uniforme, se preservan en mayor precision (Q8_0, Q6_K, BF16) los tensores criticos (output, embeddings, proyecciones de atencion en capas seleccionadas y parametros del camino recurrente/SSM), mientras que otras proyecciones se comprimen a Q4_K. El resultado es un GGUF de ~14,39 GiB pensado para ejecutarse en llama.cpp en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM/recurrentes (hibrida, derivada de Qwen4) |
| Parametros totales | 55.518.065.792 (dato real de safetensors) |
| Parametros activos | aproximadamente 35B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: Q4_K, Q5_K, Q6_K, Q8_0, BF16 (etiquetas IQ3_S e IQ3_XXS presentes en tags, sin detalle en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con un componente hibrido: la model card menciona explicitamente tensores de tipo SSM y recurrentes (por ejemplo, `ple_conv1d.weight` en BF16) junto con proyecciones de atencion convencionales (`attn_q`, `attn_k`, `attn_v`, `attn_output`, `attn_qkv_gate`). La nomenclatura A3B sugiere aproximadamente 35B parametros activos sobre un total de 55,5B, lo que implica un enrutamiento MoE con un subconjunto de expertos activos por token.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o post-entrenamiento especifico. La variante "Abliterated" implica una modificacion post-entrenamiento orientada a suprimir direcciones de rechazo en el espacio de activaciones, aunque no se detalla la metodologia (la etiqueta "heretic" sugiere el uso de herramientas de abliteration de ese ecosistema). La cuantizacion MiniPlus se describe como "auditada desde el GGUF fisico", con una asignacion de precision por tensor documentada en un mapa completo (`tensor-map.tsv`).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Razonamiento (tag "reasoning" en la model card).
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text).
- Soporte de cuantizacion para inferencia local en llama.cpp.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: el autor distribuye V-Agent, un agente de escritorio Windows con siete servidores MCP que puede ejecutar este GGUF localmente, aunque la model card no detalla capacidades nativas de agente del modelo.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Asistente conversacional local en escritorio: el GGUF de ~14,39 GiB cabe en GPUs de consumo con 16-24 GB de VRAM, permitiendo un chatbot privado sin telemetria mediante llama.cpp o V-Agent.
- Procesamiento image-text-to-text: al declarar el pipeline image-text-to-text, puede emplearse para describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados, siempre que el runtime GGUF soporte el proyector multimodal correspondiente.
- Razonamiento con cadena de pensamiento en local: la etiqueta "reasoning" sugiere utilidad para tareas de resolucion de problemas paso a paso en entornos sin conexion.
- Integracion en V-Agent para flujos con herramientas: el agente del autor integra busqueda web DuckDuckGo, lectura de paginas, ejecucion de comandos y gestion de ficheros, usando este modelo como motor local de razonamiento.
- Prototipado de agentes MCP: los siete servidores MCP de V-Agent permiten conectar el modelo a herramientas externas (HTTP, Hugging Face, navegador autonomo) para pruebas de automatizacion.
- Experimentacion con cuantizacion selectiva: investigadores pueden comparar la calidad de MiniPlus (14,39 GiB) frente a NanoPlus (11,58 GiB) y MicroPlus (9,94 GiB) del mismo autor para estudiar el impacto de la precision por tensor en tareas de razonamiento.
- Despliegue en estaciones de trabajo sin GPU dedicada de gama alta: al ser GGUF con mezcla Q4_K/Q5_K, es viable en CPU con llama.cpp, aunque con latencia mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,39 GiB solo para los pesos en precision MiniPlus; con overhead de contexto KV cache, se recomienda 18-24 GB para contextos amplios.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB, con contexto limitado), A100/H100 para despliegues multi-usuario.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizacion MiniPlus; las variantes NanoPlus (11,58 GiB) y MicroPlus (9,94 GiB) amplian la compatibilidad a GPUs de 12 GB.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (Windows 10/11), Strata/PolyStrata y Strata Rust segun la model card; compatibilidad con endpoints declarada en los tags.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B VAL-APEX MiniPlus V3 Abliterated (este) | 55,5B totales, ~35B activos | no disponible | GGUF mixta, 14,39 GiB | Apache 2.0 | Abliterated, auditado por tensor |
| Swift-Qwen4-35B-A3B VAL-APEX NanoPlus V3 Abliterated | 55,5B totales | no disponible | GGUF mixta, 11,58 GiB | Apache 2.0 | Menor footprint, misma base |
| Swift-Qwen4-35B-A3B VAL-APEX MicroPlus V3 Abliterated | 55,5B totales | no disponible | GGUF mixta, 9,94 GiB | Apache 2.0 | Menor footprint, misma base |
| ukisai/Swift-Qwen4-35B-A3B (base) | 55,5B totales | no disponible | safetensors | Apache 2.0 | Sin abliteration, sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo del modelo, lo que puede reducir salvaguardas ante contenidos sensibles; no es adecuado para despliegues publicos sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que cuantifiquen este riesgo.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y chino (idiomas habituales de la familia Qwen) es incierto.
- Longitud de contexto no disponible; debe verificarse en el runtime antes de disenar flujos con contextos largos.
- La cuantizacion mixta puede degradar tareas especificas (por ejemplo, matematicas o codigo) respecto al modelo base en BF16; no hay evaluaciones publicadas.
- El modelo base es experimental (etiqueta "qwen4exp" en los tags) y su procedencia (ukisai) no esta verificada como organizacion oficial.
- El repo ocupa 107,4 GB en total; descargar solo el fichero GGUF deseado, no el repositorio completo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- La model card incluye enlaces a software de terceros (V-Agent, Ko-fi); verificar su procedencia antes de instalar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Variante Base MiniPlus: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante Base NanoPlus: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante Abliterated NanoPlus: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante Base MicroPlus: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante Abliterated MicroPlus: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Mapa por tensor: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF/blob/main/tensor-map.tsv
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (releases): https://github.com/IsValorum/V-Agent/releases/latest
- V-Agent (arquitectura): https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum

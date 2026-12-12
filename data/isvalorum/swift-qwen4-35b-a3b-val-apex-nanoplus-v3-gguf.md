# IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF

## Resumen

Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF es una cuantización GGUF del modelo base ukisai/Swift-Qwen4-35B-A3B, publicada por IsValorum dentro de su serie de cuantizaciones APEX. El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) derivado de la familia Qwen4, con 55.518.065.792 parámetros totales en safetensors y una designación comercial de "35B-A3B" que sugiere aproximadamente 3 mil millones de parámetros activos por token. Esta variante concreta, NanoPlus, ocupa 11,58 GiB en disco y emplea cuantizaciones mixtas que combinan tipos IQ2/IQ3 con tensores seleccionados en Q4_K, Q5_K, Q6_K, Q8_0 y BF16.

El interés de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño total en hardware de consumo mediante una asignación quirúrgica de precisión por tensor: se preservan en alta precisión las proyecciones de atención (Q8_0) y los tensores globales de salida y embeddings (Q6_K/Q5_K), mientras que las proyecciones de atención y los expertos se comprimen con tipos IQ2 e IQ3. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada, y el modelo incluye un modo de razonamiento explícito (etiquetas think) según las etiquetas de la model card.

La licencia es Apache 2.0, heredada del modelo base, y el autor distribuye además una herramienta propia (V-Agent) para ejecutar GGUF localmente en Windows. El repositorio tiene 116,8 GB de tamaño total (incluye múltiples archivos de cuantización) y fue creado el 11 de diciembre de 2026. No se han publicado idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE); incluye componentes SSM/recurrentes (tensores `ple_conv1d`) |
| Parámetros totales | 55.518.065.792 (55,5 B) |
| Parámetros activos | Aproximadamente 3 B (según la designación "A3B"; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ2_XXS, IQ2_S, IQ3_XXS (etiquetas); mezcla auditada con Q4_K, Q5_K, Q6_K, Q8_0 y BF16 en tensores seleccionados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con componentes híbridos: la model card menciona tensores de tipo SSM y recurrentes (`ple_conv1d`, `ple_ke`, presumiblemente relacionados con capas de estado recurrente o path parallel), junto con proyecciones de atención convencionales (`attn_q`, `attn_k`, `attn_v`, `attn_output`) y una proyección combinada `attn_qkv_gate` presente en 30 capas. La numeración de capas llega hasta `blk.39`, lo que indica al menos 40 bloques. El número total de parámetros (55,5 B) con una designación de 3 B activos implica un ratio de activación muy bajo, típico de MoE con muchos expertos poco activados por token.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card del repositorio cuantizado no documenta el proceso de entrenamiento original. La innovación técnica destacable de esta publicación es la cuantización quirúrgica por tensor: las proyecciones de atención en capas alternas (bloques 3, 7, 11... hasta 39, en pasos de 4) se mantienen en Q8_0, los embeddings en Q5_K, la capa de salida en Q6_K y el tensor recurrente `ple_conv1d` en BF16, mientras el resto se comprime con tipos IQ2/IQ3. El autor declara que las cuantizaciones se calcularon de forma independiente en clústeres cloud financiados de su bolsillo, e incluye un mapa completo por tensor en `tensor-map.tsv`.

## Capacidades

- Generación de texto conversacional y razonamiento explícito mediante etiquetas think (modo de pensamiento declarado en las etiquetas del modelo).
- Procesamiento de entrada multimodal image-text-to-text (pipeline declarado), aunque no se detalla la arquitectura del adaptador visual en la información disponible.
- Razonamiento multi-paso y matemáticas, inferido de la etiqueta "reasoning".
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card, pero la integración con V-Agent y sus servidores MCP sugiere flujos de agente con herramientas.
- Capacidades multilingües: no disponible.
- Ejecución local en llama.cpp (CUDA, Vulkan, CPU) mediante GGUF.
- Compatible con endpoints ("endpoints_compatible" en las etiquetas).

## Casos de uso

- Asistente de razonamiento local en estaciones de trabajo con GPU de consumo: el modelo puede ejecutarse en 11,58 GiB, lo que permite desplegarlo en tarjetas con 12-16 GB de VRAM y usarlo para tareas de análisis y resolución de problemas con modo de pensamiento activado.
- Agente de escritorio con herramientas: a través de V-Agent y sus siete servidores MCP (archivos, comandos, búsqueda web DuckDuckGo, navegador autónomo, descargas HTTP), el modelo puede orquestar acciones sobre el sistema local manteniendo la inferencia en la máquina del usuario.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o páginas escaneadas combinándola con razonamiento textual.
- Prototipado de pipelines RAG en local: su tamaño reducido en disco y su compatibilidad con llama.cpp permiten integrarlo en entornos de desarrollo sin GPU de datacenter, con verificación SHA-256 de los pesos al descargarlos.
- Evaluación comparativa de cuantizaciones: la familia VAL-APEX ofrece cinco niveles (MiniPlus, NanoPlus, MicroPlus y variantes abliterated), lo que permite medir el impacto de la compresión IQ2/IQ3 frente a Q4/Q8 en la misma tarea.
- Educación e investigación: útil para estudiar el comportamiento de modelos MoE híbridos con componentes SSM en hardware asequible, y para reproducir experimentos de cuantización quirúrgica por tensor.
- Despliegue en entornos con requisitos de privacidad: la inferencia local sin telemetría (según V-Agent) encaja en escenarios donde los datos no pueden salir de la máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,58 GiB de pesos en la variante NanoPlus, más overhead de contexto KV; se recomienda un mínimo de 12-14 GB de VRAM para contexto corto y 16 GB o más para contextos largos.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), RTX 3090 (24 GB); en el segmento profesional, A100 y H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con cuantización NanoPlus; la variante MicroPlus (9,94 GiB) amplía la compatibilidad a GPUs de 10-12 GB.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (Windows 10/11), y cualquier frontend compatible con GGUF (LM Studio, Unsloth Studio según la model card). No se menciona soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B VAL-APEX NanoPlus (este) | 55,5 B | ~3 B | No disponible | Apache 2.0 | GGUF (11,58 GiB) | Cuantización quirúrgica IQ2/IQ3 con tensores selectos en Q8_0/BF16 |
| Swift-Qwen4-35B-A3B VAL-APEX MiniPlus | 55,5 B | ~3 B | No disponible | Apache 2.0 | GGUF (14,39 GiB) | Mayor huella, presumiblemente mayor fidelidad de cuantización |
| Swift-Qwen4-35B-A3B VAL-APEX MicroPlus | 55,5 B | ~3 B | No disponible | Apache 2.0 | GGUF (9,94 GiB) | Menor huella, mayor compresión |
| Modelo base ukisai/Swift-Qwen4-35B-A3B | 55,5 B | ~3 B | No disponible | Apache 2.0 | Safetensors | Pesos sin cuantizar, referencia de calidad |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes ni frente a modelos de otras familias.

## Limitaciones y advertencias

- La cuantización IQ2/IQ3 puede degradar la calidad en tareas sensibles a precisión numérica (matemáticas, código) en comparación con el modelo base en BF16; la asignación quirúrgica mitiga pero no elimina esta pérdida.
- No se han publicado evaluaciones de sesgo, alucinación ni robustez para este modelo ni para su base.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento adecuado fuera del inglés o el chino sin verificación empírica.
- La longitud de contexto no está especificada, lo que impide planificar despliegues con ventanas largas sin pruebas previas.
- El pipeline image-text-to-text está declarado, pero no se detalla el adaptador visual ni sus requisitos; la funcionalidad multimodal debe validarse antes de usarla en producción.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base y de los datos de entrenamiento originales antes de un uso comercial.
- El repositorio incluye múltiples archivos de cuantización (116,8 GB en total); es necesario seleccionar el archivo correcto y verificar su SHA-256 para evitar descargas corruptas.
- El autor promociona su propia herramienta V-Agent; la integración con ella no implica auditoría independiente de la calidad del modelo.
- El modelo tiene 0 descargas en el momento de la ficha, por lo que no existe validación comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Variante MiniPlus: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante NanoPlus abliterated: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Herramienta V-Agent: https://github.com/IsValorum/V-Agent
- Descargas de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum

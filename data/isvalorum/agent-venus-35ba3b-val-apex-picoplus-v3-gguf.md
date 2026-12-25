# IsValorum/Agent-Venus-35BA3B-VAL-APEX-PicoPlus-V3-GGUF

## Resumen

Agent-Venus-35BA3B es un modelo de lenguaje multimodal (texto e imagen) con arquitectura MoE desarrollado por inclusionAI. Sobre ese modelo base, el usuario IsValorum publica esta variante cuantizada en formato GGUF dentro de su serie APEX, bautizada como PicoPlus V3. La cuantizacion se ha generado con un mapa de precision por tensor auditado (imatrix) y esta pensada para ejecutarse en llama.cpp y en el escritorio V-Agent del propio autor.

El modelo combina capas de atencion con capas SSM/recurrentes, tal y como revelan los tensores auditados del GGUF (tensores `ssm_a`, `ssm_beta_alpha`, `attn_qkv_gate`, entre otros). El nombre indica 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, lo que permite un despliegue relativamente asequible a pesar del tamano. La variante PicoPlus ocupa 8,75 GiB en disco, la mas ligera de la familia VAL-APEX V3, y el repositorio completo suma 60,4 GB al incluir multiples cuantizaciones.

Es relevante ahora porque permite ejecutar localmente un modelo de agentes multimodal en GPU de consumo, con soporte para flujos de agentes a traves de V-Agent y siete servidores MCP integrados. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion y capas SSM/recurrentes (deducido de los tensores del GGUF) |
| Parametros totales | 35B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | 3B aproximados (segun el sufijo A3B del nombre; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla de precision por tensor: Q8_0, Q6_K, Q5_K, Q4_K, BF16 y F32 (variante PicoPlus de 8,75 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Agent-Venus-35BA3B, un MoE multimodal de tipo image-text-to-text. El mapa de tensores del GGUF cuantizado muestra una estructura hibrida: capas de atencion (proyecciones `attn_q`, `attn_k`, `attn_v`, `attn_output` y `attn_qkv_gate`) combinadas con parametros del camino recurrente/SSM (`ssm_a`, `ssm_beta_alpha`, `ple_conv1d`, `ple_key`, `ple_value`). Esta mezcla sugiere un diseno tipo Mamba o hibrido atencion-SSM, aunque la model card no detalla la arquitectura exacta, el numero de tokens de entrenamiento ni si se aplico RLHF o DPO.

La innovacion destacable de esta publicacion es el proceso de cuantizacion APEX: un mapa de precision quirurgico por tensor, auditado y generado con imatrix sobre clusters de computo en la nube financiados por el autor. Los tensores globales usan Q6_K (`output.weight`) y Q4_K (`token_embd.weight`); las proyecciones de atencion se mantienen en Q8_0 o Q5_K en capas concretas; y los parametros del camino recurrente se conservan en BF16 o F32 para preservar la precision del estado. Esta asignacion selectiva busca reducir el impacto de la cuantizacion sobre la calidad frente a cuantizaciones uniformes.

## Capacidades

- Generacion de texto y procesamiento de imagenes (pipeline image-text-to-text).
- Razonamiento y ejecucion de tareas de agente, con flujos de varios pasos.
- Soporte de tool calling y function calling a traves de V-Agent y sus siete servidores MCP (archivos, comandos, busqueda web DuckDuckGo, navegador autonomo, escritorio, descargas HTTP y Hugging Face).
- Capacidades multilingues: no detalladas en la informacion disponible.
- Capacidad de agente multimodal: combinacion de entradas de texto e imagen en flujos de trabajo locales.
- Integracion con llama.cpp (CUDA, Vulkan y CPU) y con motores locales adicionales de V-Agent (Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya).

## Casos de uso

- Agente de escritorio en Windows: ejecutar Agent-Venus-35BA3B en local dentro de V-Agent, con siete servidores MCP para automatizar gestion de archivos, comandos y navegacion web sin depender de la nube.
- Asistente de programacion local: con 8,75 GiB de huella, el modelo cabe en una GPU de 12 GB y puede usarse para generar y revisar codigo mediante llama.cpp en un equipo de desarrollo sin enviar codigo a servidores externos.
- Automatizacion de busqueda e investigacion: utilizar el servidor MCP de DuckDuckGo y lectura de paginas para resumir fuentes y elaborar informes multi-paso.
- Procesamiento de documentos e imagenes: el pipeline image-text-to-text permite extraer e interpretar informacion de capturas o imagenes junto a texto en flujos de trabajo locales.
- Descarga y gestion de modelos desde Hugging Face: a traves de MCP, con verificacion SHA-256, para construir un catalogo local con estimaciones de ajuste al hardware.
- Prototipado de agentes en entornos aislados: los espacios de trabajo aislados y las aprobaciones por accion de V-Agent permiten probar agentes autonomos sobre ficheros y comandos de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la variante PicoPlus: aproximadamente 8,75 GiB de pesos; con overhead de contexto y KV cache, unos 10-12 GB segun longitud de contexto.
- GPU recomendadas para PicoPlus: RTX 3090, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100. Cabe en GPU de consumo de 12 GB o superior.
- Otras variantes de la familia: MicroPlus 9,94 GiB, NanoPlus 11,58 GiB, MiniPlus 14,39 GiB (requieren mas VRAM cuanto mayor sea la huella).
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent para Windows 10/11, y los motores Strata/PolyStrata, Strata Rust y Project Maya del ecosistema del autor.
- Latencia y throughput: no disponibles (no publicados en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agent-Venus-35BA3B VAL-APEX PicoPlus V3 | 35B totales / ~3B activos (segun nombre) | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Agent-Venus-35BA3B VAL-APEX MicroPlus V3 | 35B / ~3B activos | no disponible | Apache 2.0 | GGUF, 9,94 GiB |
| Agent-Venus-35BA3B VAL-APEX NanoPlus V3 | 35B / ~3B activos | no disponible | Apache 2.0 | GGUF, 11,58 GiB |
| inclusionAI/Agent-Venus-35BA3B (base) | 35B / ~3B activos | no disponible | Apache 2.0 | Pesos originales |

No se dispone de datos de rendimiento comparativos entre estas variantes ni frente a modelos de otra familia en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha documentado ninguno en la model card.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas para esta cuantizacion.
- La cuantizacion Q4/Q5 en algunos tensores puede degradar la calidad respecto al modelo base en BF16; no se han publicado metricas de perdida de calidad.
- Longitud de contexto e idiomas soportados no estan especificados: hay que verificarlos contra el modelo base antes de usarlo en produccion.
- La model card no detalla la arquitectura exacta, el entrenamiento ni los datos utilizados.
- Aunque la licencia es Apache 2.0, la model card del modelo base debe revisarse por si anade restricciones adicionales.
- El repo ocupa 60,4 GB: hay que descargar solo los ficheros de la variante deseada para no consumir espacio innecesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-PicoPlus-V3-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Variante MiniPlus: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-MicroPlus-V3-GGUF
- Proyecto V-Agent: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum

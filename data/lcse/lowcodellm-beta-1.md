# LCSE/LowCodeLLM-Beta-1

## Resumen

LowCodeLLM Beta 1 es un modelo de lenguaje especializado en desarrollo low-code sobre Mendix y su lenguaje MDL (Mendix Definition Language), desarrollado por LCSE. Se construye a partir de Qwen4-35B-A3B (licencia Apache-2.0) mediante poda de expertos (se retienen 160 de los 256 expertos por capa MoE) y la fusión de un adaptador LoRA entrenado sobre Mendix/MDL. El resultado es un modelo orientado a ejecución local en GPU NVIDIA de 16 GB o 24 GB, con el objetivo de que proyectos y prompts permanezcan en la máquina del usuario.

El modelo se distribuye exclusivamente en formato GGUF (dos variantes de cuantización del mismo modelo: Q4_K_XL para 24 GB e IQ4_XS para 16 GB) y está pensado para funcionar con Ollama o llama.cpp, exponiendo una API compatible con OpenAI. Su propuesta de valor es doble: por un lado, comprensión del dominio Mendix/MDL (propuesta de scripts MDL, asistencia en tareas de toolchain como `mxcli` y `mx check`); por otro, servir como motor de agentes que usan herramientas dentro de flujos de desarrollo Mendix.

Se trata de una versión beta explícita, no de software de producción. El autor reporta mejoras medibles frente al modelo base podado en tareas Mendix (33/48 tareas resueltas con cierre limpio en 48/48 ejecuciones, 49 % menos tokens, 1,85× más rápido y 17/24 tareas difíciles frente a 13/24 del base), pero advierte de fallos ocasionales: falsos positivos de éxito, omisión de comprobaciones, errores de lógica de negocio y cambios no intencionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con poda de expertos a 160/256 por capa y LoRA fusionado |
| Parametros totales | 43.987.044.224 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens por defecto; verificado hasta 98.304 tokens (96k) en la variante de 16 GB con llama.cpp; Strata probado hasta 131.072 |
| Tipos de cuantizacion | GGUF: UD-Q4_K_XL-k160e (variante 24 GB) e IQ4_XS-k160e (variante 16 GB); KV cache q8_0 en los comandos de ejemplo |
| Idiomas soportados | en, pl |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards por variante: `-00001-of-00002` y `-00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). Sobre esa base se aplican dos transformaciones: poda de expertos, reteniendo 160 de los 256 expertos por capa MoE, y fusión de un adaptador LoRA entrenado específicamente en Mendix/MDL. El perfil de expertos resultante (40 capas × 256 expertos, con 160 activos) se documenta en el fichero `expert-profile-40x256.bin` que requiere el runtime Strata para cargar el modelo.

Un detalle técnico relevante es la separación de shards: el segundo shard (`-00002-of-00002`) contiene los embeddings de token por capa (PLE/engram) y se ubica en memoria de host mediante el flag `-ot per_layer_token_embd=CPU`, lo que permite ejecutar el modelo en GPUs de 16 GB y 24 GB con contexto largo. El autor menciona decodificación especulativa MTP (multi-token prediction) embebida en el paquete de Ollama (`draft_num_predict 1`) y un `reasoning-budget` configurable (2.048 por defecto en los comandos de llama.cpp). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el dominio de desarrollo Mendix/MDL: propuesta de scripts MDL y comprensión de conceptos de la plataforma Mendix.
- Soporte de tool calling / function calling: el autor reporta que las llamadas a herramientas funcionaron con Strata a 65.536, 98.304 y 131.072 tokens de contexto.
- Actuación como modelo de agentes con herramientas: orientado a agentes que operan sobre toolchain Mendix (`mxcli`, `mx check`, Mendix 11.17.0).
- Modo de razonamiento (etiquetas think) con presupuesto configurable (`--reasoning-budget`, `--think=false` en CLI).
- Capacidades multilingües limitadas a inglés y polaco según los metadatos.
- Decodificación especulativa MTP embebida en el paquete de Ollama.
- API compatible con OpenAI a través de `llama-server` y de Ollama; Strata añade compatibilidad con API de OpenAI y Anthropic.

## Casos de uso

- Asistencia en desarrollo Mendix local: el modelo propone scripts MDL y explica conceptos de Mendix mientras proyectos y prompts permanecen en la máquina del desarrollador, sin enviar código a servicios externos. Adecuado por su especialización de dominio y su ejecución en GPU de 16-24 GB.
- Agente de toolchain Mendix: integrado como motor de un agente que invoca `mxcli` y `mx check` para inspeccionar, editar y validar proyectos. El autor reporta 33/48 tareas resueltas con cierre limpio en 48/48 ejecuciones usando la variante de 24 GB.
- Generación one-shot de MDL válido: sin hoja de referencia, el modelo generó MDL válido en 22/37 tareas one-shot frente a 10/37 del base, lo que lo hace útil para prototipado rápido de definiciones MDL.
- Automatización de tareas difíciles de Mendix: 17/24 tareas difíciles resueltas frente a 13/24 del base, con 49 % menos tokens y 1,85× más velocidad, lo que reduce coste y latencia en pipelines de agente.
- Contexto largo para proyectos grandes: con 65.536 tokens por defecto y hasta 98.304 verificados en 16 GB (y 131.072 en Strata), puede cargar ficheros MDL extensos, documentación y trazas de herramienta en una sola ventana.
- Despliegue local con API compatible con OpenAI: mediante `llama-server` u Ollama, se puede integrar en herramientas internas que ya hablan el protocolo OpenAI sin infraestructura en la nube.
- Evaluación comparativa de agentes sobre Mendix: el modelo sirve como baseline reproducible en banco de pruebas propio (48 tareas reportadas) para medir mejoras de prompts, herramientas o cuantizaciones.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no son benchmarks estándar publicados, sino resultados de su suite de tareas Mendix):

| Metrica | LowCodeLLM Beta 1 (24 GB) | Base podado |
|---|---|---|
| Tareas Mendix resueltas con cierre limpio | 33/48 (48/48 ejecuciones limpias) | no disponible |
| Tareas difíciles resueltas | 17/24 | 13/24 |
| MDL válido one-shot sin hoja de referencia | 22/37 | 10/37 |
| Uso de tokens | 49 % menos | referencia |
| Velocidad | 1,85× más rápido | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: variante Q4_K_XL para GPU de 24 GB (descarga combinada de 27,98 GB); variante IQ4_XS para GPU de 16 GB (descarga combinada de 25,26 GB). El segundo shard (PLE/engram) se descarga a memoria de host con `-ot per_layer_token_embd=CPU`, por lo que se necesita RAM adicional para el sistema operativo y el runtime.
- GPU recomendadas: RTX 5060 Ti 16 GB probada con Strata en Ubuntu 24.04 con 16 GB de RAM; el autor indica GPU NVIDIA de 16 GB o 24 GB como objetivo.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB y 24 GB con las cuantizaciones indicadas.
- Opciones de despliegue: Ollama (`lcse/lowcodellm:beta-1-iq4-xs` y `lcse/lowcodellm:beta-1-q4-k-xl`), llama.cpp (build b13034 o superior; b13356 para 96k de contexto) y Strata 0.2.38 / engine 0.1.89 (experimental, solo variante de 16 GB).
- Latencia y throughput: no se publican cifras absolutas; solo la mejora relativa de 1,85× frente al base podado y el 49 % menos de tokens.
- Contexto por hardware: 65.536 tokens por defecto; 98.304 verificados en 16 GB con llama.cpp; 131.072 probados con Strata (búsqueda de código oculto en prompts de 59.792, 87.719 y 120.724 tokens, una ejecución por longitud).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LowCodeLLM Beta 1 | 43,99 B totales (MoE podado 160/256) | 65.536 por defecto; hasta 98.304 verificado | Mendix/MDL, agentes con herramientas | Apache-2.0 | GGUF en Hugging Face, Ollama |
| Qwen4-35B-A3B (base) | 35 B clase A3B (MoE 256 expertos) | no disponible | Propósito general | Apache-2.0 | Hugging Face |
| Base podado (160/256) | 43,99 B totales | no disponible | Propósito general podado | Apache-2.0 | no disponible como release separado |

La comparación directa con alternativas de la misma categoría (modelos especializados en low-code/Mendix) no está disponible en la información proporcionada. Frente al base Qwen4-35B-A3B, el autor reporta ventajas en tareas Mendix (33/48 frente a base podado, 17/24 frente a 13/24 en difíciles, 22/37 frente a 10/37 en MDL one-shot) y en eficiencia (49 % menos tokens, 1,85× más rápido).

## Limitaciones y advertencias

- Es una versión beta explícita, no software de producción: el autor advierte de que puede afirmar éxito cuando queda un problema, detenerse antes de comprobar un detalle, cometer errores de lógica de negocio o cambiar algo de forma no intencionada.
- Recomendación operativa del autor: ejecutar sobre una copia, revisar los diffs y pasar `mx check` y pruebas de comportamiento antes de aplicar cambios.
- Riesgo de alucinación en la generación de MDL y en la evaluación de resultados de herramientas; los benchmarks reportados son de la suite propia del autor, no de terceros.
- Idiomas soportados limitados a inglés y polaco; no se declara soporte de español.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B (también Apache-2.0); conviene revisar las condiciones del modelo base.
- El repositorio no incluye harness ni instalador: la inspección de proyectos, las ediciones y la validación requieren herramientas separadas.
- Strata es experimental y no reconoce el modelo podado por nombre: requiere el fichero de perfil `expert-profile-40x256.bin` con ese nombre exacto; sin él, el motor se detiene al cargar. No probado en Windows, ni con MTP, ni con la variante de 24 GB, ni en sesiones de agente largas, ni con la suite Mendix bajo Strata.
- El segundo shard GGUF consume memoria de host; hay que reservar RAM adicional para el sistema operativo y el runtime.
- La cuantización IQ4_XS y Q4_K_XL difieren ligeramente en resultados de benchmark, no en nivel de capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LCSE/LowCodeLLM-Beta-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de Ollama: https://ollama.com/lcse/lowcodellm
- Descarga de Ollama: https://ollama.com/download
- Runtime Strata: https://github.com/Niko1221/Strata

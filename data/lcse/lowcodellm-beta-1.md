# LCSE/LowCodeLLM-Beta-1

## Resumen

LowCodeLLM Beta 1 es un modelo de lenguaje especializado en desarrollo low-code para la plataforma Mendix y su lenguaje MDL (Mendix Definition Language), desarrollado por LCSE. Se construye sobre el modelo base Qwen4-35B-A3B (Apache-2.0) mediante poda de expertos en las capas MoE (se retienen 160 de 256 expertos por capa) y la fusión de un adaptador LoRA entrenado específicamente en conceptos y scripts de Mendix/MDL. El resultado es un modelo orientado a ejecución local en GPU NVIDIA de 16 GB o 24 GB mediante Ollama o llama.cpp, de modo que los proyectos y prompts permanecen en la máquina del usuario.

El modelo se distribuye en formato GGUF con dos variantes de cuantización del mismo modelo base: Q4_K_XL (orientada a GPUs de 24 GB) e IQ4_XS (orientada a GPUs de 16 GB). Según la model card, un agente basado en la variante de 24 GB resolvió 33 de 48 tareas de Mendix con finalización limpia en 48 de 48 ejecuciones, empleó un 49 % menos de tokens y fue 1,85 veces más rápido que el modelo base podado. Es relevante ahora porque permite automatizar tareas de desarrollo Mendix con un modelo que cabe en hardware de consumo, sin enviar código o prompts a servicios en la nube.

Se trata de una versión beta, no de software de producción. El autor advierte explícitamente de que el modelo puede declarar éxito cuando queda algún problema pendiente, detenerse antes de comprobar un detalle, cometer errores de lógica de negocio o modificar algo de forma no intencionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atención estándar; modelo base Qwen4-35B-A3B |
| Parametros totales | 43.987.044.224 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens por defecto; verificado hasta 98.304 tokens (96k) en la variante IQ4_XS con llama.cpp |
| Tipos de cuantizacion | GGUF: UD-Q4_K_XL-k160e (24 GB) e IQ4_XS-k160e (16 GB) |
| Idiomas soportados | inglés (en) y polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por variante) |

## Arquitectura y entrenamiento

LowCodeLLM Beta 1 parte de Qwen4-35B-A3B, un transformer con capas de mezcla de expertos (MoE). Sobre esa base se aplican dos transformaciones: poda de expertos, reteniendo 160 de los 256 expertos por capa MoE, y fusión de un adaptador LoRA entrenado con datos de Mendix y MDL. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

El modelo aprovecha dos innovaciones técnicas del stack de inferencia. Por un lado, incluye decodificación especulativa MTP (multi-token prediction) embebida, configurable con `draft_num_predict 1` en Ollama o `--spec-type draft-mtp --spec-draft-n-max 1` en llama.cpp. Por otro, la variante GGUF divide los pesos en dos shards: el primero selecciona el modelo y el segundo contiene embeddings por capa (PLE/engram) que se descargan a memoria host mediante `-ot per_layer_token_embd=CPU`. El modelo soporta modo de razonamiento (etiquetas think) con un presupuesto configurable (`--reasoning-budget 2048`).

## Capacidades

- Generación de texto y razonamiento orientado a desarrollo de software.
- Comprensión de conceptos Mendix y del lenguaje MDL: propone scripts MDL y entiende la estructura de proyectos Mendix.
- Actuación como modelo tras agentes con uso de herramientas (tool calling) en el ecosistema Mendix, incluyendo `mxcli` y `mx check`.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y presupuesto de razonamiento configurable.
- Capacidades conversacionales multi-turno con contexto de 65.536 tokens (hasta 98.304 en la variante de 16 GB).
- Multilingüe limitado a inglés y polaco según los metadatos del modelo.
- Decodificación especulativa MTP integrada para acelerar la generación.
- API compatible con OpenAI a través de `llama-server` y Ollama.

## Casos de uso

- Generación de scripts MDL para proyectos Mendix: el modelo propone scripts MDL válidos a partir de descripciones en lenguaje natural, lo que según la model card logró 22 de 37 tareas one-shot frente a 10 de 37 del modelo base sin hoja de referencia.
- Agente de desarrollo Mendix con uso de herramientas: integrado con `mxcli` y `mx check`, el modelo puede inspeccionar proyectos, proponer cambios y validarlos; en pruebas con la cadena de herramientas real resolvió 33 de 48 tareas con finalización limpia.
- Asistente de revisión y validación de proyectos Mendix: el modelo puede ejecutarse localmente para revisar diffs y ejecutar comprobaciones antes de aplicar cambios a un proyecto.
- Automatización de tareas de refactorización en Mendix: con contexto de 65.536 tokens puede manejar archivos y módulos extensos de un proyecto en una sola ventana.
- Desarrollo asistido con privacidad de código: al ejecutarse en GPU local (16 GB o 24 GB) con Ollama o llama.cpp, el código y los prompts no salen de la máquina, lo que encaja en entornos con requisitos de confidencialidad.
- Prototipado rápido de lógica de negocio en MDL: útil para generar borradores de lógica que luego se revisan manualmente, dado el carácter beta del modelo.
- Evaluación de agentes de código en pipelines internos: la API compatible con OpenAI de `llama-server` permite integrar el modelo en harnesses de evaluación o CI internos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan el modelo con su base podado en tareas de Mendix:

| Metrica | LowCodeLLM Beta 1 (24 GB) | Base podado |
|---|---|---|
| Tareas Mendix resueltas (de 48) | 33/48 | no disponible |
| Ejecuciones con finalización limpia | 48/48 | no disponible |
| Tareas duras resueltas (de 24) | 17/24 | 13/24 |
| MDL válido one-shot sin hoja de referencia (de 37) | 22/37 | 10/37 |
| Reducción de tokens | 49 % menos | referencia |
| Velocidad relativa | 1,85× más rápido | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14.025 MiB en la variante IQ4_XS a 65.536 de contexto (RTX A4000 16 GB, con 2,3 GiB libres); 15.031 MiB tras carga a 98.304 de contexto; 16.602 MiB en la variante Q4_K_XL a 65.536 de contexto (RTX 3090 24 GB).
- GPU recomendadas: RTX 3090 24 GB para la variante Q4_K_XL; RTX A4000 16 GB para la variante IQ4_XS. Cualquier GPU NVIDIA con 16 GB o 24 GB de VRAM es el objetivo declarado.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB y 24 GB; la variante IQ4_XS está pensada para 16 GB.
- Opciones de despliegue: Ollama (`ollama run lcse/lowcodellm:beta-1-iq4-xs` o `beta-1-q4-k-xl`) y llama.cpp (build b13034 o superior; b13356 para 96k de contexto). `llama-server` expone una API compatible con OpenAI.
- Latencia y throughput: en RTX 3090 con Q4_K_XL a 65.536 de contexto, ~83 tok/s de mediana con MTP desactivado y ~110 tok/s con MTP activado a 170 W (~611 tok/s de prompt). En RTX A4000 con IQ4_XS a 65.536, ~70,7 tok/s de generación y ~1.946 tok/s de prompt; a 98.304, 80,9-89,6 tok/s de generación y 1.846-2.124 tok/s de prompt.
- Memoria host adicional: el segundo shard GGUF (embeddings por capa) se descarga a memoria del sistema con `-ot per_layer_token_embd=CPU`; hay que reservar memoria host para el sistema operativo y el runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LowCodeLLM Beta 1 | 43.987.044.224 (MoE, 160/256 expertos) | 65.536 (hasta 98.304 verificado) | Mendix / MDL | Apache-2.0 | GGUF en Hugging Face y Ollama |
| Qwen4-35B-A3B (base) | 35B clase A3B (MoE) | no disponible | Propósito general | Apache-2.0 | Hugging Face |
| Base podado (160/256 expertos) | no disponible | no disponible | Propósito general | Apache-2.0 | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de propósito general de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una versión beta, no software de producción: el autor recomienda ejecutarlo sobre una copia, revisar los diffs y pasar `mx check` y pruebas de comportamiento antes de aplicar cambios.
- Puede declarar éxito cuando queda algún problema pendiente.
- Puede detenerse antes de comprobar un detalle faltante.
- Puede cometer errores de lógica de negocio.
- Puede modificar algo de forma no intencionada.
- Idiomas soportados limitados a inglés y polaco según los metadatos; no se declara soporte de español.
- La licencia Apache-2.0 permite uso comercial, pero el estado beta y los riesgos anteriores deben tenerse en cuenta en producción.
- El servidor proporciona solo inferencia; la inspección de proyectos, las ediciones y la validación requieren herramientas separadas y no se incluye harness ni instalador en esta release.
- Requiere llama.cpp build b13034 o superior (b13356 para 96k de contexto) y memoria host adicional para el segundo shard GGUF.
- El rendimiento depende fuertemente de la decodificación especulativa (MTP) y del límite de potencia de la GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LCSE/LowCodeLLM-Beta-1
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de Ollama: https://ollama.com/lcse/lowcodellm
- Descarga de Ollama: https://ollama.com/download
- Los resultados de búsqueda web no contienen enlaces relevantes al modelo; los resultados sobre "LCSE" corresponden a ligas deportivas y no guardan relación con este proyecto.

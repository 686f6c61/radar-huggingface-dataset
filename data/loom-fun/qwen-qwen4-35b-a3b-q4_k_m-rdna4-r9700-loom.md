# loom-fun/Qwen-Qwen4-35B-A3B-Q4_K_M-RDNA4-R9700-loom

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture of Experts con 35 mil millones de parametros totales y 3 mil millones activos por token, segun la nomenclatura del checkpoint base `loom-fun/Qwen4-35B-A3B-GGUF`. El paquete que nos ocupa, publicado por `loom-fun`, no contiene pesos nuevos: es un artefacto de despliegue en formato Loom (programas `.loom` y un `model.json`) generado a partir del GGUF original cuantizado en Q4_K_M, optimizado especificamente para la GPU AMD Radeon AI PRO R9700 (arquitectura RDNA 4, `gfx1201`).

La relevancia de este lanzamiento es de infraestructura mas que de modelado: demuestra que el checkpoint puede servirse integramente en VRAM en una GPU de consumo profesional AMD con una ventana de contexto de 262.144 tokens, incluyendo entrada de imagen, decodificacion especulativa MTP de profundidad 3 y un servidor compatible con la API de OpenAI. El paquete incluye mediciones reales sobre hardware (prefill de 4.820 tok/s, decodificacion de 114,6 tok/s con contexto casi lleno), lo que lo convierte en una referencia util para quien quiera evaluar el rendimiento de inferencia local de un MoE multimodal de este tamano en RDNA 4.

La licencia declarada es MIT y el pipeline es `image-text-to-text`. La informacion disponible no detalla la composicion del dataset de entrenamiento ni los idiomas soportados; los datos tecnicos proceden del `model.json`, del README del autor y de las mediciones incluidas en el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con proyector de vision; decodificacion especulativa MTP (multi-token prediction) |
| Parametros totales | 35B (35 mil millones) |
| Parametros activos | 3B (3 mil millones) por token |
| Longitud de contexto | 262.144 tokens por peticion (preset `chat-r9700`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas Loom (`.loom`) con `model.json`, `tokenizer.json` y `llm_config.json` |
| Salida maxima | 65.536 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Hardware objetivo | AMD Radeon AI PRO R9700 (RDNA 4, `gfx1201`) |
| Presupuesto de memoria de servicio | 33.800.000.000 bytes (~31,5 GiB) |
| Version del runtime | `hrx-loom` 0.3.0 (hrx-system `e2c41a7`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos, lo que reduce el coste computacional por token a la vez que mantiene una capacidad de representacion propia de un modelo mucho mayor. Incorpora un proyector de vision independiente en BF16 que permite entrada de imagen en formato `image_url` al estilo de la API de OpenAI. El paquete Loom no modifica los pesos: genera kernels y programas especificos para `gfx1201` a partir del GGUF Q4_K_M original mediante el flujo `loom-skills`.

La innovacion tecnica destacable en este artefacto es la integracion de decodificacion especulativa basada en MTP con profundidad 3, activada por defecto, y una gestion de memoria por slabs (`state_slab_bytes=8mib`, `weight_slab_bytes=64mib`, `pool_backing=elastic`) que permite mantener 256K de contexto en VRAM con carga perezosa de los "PLE engrams" desde disco. El prefill se realiza en fragmentos de 1.024 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto y niveles de esfuerzo configurables (`low`, `high`, `xhigh`; por defecto `high`).
- Entrada de imagen (image-text-to-text) mediante proyector BF16 y partes `image_url` compatibles con OpenAI.
- Tool calling y function calling en formato OpenAI (`tools` y `tool_calls`), con soporte de bucles multi-turno de agentes.
- Decodificacion especulativa MTP de profundidad 3 activada por defecto, con equivalencia exacta verificada frente a la decodificacion sin especulacion.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`, `min_p`, `presence_penalty`, `frequency_penalty` y `repeat_penalty`; muestreador en GPU con hasta 64 candidatos por token.
- Servidor HTTP con endpoint `/v1/chat/completions` compatible con la API de OpenAI.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Audio: no soportado (marcado como no aplicable en la model card).

## Casos de uso

- Analisis de documentos largos con imagen: con 262.144 tokens de contexto en VRAM, el modelo puede procesar contratos, informes o expedientes completos junto con capturas o diagramas en una sola peticion, sin fragmentacion ni perdida de coherencia entre secciones.
- Asistentes de codigo con tool calling: el soporte de `tools` y `tool_calls` permite integrar el modelo en flujos donde consulta repositorios, ejecuta comandos o llama a APIs externas, con el modo de razonamiento ajustable segun la complejidad de la tarea.
- Agentes multi-paso en local: la combinacion de contexto largo, tool calling y decodificacion especulativa lo hace adecuado para bucles de agente que acumulan historial extenso sin degradar el throughput (114,6 tok/s con contexto casi lleno en R9700).
- Procesamiento de imagenes en pipelines de documentacion: extraccion de informacion de capturas de pantalla, diagramas tecnicos o tablas escaneadas mediante el proyector de vision, con salida estructurada a traves de la API.
- Despliegue soberano en hardware AMD: organizaciones que operan exclusivamente con GPUs Radeon AI PRO R9700 pueden servir un MoE multimodal de 35B en una sola tarjeta (31,11 GiB de VRAM pico) sin depender de CUDA ni de servicios en la nube.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones de prefill, decodificacion y TTFT que permiten contrastar el rendimiento de Loom frente a llama.cpp u otros backends sobre el mismo GGUF.
- Prototipado de chat multimodal con razonamiento: el endpoint compatible con OpenAI y el control de `enable_thinking` y `reasoning_effort` facilitan experimentar con distintos niveles de razonamiento sin cambiar de infraestructura.

## Benchmarks y rendimiento

Mediciones incluidas en el paquete sobre una AMD Radeon AI PRO R9700 (preset `chat-r9700`, contexto de 256K, imagen de 1.024 × 1.024, fragmentos de prefill de 1.024 tokens, MTP profundidad 3):

| Metrica | Valor |
|---|---|
| Prompt | 261.945 tokens (incluye imagen), 192 tokens generados |
| Prefill | 4.820 tok/s |
| Decodificacion | 114,6 tok/s |
| TTFT | 54,35 s |
| VRAM pico de placa | 31,11 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `agent`, `agent_think_off`, `logits`) figuran como "sin evidencia" en la model card; solo `spec` (16/16 completions exactas) y `sampling` pasan, en una ejecucion local del 2026-12-07.

## Requisitos de hardware

- VRAM estimada: ~31,11 GiB pico con contexto de 256K e imagen en Q4_K_M; el preset reserva un presupuesto de servicio de 33.800.000.000 bytes (~31,5 GiB).
- GPU objetivo: AMD Radeon AI PRO R9700 (RDNA 4, `gfx1201`). Los kernels `.loom` se generan especificamente para esta arquitectura.
- GPU de consumo: cabe en una unica R9700 de 32 GB; no se documenta soporte para otras GPU AMD ni para NVIDIA en este paquete.
- Despliegue: `hrx-loom` 0.3.0 via `pipx`, con `loom-fetch` para descargar el paquete y `loom-serve` para servir; endpoint compatible con OpenAI en el puerto 8080.
- Ajustes de servicio relevantes: `completion_spin_ns=4294967295` (espera activa de completions en GPU), `pool_backing=elastic`, slabs de estado y pesos configurables.
- Latencia y throughput: TTFT de 54,35 s para un prompt de 261.945 tokens; 114,6 tok/s de decodificacion con contexto casi lleno; 4 peticiones concurrentes.
- Almacenamiento: los "PLE engrams" se cargan de forma perezosa desde disco, por lo que conviene disponer de almacenamiento rapido para el primer acceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete) | 35B totales / 3B activos | 262.144 | Texto + imagen | MIT | Empaquetado Loom para RDNA 4; 114,6 tok/s en R9700 |
| Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos | no disponible en la informacion | Texto + imagen | MIT | Checkpoint GGUF sin empaquetar; sirve como referencia de llama.cpp |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos MoE multimodales de 35B/3B en la informacion proporcionada |

## Limitaciones y advertencias

- Las puertas de correccion principales (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `agent`, `agent_think_off`, `logits`) no tienen evidencia registrada en la model card; solo `spec` y `sampling` han pasado, en una unica ejecucion local. La fidelidad frente a llama.cpp no esta verificada de forma exhaustiva.
- El paquete esta generado exclusivamente para `gfx1201` (RDNA 4, R9700); no es portable a otras GPU sin regenerar los programas.
- El muestreador en GPU considera como maximo 64 candidatos por token, incluso con `top_k` a cero u omitido, lo que puede alterar la distribucion frente a otros backends.
- El modo de pensamiento esta activado por defecto; en produccion conviene desactivarlo explicitamente (`enable_thinking: false`) para controlar latencia y coste.
- No se dispone de informacion sobre sesgos, idiomas soportados ni calidad multilingue; no se puede garantizar un comportamiento adecuado fuera de los idiomas no documentados.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de fidelidad factual publicadas en la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo base y sus pesos originales pueden estar sujetos a condiciones adicionales no detalladas en este paquete.
- El rendimiento medido (114,6 tok/s, TTFT de 54,35 s) corresponde a una configuracion concreta con cache caliente; en cache frio los tiempos de carga de PLE desde disco pueden ser significativamente mayores.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/Qwen-Qwen4-35B-A3B-Q4_K_M-RDNA4-R9700-loom
- Checkpoint base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Informe de validacion: `REPORT.md` dentro del paquete (referenciado en la model card)

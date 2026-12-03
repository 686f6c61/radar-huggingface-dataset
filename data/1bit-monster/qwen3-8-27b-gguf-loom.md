# 1bit-MONSTER/Qwen3.8-27B-GGUF-loom

## Resumen

Qwen3.8-27B-GGUF-loom es un paquete de despliegue para AMD Loom (extensión `.loom` más un `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3.8-27B-UD-Q4_K_XL.gguf` del repositorio `unsloth/Qwen3.8-27B-GGUF`. Lo publica el usuario 1bit-MONSTER y está pensado específicamente para ejecutarse en hardware AMD Ryzen AI Max+ 395 "Strix Halo" (iGPU Radeon 8060S, gfx1151) mediante el runtime `hrx-loom`, construido sobre IREE.

No se trata de un modelo nuevo ni de un fine-tune: es un artefacto de empaquetado y configuración de inferencia (preset de memoria, decodificación especulativa MTP con profundidad 3, servidor compatible con la API de OpenAI). Su relevancia es práctica: demuestra que un modelo de 27B en cuantización Q4_K_XL puede servirse en una iGPU de consumo con velocidades de decodificación de 22-26 tok/s y prefill de 460-540 tok/s, superando a llama.cpp ROCm en las mismas condiciones de máquina y sesión.

La información disponible sobre el modelo base (arquitectura, datos de entrenamiento, benchmarks de calidad) es muy limitada: la model card se centra en el rendimiento del motor Loom, no en las capacidades del modelo. Los datos de arquitectura y entrenamiento que aparecen a continuación se limitan a lo que se puede inferir del nombre y de la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | transformer (heredada del modelo base Qwen3.8-27B; detalles no disponibles) |
| Parámetros totales | 27B (según el nombre del checkpoint) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens por petición (según la model card) |
| Tipos de cuantización | Q4_K_XL (UD, Unsloth Dynamic); otras variantes del repo base no detalladas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json` para Loom) |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones concurrentes |
| Decodificación especulativa | MTP, profundidad 3, activada por defecto |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no incluye información sobre la arquitectura interna ni el proceso de entrenamiento del modelo base. El checkpoint subyacente es `Qwen3.8-27B-UD-Q4_K_XL.gguf` de Unsloth, una cuantización dinámica Q4_K_XL de un modelo Qwen de 27B. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones de atención.

Lo que sí está documentado es la capa de inferencia: Loom sirve el GGUF con un preset de memoria de backing fijo (`--pool_backing=fixed`), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y decodificación especulativa MTP con profundidad 3 activada por defecto. El motor está construido sobre IREE y expone un servidor HTTP compatible con OpenAI. La decodificación especulativa es la innovación operativa destacada: en las pruebas de la model card, el margen frente a llama.cpp ROCm (sin drafting) es de +21 % a +23 % en decodificación.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto (se desactiva con `chat_template_kwargs: {"enable_thinking": false}`).
- Control de esfuerzo de razonamiento mediante `reasoning_effort` con valores low, medium, high y xhigh (por defecto xhigh).
- Tool calling / function calling en formato OpenAI (`tools` y `tool_calls`).
- Decodificación especulativa MTP con profundidad 3, activa por defecto.
- Contexto de 262.144 tokens por petición, con hasta 4 peticiones concurrentes.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream la tiene según la model card.
- Audio: no aplicable.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Muestreo (sampling): no determinado según la model card.

## Casos de uso

- Asistente conversacional local en estación de trabajo con iGPU Strix Halo: el modelo sirve conversaciones multi-turno con contexto de hasta 262k tokens a 22-26 tok/s de decodificación, suficiente para uso interactivo individual sin GPU dedicada.
- Procesamiento de documentos largos: el prefill de 460-540 tok/s permite ingerir documentos de 8k-32k tokens en decenas de segundos, adecuado para resumen y extracción sobre contratos, informes o expedientes.
- Automatización con tool calling: la API OpenAI-style con `tools` y `tool_calls` permite integrarlo en orquestadores de agentes existentes (LangChain, LlamaIndex) sin adaptadores propietarios.
- Razonamiento con esfuerzo configurable: usar `reasoning_effort: low` para tareas de clasificación o extracción rápida y `xhigh` para problemas de varios pasos, ajustando coste y latencia por caso.
- Despliegue en entornos con restricciones de memoria: la cuantización Q4_K_XL y el pool de memoria fijo permiten ejecutar un 27B en una iGPU con memoria unificada, sin depender de VRAM dedicada.
- Servicio de inferencia para pequeños equipos: 4 peticiones concurrentes con 46,4 tok/s agregados permiten atender a un grupo reducido de usuarios internos en una sola máquina.
- Evaluación y benchmarking de motores de inferencia: el paquete incluye preset y metodología reproducibles, útil para comparar Loom frente a llama.cpp en el mismo hardware.

## Benchmarks y rendimiento

Rendimiento del motor Loom frente a llama.cpp ROCm, mismo GGUF, misma máquina (Ryzen AI Max+ 395, Radeon 8060S) y misma sesión. Mediana de 1 sesión.

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 21,7 | 26,2 | +21 % | 13,5 | 194 % ‡ |
| Decode tok/s, contexto 2k | 21,3 | 26,1 | +23 % | 13,4 | 195 % ‡ |
| Decode tok/s, contexto 32k | 20,1 | 22,5 | +12 % | 12,0 | 188 % ‡ |
| Prefill tok/s, documento 1k | 286,7 | 519,2 | +81 % | 880,4 | 59 % |
| Prefill tok/s, documento 2k | 294,6 | 516,5 | +75 % | 876,9 | 59 % |
| Prefill tok/s, documento 8k | 294,2 | 542,2 | +84 % | 856,7 | 63 % |
| Prefill tok/s, documento 16k | 275,6 | 506,4 | +84 % | 831,1 | 61 % |
| Prefill tok/s, documento 32k | 251,6 | 459,6 | +83 % | 784,3 | 59 % |
| 4 streams, decode agregado tok/s | 39,5 | 46,4 | +17 % | 53,7 | 86 % |
| Decodificación especulativa, tokens aceptados | — | — | — | n/a | n/a |

Notas: ‡ indica medición por encima del techo modelado; el roofline es una estimación (228 GB/s de ancho de banda efectivo, 44 TFLOP/s sostenidos a 85 W). En las filas de decodificación y prefill de un solo stream, Loom usa MTP profundidad 3 y llama.cpp ROCm no usa drafting, por lo que no es una comparación equivalente en ese aspecto. Los 4 streams se ejecutaron sin drafting en ambos motores. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: cuantización Q4_K_XL de un modelo de 27B, aproximadamente 15-17 GB de pesos; en Strix Halo se usa memoria unificada, no VRAM dedicada. El preset de Loom reserva un pool de memoria fijo por adelantado.
- GPU objetivo: AMD Radeon 8060S (gfx1151) en Ryzen AI Max+ 395. El paquete está generado y medido para ese hardware.
- GPU de consumo: cabe en iGPU Strix Halo con memoria unificada amplia; no hay datos para GPUs NVIDIA consumer en la información disponible.
- Despliegue: `hrx-loom` versión 0.3.0 (instalación vía `pipx install "hrx-loom[hf]==0.3.0"`), comandos `loom-fetch` y `loom-serve`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este paquete concreto.
- En hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` y `SystemCallErrorNumber=ENOSYS`, o elevar `ulimit -l`.
- Latencia y throughput medidos: decodificación 22,5-26,2 tok/s; prefill 459,6-542,2 tok/s; agregado de 4 streams 46,4 tok/s.
- Carga de la máquina durante la medición: load average 1,84 al inicio y 3,73 al final, sobre 32 núcleos (equipo efectivamente inactivo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Motor/hardware | Throughput decode | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-GGUF-loom (este) | 27B | 262.144 | Loom / Strix Halo | 26,2 tok/s | MIT | Hugging Face |
| Qwen3.8-27B-GGUF (base Unsloth) | 27B | no disponible | llama.cpp u otros | no disponible | MIT (según este repo) | Hugging Face |
| llama.cpp ROCm (mismo GGUF) | 27B | no disponible | llama.cpp / Strix Halo | 21,7 tok/s | MIT (herramienta) | GitHub |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni evaluación de calidad del modelo base; no hay datos para evaluar su fiabilidad en producción.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en castellano.
- La entrada de imagen no está soportada por Loom aunque el modelo upstream la tenga; no usar el paquete si se necesita visión.
- La comparación de rendimiento frente a llama.cpp no es equivalente en decodificación de un solo stream: Loom usa MTP profundidad 3 y llama.cpp no usa drafting. Los márgenes de +21 % a +23 % incluyen ese efecto.
- Las mediciones son mediana de 1 sesión; no hay repetición estadística ni intervalos de confianza. El margen de ruido declarado es de ±3 %.
- Los valores marcados con ‡ superan el techo roofline modelado, lo que indica que la estimación de ancho de banda o el modelo de rendimiento no capturan completamente el comportamiento medido.
- El rendimiento está medido exclusivamente en AMD Ryzen AI Max+ 395 con Radeon 8060S; no hay datos para otras GPUs.
- El despliegue requiere `hrx-loom==0.3.0` y, en hosts con memlock bajo, lanzar bajo `systemd-run` con filtros de syscalls; no es un despliegue estándar de llama.cpp u Ollama.
- Licencia MIT declarada, lo que permite uso comercial, pero conviene verificar la licencia del modelo base Qwen subyacente antes de explotación comercial.
- Solo 34 descargas y 0 likes en el momento de la ficha: muy poca validación comunitaria.
- El paquete es un artefacto de empaquetado, no un modelo verificado de forma independiente; la corrección de kernels aparece truncada en la model card ("kernel_tes...").

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-GGUF-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/

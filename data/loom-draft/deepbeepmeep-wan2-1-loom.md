# loom-draft/DeepBeepMeep-Wan2.1-loom

## Resumen

DeepBeepMeep-Wan2.1-loom es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente por la herramienta `loom-port` a partir del checkpoint GGUF `Qwen3_8_27B_Uncensored/Qwen3.8-27B-Uncensored-Q4_K_M.gguf` del repositorio `DeepBeepMeep/Wan2.1`. El objetivo es servir ese checkpoint en GPU AMD mediante el runtime `hrx-loom`/`loom-serve` (ecosistema Loom, orientado a aceleradores ROCm como Strix Halo gfx1151), exponiendo una API compatible con OpenAI (`/v1/chat/completions`).

El paquete se publica como borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y es necesario compilar `loom-serve` desde el commit concreto de `loom-port` (`40c6eb6cf9`) contra `ROCm/hrx-system` (`4804a0259e`). La model card declara una ventana de contexto de 40.960 tokens por petición, concurrencia de 1 petición y un máximo de 4.096 tokens de salida por preset.

La relevancia es de infraestructura más que de modelado: no se trata de un modelo nuevo, sino de una vía de despliegue alternativa (frente a llama.cpp) para un GGUF cuantizado Q4_K_M en hardware AMD con memoria unificada. La tarjeta no documenta arquitectura, entrenamiento ni benchmarks del modelo subyacente, y las mediciones de rendimiento y las puertas de corrección aparecen como "no re-medidas".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF base; la tarjeta no describe la arquitectura del modelo) |
| Parametros totales | no disponible (el nombre del fichero sugiere ~27B, sin confirmar en la tarjeta) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`) |

## Arquitectura y entrenamiento

La tarjeta no aporta información sobre la arquitectura del modelo subyacente ni sobre su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo único documentado es la cadena de empaquetado: el checkpoint GGUF `Qwen3_8_27B_Uncensored/Qwen3.8-27B-Uncensored-Q4_K_M.gguf` de `DeepBeepMeep/Wan2.1` (revisión `548b081`) se convierte mediante `loom-port` (generador `40c6eb6cf9`, sin LLM en el bucle) en programas `.loom` compilados contra `ROCm/hrx-system` `4804a0259e` con backports de runtime propios.

Los artefactos incluyen `model.json`/`model.json.lock` (tarjeta y ficheros fuente fijados con verificación sha256 por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. La tarjeta declara que la decodificación especulativa no es aplicable y que las entradas de imagen y audio no son aplicables. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran todas como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de corrección numérica frente a llama.cpp.

## Capacidades

- Servidor HTTP con API estilo OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40.960 tokens por petición y máximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia soportada: 1 petición concurrente.
- Tool calling / function calling: estado "not determined" en la tarjeta.
- Razonamiento / modo thinking: estado "not determined"; el esfuerzo de razonamiento también "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Decodificación especulativa: no aplicable.
- Entrada de imagen y entrada/salida de audio: no aplicable.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio local de chat en GPU AMD con memoria unificada: desplegar `loom-serve` en un equipo con Strix Halo (gfx1151) para atender peticiones `/v1/chat/completions` desde aplicaciones cliente que ya hablan el protocolo OpenAI, sin cambiar el código de integración.
- Evaluación de la ruta Loom frente a llama.cpp: usar el paquete como sujeto de prueba para ejecutar las puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `agent`) y comparar salidas token a token contra la referencia de llama.cpp sobre el mismo GGUF.
- Procesamiento de documentos largos de hasta 40.960 tokens: resúmenes, extracción de datos o preguntas sobre contratos, informes o expedientes que caben en una única petición, dado el contexto declarado.
- Asistente de desarrollo en estación de trabajo: integrar el endpoint en un plugin de editor o CLI que consuma la API compatible con OpenAI para autocompletado y explicación de código, siempre que se valide antes el comportamiento de tool calling (hoy no determinado).
- Prototipado de agentes multi-turno: el paquete incluye puertas `agent` y `agent_think_off` orientadas a bucles de tool calling con reutilización de historial; útil para validar el runtime antes de llevar un agente a producción, aunque el resultado de esas puertas no está registrado.
- Experimentación con cuantización Q4_K_M en hardware de consumo: medir latencia y throughput de un GGUF de ~27B en un único SoC con memoria compartida, con `--pool_backing=fixed` y espera activa de finalizaciones GPU (`completion_spin_ns=4294967295`).
- Integración vía Lemonade: flujo `lemonade pull loom-draft/DeepBeepMeep-Wan2.1-loom` para gestores de modelos locales, condicionado a que una versión de `hrx-loom` incluya la revisión necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de corrección aparecen sin medición registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El checkpoint es un GGUF Q4_K_M de un modelo cuyo nombre de fichero indica ~27B, lo que sitúa el peso en el orden de decenas de GB; la tarjeta no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el runtime se invoca con `--device=amdgpu://`.
- Compatibilidad con GPU de consumo: no confirmada; el paquete está orientado a ROCm/amdgpu y no se documenta soporte en NVIDIA ni en GPU de consumo discretas.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía.
- Ajustes de ejecución documentados: `--pool_backing=fixed` (reserva el pool de memoria por adelantado) y `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU mientras hay trabajo en GPU).
- Latencia y throughput: no disponibles (sin mediciones registradas).

## Comparativa con modelos similares

| Aspecto | DeepBeepMeep-Wan2.1-loom | llama.cpp sobre el mismo GGUF | Lemonade / hrx-loom 0.3.0 |
|---|---|---|---|
| Naturaleza | Paquete Loom generado por `loom-port` | Runtime de referencia del ecosistema GGUF | Gestor y runtime de modelos locales |
| Contexto declarado | 40.960 tokens por peticion | no disponible en la informacion | no disponible en la informacion |
| Concurrencia | 1 peticion | no disponible en la informacion | no disponible en la informacion |
| Estado de soporte | Borrador; requiere `loom-serve` compilado desde commit concreto | Operativo (referencia usada en las puertas) | No puede servir este paquete aun |
| Licencia | MIT | no disponible en la informacion | no disponible en la informacion |
| Rendimiento medido | No re-medido | Referencia de comparacion | No aplica |

No se dispone de datos para comparar con modelos de la misma categoría (mismo tamaño o misma tarea) más allá de los runtimes citados.

## Limitaciones y advertencias

- Estado de borrador: el paquete solo funciona con `loom-serve` compilado desde el commit `40c6eb6cf9` de `loom-port`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no lo sirven.
- Sin evidencia de corrección: todas las puertas (`golden`, `compare`, `kl`, `sampling`, `agent`, `logits`, `decision`, etc.) están sin re-medir en Strix Halo; no hay garantía publicada de equivalencia numérica con llama.cpp.
- Sin mediciones de rendimiento: no hay latencia ni throughput publicados para este paquete.
- Capacidades sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo figuran como "not determined".
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens por preset.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- El checkpoint de origen se etiqueta como "Uncensored", lo que implica ausencia esperable de filtros de seguridad y mayor riesgo de contenido inapropiado o de alucinación sin salvaguardas; conviene evaluarlo antes de cualquier uso en producción.
- La licencia MIT se aplica al paquete; no se documentan las condiciones del checkpoint base `DeepBeepMeep/Wan2.1` ni del modelo original, por lo que deben verificarse por separado antes de un uso comercial.
- El nombre del repositorio (`Wan2.1`) y el del checkpoint (`Qwen3.8-27B-Uncensored`) no coinciden; la tarjeta no aclara la relación entre ambos, lo que añade ambigüedad sobre el modelo realmente servido.
- Las puertas `vision` y `spec` se listan como no aplicables, de modo que no hay soporte de imagen ni decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/DeepBeepMeep-Wan2.1-loom
- Modelo base: https://huggingface.co/DeepBeepMeep/Wan2.1
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

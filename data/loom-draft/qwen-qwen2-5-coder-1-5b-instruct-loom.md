# loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf` de Qwen. No es un modelo nuevo ni un fine-tuning: es una traduccion del grafo de inferencia a programas `.loom` generados automaticamente por la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el proceso de generacion.

El modelo subyacente, Qwen2.5-Coder-1.5B-Instruct, es un transformer decoder-only de 1.500 millones de parametros especializado en generacion de codigo, desarrollado por el equipo Qwen de Alibaba. Este paquete concreto esta orientado a GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), y expone una API compatible con OpenAI (`/v1/chat/completions`).

Su relevancia es fundamentalmente de infraestructura: demuestra la viabilidad de ejecutar modelos GGUF sobre el stack ROCm de AMD mediante un runtime alternativo a llama.cpp, con verificacion de correctitud por compuertas (gates) frente a la referencia de llama.cpp. Es un artefacto en estado de borrador (draft runtime), con 56 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder), empaquetado como programas Loom |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) convertido a `program/*.loom` + `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF @ `f86cb2c` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen2.5-Coder en su variante Instruct de 1.5B parametros. La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la variante Instruct; estos datos corresponden a la model card original de Qwen y no aparecen en el paquete Loom.

La innovacion tecnica de este artefacto no esta en el modelo sino en el runtime: `loom-port` traduce el grafo de inferencia del GGUF a programas `.loom` que se ejecutan sobre `hrx-system` (ROCm) con kernels generados y verificados contra implementaciones de referencia. El paquete incluye compuertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que comparan la salida de Loom con la de llama.cpp token a token, con tolerancia para empates cercanos. En el momento de la consulta, ninguna de estas compuertas tiene mediciones registradas para Strix Halo: todas figuran como "not yet re-measured".

## Capacidades

- Generacion de texto y codigo en el modelo base Qwen2.5-Coder-1.5B-Instruct.
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 32.768 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" en la model card del paquete.
- Razonamiento / thinking: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete esta disenado explicitamente para gfx1151 (Ryzen AI Max+ 395), permitiendo ejecutar un modelo de codigo de 1.5B en Q4_K_M sobre hardware AMD sin depender de llama.cpp.
- Asistente de autocompletado de codigo en IDE: con 32.768 tokens de contexto y 4.096 de salida, el modelo puede mantener el contexto de un fichero o un modulo completo y sugerir completados o funciones.
- Servicio HTTP compatible con OpenAI para prototipado: permite sustituir un endpoint de OpenAI por el servidor local `loom-serve` sin cambiar el codigo cliente, util para entornos de desarrollo aislados.
- Evaluacion comparativa de runtimes: las compuertas de correctitud (`compare`, `kl`, `golden`) permiten medir la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF, util para equipos que evaluan migraciones de runtime.
- Generacion de tests unitarios y documentacion tecnica: el modelo base esta orientado a tareas de codigo; con el preset de 4.096 tokens de salida puede producir suites de tests o docstrings para funciones existentes.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita la integracion en productos propietarios, sujeto a las condiciones del modelo base.
- Integracion via Lemonade: `lemonade pull loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom` permite gestionar el paquete como cualquier otro modelo del gestor de Lemonade.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del paquete indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo "are not yet re-measured", y que todas las compuertas de correctitud carecen de evidencia registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput/latencia en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un modelo de 1.5B en Q4_K_M ocupa aproximadamente 1 GB de pesos, pero la model card no publica el consumo real del runtime Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun los tags y la model card.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta construido contra ROCm/hrx-system.
- Opciones de despliegue:
  - `loom-serve` desde `hrx-loom` 0.3.0 (requiere compilar desde el commit `c78994a957` de loom-port, ya que la version publicada 0.3.0 no puede servir estos programas).
  - Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom`).
  - `loom-fetch` para descargar el paquete desde Hugging Face.
- Flags recomendados en la model card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completados GPU) y `--pool_backing=fixed` (pool de memoria fijo).
- Latencia y throughput: no disponibles; no hay mediciones registradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen-Qwen2.5-Coder-1.5B-Instruct-loom (este) | 1.5B | 32.768 | Loom / ROCm | MIT | Draft, sin mediciones |
| Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF (base) | 1.5B | 32.768 (segun Qwen) | llama.cpp, Ollama, etc. | MIT (segun el paquete) | Estable, ampliamente usado |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (safetensors) | 1.5B | 32.768 (segun Qwen) | vLLM, TGI, transformers | MIT (segun el paquete) | Estable |

La comparativa se limita al propio modelo base porque la informacion proporcionada no incluye datos de otros modelos de codigo de tamano similar (por ejemplo, variantes de 1-2B de otras familias) ni sus cifras de rendimiento. La diferencia relevante entre este paquete y el GGUF original no es el modelo sino el runtime: Loom sobre ROCm frente a llama.cpp.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con un commit concreto de `loom-port` (`c78994a957`) y requieren compilar `loom-serve` desde ese mismo commit; la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correctitud: todas las compuertas (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) figuran como "not yet re-measured" para Strix Halo; no hay garantia verificada de que la salida coincida con llama.cpp.
- Rendimiento no medido: no hay datos de latencia ni throughput frente a llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con carga concurrente.
- Tool calling y muestreo figuran como "not determined": no se puede asumir su funcionamiento en flujos de agentes.
- Sin soporte de vision, audio, razonamiento ni decodificacion especulativa (marcados como no aplicables).
- Idioma: la model card del paquete no declara idiomas soportados; el modelo base Qwen2.5-Coder esta orientado principalmente a ingles y codigo.
- Riesgo de alucinacion: inherente a un modelo de 1.5B en tareas de codigo; no hay evaluaciones publicadas en este paquete.
- Licencia MIT declarada en el paquete, pero conviene verificar las condiciones del modelo base Qwen2.5-Coder-1.5B-Instruct antes de uso comercial.
- Dependencia de hardware AMD: el paquete esta construido contra ROCm/hrx-system y no se declara soporte para otras plataformas.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

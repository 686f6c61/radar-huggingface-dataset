# loom-draft/MaziyarPanahi-gemma-3-4b-it-loom

## Resumen

`loom-draft/MaziyarPanahi-gemma-3-4b-it-loom` es un paquete de despliegue para el runtime Loom de AMD (ROCm/hrx-system), generado a partir del checkpoint GGUF `MaziyarPanahi/gemma-3-4b-it-GGUF` (`gemma-3-4b-it.Q4_K_M.gguf`), que a su vez deriva del modelo Gemma 3 4B instruction-tuned de Google. No se trata de un modelo nuevo ni de un fine-tuning: el checkpoint GGUF subyacente no se modifica y el paquete aporta programas `.loom`, un `model.json` y la configuracion necesaria para servir el modelo con `loom-serve` o Lemonade.

El paquete esta orientado a hardware AMD, en concreto a la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), y expone una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es de infraestructura: permite ejecutar un modelo Gemma 3 4B cuantizado en Q4_K_M sobre GPUs AMD con un runtime propio, sin depender de llama.cpp.

Es un draft runtime: los programas se generaron con loom-port `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos sin recompilar `loom-serve` desde ese mismo commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Gemma 3 4B instruction-tuned) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun metadatos del repo y model card) |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Modelo base | `MaziyarPanahi/gemma-3-4b-it-GGUF` @ `55ebd63` |
| Runtime | Loom (ROCm/hrx-system), `loom-serve`, Lemonade |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: es un artefacto de compilacion y empaquetado de un checkpoint GGUF preexistente. El modelo subyacente es Gemma 3 4B instruction-tuned de Google, cuantizado en Q4_K_M por MaziyarPanahi, y los programas Loom se generan con `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system (`4804a0259e`). Segun la model card, la generacion es puramente del generador, sin LLM en el bucle.

No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas del runtime mas alla de las opciones de despliegue documentadas: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado. No hay decodificacion especulativa en este paquete (marcada como "not applicable").

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion.
- Tool calling: no disponible en este paquete (marcado como "not applicable").
- Razonamiento / thinking: no disponible (marcado como "not applicable").
- Razonamiento con esfuerzo configurable: no disponible.
- Decodificacion especulativa: no disponible.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no disponible.
- Multilingue: no disponible en la informacion proporcionada.
- Concurrencia: 1 peticion concurrente.
- Muestreo: no determinado ("sampling: ?").

## Casos de uso

- Asistente conversacional local en APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone `/v1/chat/completions`, por lo que se puede integrar como backend local de un chatbot sin GPU dedicada de NVIDIA.
- Prototipado de aplicaciones con API OpenAI: al usar el mismo esquema de peticiones, se puede cambiar el endpoint a `http://127.0.0.1:8080/v1` sin reescribir el cliente.
- Procesamiento de documentos de hasta 40.960 tokens: resumenes, extraccion de informacion y preguntas y respuestas sobre textos largos dentro de la ventana de contexto del paquete.
- Evaluacion de la pila Loom/ROCm: util para desarrolladores que quieran medir rendimiento y correccion de Loom frente a llama.cpp en el mismo GGUF, aunque las metricas de Strix Halo aun no estan remedidas.
- Despliegue en entornos con requisitos de licencia permisiva: el paquete declara licencia MIT, lo que facilita su integracion en proyectos internos o comerciales sujetos a revision legal.
- Generacion de texto por lotes de baja concurrencia: con 1 peticion concurrente y 4.096 tokens de salida maxima, encaja en tareas secuenciales tipo resumen o redaccion asistida en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 4B, lo que en la practica ronda los 3 GB de pesos, pero la model card no publica una cifra de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a AMD via ROCm/hrx-system, no se menciona soporte en GPUs NVIDIA ni en GPUs AMD de escritorio.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `40c6eb6cf9` de loom-port) y Lemonade (`lemonade pull loom-draft/MaziyarPanahi-gemma-3-4b-it-loom`).
- Nota de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit indicado.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-gemma-3-4b-it-loom` | 4B | 40.960 tokens | `.loom` (desde GGUF Q4_K_M) | MIT | Paquete draft para Loom/AMD |
| `MaziyarPanahi/gemma-3-4b-it-GGUF` | 4B | no disponible | GGUF | MIT (segun el paquete derivado) | Publico en Hugging Face |
| Gemma 3 4B instruction-tuned (Google) | 4B | no disponible | safetensors / GGUF | no disponible en la informacion proporcionada | Publico en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo sin recompilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port.
- Sin evidencia de correccion: todas las puertas de calidad (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".
- Sin mediciones de rendimiento en Strix Halo: no hay datos de latencia ni throughput frente a llama.cpp.
- Capacidades recortadas respecto al modelo upstream: no hay tool calling, ni thinking, ni decodificacion especulativa, y la entrada de imagen no esta soportada por Loom aunque el modelo base si la tiene.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con varios usuarios.
- Salida maxima de 4.096 tokens por peticion.
- Muestreo no determinado: no se especifica el comportamiento de temperatura, top_k, seed ni penalizaciones.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; son los inherentes al modelo base Gemma 3 4B, no evaluados en este paquete.
- Licencia: el paquete declara MIT, pero la licencia del modelo base Gemma 3 de Google no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Tamano del repo reportado como 0.0 GB, lo que sugiere que los pesos no estan materializados en el repositorio tal como lo reporta Hugging Face; el despliegue depende de `loom-fetch`.
- Los resultados de busqueda web obtenidos corresponden a productos no relacionados (Loom video messaging y la marca de ropa Loom), por lo que no aportan informacion tecnica sobre este paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/MaziyarPanahi/gemma-3-4b-it-GGUF
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

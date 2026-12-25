# loom-draft/unsloth-Qwen2.5-VL-3B-Instruct-loom

## Resumen
`loom-draft/unsloth-Qwen2.5-VL-3B-Instruct-loom` es un paquete de runtime para AMD Loom (herramienta de ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen2.5-VL-3B-Instruct-UD-Q4_K_XL.gguf` de unsloth, derivado a su vez de Qwen2.5-VL-3B-Instruct de Alibaba Qwen. El paquete contiene programas `.loom` generados con `loom-port` y una tarjeta `model.json`, y su objetivo es servir el modelo en GPUs AMD (en concreto el APU Ryzen AI Max+ 395, "Strix Halo", gfx1151) mediante una API compatible con OpenAI.

Lo relevante no es el modelo base (Qwen2.5-VL-3B-Instruct es un modelo vision-lenguaje de 3 590 millones de parametros ya conocido), sino el empaquetado experimental: un runtime alternativo a llama.cpp para hardware AMD. La model card advierte que es un borrador (`Draft runtime`) que requiere compilar `loom-serve` desde un commit concreto de `loom-port`, porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo. El repositorio en el momento de esta ficha ocupa 0,0 GB y registra 0 descargas y 0 likes, y todas las mediciones de rendimiento y correccion estan pendientes de repetir.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (modelo base Qwen2.5-VL-3B-Instruct); empaquetado para Loom |
| Parametros totales | 3B (3 590 millones en el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40 960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Unica variante publicada: UD-Q4_K_XL (GGUF) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT (la del paquete; ver avisos) |
| Formato de pesos | `.loom` (`program/*.loom`, `weights.loom`) generados a partir de un GGUF Q4_K_XL |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen2.5-VL-3B-Instruct, un transformer vision-lenguaje de 3B parametros con capacidad de entrada de imagenes. En este repositorio no se entrena ni se modifica el checkpoint: `loom-port` genera a partir del GGUF `Qwen2.5-VL-3B-Instruct-UD-Q4_K_XL.gguf` un conjunto de programas `.loom` y ficheros auxiliares (`tokenizer.json`, `llm_config.json`, `model.json` con hashes SHA-256). La model card no detalla la composicion del dataset de entrenamiento del modelo base, ni si hubo RLHF/DPO, ni innovaciones como decodificacion especulativa (marcada como no aplicable en la tabla de features).

En cuanto al runtime, la ficha del paquete indica que la generacion se hizo sin LLM en el bucle ("the generator alone, no LLM in the loop"), con un commit concreto de `loom-port` (`85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) y backports del runtime. La API expuesta es compatible con `/v1/chat/completions` de estilo OpenAI, con `max_tokens` de 4 096 y concurrencia de 1 peticion. No hay soporte de tool calling, modo razonamiento con etiquetas think, ni decodificacion especulativa. El muestreo no esta determinado en la informacion disponible.

## Capacidades
- Generacion de texto en modo chat mediante API OpenAI-compatible (`/v1/chat/completions`).
- Capacidad de entrada de imagenes: **no soportada** por Loom aunque el modelo base (Qwen2.5-VL) si la tiene.
- Tool calling / function calling: no aplicable segun la model card.
- Razonamiento / thinking mode: no aplicable.
- Decodificacion especulativa: no aplicable.
- Contexto de hasta 40 960 tokens por peticion.
- Concurrencia: 1 peticion simultanea.
- Salida maxima: 4 096 tokens (preset `max_tokens`).
- Muestreo (temperature, top_k, seed, etc.): no determinado en la informacion disponible.
- Multilingue: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no aplicable en este runtime.

## Casos de uso
- Chat de texto general sobre GPU AMD Strix Halo: para servir un modelo de 3B en local con API compatible con OpenAI y consumirlo desde aplicaciones existentes sin cambiar el cliente.
- Prototipado de pipelines de investigacion sobre roca ROCm/gfx1151: usar el paquete como banco de pruebas de un runtime emergente frente a llama.cpp en el mismo GGUF.
- Evaluacion de runtime alternativo en entornos AMD: comparar tokens/s y correccion (logits, greedy output) frente a llama.cpp cuando haya mediciones disponibles.
- Generacion de texto largo con contexto amplio (hasta 40 960 tokens) en local para documentos de 1k-32k tokens, segun los propios gates de correccion del proyecto.
- Despliegue experimental en estaciones de trabajo con Ryzen AI Max+ 395: ejemplo de como empaquetar un GGUF cuantizado en formato `.loom` para servirlo via `loom-serve`.
- Integracion en tier de "borrador" para desarrolladores que quieran contribuir al ecosistema Loom generando paquetes con `loom-port` desde otros GGUF y someterlos a los gates de `loom-benchmark`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todos los gates de correccion (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, agent_think_off, sampling, logits, decision) estan pendientes de nueva ejecucion.

## Requisitos de hardware
- GPU objetivo indicada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con ROCm/hrx-system.
- VRAM estimada: no disponible en la informacion proporcionada (cuantizacion UD-Q4_K_XL, modelo de 3B; no se da cifra).
- GPU recomendadas: Strix Halo/APU AMD con soporte ROCm; no se enumeran otras GPU en la informacion disponible.
- Compatibilidad con consumer GPU: no confirmada; el paquete esta orientado a gfx1151.
- Despliegue: `loom-serve` via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`, o via Lemonade (`lemonade pull`), advirtiendo que las versiones publicadas no sirven todavia el paquete y hay que compilar `loom-serve` desde el commit indicado con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Criterio | `loom-draft/unsloth-Qwen2.5-VL-3B-Instruct-loom` | Qwen2.5-VL-3B-Instruct (base) | Unsloth GGUF Q4_K_XL |
|---|---|---|---|
| Parametros | 3B | 3B | 3B |
| Entrada de imagen | No soportada por Loom | Si | Si (via GGUF + projector) |
| Contexto | 40 960 por peticion | Segun modelo base | Segun modelo base |
| Tool calling | No aplicable | Si (en instruct) | Si |
| Motor | Loom (`loom-serve`, ROCm) | LLM estandar / vLLM / TGI | llama.cpp / Ollama / vLLM |
| Licencia | MIT (paquete) | Qwen (ver avisos) | MIT (repo unsloth) |
| Estado | Borrador experimental, 0 descargas | Disponible | Disponible |

## Limitaciones y advertencias
- Es un runtime en estado de borrador: `hrx-loom 0.3.0` y Lemonade no pueden servir el paquete todavia; hace falta compilar `loom-serve` desde un commit concreto.
- La entrada de imagenes del modelo base no esta soportada por Loom en este paquete, por lo que se pierde la funcionalidad vision del modelo original.
- Concurrencia limitada a 1 peticion; capacidad multi-usuario muy restringida.
- Tool calling y thinking mode marcados como "not applicable"; no apto para flujos de agentes.
- Todos los gates de correccion estan pendientes de re-ejecucion: no hay evidencia publicada de equivalencia con llama.cpp en greedy tokens, logits o distribucion de muestreo en este hardware.
- Muestreo no determinado: no hay evidencia de comportamiento con temperatura, top_k, seed ni penalizaciones.
- Sin mediciones de rendimiento (tokens/s, latencia) en Strix Halo.
- La licencia del paquete es MIT, pero el modelo base Qwen puede tener condiciones adicionales; conviene verificar la licencia de Qwen2.5-VL antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Repositorio con 0 GB y 0 descargas: no hay comunidad ni evidencia de uso real.

## Enlaces
- Hugging Face del paquete: https://huggingface.co/loom-draft/unsloth-Qwen2.5-VL-3B-Instruct-loom
- Checkpoint GGUF base: https://huggingface.co/unsloth/Qwen2.5-VL-3B-Instruct-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit concreto de `loom-port`: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: las busquedas web devolvieron resultados de Loom (video) y Loom (ropa), no relacionados con este modelo.

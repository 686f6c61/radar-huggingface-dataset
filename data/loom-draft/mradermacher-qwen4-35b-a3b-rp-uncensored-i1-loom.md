# loom-draft/mradermacher-Qwen4-35B-A3B-RP-Uncensored-i1-loom

## Resumen

`loom-draft/mradermacher-Qwen4-35B-A3B-RP-Uncensored-i1-loom` es un paquete de despliegue para el runtime AMD Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen4-35B-A3B-RP-Uncensored.i1-Q4_K_M.gguf` de mradermacher, un fine-tune "uncensored" orientado a roleplay del modelo Qwen4-35B-A3B. No es un modelo nuevo: es una conversión del GGUF a programas `.loom` y una tarjeta `model.json` generadas con la herramienta `loom-port`, sin LLM en el bucle.

El interes practico esta en que permite ejecutar un modelo MoE de 35.000 millones de parametros totales (con 3.000 millones activos por token, segun la nomenclatura A3B) en GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) mediante un servidor compatible con la API de OpenAI (`/v1/chat/completions`). El paquete se publica como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del checkpoint base; detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del checkpoint) |
| Parametros activos | 3B (segun la nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json` y `llm_config.json` |

## Arquitectura y entrenamiento

El checkpoint subyacente es un fine-tune de Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos) realizado por mradermacher con el sufijo `RP-Uncensored`, lo que indica un ajuste orientado a roleplay y a reducir rechazos del modelo original. No se dispone de detalles sobre el dataset de entrenamiento, numero de tokens, ni si se empleo RLHF o DPO. La cuantizacion Q4_K_M es una cuantizacion de 4 bits con mezcla de precisiones (K-quants) típica de llama.cpp.

El paquete Loom en si no modifica los pesos: `loom-port` genera kernels y programas `.loom` a partir del GGUF y del `llm_config.json`, con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones GPU (`completion_spin_ns=4294967295`). El servidor expone una API estilo OpenAI con 1 peticion concurrente y un maximo de 4.096 tokens de salida por defecto. No se aplica decodificacion especulativa (marcada como "not applicable").

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Roleplay y dialogo creativo sin filtros de rechazo, segun el fine-tune `RP-Uncensored`.
- Razonamiento y modo "thinking": estado no determinado en la tarjeta del paquete (etiquetas think no verificadas).
- Tool calling / function calling: estado no determinado; existe una puerta de validacion (`agent`) pero sin mediciones registradas.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Audio: no aplicable.
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea; el resto se encola.

## Casos de uso

- Roleplay y narrativa interactiva en local: el fine-tune `RP-Uncensored` esta ajustado para dialogos de personaje sin rechazos, y el contexto de 40.960 tokens permite mantener historiales largos de conversacion en una sola peticion.
- Asistente personal offline en un mini-PC con Strix Halo: al ejecutarse sobre la GPU integrada gfx1151 con Q4_K_M, se puede desplegar un modelo de 35B en un equipo sin GPU dedicada, con `loom-serve` escuchando en `127.0.0.1:8080`.
- Integracion con clientes compatibles con OpenAI: cualquier cliente que apunte a `/v1/chat/completions` (por ejemplo, interfaces de chat o scripts propios) puede usar el modelo cambiando la URL base, sin adaptar el codigo.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Generacion de texto por lotes de hasta 4.096 tokens de salida: util para tareas de redaccion o resumenes donde no se necesita concurrencia alta, dado el limite de 1 peticion simultanea.
- Prototipado de agentes con tool calling: aunque el soporte no esta verificado, la puerta `agent` y `agent_think_off` permiten validar bucles multi-turno de llamadas a herramientas antes de llevarlos a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "not yet re-measured" y que ninguna de las puertas de correccion tiene ejecuciones registradas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 35B ocupa del orden de 20 GB de pesos, mas la cache KV para 40.960 tokens, que depende de la configuracion del modelo (no disponible).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el unico dispositivo mencionado en la tarjeta.
- GPU consumer: no se documenta soporte para RTX 4090 ni otras GPU NVIDIA; el runtime es ROCm/hrx-system.
- Despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`, aunque para este paquete hay que compilarlo desde el commit `c78994a957` de loom-port con Bazel) o Lemonade (`lemonade pull loom-draft/mradermacher-Qwen4-35B-A3B-RP-Uncensored-i1-loom`), con la advertencia de que las versiones publicadas aun no sirven estos programas.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo estan pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B-RP-Uncensored-i1, Loom) | 35B totales / 3B activos | 40.960 tokens | `.loom` + GGUF Q4_K_M | MIT | Solo runtime Loom en Strix Halo; gates sin medir |
| `mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF` | 35B totales / 3B activos | no disponible | GGUF | MIT (segun este paquete) | Checkpoint fuente; ejecutable con llama.cpp |
| Qwen4-35B-A3B base | 35B totales / 3B activos | no disponible | safetensors/GGUF | no disponible | Modelo original sin fine-tune RP; detalles no disponibles |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra una revision concreta de ROCm/hrx-system y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured"; no hay garantia medida de que la salida coincida con llama.cpp.
- Fine-tune "uncensored": el ajuste RP reduce los rechazos del modelo base, lo que aumenta el riesgo de generar contenido inapropiado o no alineado; requiere moderacion propia en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas para este checkpoint.
- Concurrencia limitada a 1 peticion simultanea y 4.096 tokens de salida maximos por defecto, lo que restringe despliegues de alto trafico.
- Sin soporte de imagen en Loom aunque el modelo upstream la tenga; tool calling, razonamiento y sampling sin determinar.
- Idiomas soportados no documentados; no se puede asumir un buen rendimiento multilingue.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base de Qwen4 no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen4-35B-A3B-RP-Uncensored-i1-loom
- Checkpoint fuente: https://huggingface.co/mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

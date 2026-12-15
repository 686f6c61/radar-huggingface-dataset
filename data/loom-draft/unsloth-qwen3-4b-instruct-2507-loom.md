# loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom

## Resumen

`loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom` es un paquete de inferencia en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Qwen3-4B-Instruct-2507-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-4B-Instruct-2507-GGUF`. No es un modelo nuevo: es una recompilacion del Qwen3-4B-Instruct-2507 original de Alibaba Qwen en un runtime especifico llamado Loom, orientado a GPUs AMD (en concreto la APU Ryzen AI Max+ 395 "Strix Halo", gfx1151), generado con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El modelo subyacente es un transformer denso de 4.000 millones de parametros, ajustado para instrucciones y con una ventana de contexto de 40.960 tokens segun la configuracion del paquete. La relevancia de este repositorio concreto es acotada: sirve como prueba de concepto de un runtime alternativo a llama.cpp sobre hardware AMD, y su propia model card advierte de que es un "draft runtime" que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir.

El repositorio tiene un tamano declarado de 0.0 GB, 1 descarga y 0 likes, y fue creado el 15 de diciembre de 2026. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (segun nombre del modelo base; no detallado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen, empaquetado en formato Loom) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generado desde GGUF |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe el entrenamiento del modelo base Qwen3-4B-Instruct-2507: no se indican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se detalla es el proceso de empaquetado: `loom-port` (commit `bbb57cca9b`) genera programas Loom y una tarjeta `model.json` a partir del GGUF `Qwen3-4B-Instruct-2507-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-4B-Instruct-2507-GGUF` (revision `a06e946`), compilando contra ROCm/hrx-system (commit `4804a0259e`) con backports de runtime propios.

El paquete incluye `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), los programas generados `program/*.loom`, los pesos `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y un `REPORT.md` con la metodologia de medida. El runtime expone opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria), que son las empleadas en las mediciones de rendimiento de la tarjeta.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Capacidad de tool calling: marcada como "not determined" en la tabla de caracteristicas del paquete.
- Modo de razonamiento o thinking: marcado como "not determined"; el "reasoning effort" figura como "not applicable".
- Decodificacion especulativa: "not applicable".
- Entrada de imagen: "not applicable".
- Entrada o salida de audio: "not applicable".
- Muestreo (temperature, top_k, seed, penalizaciones): "not determined".
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de runtimes alternativos en hardware AMD: el paquete permite comparar el rendimiento y la correccion de Loom frente a llama.cpp sobre una APU Strix Halo (gfx1151), ejecutando el mismo GGUF cuantizado en Q4_K_XL.
- Pruebas de integracion con clientes compatibles con OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede apuntar un cliente existente (por ejemplo, un SDK de OpenAI) al servidor local sin cambios de codigo.
- Prototipado de asistentes conversacionales de un solo usuario: con 40.960 tokens de contexto y concurrencia 1, es adecuado para sesiones interactivas individuales con documentos largos de hasta decenas de miles de tokens.
- Validacion de correccion numerica de kernels: las puertas de `loom-benchmark` (kernel_tests, golden, compare, kl) permiten verificar que los kernels generados coinciden con las implementaciones de referencia y con la salida de llama.cpp.
- Investigacion sobre compilacion de modelos a programas: util para estudiar como `loom-port` traduce un GGUF a programas `.loom` sin intervencion de un LLM y que fidelidad numerica se obtiene.
- Banco de pruebas de cuantizacion UD-Q4_K_XL: permite medir en un runtime concreto la degradacion de calidad de la cuantizacion dinamica de Unsloth frente a una ejecucion f32 de referencia (puerta `kl`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo "are not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecucion registrada no constituye evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint de origen es una cuantizacion Q4_K_XL de un modelo de 4B, lo que situa el peso de los pesos en el orden de 2 a 3 GB, aunque la informacion proporcionada no da cifra exacta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la seccion de rendimiento de la tarjeta.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a AMD via ROCm/hrx-system y no se menciona soporte en GPUs NVIDIA ni en tarjetas consumer discretas.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), o Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom`). Advertencia: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `bbb57cca9bfc4f265a3c8a32208d6b870b5eb941` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (sin mediciones registradas).
- Concurrencia maxima: 1 peticion simultanea.
- Memoria: el preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom` | 4B | 40.960 tokens | Loom (`.loom`) | MIT | Paquete de runtime para AMD Loom; sin mediciones publicadas |
| `unsloth/Qwen3-4B-Instruct-2507-GGUF` | 4B | no disponible en la informacion | GGUF (UD-Q4_K_XL) | MIT | Checkpoint de origen, ejecutable con llama.cpp |
| Qwen3-4B-Instruct-2507 (original) | 4B | no disponible en la informacion | safetensors (formato habitual) | MIT | Modelo base de Alibaba Qwen |

La comparativa se limita a estos tres elementos porque la busqueda web no devolvio informacion sobre modelos alternativos de la misma categoria; los resultados de busqueda corresponden a productos no relacionados con IA (Loom de grabacion de video y la marca de ropa Loom).

## Limitaciones y advertencias

- Es un "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Ausencia total de evidencia de correccion: ninguna de las puertas de `loom-benchmark` tiene ejecucion registrada para Strix Halo, por lo que no hay garantia publicada de que la salida coincida con llama.cpp.
- Tool calling, razonamiento y muestreo figuran como "not determined": no se sabe si funcionan correctamente en este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con varios usuarios.
- Salida maxima de 4.096 tokens por peticion, inferior a la ventana de contexto de 40.960 tokens.
- Sin soporte de imagen, audio ni decodificacion especulativa.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- Repositorio con 1 descarga y 0 likes y creado en diciembre de 2026: no hay evidencia de uso ni de mantenimiento comunitario.
- La licencia MIT del paquete no exime de verificar las condiciones del modelo base y del checkpoint GGUF de origen.
- Riesgo de alucinacion y sesgos del modelo base: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-4B-Instruct-2507-loom
- Checkpoint de origen: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web obtenidos no guardan relacion con el modelo (corresponden a Loom de grabacion de video y a la marca de ropa Loom).

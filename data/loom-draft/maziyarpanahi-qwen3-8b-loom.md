# loom-draft/MaziyarPanahi-Qwen3-8B-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen3-8B-loom` es un paquete de despliegue para la plataforma Loom de AMD (ROCm/hrx-system), no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF sin modificar `Qwen3-8B.Q4_K_M.gguf` de MaziyarPanahi (derivado de Qwen3-8B) en forma de programas `.loom`, un `model.json` y el tokenizador, generados automaticamente con la herramienta `loom-port` (sin intervencion de un LLM en el proceso).

El objetivo es ejecutar Qwen3-8B cuantizado en Q4_K_M sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), ofreciendo una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o Lemonade. Es relevante porque ilustra una via alternativa a llama.cpp para servir modelos GGUF en hardware AMD, aunque se trata de un runtime en estado draft: la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas sin compilar `loom-serve` desde un commit concreto de loom-port.

El modelo subyacente es Qwen3-8B, un transformer denso de 8.000 millones de parametros con modo de razonamiento (etiquetas think) y ventana de contexto nativa de 40.960 tokens segun la configuracion del paquete. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B), empaquetado como programas Loom |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-8B.Q4_K_M.gguf) empaquetado en programas `.loom` y `weights.loom` |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `40c6eb6cf9` |
| Runtime objetivo | ROCm/hrx-system commit `4804a0259e` |
| Hardware de referencia | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |
| Tamano del repo | 0,0 GB (declarado) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: reutiliza el checkpoint GGUF `Qwen3-8B.Q4_K_M.gguf` de `MaziyarPanahi/Qwen3-8B-GGUF` (revision `ac6dd95`). La arquitectura subyacente corresponde a Qwen3-8B, un transformer denso de 8.000 millones de parametros. Los programas `.loom` se generan con `loom-port`, una herramienta que traduce el grafo del modelo y sus kernels a codigo ejecutable sobre el runtime de AMD (hrx-system), sin bucle de LLM en la generacion.

El paquete incluye `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json`, `model.json.lock`, `info.json` y `REPORT.md`. La verificacion de integridad se realiza mediante sha256 de los ficheros fuente en `loom-fetch`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base, ya que la model card del paquete no lo detalla.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y salida maxima de 4.096 tokens.
- Razonamiento / thinking: estado "no determinado" en la tabla de features del paquete.
- Tool calling / function calling: estado "no determinado".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "no determinado".
- Concurrencia: 1 peticion concurrente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat local en Strix Halo: desplegar Qwen3-8B Q4_K_M en un Ryzen AI Max+ 395 mediante `loom-serve` o Lemonade y exponer un endpoint OpenAI en `127.0.0.1:8080` para asistentes locales sin GPU NVIDIA. Adecuado porque el paquete esta orientado especificamente a gfx1151.
- Evaluacion de runtimes alternativos a llama.cpp en AMD: usar el paquete para comparar la fidelidad de logits, la consistencia concurrente y el muestreo frente a la referencia de llama.cpp mediante las gates de `loom-benchmark`. Util para ingenieros que evaluan el stack ROCm/hrx-system.
- Prototipado de aplicaciones con contexto largo: el limite de 40.960 tokens por peticion permite procesar documentos extensos o historiales de conversacion largos en una sola llamada, siempre que se respete la salida maxima de 4.096 tokens.
- Integracion en pipelines de desarrollo con API OpenAI: al exponer `/v1/chat/completions`, cualquier cliente compatible con OpenAI puede apuntar al servidor local para tareas de generacion de texto en entornos de desarrollo sin conexion a servicios en la nube.
- Pruebas de regresion de kernels: los programas generados incluyen kernels que pueden validarse contra implementaciones de referencia mediante `kernel_tests` y las gates de correccion, util para desarrolladores que contribuyen al runtime.
- Banco de pruebas de cuantizacion Q4_K_M: medir el impacto de la cuantizacion Q4_K_M de Qwen3-8B en calidad y latencia sobre hardware AMD, comparando con la misma cuantizacion en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento para Strix Halo (gfx1151) "no se han vuelto a medir todavia", y todas las gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es Q4_K_M de 8B, lo que tipicamente ocupa del orden de 5 GB en pesos, pero la model card no publica cifras de memoria.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend `amdgpu://`.
- Compatibilidad con GPU consumer NVIDIA: no aplicable; el paquete esta generado contra el runtime AMD ROCm/hrx-system.
- Opciones de despliegue:
  - Lemonade: `lemonade pull loom-draft/MaziyarPanahi-Qwen3-8B-loom` (segun la model card, la version publicada de Lemonade todavia no puede servir estos programas draft).
  - `loom-serve` desde `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve --model=Qwen3-8B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
  - Compilacion manual de `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; la model card indica que las mediciones para Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime | Observaciones |
|---|---|---|---|---|---|---|
| loom-draft/MaziyarPanahi-Qwen3-8B-loom | 8B denso | 40.960 tokens | Q4_K_M | MIT | hrx-loom / Loom (AMD) | Paquete draft, gates sin medir |
| MaziyarPanahi/Qwen3-8B-GGUF | 8B denso | Segun Qwen3-8B | GGUF (incluye Q4_K_M) | MIT | llama.cpp, Ollama, etc. | Checkpoint fuente sin empaquetar |
| Qwen/Qwen3-8B | 8B denso | Segun model card oficial | safetensors / GGUF | MIT (segun el paquete) | Multiples | Modelo base original |

No se dispone de datos de rendimiento comparativo porque las gates del paquete no estan medidas.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de `loom-port` `40c6eb6cf9` y requieren backports de runtime; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde el commit indicado.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con carga concurrente.
- Salida maxima de 4.096 tokens por peticion, que puede ser insuficiente para tareas de generacion larga.
- Tool calling, razonamiento/thinking y muestreo aparecen como "no determinado": no hay evidencia publicada de su funcionamiento en este paquete.
- Todas las gates de correccion estan sin medir ("not yet re-measured"), por lo que no hay evidencia de fidelidad frente a llama.cpp.
- Repo con 0 descargas y 0 likes; sin senales de adopcion ni mantenimiento verificado.
- Licencia MIT declarada en la tarjeta, pero conviene verificar las condiciones del modelo base Qwen3-8B antes de uso comercial.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados no disponibles en la tarjeta.
- Dependencia de hardware AMD especifico (gfx1151); no hay informacion sobre otros backends.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-8B-loom
- Checkpoint fuente: https://huggingface.co/MaziyarPanahi/Qwen3-8B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

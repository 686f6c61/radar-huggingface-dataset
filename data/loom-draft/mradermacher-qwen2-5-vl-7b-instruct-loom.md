# loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom

## Resumen

`loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom` es un paquete de ejecucion (formato `.loom`, con programas generados y una tarjeta `model.json`) para el runtime Loom de AMD, construido a partir del checkpoint GGUF sin modificar `mradermacher/Qwen2.5-VL-7B-Instruct-GGUF` en cuantizacion Q4_K_M. El modelo subyacente es Qwen2.5-VL-7B-Instruct, un modelo multimodal de vision y lenguaje de 7.000 millones de parametros desarrollado por Alibaba Qwen, convertido a GGUF por mradermacher. El paquete ha sido generado con la herramienta `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system `4804a0259e`.

El interes de esta publicacion no reside en el modelo en si, sino en el formato de despliegue: traduce un GGUF de llama.cpp a programas Loom ejecutables sobre GPU AMD (en concreto apunta a Strix Halo, gfx1151) con una API compatible con OpenAI. Es un artefacto en estado de borrador ("draft runtime"): la propia tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

Relevancia actual: muestra la emergencia de un ecosistema alternativo de inferencia para hardware AMD integrado, con enfasis en portabilidad de checkpoints GGUF existentes y en verificacion formal de correccion frente a llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL, vision-lenguaje); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | 7B (segun el nombre del modelo base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-VL-7B-Instruct, un modelo de lenguaje y vision de la familia Qwen2.5-VL de Alibaba. Esta publicacion no aporta informacion sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO): esos datos no estan disponibles en la informacion proporcionada.

Lo que si describe la tarjeta es la capa de despliegue: `loom-port` genera programas `.loom` a partir del GGUF `Qwen2.5-VL-7B-Instruct.Q4_K_M.gguf` (commit `cfa2baa` del repositorio de mradermacher), sin bucle de LLM en la generacion. El paquete incluye `model.json` con ficheros fuente fijados por sha256, `tokenizer.json`, `llm_config.json`, `info.json` con mediciones y evidencias de puertas, y `REPORT.md` con la metodologia. El runtime expone una API estilo OpenAI en `/v1/chat/completions`, con 1 peticion concurrente y un maximo de 4.096 tokens de salida por defecto.

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Concurrencia: 1 peticion simultanea.
- Salida maxima: 4.096 tokens (preset `max_tokens`).
- Tool calling: no aplicable segun la tarjeta.
- Razonamiento / modo thinking: no aplicable segun la tarjeta.
- Decodificacion especulativa: no aplicable segun la tarjeta.
- Entrada de imagen: **no soportada por Loom**, aunque el modelo upstream Qwen2.5-VL si la tiene. Esta es la limitacion funcional mas importante del paquete.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, etc.): estado no determinado ("not determined") en la tarjeta.

## Casos de uso

- Servicio de chat de texto en local sobre GPU AMD Strix Halo: el paquete expone un endpoint compatible con OpenAI, de modo que cualquier cliente que hable con la API de OpenAI puede apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de codigo. Adecuado para prototipos y entornos de desarrollo en hardware AMD integrado.
- Procesamiento de documentos largos en texto: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola pasada, sin troceado agresivo.
- Evaluacion de la cadena de herramientas Loom: este paquete sirve como banco de pruebas para validar `loom-port`, `loom-fetch` y `loom-serve` frente a una referencia de llama.cpp, gracias a las puertas de correccion (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`).
- Integracion en Lemonade: el flujo documentado (`lemonade pull loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom`) permite desplegar el modelo desde el gestor de Lemonade, util para entornos de escritorio con GPU AMD.
- Generacion de texto asistida en pipelines de CI: al ser un artefacto versionado con `model.json.lock` y verificacion sha256 de los ficheros fuente, encaja en flujos reproducibles donde se necesita fijar exactamente la version del modelo y del runtime.
- Comparativa de rendimiento entre runtimes: la tarjeta incluye una seccion "Performance vs llama.cpp" pensada para medir throughput y latencia en Strix Halo (gfx1151), util para decidir entre Loom y llama.cpp en ese hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones para Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un checkpoint de 7B en Q4_K_M ocupa del orden de 4-5 GB de pesos; el runtime usa un pool de memoria fijo (`--pool_backing=fixed`) que se reserva por adelantado, pero la tarjeta no publica el tamano del pool.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la seccion de rendimiento.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a AMD (ROCm/hrx-system) y no se mencionan GPUs NVIDIA.
- Opciones de despliegue:
  - `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar el paquete.
  - Lemonade (`lemonade pull ...`), aunque la tarjeta advierte de que la version publicada no puede servirlo todavia.
  - Compilacion manual de `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; las mediciones aun no se han repetido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom` | 7B | 40.960 tokens | `.loom` (desde GGUF Q4_K_M) | MIT | Runtime AMD Loom, borrador; sin vision en Loom |
| `mradermacher/Qwen2.5-VL-7B-Instruct-GGUF` | 7B | No disponible | GGUF | MIT | Checkpoint de origen; ejecutable en llama.cpp con vision |
| Qwen2.5-VL-7B-Instruct (Alibaba Qwen) | 7B | No disponible | safetensors | No disponible | Modelo original en Hugging Face; vision y lenguaje completos |

La comparativa se limita a los tres artefactos implicados en la cadena de conversion; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: la tarjeta indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit indicado de loom-port.
- Sin vision: aunque el modelo base Qwen2.5-VL-7B-Instruct es multimodal, Loom no soporta entrada de imagen en este paquete.
- Sin tool calling ni modo thinking: la tarjeta los marca como "not applicable".
- Sin decodificacion especulativa.
- Sin mediciones de rendimiento ni evidencias de correccion registradas para Strix Halo; todas las puertas aparecen como "not yet re-measured".
- Muestreo no determinado: el comportamiento de temperature, top_k, seed y penalizaciones no esta verificado.
- Concurrencia limitada a 1 peticion simultanea.
- Salida maxima de 4.096 tokens por defecto.
- Idiomas soportados no documentados en la tarjeta; no se puede garantizar cobertura multilingue especifica.
- Licencia MIT declarada por el paquete; conviene verificar la licencia del checkpoint original de Qwen2.5-VL antes de uso comercial, ya que la informacion proporcionada no la detalla.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de 7B en cuantizacion Q4_K_M, es esperable una degradacion respecto al modelo en precision completa, pero no hay datos que lo cuantifiquen.
- La busqueda web realizada devolvio unicamente resultados sobre Loom (la aplicacion de grabacion de video) y la marca de ropa Loom, sin relacion con este runtime; no hay informacion externa adicional disponible.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen2.5-VL-7B-Instruct-loom
- Checkpoint base (GGUF): https://huggingface.co/mradermacher/Qwen2.5-VL-7B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

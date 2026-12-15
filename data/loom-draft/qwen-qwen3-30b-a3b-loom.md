# loom-draft/Qwen-Qwen3-30B-A3B-loom

## Resumen

`loom-draft/Qwen-Qwen3-30B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3-30B-A3B-Q4_K_M.gguf` de Qwen, sin modificar los pesos. Lo publica el usuario `loom-draft` y su proposito no es ofrecer un modelo nuevo, sino empaquetar un modelo existente para el runtime Loom de AMD, orientado a GPUs integradas como la Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es Qwen3-30B-A3B, un transformer de tipo Mixture-of-Experts con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, cuantizado en Q4_K_M. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida segun el preset.

Es relevante ahora porque demuestra la via de ejecucion de modelos GGUF grandes sobre hardware AMD integrado mediante kernels generados por `loom-port`, aunque se trata de un runtime en estado de borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y las mediciones de rendimiento y correccion no se han vuelto a realizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Qwen3-30B-A3B) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); paquete Loom con `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Runtime | Loom (`loom-serve`, `hrx-loom`), dispositivo `amdgpu://` |
| Tamano del repo | 0,0 GB (según Hugging Face; el repo no contiene los pesos) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: `loom-port` (commit `40c6eb6cf9`) genera programas Loom a partir del GGUF `Qwen3-30B-A3B-Q4_K_M.gguf` del repositorio `Qwen/Qwen3-30B-A3B-GGUF` en la revision `e4d4baf`. El generador se ejecuta sin un LLM en el bucle y produce kernels y programas `.loom` compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports del propio `loom-port`.

La arquitectura efectiva es la del modelo base Qwen3-30B-A3B: un transformer MoE con 30B parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO, ya que la tarjeta del paquete no lo documenta. Tampoco se indica si el runtime implementa decodificacion especulativa: la tabla de caracteristicas la marca como "no aplicable".

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por peticion segun el preset.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; el esfuerzo de razonamiento figura como "no aplicable".
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en hardware AMD integrado: el paquete permite servir Qwen3-30B-A3B en una Ryzen AI Max+ 395 mediante `loom-serve`, con contexto de 40.960 tokens, lo que lo hace apto para un asistente personal que no dependa de la nube.
- Analisis de documentos largos en local: con 40.960 tokens de contexto se pueden procesar informes, contratos o articulos completos en una sola peticion, siempre que la salida no supere los 4.096 tokens.
- Evaluacion de runtimes alternativos: util para ingenieros que comparan el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF, ya que la tarjeta define gates de correccion (kernel_tests, golden, compare, kl, sampling, agent) y un `REPORT.md` con la metodologia.
- Integracion en Lemonade: el paquete se puede descargar con `lemonade pull loom-draft/Qwen-Qwen3-30B-A3B-loom`, pensado para flujos de trabajo con el servidor local de Lemonade una vez que el runtime lo soporte.
- Prototipado de agentes con tool calling: aunque el soporte de tool calling figura como "no determinado", el modelo base Qwen3-30B-A3B es conocido por sus capacidades de agente; el paquete incluye gates especificos (`agent`, `agent_think_off`) para validar ese comportamiento cuando se midan.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su uso y redistribucion en productos internos o comerciales, sujeto a la licencia del modelo base.
- Banco de pruebas de cuantizacion Q4_K_M: permite medir la calidad de la cuantizacion Q4_K_M frente a la ejecucion en f32 del mismo GGUF mediante el gate `kl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correccion aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: el checkpoint es Qwen3-30B-A3B en Q4_K_M; el modelo base tiene 30B parametros totales, por lo que la huella de pesos ronda los 17-18 GB en Q4_K_M (estimacion a partir del tamano y la cuantizacion, no confirmada en la tarjeta). El paquete no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. No se mencionan otras GPU.
- Compatibilidad con GPU de consumo: el hardware objetivo es una APU con memoria unificada, no una GPU discreta; no hay datos para RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: `loom-serve` (compilado desde el commit de `loom-port` `40c6eb6cf9625d77c28349cc395771493739cc54` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `hrx-loom` 0.3.0 y Lemonade. La tarjeta advierte de que `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-30B-A3B-loom` | 30B totales, ~3B activos (MoE) | 40.960 tokens | Paquete Loom (GGUF Q4_K_M base) | MIT | Runtime en borrador; gates sin medir |
| `Qwen/Qwen3-30B-A3B-GGUF` | 30B totales, ~3B activos (MoE) | no disponible en la informacion | GGUF para llama.cpp y derivados | no disponible en la informacion | Checkpoint fuente del paquete |
| llama.cpp (referencia de ejecucion) | mismo modelo | no disponible | GGUF | no disponible | Referencia usada por los gates de correccion del paquete |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `40c6eb6cf9` y requieren compilar `loom-serve` desde ese commit; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured": no hay evidencia registrada de correccion en Strix Halo.
- Rendimiento frente a llama.cpp sin medir en el hardware objetivo.
- Tool calling, modo thinking y muestreo figuran como "no determinado"; no se debe asumir su funcionamiento en produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con trafico paralelo.
- Maximo de 4.096 tokens de salida por peticion, inferior al contexto de entrada.
- Idiomas soportados no disponibles en la tarjeta del paquete.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; son los inherentes al modelo base Qwen3-30B-A3B.
- Licencia MIT del paquete, pero la licencia del modelo base no se detalla en la informacion disponible; conviene verificar los terminos de Qwen3-30B-A3B antes de uso comercial.
- El repositorio tiene un tamano de 0,0 GB: no contiene los pesos, que se obtienen con `loom-fetch` desde el checkpoint fuente.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-30B-A3B-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Repositorio `hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

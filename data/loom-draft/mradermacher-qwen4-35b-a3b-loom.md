# loom-draft/mradermacher-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/mradermacher-Qwen4-35B-A3B-loom` es un paquete de inferencia en formato Loom (`.loom` + `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF no modificado `mradermacher/Qwen4-35B-A3B-GGUF`, en su cuantizacion `Qwen4-35B-A3B.Q4_K_M.gguf`. No es un modelo entrenado por el autor del repositorio: es un artefacto de portabilidad que traduce un GGUF existente a programas Loom ejecutables sobre el runtime `hrx-loom` de ROCm, orientados a GPU AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 "Strix Halo").

El modelo subyacente es Qwen4-35B-A3B, un modelo de la familia Qwen con 35.000 millones de parametros totales y 3.000 millones activos (arquitectura Mixture-of-Experts segun la nomenclatura A3B), distribuido en cuantizacion Q4_K_M. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida definido en el preset.

Su relevancia es acotada pero tecnica: demuestra el estado de un runtime alternativo (Loom/hrx-system) para ejecutar modelos MoE grandes en hardware AMD de consumo con memoria unificada. El propio autor lo etiqueta como "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas, y las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el nombre A3B sugiere Mixture-of-Experts con 3B activos) |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador del modelo) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas Loom (`program/*.loom`, `weights.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD gfx1151 (Ryzen AI Max+ 395 "Strix Halo") |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen4-35B-A3B ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada. Lo unico que se puede afirmar con certeza es que el identificador indica 35B de parametros totales con 3B activos, lo que corresponde a un diseno Mixture-of-Experts con enrutado disperso, y que el checkpoint de origen es un GGUF cuantizado en Q4_K_M producido por el usuario `mradermacher`.

La innovacion tecnica del paquete no esta en el modelo sino en la capa de ejecucion: `loom-port` (commit `c78994a957`) genera programas Loom a partir del GGUF sin modificar el checkpoint y sin intervencion de un LLM en el bucle. Los programas se compilan contra `ROCm/hrx-system` (revision `4804a0259e`) con backports de runtime propios. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` con las mediciones y evidencias de puertas, y un `REPORT.md` con el procedimiento de medida. La decodificacion especulativa se marca como "no aplicable" en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling: estado "no determinado" en la tarjeta del autor.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento configurable: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo de origen si la soporta.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado" en el paquete.
- Multilingue: no disponible.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta disenado para ejecutarse en un Ryzen AI Max+ 395 con memoria unificada, aprovechando el runtime `hrx-loom` sobre ROCm gfx1151. Es el escenario para el que se genero.
- Evaluacion de runtimes alternativos frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) pensadas para comparar token a token la salida de Loom contra la referencia de llama.cpp sobre el mismo GGUF.
- Procesamiento de documentos largos: con 40.960 tokens de contexto se pueden pasar contratos, informes o articulos completos en una sola peticion, aunque con 1 sola peticion concurrente el rendimiento agregado sera bajo.
- Asistente conversacional de un solo usuario: el limite de concurrencia de 1 peticion lo hace adecuado para uso personal o de escritorio, no para servicio multiusuario.
- Pruebas de integracion con la API OpenAI: el endpoint `/v1/chat/completions` permite sustituir un cliente OpenAI existente por `loom-serve` para validar flujos de aplicacion.
- Prototipado de agentes y tool calling: el paquete incluye puertas `agent` y `agent_think_off` para validar bucles multi-turno con llamadas a herramientas, aunque el estado de tool calling figura como no determinado.
- Comparacion de cuantizaciones: al estar fijado a Q4_K_M, sirve como punto de referencia frente a otras cuantizaciones del mismo modelo base en GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta del autor indica explicitamente que los resultados de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35B de parametros en Q4_K_M (aproximadamente 4,5-5 bits efectivos por peso) el peso del modelo ronda los 20-22 GB, mas overhead de contexto para 40.960 tokens; el paquete usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada. No se mencionan otras GPU.
- GPU consumer: el unico hardware referenciado es el SoC Strix Halo; no hay datos para RTX 4090, A100, H100 ni otras.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/mradermacher-Qwen4-35B-A3B-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; las mediciones no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-Qwen4-35B-A3B-loom` | 35B totales / 3B activos | 40.960 tokens | Loom (desde GGUF Q4_K_M) | MIT | Runtime draft, solo AMD gfx1151, 1 peticion concurrente |
| `mradermacher/Qwen4-35B-A3B-GGUF` | 35B totales / 3B activos | no disponible | GGUF | MIT (heredada) | Checkpoint de origen; ejecutable con llama.cpp |
| `Qwen/Qwen4-35B-A3B` (modelo upstream) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo original; soporta entrada de imagen segun la tarjeta |

La comparativa se limita a las tres variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin mediciones de rendimiento ni de correccion: todas las puertas aparecen como "not yet re-measured" y el rendimiento en Strix Halo no se ha vuelto a medir.
- Concurrencia de 1 peticion: no apto para servicio multiusuario ni para cargas con paralelismo.
- Entrada de imagen no soportada por Loom, aunque el modelo de origen si la soporta.
- Tool calling, razonamiento y muestreo figuran como "no determinado": no hay evidencia de que funcionen correctamente en este paquete.
- Contexto limitado a 40.960 tokens por peticion y salida limitada a 4.096 tokens por el preset.
- Hardware restringido a AMD gfx1151; no hay soporte documentado para GPU NVIDIA ni para otras arquitecturas AMD.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones publicadas para este paquete.
- Licencia MIT declarada en la tarjeta, pero el modelo base y el checkpoint de origen pueden tener condiciones adicionales no detalladas aqui; conviene verificar la licencia del modelo upstream antes de uso comercial.
- El paquete no modifica el checkpoint: cualquier limitacion del GGUF Q4_K_M de origen (perdida de precision por cuantizacion) se hereda.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen4-35B-A3B-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen4-35B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

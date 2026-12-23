# loom-draft/unsloth-gpt-oss-20b-loom

## Resumen

`loom-draft/unsloth-gpt-oss-20b-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `unsloth/gpt-oss-20b-GGUF`, en concreto el fichero `gpt-oss-20b-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y lo genera la herramienta `loom-port`, un traductor que compila los pesos GGUF a programas nativos de Loom para ejecutarse sobre el runtime `hrx-system` de ROCm.

El modelo subyacente es gpt-oss-20b, un modelo de 20.000 millones de parametros en arquitectura transformer con mezcla de expertos (MoE) y modo de razonamiento, distribuido originalmente por OpenAI y empaquetado en GGUF por Unsloth. Este paquete concreto no modifica los pesos: solo los recompila para el backend Loom, orientado a GPUs AMD (en particular Strix Halo, gfx1151).

Su relevancia es de nicho pero practica: permite servir gpt-oss-20b en hardware AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por peticion y un maximo de 4.096 tokens de salida. Es un runtime en estado de borrador, con las puertas de correccion aun sin re-medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base gpt-oss-20b |
| Parametros totales | 20.000 millones (modelo base gpt-oss-20b) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, recompilado a programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

Los pesos provienen del checkpoint `unsloth/gpt-oss-20b-GGUF` (revision `d449b42`), fichero `gpt-oss-20b-UD-Q4_K_XL.gguf`, cuantizado en Q4_K_XL por Unsloth. El paquete Loom no reentrena ni modifica el modelo: `loom-port` (commit `85a695125d`) traduce el GGUF a programas `.loom` y `weights.loom` ejecutables sobre el runtime `hrx-system` de ROCm (commit `cffb8e5e85`), con backports de runtime propios.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineamiento del modelo base. La tarjeta tampoco documenta innovaciones de decodificacion: la decodificacion especulativa figura como "no aplicable" y el modo de razonamiento como "no aplicable" en este paquete. El unico ajuste de ejecucion destacado es `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU, y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia limitada a una peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta.
- Esfuerzo de razonamiento: estado "no determinado".
- Modo de razonamiento y decodificacion especulativa: marcados como "no aplicable" en este paquete.
- Entrada de imagen y audio: marcadas como "no aplicable".
- Muestreo (temperatura, top_k, semilla): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre GPU AMD: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, util para prototipar asistentes en equipos con Strix Halo sin depender de CUDA.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, permite resumir o extraer informacion de contratos, informes o articulos de decenas de miles de tokens en una sola llamada.
- Generacion de texto en pipelines internos: la API HTTP estandar facilita integrarlo en scripts y flujos de automatizacion que ya hablan el protocolo de OpenAI.
- Evaluacion de runtimes alternativos: sirve como banco de pruebas para comparar el backend Loom frente a llama.cpp sobre el mismo GGUF, con las puertas `golden`, `compare` y `kl` de loom-benchmark.
- Desarrollo de agentes (con reservas): la tarjeta contempla pruebas de bucle multi-turno con tool calling (`agent`, `agent_think_off`), aunque el soporte de tool calling figura como no determinado.
- Inferencia de un solo usuario en escritorio: al limitar la concurrencia a 1, encaja en escenarios de asistente personal o estacion de trabajo individual mas que en servidores compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "aun no se han vuelto a medir", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint es un GGUF Q4_K_XL de un modelo de 20.000 millones de parametros, lo que orientativamente lo situa en el orden de 12-13 GB de pesos, aunque la tarjeta no lo confirma.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con runtime ROCm `hrx-system`.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para el backend `amdgpu` de Loom.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/unsloth-gpt-oss-20b-loom`). La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo estan pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/unsloth-gpt-oss-20b-loom | 20.000 M (MoE) | 40.960 | Loom (`.loom`) | MIT | Runtime en borrador, solo AMD |
| unsloth/gpt-oss-20b-GGUF | 20.000 M (MoE) | no disponible | GGUF | MIT | Checkpoint de origen, compatible con llama.cpp |
| gpt-oss-20b (original) | 20.000 M (MoE) | no disponible | safetensors | MIT | Modelo base de OpenAI |

La comparativa se limita al mismo modelo en distintos empaquetados, ya que la informacion disponible no incluye datos de rendimiento ni de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y no los sirven hrx-loom 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: ninguna puerta de loom-benchmark tiene ejecucion registrada en Strix Halo; no hay garantia documentada de equivalencia con llama.cpp.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos.
- Tool calling, esfuerzo de razonamiento y muestreo figuran como "no determinado"; no deben asumirse en produccion.
- Modo de razonamiento, decodificacion especulativa, vision y audio marcados como "no aplicable" en este paquete.
- Licencia MIT heredada del modelo base; conviene verificar las condiciones del checkpoint original de gpt-oss-20b antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no hay garantia de cobertura multilingue.
- Tamano del repo de 0,0 GB y solo 79 descargas: senal de paquete experimental con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-gpt-oss-20b-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/gpt-oss-20b-GGUF
- Runtime ROCm hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

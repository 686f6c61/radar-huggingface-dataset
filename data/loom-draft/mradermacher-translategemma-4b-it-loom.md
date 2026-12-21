# loom-draft/mradermacher-translategemma-4b-it-loom

## Resumen

`loom-draft/mradermacher-translategemma-4b-it-loom` es un paquete de ejecucion (formato `.loom`) que empaqueta el checkpoint GGUF `translategemma-4b-it.Q4_K_M.gguf`, derivado a su vez de `mradermacher/translategemma-4b-it-GGUF`, una cuantizacion Q4_K_M del modelo `google/translategemma-4b-it`. El paquete lo publica el usuario `loom-draft` y lo genera la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso de generacion, a partir de programas `.loom` y un `model.json` que describen el modelo para el runtime Loom de AMD (ROCm/hrx-system).

El modelo subyacente es un modelo de traduccion de 4.000 millones de parametros en su variante instruct (`-it`), pensado para tareas de traduccion automatica. El paquete anade una capa de despliegue especifica para GPU AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 "Strix Halo"), exponiendo una API compatible con OpenAI (`/v1/chat/completions`).

Su relevancia es acotada y experimental: es un "draft runtime" que no puede servirse con la version publicada de hrx-loom 0.3.0 ni con Lemonade sin compilar `loom-serve` desde el mismo commit de loom-port, y ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, etc.) tiene mediciones registradas para Strix Halo. Debe tratarse como material de evaluacion temprana, no como un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma, transformer; detalles no confirmados en la informacion proporcionada) |
| Parametros totales | 4.000 millones (segun el nombre `4b` del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete incluye el checkpoint `translategemma-4b-it.Q4_K_M.gguf` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `translategemma-4b-it` ni su proceso de entrenamiento: no se indican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. El nombre y el identificador `google/translategemma-4b-it` sugieren un modelo de traduccion de la familia Gemma con 4.000 millones de parametros en variante instruct, pero estos extremos no se detallan en la model card proporcionada.

Lo que si se documenta es la capa de empaquetado: `loom-port` genera programas `.loom` y kernels a partir del GGUF sin modificar, junto con un `tokenizer.json`, un `llm_config.json` y un `model.json` con ficheros fuente fijados por sha256. El paquete se construyo contra ROCm/hrx-system `cffb8e5e85` con backports de runtime de loom-port. La model card indica que el modelo upstream soporta entrada de imagen, pero Loom no la soporta en esta version. No se documentan innovaciones como decodificacion especulativa (marcada como "not applicable") ni modos de razonamiento (tambien "not applicable").

## Capacidades

- Generacion de texto y traduccion automatica (el modelo base es un modelo de traduccion instruct).
- API compatible con OpenAI mediante `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion.
- Salida limitada a 4.096 tokens por peticion (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no aplicable segun la model card.
- Razonamiento / thinking: no aplicable segun la model card.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado" en la model card.

## Casos de uso

- Traduccion de documentos largos: el contexto de 40.960 tokens permite traducir articulos, informes o capitulos completos en una sola peticion, manteniendo coherencia terminologica dentro del documento.
- Traduccion por lotes en pipelines locales: al ejecutarse sobre GPU AMD con un runtime propio, puede integrarse en un flujo de procesamiento offline de textos (por ejemplo, localizacion de contenido) sin depender de servicios en la nube.
- Evaluacion comparativa de runtimes: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `consistency`) disenadas para comparar Loom frente a llama.cpp sobre el mismo GGUF; es util para validar la fidelidad numerica de kernels generados.
- Pruebas de integracion con API OpenAI: al exponer `/v1/chat/completions`, permite probar clientes compatibles con OpenAI contra un backend local AMD sin cambiar el codigo de la aplicacion.
- Prototipado en hardware Strix Halo: para desarrolladores con Ryzen AI Max+ 395 que quieran experimentar con inferencia local de un modelo de traduccion de 4B en Q4_K_M.
- Banco de pruebas de cuantizacion Q4_K_M: util para medir el impacto de la cuantizacion Q4_K_M en tareas de traduccion frente a otras precisiones del mismo checkpoint.
- Evaluacion de entradas multimodales (con limitaciones): el modelo upstream admite imagen, pero Loom no; el paquete no sirve para casos que requieran vision en esta version.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) no tienen ejecuciones registradas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 4.000 millones de parametros en Q4_K_M, la estimacion habitual ronda los 2,5-3 GB de pesos, mas overhead de contexto y runtime; no confirmado en la informacion proporcionada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a AMD con backend ROCm/hrx-system y no se mencionan otras GPU.
- Opciones de despliegue:
  - `loom-serve` (requiere compilar desde el commit `85a695125d` de loom-port con Bazel: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
  - Lemonade (`lemonade pull loom-draft/mradermacher-translategemma-4b-it-loom`), aunque la model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia.
  - `loom-fetch` para descargar el paquete desde Hugging Face.
- Ajustes recomendados en la model card: `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-translategemma-4b-it-loom` | 4B | 40.960 tokens | `.loom` (GGUF Q4_K_M empaquetado) | MIT | Runtime Loom para AMD Strix Halo; draft runtime sin mediciones |
| `mradermacher/translategemma-4b-it-GGUF` | 4B | no disponible | GGUF (incluye Q4_K_M) | MIT (segun el paquete derivado) | Checkpoint GGUF sin empaquetar; ejecutable con llama.cpp |
| `google/translategemma-4b-it` | 4B | no disponible | no disponible | no disponible | Modelo upstream; la model card del paquete indica que soporta imagen |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Draft runtime: los programas se generaron con loom-port `85a695125d` contra ROCm/hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: ninguna puerta de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene mediciones registradas para Strix Halo; no hay evidencia de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no se han vuelto a medir los resultados frente a llama.cpp en Strix Halo.
- Concurrencia limitada a 1 peticion simultanea.
- Salida limitada a 4.096 tokens por peticion.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Tool calling, razonamiento/thinking, esfuerzo de razonamiento y decodificacion especulativa marcados como no aplicables.
- Estado del muestreo (temperature, top_k, seed, penalizaciones) no determinado.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo de traduccion, conviene validar terminologia especializada.
- Licencia MIT segun los metadatos del paquete; no se detallan restricciones adicionales del modelo upstream en la informacion proporcionada.
- Tamano del repo reportado como 0,0 GB en Hugging Face, lo que puede indicar que los ficheros grandes no estan contabilizados o que el paquete no esta completo en el momento de la consulta.
- Uso comercial: la licencia MIT lo permite en principio, pero el estado de draft runtime y la ausencia de validacion de correccion desaconsejan su uso en produccion sin pruebas propias.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-translategemma-4b-it-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/translategemma-4b-it-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

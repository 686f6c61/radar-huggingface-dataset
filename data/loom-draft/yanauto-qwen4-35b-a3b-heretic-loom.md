# loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom

## Resumen

`loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom` es un paquete de despliegue en formato Loom (`.loom` programs más un `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `Qwen4-35B-A3B-Heretic-Q4_K_M.gguf` del modelo base `yanauto/Qwen4-35B-A3B-Heretic`. No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad que traduce el grafo y los pesos GGUF a programas Loom ejecutables sobre el runtime `hrx-loom` de ROCm, orientado a GPUs AMD (en concreto Strix Halo / gfx1151).

El interés practico es la ejecucion local de un modelo MoE de 35B parametros totales y 3B activos en cuantizacion Q4_K_M sobre hardware AMD integrado, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). El paquete esta marcado por el propio autor como **draft runtime**: requiere compilar `loom-serve` desde un commit concreto de `loom-port` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

La ficha se redacta a partir de la model card y los metadatos de Hugging Face; la informacion sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base no esta disponible en las fuentes consultadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica MoE con 35B totales y 3B activos; arquitectura interna del base no detallada) |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `weights.loom` + `tokenizer.json` + `llm_config.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Backend | `hrx-loom` (ROCm), dispositivo `amdgpu://` |
| Modelo base | `yanauto/Qwen4-35B-A3B-Heretic` @ `dbf5073` |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna del modelo base (tipo de atencion, capas, configuracion de expertos, funcion de activacion) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La model card del paquete Loom no describe el modelo, sino el proceso de generacion del paquete.

Lo que si documenta la card es la cadena de generacion: `loom-port` (commit `c78994a957`) compilo el GGUF `Qwen4-35B-A3B-Heretic-Q4_K_M.gguf` contra `ROCm/hrx-system` (`4804a0259e`) con backports de runtime, generando los programas `.loom` y el `model.json` (schema `loom-card/3`, generador `7742274`) sin intervencion de un LLM en el bucle. El paquete incluye `model.json.lock` con hashes sha256 verificados por `loom-fetch`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medida.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "not determined" en la card.
- Razonamiento / modo thinking: estado "not determined".
- Reasoning effort: estado "not determined".
- Sampling (temperature, top_k, seed, penalizaciones): estado "not determined".
- Entrada de imagen: **no soportada** en Loom, aunque el modelo base si la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible.

## Casos de uso

- **Asistente conversacional local en estacion de trabajo AMD**: el paquete expone un endpoint OpenAI-compatible en `127.0.0.1:8080` que se puede conectar a clientes existentes (SDKs de OpenAI, interfaces de chat) sin adaptar codigo, con 40.960 tokens de contexto para conversaciones largas.
- **Procesamiento de documentos extensos en local**: con 40.960 tokens de ventana se pueden pasar informes, contratos o articulos completos en una sola peticion y pedir resumenes o extraccion de datos, manteniendo los datos en la maquina del usuario.
- **Prototipado de pipelines de agentes**: el endpoint compatible con OpenAI permite integrar el modelo en frameworks de agentes (LangChain, LlamaIndex) para pruebas de concepto, aunque el tool calling no esta verificado y la concurrencia es de 1 peticion.
- **Evaluacion de modelos MoE en hardware Strix Halo**: el paquete esta pensado para medir rendimiento y correctitud de Loom frente a llama.cpp en gfx1151, con gates de correctitud (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) definidos en `loom-benchmark`.
- **Generacion de codigo asistida en local**: el modelo base es de la familia Qwen, orientada historicamente a codigo; con 4.096 tokens de salida se pueden generar funciones completas o parches, siempre que se valide el comportamiento en tareas de codigo (no hay benchmarks publicados en la card).
- **Despliegue sin dependencia de CUDA**: para entornos con GPUs AMD donde no se quiere montar llama.cpp ni vLLM, `loom-serve` ofrece un servidor HTTP nativo con `loom-fetch` para descargar el paquete desde Hugging Face.
- **Banco de pruebas de cuantizacion Q4_K_M**: util para comparar la calidad de la cuantizacion Q4_K_M del modelo base frente a otras cuantizaciones usando los gates `kl` y `compare` contra la referencia de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) **no se han vuelto a medir** para este paquete, y que todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Un gate sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la card. Por el tamano del modelo (35B totales en Q4_K_M) el peso ronda los 20 GB, pero la cifra no esta confirmada en la informacion proporcionada.
- **GPU objetivo**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un SoC con memoria unificada; el paquete se genero especificamente para esa plataforma.
- **GPU recomendadas**: no disponible. El runtime es ROCm (`hrx-loom`), por lo que no aplica a GPUs NVIDIA.
- **Cabe en GPU consumer**: si, en Strix Halo (memoria unificada), segun el diseno del paquete; no hay datos para otras GPUs AMD consumer.
- **Opciones de despliegue**:
  - `loom-serve` (requiere compilar desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque las versiones publicadas de `hrx-loom` 0.3.0 no sirven el paquete).
  - Lemonade: `lemonade pull loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom` (la card advierte que Lemonade todavia no puede servirlo).
  - `loom-fetch huggingface:loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom:chat --output=Qwen4-35B-A3B` para descargar.
- **Flags recomendados**: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- **Latencia y throughput**: no disponibles (las mediciones en Strix Halo no se han vuelto a medir).

## Comparativa con modelos similares

No hay datos de rendimiento del paquete ni del modelo base en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa fiable. A nivel de artefacto, la comparativa relevante es entre formatos de despliegue del mismo checkpoint:

| Aspecto | Loom (este paquete) | llama.cpp (referencia) | vLLM / TGI |
|---|---|---|---|
| Modelo | Qwen4-35B-A3B-Heretic Q4_K_M | mismo GGUF | mismo modelo (otro formato) |
| Hardware | AMD ROCm / gfx1151 | CPU, CUDA, ROCm | CUDA principalmente |
| API | OpenAI-compatible | servidor propio OpenAI-like | OpenAI-compatible |
| Contexto | 40.960 tokens | no disponible | no disponible |
| Concurrencia | 1 | no disponible | alta (batching) |
| Estado | draft runtime, gates sin medir | maduro | maduro |
| Licencia | MIT | MIT | MIT |

## Limitaciones y advertencias

- **Runtime en estado draft**: los programas se generaron contra un commit concreto de `loom-port` (`c78994a957`) y `ROCm/hrx-system` (`4804a0259e`); las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos. Es necesario compilar `loom-serve` desde ese commit.
- **Sin evidencia de correctitud**: todos los gates de correctitud figuran como "not yet re-measured"; no hay pruebas registradas de que la salida coincida con llama.cpp ni de que los kernels generados sean correctos.
- **Capacidades sin determinar**: tool calling, modo thinking, reasoning effort y sampling no estan verificados ("not determined").
- **Sin vision**: la entrada de imagen del modelo base no esta soportada en Loom.
- **Concurrencia limitada a 1 peticion**: no apto para cargas de produccion con multiples usuarios simultaneos sin escalado horizontal.
- **Salida maxima de 4.096 tokens**: limita tareas de generacion larga.
- **Hardware restringido**: disenado para AMD Strix Halo (gfx1151); no hay soporte documentado para CUDA ni para otras GPUs AMD.
- **Idiomas no documentados**: la card no declara idiomas soportados; no se puede asumir calidad multilingue sin evaluacion.
- **Riesgo de alucinacion y sesgos**: no hay informacion sobre sesgos ni evaluaciones de seguridad del modelo base en las fuentes consultadas.
- **Licencia MIT**: permite uso comercial, pero el modelo base es un derivado de la familia Qwen; conviene revisar las condiciones del checkpoint de origen (`yanauto/Qwen4-35B-A3B-Heretic`) antes de desplegar en produccion.
- **Paquete sin traccion**: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado el artefacto.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

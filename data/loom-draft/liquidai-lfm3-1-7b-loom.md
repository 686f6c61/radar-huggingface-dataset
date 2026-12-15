# loom-draft/LiquidAI-LFM3-1.7B-loom

## Resumen

`loom-draft/LiquidAI-LFM3-1.7B-loom` es un paquete de despliegue para AMD Loom del checkpoint GGUF `LiquidAI/LFM3-1.7B-GGUF` (concretamente la cuantizacion `LFM3-1.7B-Q4_K_M.gguf`), publicado por el usuario `loom-draft`. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto generado con la herramienta `loom-port` (commit `40c6eb6cf9`) que traduce el GGUF original a programas `.loom` y una tarjeta `model.json`, es decir, un runtime portado para el stack ROCm/hrx-system de AMD.

El objetivo del paquete es ejecutar el modelo LFM3-1.7B de LiquidAI sobre GPUs AMD mediante `loom-serve`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). La relevancia es acotada y experimental: la propia model card lo etiqueta como "draft runtime" y advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

El repositorio tiene un tamano de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, y fue creado el 15 de diciembre de 2026. La licencia declarada es MIT. La informacion disponible sobre el modelo subyacente (arquitectura, parametros activos, idiomas, datos de entrenamiento) no aparece en la model card de este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base `LiquidAI/LFM3-1.7B-GGUF`; no se detalla en la model card) |
| Parametros totales | 1.7B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` (`program/*.loom`, `weights.loom`) mas `tokenizer.json`, `llm_config.json` y `model.json` |
| Tamano del repositorio | 0.0 GB |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API expuesta | `/v1/chat/completions` estilo OpenAI |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador de tarjeta | `7742274` |
| Checkpoint de origen | `LiquidAI/LFM3-1.7B-GGUF` @ `cd0c74c`, fichero `LFM3-1.7B-Q4_K_M.gguf` |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del checkpoint `LiquidAI/LFM3-1.7B-GGUF`. Lo unico documentado es el proceso de generacion del paquete: `loom-port` (commit `40c6eb6cf9`, construido contra ROCm/hrx-system `4804a0259e` con backports de runtime) convierte el GGUF sin modificar en programas `.loom` mediante generacion automatica, sin LLM en el bucle.

El artefacto resultante es un runtime portado, no un modelo nuevo: los pesos provienen del GGUF original y la tarjeta incluye ficheros de trazabilidad (`model.json.lock` con hashes sha256 verificados por `loom-fetch`, `info.json` con mediciones y versiones, `REPORT.md` con el setup y los comandos de medida). Las versiones de `loom-skills` y `hrx-loom` figuran como "unknown".

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" (no determinado) en la tabla de features.
- Razonamiento / thinking: estado "not determined"; reasoning effort marcado como "not applicable".
- Decodificacion especulativa: "not applicable".
- Entrada de imagen: "not applicable".
- Entrada/salida de audio: "not applicable".
- Muestreo (sampling): estado "not determined".
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion experimental de LFM3-1.7B sobre GPUs AMD: el paquete permite lanzar el checkpoint GGUF en `loom-serve` sobre un dispositivo `amdgpu://` y comparar su comportamiento frente a llama.cpp, que es precisamente el proposito de las puertas de correccion (`golden`, `compare`, `kl`) descritas en la tarjeta.
- Pruebas de integracion con Lemonade: la tarjeta documenta `lemonade pull loom-draft/LiquidAI-LFM3-1.7B-loom` como via de arranque, util para validar el flujo de despliegue de paquetes Loom en ese servidor.
- Chat local de baja concurrencia: con 1 peticion concurrente y 40.960 tokens de contexto, encaja en escenarios de asistente personal o prototipos de un solo usuario donde no se requiere paralelismo.
- Validacion de kernels generados: las puertas `kernel_tests` comparan los kernels generados por `loom-port` contra implementaciones de referencia, lo que sirve para auditar la correccion numerica del port antes de adoptarlo en produccion.
- Banco de pruebas de cuantizacion Q4_K_M: al fijar el fichero `LFM3-1.7B-Q4_K_M.gguf` y la configuracion `llm_config.json`, el paquete permite reproducir medidas de calidad y latencia de esa cuantizacion concreta en hardware AMD.
- Integracion en pipelines de investigacion sobre ROCm: los ficheros `program/*.loom` y `weights.loom` permiten inspeccionar y versionar el resultado del port, con hashes verificados por `loom-fetch`, para trazabilidad en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que, para Strix Halo (gfx1151, AMD Ryzen AI Max+ 395), "the results for this package are not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint es de 1.7B en cuantizacion Q4_K_M, pero la tarjeta no publica cifras de memoria.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con dispositivo `amdgpu://`.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado al stack ROCm/hrx-system y no se mencionan GPUs NVIDIA ni modelos concretos de RTX.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que esa version publicada no puede servir estos programas y hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`); Lemonade mediante `lemonade pull`.
- Opciones de descarga: `loom-fetch huggingface:loom-draft/LiquidAI-LFM3-1.7B-loom:chat --output=LFM3-1.7B`.
- Ajustes de ejecucion relevantes: `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo; es el ajuste usado en las mediciones de la tarjeta).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del paquete, por lo que la comparativa se limita a caracteristicas verificables frente a alternativas de despliegue del mismo checkpoint.

| Aspecto | `loom-draft/LiquidAI-LFM3-1.7B-loom` | `LiquidAI/LFM3-1.7B-GGUF` (origen) | llama.cpp (referencia de la tarjeta) |
|---|---|---|---|
| Naturaleza | Paquete Loom generado con `loom-port` | Checkpoint GGUF original | Runtime de inferencia GGUF |
| Parametros | 1.7B (heredados) | 1.7B | 1.7B (mismo fichero) |
| Contexto | 40.960 tokens por peticion | no disponible | no disponible |
| Cuantizacion | Q4_K_M | Q4_K_M y otras del repo | Q4_K_M |
| Licencia | MIT | MIT (segun este paquete) | no aplica |
| Estado | Draft runtime, gates sin re-medir | Publicado | Usado como referencia en las puertas `golden`, `compare`, `kl` |
| Disponibilidad | 0 descargas, 0 likes | Repositorio de LiquidAI | Ampliamente disponible |

## Limitaciones y advertencias

- Runtime en estado de borrador: la tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" para Strix Halo; la tarjeta indica que una puerta sin ejecucion registrada no aporta evidencia.
- Rendimiento no medido: no hay cifras de latencia, throughput ni comparativa con llama.cpp para este paquete.
- Concurrencia de 1 peticion: no es adecuado para cargas de produccion con multiples usuarios simultaneos.
- Salida maxima de 4.096 tokens por peticion, lo que limita respuestas largas.
- Tool calling, razonamiento y muestreo marcados como "not determined": no se puede asumir su funcionamiento en produccion.
- Sin soporte de imagen, audio ni decodificacion especulativa ("not applicable").
- Idiomas soportados no disponibles: no se puede verificar cobertura multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; al tratarse de un modelo de 1.7B, el riesgo de alucinacion debe considerarse en cualquier uso productivo.
- Restricciones de licencia: MIT segun la tarjeta, pero la informacion sobre la licencia del checkpoint base no se detalla en este repositorio.
- Repositorio sin traccion: 0 descargas, 0 likes y 0.0 GB de tamano en el momento de la consulta, lo que sugiere un artefacto de borrador sin validacion comunitaria.
- Dependencia de hardware concreto: el flujo documentado apunta a `amdgpu://` y Strix Halo (gfx1151); no hay informacion sobre otros dispositivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM3-1.7B-loom
- Checkpoint base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/

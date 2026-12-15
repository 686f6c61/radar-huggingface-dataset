# loom-draft/unsloth-Qwen3.5-9B-MTP-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-9B-MTP-loom` es un paquete de despliegue para AMD Loom (el runtime de inferencia de ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3.5-9B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.5-9B-MTP-GGUF` como programas `.loom` y una tarjeta `model.json`. No es un modelo entrenado desde cero ni un fine-tune: es una conversión de formato generada automáticamente con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervención de un LLM en el bucle.

El interes practico esta en que permite servir el modelo Qwen3.5-9B en cuantizacion Q4_K_XL sobre GPUs AMD mediante `loom-serve` o Lemonade, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). El paquete esta marcado explicitamente como "draft runtime": requiere una version concreta de `loom-serve` compilada desde el mismo commit de `loom-port`, y ni hrx-loom 0.3.0 ni Lemonade pueden servirlo todavia sin ese paso.

El repo tiene 0 descargas, 0 likes y un tamano de 0,0 GB en el momento de la consulta, lo que refleja que es un artefacto de borrador recien publicado (creado el 15 de diciembre de 2026). La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B, checkpoint base); paquete de programas `.loom` generados |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL), formato GGUF de origen |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3.5-9B-UD-Q4_K_XL.gguf`); empaquetado como `weights.loom` y `program/*.loom` |
| Modelo base | unsloth/Qwen3.5-9B-MTP-GGUF @ `9716a63` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B en su variante MTP (multi-token prediction), distribuido por Unsloth como GGUF cuantizado en Q4_K_XL. Este paquete no aporta entrenamiento ni ajuste: `loom-port` compila el grafo de inferencia del GGUF a programas `.loom` que ejecuta el runtime `loom-serve` sobre GPUs AMD (objetivo declarado: Strix Halo, gfx1151). Los ficheros incluidos son `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esa informacion corresponderia a la model card de Qwen3.5-9B y no esta incluida en la informacion proporcionada. La innovacion tecnica destacable del paquete es la propia conversion a Loom: kernels generados para AMD, verificados contra implementaciones de referencia mediante gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, entre otros), aunque en este momento todos figuran como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling: estado "not determined" en la tabla de features del autor; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; el campo `reasoning effort` figura como "not applicable".
- Decodificacion especulativa: "not applicable" en este paquete (aunque el modelo base se denomine MTP).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Multilingue: no disponible (no se declaran idiomas en la informacion del repo).
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio local de chat sobre GPU AMD: desplegar el modelo con `loom-serve` o Lemonade y consumirlo desde una aplicacion cliente mediante la API OpenAI-style en `http://127.0.0.1:8080/v1/chat/completions`, aprovechando el contexto de 40.960 tokens.
- Procesamiento de documentos largos en local: analisis y resumen de documentos de hasta ~40k tokens en un equipo con GPU AMD (Strix Halo), sin depender de servicios en la nube.
- Evaluacion y validacion del runtime Loom: el paquete sirve como banco de pruebas para medir correctitud (gates `golden`, `compare`, `kl`) y rendimiento frente a llama.cpp sobre el mismo GGUF.
- Integracion en pipelines de desarrollo con Lemonade: usar `lemonade pull loom-draft/unsloth-Qwen3.5-9B-MTP-loom` para incorporar el modelo a un entorno de desarrollo que ya use el servidor Lemonade.
- Prototipado de asistentes conversacionales: con 4.096 tokens maximos de salida y contexto de 40k, es adecuado para respuestas largas generadas en una sola pasada en entornos de investigacion.
- Comparativas de cuantizacion: al estar basado en el GGUF Q4_K_XL de Unsloth, permite contrastar la calidad de salida de Loom frente a llama.cpp con el mismo checkpoint y los mismos prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todos los gates de correctitud figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput/latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un Q4_K_XL de un modelo de 9B, por lo que el peso en memoria ronda el rango de ~5-6 GB, aunque el autor no publica la cifra.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPU consumer: no confirmada; el runtime Loom apunta a `amdgpu://` y no se mencionan GPUs NVIDIA ni consumer AMD distintas de Strix Halo.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull`). Requiere compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` si se usa la version publicada de hrx-loom 0.3.0.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles (no re-medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3.5-9B-MTP-loom | 9B | 40.960 | Loom (`.loom`) | MIT | Draft runtime; solo AMD via loom-serve/Lemonade |
| unsloth/Qwen3.5-9B-MTP-GGUF | 9B | no disponible | GGUF | no disponible | Checkpoint de origen; sirve en llama.cpp y otros runtimes GGUF |
| Qwen3.5-9B (upstream) | 9B | no disponible | safetensors/GGUF | no disponible | Modelo original; incluye entrada de imagen, no soportada por Loom |

La comparativa se limita al ecosistema del propio modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: la model card advierte que los programas provienen de un "draft runtime" y que hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia sin compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correctitud: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo; no hay prueba publicada de que la salida coincida con llama.cpp.
- Tool calling y razonamiento sin determinar: el soporte de function calling y de modo thinking no esta confirmado en este paquete.
- Sin vision: la entrada de imagen del modelo upstream no esta soportada por Loom.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe escenarios de alta carga.
- Idiomas no declarados: no se especifica que idiomas soporta el modelo.
- Repo vacio en metricas: 0 descargas y 0 likes; tamano de repo 0,0 GB, lo que sugiere que el artefacto puede no estar completo o es un borrador recien creado.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base Qwen3.5-9B no se detalla en la informacion proporcionada; conviene verificar las condiciones del checkpoint upstream antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponible (no hay evaluaciones publicadas para este paquete).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-9B-MTP-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-9B-MTP-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

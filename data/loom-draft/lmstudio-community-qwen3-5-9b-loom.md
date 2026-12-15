# loom-draft/lmstudio-community-Qwen3.5-9B-loom

## Resumen

`loom-draft/lmstudio-community-Qwen3.5-9B-loom` es un paquete de despliegue en formato Loom (`.loom`) generado a partir del checkpoint GGUF cuantizado `Qwen3.5-9B-Q4_K_M.gguf` de `lmstudio-community`, orientado a ejecutar el modelo Qwen3.5-9B sobre GPUs AMD mediante el runtime `hrx-loom` / `loom-serve`. No es un modelo entrenado ni afinado: es un artefacto de portabilidad que traduce los pesos y la configuración del GGUF original a programas Loom generados automáticamente con la herramienta `loom-port`, sin intervención de un LLM en el proceso.

El interés del paquete reside en que permite servir Qwen3.5-9B en hardware AMD (concretamente apuntando a Strix Halo, gfx1151) a través de una API compatible con OpenAI (`/v1/chat/completions`), con un contexto de 40.960 tokens por petición y un límite de 4.096 tokens de salida. Es un artefacto en estado de borrador: el runtime `hrx-loom` 0.3.0 publicado y Lemonade todavía no pueden servirlo, y las mediciones de rendimiento y las puertas de corrección no se han vuelto a medir.

El modelo subyacente, Qwen3.5-9B, es un modelo de ~9.000 millones de parámetros de la familia Qwen, con capacidades multimodales en su versión original (el paquete Loom no soporta entrada de imagen). La licencia del paquete es MIT, heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles exactos no disponibles en la informacion proporcionada |
| Parametros totales | ~9B (segun el nombre del checkpoint Qwen3.5-9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `weights.loom` (paquete Loom) |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre la arquitectura interna ni sobre el entrenamiento del modelo base. Lo que se sabe es que el checkpoint de partida es `Qwen3.5-9B-Q4_K_M.gguf` de `lmstudio-community`, cuantizado en Q4_K_M, y que el paquete Loom se genera con `loom-port` (commit `40c6eb6cf9`) contra `ROCm/hrx-system` (commit `4804a0259e`). El proceso de generacion es puramente mecanico: no hay un LLM en el bucle, y los programas `.loom` se producen a partir de la configuracion (`llm_config.json`) y el tokenizador (`tokenizer.json`) del checkpoint.

El artefacto incluye un `model.json` con bloqueo de ficheros fuente verificados por sha256, un `REPORT.md` con el metodo de medicion y un `info.json` con las mediciones y evidencias de las puertas de correccion. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) existen en el diseno pero aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de su cumplimiento.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Concurrencia: 1 peticion simultanea.
- Limite de salida: 4.096 tokens (preset `max_tokens`).
- Tool calling: estado "not determined" (no determinado).
- Razonamiento / thinking: estado "not determined"; el modelo base soporta etiquetas think, pero el paquete no confirma su comportamiento.
- Razonamiento con esfuerzo variable (reasoning effort): no aplica.
- Decodificacion especulativa: no aplica.
- Entrada de imagen: no soportada por Loom (aunque el modelo original si la soporta).
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en GPUs AMD Strix Halo: el paquete esta pensado para desplegar Qwen3.5-9B en un Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve`, exponiendo un endpoint compatible con OpenAI que se puede consumir con cualquier cliente HTTP o SDK.
- Integracion con Lemonade: `lemonade pull loom-draft/lmstudio-community-Qwen3.5-9B-loom` permite descargar y gestionar el paquete desde el gestor de Lemonade, util para entornos de desarrollo que ya usan ese servidor.
- Prototipado de pipelines de inferencia con contexto largo: con 40.960 tokens por peticion se pueden procesar documentos extensos o conversaciones multi-turno sin truncar, aunque con una sola peticion concurrente.
- Evaluacion comparativa frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`) disenadas para comparar token a token contra una referencia de llama.cpp sobre el mismo GGUF, lo que lo hace util en estudios de portabilidad de kernels.
- Entornos de investigacion en ROCm/hrx: al ser un artefacto de borrador con `loom-serve` compilable desde un commit concreto, sirve para validar el runtime y los kernels generados antes de que se publiquen releases estables.
- Despliegue en memoria fija: la opcion `--pool_backing=fixed` reserva el pool de memoria por adelantado, adecuada para entornos donde se quiere evitar crecimiento elastico de memoria en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento para Strix Halo (gfx1151) "not yet re-measured" y que las puertas de correccion no tienen ejecuciones registradas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint es Q4_K_M de un modelo de ~9B, lo que en la practica suele situarse en el entorno de 5-6 GB de pesos, pero el paquete no publica cifras.
- GPU recomendadas: AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395, segun la model card.
- GPU consumer: el paquete apunta a GPU integradas AMD de la plataforma Strix Halo; no se indica compatibilidad con GPUs NVIDIA ni con otras AMD.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade, y compilacion manual de `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con Bazel. El runtime publicado `hrx-loom` 0.3.0 y Lemonade no pueden servir este paquete todavia.
- Latencia y throughput: no disponibles; las mediciones de rendimiento no se han vuelto a medir.
- Parametros de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-Qwen3.5-9B-loom` | ~9B | 40.960 tokens | MIT | Paquete Loom en HF, runtime en borrador | Port a Loom para AMD Strix Halo; sin mediciones registradas |
| `lmstudio-community/Qwen3.5-9B-GGUF` | ~9B | no disponible en la informacion proporcionada | MIT (heredada) | GGUF en HF | Checkpoint de origen, ejecutable con llama.cpp/LM Studio |
| Qwen3.5-9B (modelo original) | ~9B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | HF | Modelo base con soporte de imagen; el paquete Loom no lo soporta |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el paquete se genero con un commit concreto de `loom-port` y no puede servirse con `hrx-loom` 0.3.0 ni con Lemonade; hay que compilar `loom-serve` desde ese commit.
- Sin mediciones: todas las puertas de correccion y el rendimiento en Strix Halo aparecen como "not yet re-measured"; no hay evidencia registrada de correccion numerica ni de velocidad.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con trafico concurrente.
- Sin soporte de imagen en Loom, pese a que el modelo original si lo soporta.
- Tool calling, razonamiento y muestreo marcados como "not determined"; no se debe asumir su funcionamiento en produccion.
- Sin datos de idiomas soportados ni de sesgos conocidos en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en este paquete; al ser un port sin mediciones de calidad, no hay garantia de paridad con el modelo original.
- Licencia MIT: permite uso comercial, pero el artefacto depende de un runtime en desarrollo y de un commit no publicado como release.
- El modelo base es Qwen3.5-9B cuantizado en Q4_K_M, por lo que la precision numerica es inferior a la del modelo en fp16/bf16.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.5-9B-loom
- Checkpoint base: https://huggingface.co/lmstudio-community/Qwen3.5-9B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

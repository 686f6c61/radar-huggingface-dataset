# ExemplumLab/granite-4.1-3b-ops-json-lora-v1

## Resumen

`ExemplumLab/granite-4.1-3b-ops-json-lora-v1` es un adaptador LoRA de ambito de tarea (task-scoped) entrenado mediante SFT sobre el modelo base `ibm-granite/granite-4.1-3b` de IBM. Lo publica el usuario ExemplumLab y esta orientado a tareas operativas de tipo JSON: extraccion estructurada, parseo de logs, planificacion, coincidencia semantica y consumo de APIs HTTP. No es un modelo completo, sino un conjunto de pesos PEFT que debe cargarse sobre el modelo base fijado.

El adaptador tiene 3.000 millones de parametros en el modelo base (bf16) y se distribuye en un repositorio de 0,1 GB con licencia Apache 2.0. Su relevancia practica es acotada pero concreta: permite especializar un modelo pequeno y abierto en tareas de operaciones sin reentrenar desde cero, con evidencia de evaluacion incluida en el propio repositorio y mediciones de huella de memoria en vLLM 0.10.2 sobre una RTX 4500 Ada.

Al ser una publicacion reciente (diciembre de 2026) con 0 descargas y 0 likes, debe tratarse como un artefacto experimental de nicho, no como un modelo de referencia contrastado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `ibm-granite/granite-4.1-3b` |
| Parametros totales | 3,0 B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto medido en la evaluacion con vLLM) |
| Tipos de cuantizacion | bf16 (unica cuantizacion reportada; no se incluyen GGUF ni MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado con la metodologia `sft_lora` (supervision fina con LoRA) sobre el checkpoint `ibm-granite/granite-4.1-3b`. La model card no detalla el rango, el alpha, los modulos objetivo ni el numero de tokens de entrenamiento; tampoco indica si hubo etapas de RLHF o DPO. El entrenamiento se organiza en cinco tareas operativas empaquetadas en un unico bundle: `http-api`, `log-parsing`, `planning`, `semantic-match` y `structured-extraction`.

El repositorio incluye el adaptador (`adapter/`), los ficheros de evaluacion (`eval/`), un `manifest.json` con metadatos y checksums SHA-256, y un fichero `SHA256SUMS`. La carga se realiza con PEFT sobre el modelo base fijado mediante `PeftModel.from_pretrained`. No se incluyen pesos fusionados (merged), GGUF ni bundles MLX en esta version, por lo que el despliegue exige cargar base + adaptador por separado.

## Capacidades

- Generacion de texto y salida estructurada en JSON para tareas operativas.
- Extraccion estructurada de informacion a partir de texto no estructurado.
- Parseo de logs con salida normalizada.
- Planificacion de tareas en formato JSON.
- Coincidencia semantica entre entradas.
- Consumo y generacion de llamadas a APIs HTTP.
- Integracion con tooling compatible con PEFT (transformers + peft).
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni soporte multilingue.
- No se documenta soporte de agentes multi-paso fuera de las cinco tareas evaluadas.

## Casos de uso

- Extraccion estructurada de entidades: el adaptador convierte texto libre en JSON con campos predefinidos; en la evaluacion `structured-extraction` obtiene 27/30, lo que lo hace util para pipelines de ingesta donde el esquema es estable.
- Parseo de logs de sistemas: la tarea `log-parsing` alcanza 30/30 en el dev-pack, adecuada para normalizar lineas de log heterogeneas antes de indexarlas o alertar.
- Generacion y consumo de peticiones HTTP: la tarea `http-api` obtiene 30/30, util para construir clientes que traduzcan instrucciones en llamadas REST con payload JSON.
- Planificacion de tareas operativas: con 25/30 en `planning`, puede emplearse como primer borrador de secuencias de acciones en automatizacion interna, con revision humana.
- Deduplicacion y coincidencia semantica: con 28/30 en `semantic-match`, sirve para agrupar tickets, registros o descripciones similares en procesos de triaje.
- Especializacion sobre Granite 4.1 3B en entornos con VRAM limitada: al ser un adaptador sobre un modelo de 3 B en bf16, cabe en GPUs de gama profesional (la medicion reportada usa una RTX 4500 Ada con 8,17 GiB no-KV y recomienda 10 GB para margen de KV cache).
- Evaluacion reproducible en CI: el repositorio incluye `eval/` con resultados por pack y checksums, lo que permite verificar regresiones antes de desplegar el adaptador.

## Benchmarks y rendimiento

Resultados del dev-pack incluidos en la model card (mediciones deterministas de tarea, no capacidades generales):

| Pack | Version | Aprobados | Total | Estado |
|---|---|---:|---:|---|
| `http-api` | `2027-01` | 30 | 30 | verified |
| `log-parsing` | `2027-01` | 30 | 30 | verified |
| `planning` | `2027-01` | 25 | 30 | verified |
| `semantic-match` | `2027-01` | 28 | 30 | verified |
| `structured-extraction` | `2027-01` | 27 | 30 | verified |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Huella medida en vLLM 0.10.2 con bf16 y contexto 4096 sobre RTX 4500 Ada: 8,17 GiB no-KV (pesos 6,44 GiB + activacion pico 0,93 GiB + no-torch 0,02 GiB + CUDA graph 0,78 GiB).
- VRAM recomendada: 10 GB para dejar margen a la KV cache.
- GPU recomendadas: RTX 4500 Ada (medicion oficial); cualquier GPU con >= 10 GB de VRAM deberia ser suficiente en bf16.
- Cabe en GPU de consumo con >= 10 GB (por ejemplo, RTX 3080 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090). No se reportan mediciones en estas tarjetas.
- Opciones de despliegue: vLLM (medido), transformers + peft (carga estandar). No se incluyen GGUF ni MLX, por lo que llama.cpp y Ollama no son aplicables sin fusionar y convertir previamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ExemplumLab/granite-4.1-3b-ops-json-lora-v1` | 3,0 B (base) + LoRA | 4096 (medido) | Adaptador LoRA para 5 tareas JSON/ops | Apache 2.0 | HF, 0 descargas |
| `ibm-granite/granite-4.1-3b` | 3,0 B | no disponible en esta ficha | Modelo base generalista | Apache 2.0 | HF, modelo de referencia |
| Adaptadores LoRA de terceros sobre Granite 4.1 3B | variable | no disponible | Especializacion por tarea | variable | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores o modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones reportadas son mediciones deterministas de dev-packs de tarea, no afirmaciones de capacidad general; no deben extrapolarse a otros dominios.
- El adaptador esta acotado a cinco tareas concretas (`http-api`, `log-parsing`, `planning`, `semantic-match`, `structured-extraction`); fuera de ese ambito su comportamiento no esta garantizado.
- Riesgo de alucinacion en salidas JSON no evaluado ni documentado por el autor.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- Idiomas soportados no disponibles; no hay evidencia de rendimiento multilingue.
- Requiere cargar el modelo base `ibm-granite/granite-4.1-3b` con la misma licencia Apache 2.0; el adaptador no es autonomo.
- No se incluyen pesos fusionados, GGUF ni MLX, lo que limita el despliegue a entornos con PEFT o vLLM.
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes de usar; el autor lo recomienda explicitamente.
- El campo `pipeline` no esta disponible en la ficha de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-ops-json-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b

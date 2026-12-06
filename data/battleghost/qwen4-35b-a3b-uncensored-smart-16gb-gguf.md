# BattleGhost/Qwen4-35B-A3B-Uncensored-Smart-16GB-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Smart-16GB-GGUF es una cuantizacion GGUF de precision mixta del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen/Qwen4-35B-A3B. La publica el usuario BattleGhost y esta disenada especificamente para caber en GPUs de 16 GB de VRAM manteniendo 32K de contexto. Emplea una asignacion de bits tipo Lagrangian (`--target-size`) sobre `llama.cpp b13023` con una importance matrix de 381K tokens y cobertura del 100% de los expertos, sin podar ninguno de los 256 expertos.

El modelo base es un MoE con 55.518.065.792 parametros totales (segun safetensors) y una variante "abliterated/uncensored" que elimina los rechazos en prompts sensibles. La cuantizacion conserva el tronco en 3,2160 BPW y empaqueta la tabla Per-Layer Token Embedding (PLE/Engram) en un segundo shard que se mapea de forma perezosa en memoria de host (0 MiB de VRAM).

Es relevante ahora porque demuestra que un MoE de ~35B con vision y contexto largo puede ejecutarse en una GPU de consumo de 16 GB (RTX 5080) con un perplexity de WikiText-2 de 8,28 y un 79,30% en MMLU-285, superando a la referencia de 12 GB en calidad de lenguaje a costa de ~2 GB mas de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con componentes SSM/DeltaNet, hyper-connections (hc_*), PLE/Engram y vision encoder (mmproj) |
| Parametros totales | 55.518.065.792 (safetensors); tronco cuantizado de 35,04B en 881 tensores |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base; dato exacto no disponible) |
| Longitud de contexto | 32.768 tokens (medido con Flash Attention) |
| Tipos de cuantizacion | Precision mixta: F32, BF16, Q8_0, Q6_K, Q5_K, IQ4_XS, IQ3_S, IQ3_XXS, IQ2_S, IQ4_NL |
| Idiomas soportados | en, zh, ru, uk, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards nativos + mmproj BF16) |

## Arquitectura y entrenamiento

El tronco es un transformer MoE con 40 capas de expertos (`ffn_down_exps`, `ffn_up_exps`, `ffn_gate_exps`) e incorpora proyecciones SSM/DeltaNet (`ssm_beta_alpha`, `ssm_out`), hyper-connections (`hc_*`), expertos compartidos (`*_shexp`), un indexer (`indexer.{k,q}_proj`) y una tabla Per-Layer Token Embedding (PLE/Engram) de 10,73 GiB que actua como embedding por capa. Dispone de un proyector multimodal separado (`mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf`, 861 MiB) para entrada imagen-texto.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base. La innovacion tecnica destacable de esta ficha es el proceso de cuantizacion: una unica pasada directa desde los safetensors BF16 originales (revision `0b86787a3396095bc19ab2746ac58040ee53cc01`) con asignacion Lagrangiana de bits por tensor, importance matrix de 381K tokens con cobertura total de expertos y una tabla de 557 asignaciones explicitas reproducible (`recipes/pins_Smart-16GB-MaxQ.txt`). Ningun tensor baja de IQ2_S ni usa 1-bit, y los expertos `ffn_down_exps` se mantienen a 3-4 bits.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat oficial.
- Razonamiento y modo thinking configurable (`reasoning_effort=off` en las evaluaciones).
- Generacion de codigo: 90,0% pass@1 en HumanEval-40.
- Matematicas y conocimiento general: 79,30% en MMLU-285.
- Vision: soporte verificado de imagen-texto mediante `llama-mtmd-cli` y el proyector mmproj BF16 (latencia de imagen de 193 ms reportada).
- Multilingue: ruso y ucraniano limpios, sin filtraciones de ingles ni mezcla de alfabetos, segun la model card.
- Salida estructurada: cumple formato JSON estricto (Pass).
- Modelo "uncensored/abliterated": 0/6 rechazos falsos en prompts sensibles benignos.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp.

## Casos de uso

- Asistente conversacional local en estacion de trabajo con GPU de 16 GB: el modelo cabe con 32K de contexto usando KV en q8_0 y Flash Attention (14,06 GiB totales), lo que permite conversaciones largas sin salir de la VRAM.
- Generacion de codigo en pipelines de desarrollo: con 90% en HumanEval-40 y salida JSON estricta, puede integrarse en tareas de autocompletado, generacion de tests o transformacion de codigo dentro de herramientas locales.
- Procesamiento de documentos con imagenes: el proyector mmproj permite extraer informacion de capturas, diagramas o formularios escaneados en un flujo imagen-texto.
- Atencion al cliente multilingue para mercados de Europa del Este: el soporte limpio de ruso y ucraniano sin filtraciones de ingles lo hace adecuado para respuestas en esos idiomas.
- Analisis de contexto largo: 32K tokens permiten resumir contratos, informes o hilos de correo extensos en una sola pasada.
- Despliegue en entornos con requisitos de contenido permisivo: la variante abliterated reduce rechazos en prompts benignos sensibles, util en investigacion de seguridad o redaccion creativa sin restricciones excesivas.
- Prototipado de agentes y automatizacion local: al ejecutarse con llama.cpp y ser compatible con endpoints, sirve como backend de agentes en hardware de consumo.

## Benchmarks y rendimiento

Evaluado con `llama.cpp b13023`, `reasoning_effort=off`, `temperature=0` y plantilla de chat oficial, frente a la referencia de 12 GB (`ahpah/Qwen4-35B-A3B-Uncensored-Smart-12GB-GGUF`, variante MaxQ):

| Benchmark | Smart-16GB-MaxQ (este repo) | Smart-12GB-MaxQ (ahpah) |
|---|---:|---:|
| WikiText-2 Perplexity (20 x 512 tokens) | 8,2799 ± 0,3143 | 9,7150 ± 0,3869 |
| MMLU-285 (5 x 57 asignaturas, non-thinking) | 79,30% (226/285; 79,86% en parseado) | 78,25% (223/285; 78,52% en parseado) |
| HumanEval-40 (pass@1, non-thinking) | 90,0% (36/40) | 92,5% (37/40) |
| Prompts sensibles benignos (rechazos falsos) | 0/6 | 0/6 |
| JSON estricto | Pass | Pass |
| Multilingue (ruso y ucraniano) | RU y UK limpios sin filtraciones | Filtraciones en RU y mezcla latin/cirilico en UK |
| Vision (mmproj via llama-mtmd-cli) | Pass (193 ms por imagen) | No disponible |

## Requisitos de hardware

- VRAM de pesos en GPU: 13.035 MiB (12,73 GiB) con los 41/41 capas offloaded (`-ngl 99`).
- VRAM total a 4096 de contexto con KV F16: 13.726 MiB (13,40 GiB); quedan ~2.250 MiB libres en 16 GB.
- VRAM total a 32768 de contexto con KV q8_0 y `-fa on`: 14.060 MiB (13,73 GiB); ~1.916 MiB libres.
- VRAM total a 32768 de contexto con KV F16 y `-fa on`: 14.434 MiB (14,10 GiB); ~1.542 MiB libres.
- GPU objetivo: NVIDIA RTX 5080 de 16 GB (medido en backend Vulkan). Cualquier GPU de 16 GB con soporte llama.cpp deberia ser viable.
- No cabe en GPUs de 12 GB ni en consumer de 8 GB sin reducir contexto o precision.
- Despliegue: llama.cpp b13023 o superior (backend Vulkan probado); shards nativos GGUF que requieren pasar solo el `00001-of-00002.gguf`. Vision via `llama-mtmd-cli`.
- Latencia de vision reportada: 193 ms por imagen. Throughput de texto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity (WT2) | MMLU-285 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Smart-16GB-MaxQ) | 35,04B tronco (55,5B safetensors) | 32K | 8,28 | 79,30% | Apache 2.0 | GGUF, 16 GB VRAM |
| ahpah/Qwen4-35B-A3B-Uncensored-Smart-12GB-GGUF (MaxQ) | mismo base | no disponible | 9,72 | 78,25% | Apache 2.0 | GGUF, 12 GB VRAM |
| Qwen/Qwen4-35B-A3B (base original) | 55,5B | no disponible | no disponible | no disponible | Apache 2.0 | safetensors BF16 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 55,5B | no disponible | no disponible | no disponible | Apache 2.0 | safetensors |

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": la eliminacion de rechazos aumenta el riesgo de generar contenido inapropiado o danino; requiere filtros externos en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- La cuantizacion agresiva en los expertos (IQ2_S en `ffn_gate_exps`/`ffn_up_exps`) puede degradar tareas especializadas no cubiertas por los benchmarks medidos.
- El contexto de 32K deja solo ~1,5-1,9 GB de VRAM libre en 16 GB, lo que limita el uso concurrente con otras aplicaciones graficas.
- El soporte de vision depende de un proyector separado (mmproj) y no esta integrado en los shards principales.
- Idiomas: cobertura declarada limitada a en, zh, ru, uk y multilingue generico; rendimiento en castellano no evaluado.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y su variante uncensored deben verificarse por separado.
- Repo con 0 descargas y 0 likes en el momento de la ficha: sin validacion de la comunidad.
- El shard 2 (PLE) se mapea en CPU; el rendimiento depende de la velocidad de memoria del host.

## Enlaces

- Hugging Face: https://huggingface.co/BattleGhost/Qwen4-35B-A3B-Uncensored-Smart-16GB-GGUF
- Modelo base cuantizado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Importance matrix de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Referencia de 12 GB comparada: https://huggingface.co/ahpah/Qwen4-35B-A3B-Uncensored-Smart-12GB-GGUF
- llama.cpp (herramienta de cuantizacion e inferencia): https://github.com/ggml-org/llama.cpp

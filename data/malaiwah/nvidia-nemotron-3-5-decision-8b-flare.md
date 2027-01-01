# malaiwah/NVIDIA-Nemotron-3.5-Decision-8B-FLARE

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-FLARE es un paquete de núcleos de ejecución ("runtime cores") del motor Hyperflare (`flare`) para el modelo de decisión `nvidia/NVIDIA-Nemotron-3.5-Decision-8B`, publicado por el usuario `malaiwah` en Hugging Face. No es un modelo entrenado desde cero, sino una reempaquetación firmada (Ed25519) de los checkpoints BF16 y NVFP4 de NVIDIA orientada a inferencia sin estado sobre GPU NVIDIA Blackwell (SM120).

Su particularidad es que sustituye la generación autoregresiva por una pasada única bidireccional `ENCODE` sin caché KV (`page_tokens = 0`), que lee una cabeza de puntuación FP32 de 256 dimensiones sobre 256 marcadores especiales (`<SPECIAL_100>`..`<SPECIAL_355>`). La tarea no es generar texto, sino responder preguntas estructuradas de tipo `choice`, `noul`/`predicate` y `score` enviadas mediante `POST /v1/systemone` y `POST /v1/decisions`.

Es relevante porque permite convertir un modelo de 8B en un clasificador de decisiones de baja latencia (18-29 ms por petición) para agentes, con dos variantes: `gb202` lossless en BF16 (18,38 GiB almacenados, 18,88 GiB en VRAM) y `gb202-compact` con cuantización ModelOpt NVFP4 (11,16 GiB almacenados, 11,69 GiB en VRAM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional en modo `ENCODE` sin estado, sin decodificación autoregresiva; cabeza de clasificación FP32 `score_head` de 256 opciones |
| Parametros totales | 8B (según el nombre del modelo base; no se detalla el desglose exacto) |
| Parametros activos | No disponible (no es un MoE según la información disponible) |
| Longitud de contexto | Hasta 16.384 tokens empaquetados (16 grafos CUDA `ENCODE`, hasta 16 secuencias por lote) |
| Tipos de cuantizacion | BF16 sin pérdida (`gb202`); NVFP4 (MLP `gate_up`/`down_proj`) + FP8 E4M3 en atención (`q_proj`/`o_proj`) + BF16 en `k_proj`/`v_proj`/embeddings/normas (`gb202-compact`) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | Pesos del motor `flare` (repositorio de 21,7 GB); no se indica safetensors ni GGUF |
| Motor de inferencia | Hyperflare (`flare`), con soporte de `ENCODE` sin estado (PR NVIDIA/hyperflare-inference#1674) |
| Hardware objetivo | NVIDIA Blackwell SM120 (`gb202`: RTX PRO 6000 96 GB; `gb202-compact`: RTX 5090 32 GB / RTX 5080 16 GB) |
| Endpoints | `POST /v1/systemone`, `POST /v1/decisions` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 8B reutilizado como clasificador de decisiones: en lugar de muestrear tokens, ejecuta una pasada forward bidireccional `ENCODE` sobre el estado (`state`) y las instrucciones/criterios de las preguntas (`questions`), y proyecta la representación sobre una cabeza FP32 de 256 logits correspondientes a los marcadores `<SPECIAL_100>` a `<SPECIAL_355>`. Cada pregunta puede ser de tipo `choice` (elegir entre alternativas con descripción), `noul`/`predicate` (booleano) o `score` (puntuación ordinal), y todas se resuelven en una única pasada.

No se proporcionan detalles sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica documentada es de inferencia, no de entrenamiento: 16 grafos CUDA precompilados, ausencia de caché KV, aislamiento de "taint" de tokens ordinarios (Helios) para que cadenas no confiables dentro de `state` no puedan falsificar delimitadores de plantilla ni anclas de lectura, y empaquetado de hasta 16 secuencias y 16.384 tokens por lote.

## Capacidades

- Resolución de decisiones estructuradas multi-pregunta: tipo `choice` con criterios descriptivos, `noul`/`predicate` booleano y `score` ordinal con criterios.
- Clasificación en una sola pasada forward, sin generación de texto ni decodificación autoregresiva.
- Soporte de lotes: hasta 16 secuencias por grafo y 16.384 tokens empaquetados.
- Protección contra inyección de tokens de control en entradas no confiables (aislamiento Helios de taint).
- Integración vía HTTP con `/v1/systemone` y `/v1/decisions`; compatible con Hugging Face `DecisionPipeline`, `llama.cpp /v1/systemone` y plugins de Hermes Agent (`jev`, `decider`, `nerve`).
- Publicación firmada con Ed25519 por el editor `malaiwah`, con verificación previa al servicio mediante `flare trust add`.
- No dispone de capacidades de visión ni de audio; no es un modelo generativo de texto libre.
- Capacidades multilingües: no disponibles.

## Casos de uso

- **Aprobación de comandos en agentes de código**: el ejemplo de la model card decide si un comando de shell (`git status -s && cargo test --workspace --locked`) debe permitirse, requerir confirmación o bloquearse, combinando una pregunta `choice`, una `noul` sobre destrucción de datos y una `score` de riesgo operativo. La latencia de 18-29 ms permite evaluarlo en línea en cada paso del agente.
- **Guardarraíles de seguridad en tiempo de ejecución**: como clasificador `noul`/`predicate`, el modelo evalúa en una sola pasada si una acción propuesta puede comprometer la seguridad del host, con aislamiento de tokens no confiables para que registros de usuario maliciosos no inyecten marcadores `<SPECIAL_100>` falsos.
- **Enrutado y moderación de contenidos**: con preguntas `choice` sobre categorías definidas por criterios descriptivos, sirve para clasificar solicitudes de usuarios en un solo paso y sin caché KV, lo que simplifica el escalado horizontal y evita estado por sesión.
- **Puntuación de riesgo o prioridad**: las preguntas `score` con criterios ordinales ("minimal", "moderate", "severe") permiten asignar niveles de riesgo a operaciones, tickets o alertas dentro de un pipeline automatizado.
- **Evaluación por lotes de políticas**: el empaquetado de 16 secuencias y hasta 16.384 tokens permite evaluar en un disparo un conjunto de comandos o solicitudes contra la misma política, con 9.567 tok/s (BF16) o 15.879 tok/s (NVFP4).
- **Integración en flujos de agentes tipo Hermes**: los plugins `jev`, `decider` y `nerve` y la compatibilidad con `DecisionPipeline` permiten sustituir el harness de Transformers por el servidor `flare` manteniendo el mismo contrato de petición JSON.
- **Despliegue en estaciones de trabajo con RTX 5080/5090**: la variante `gb202-compact` (11,69 GiB de VRAM) cabe en GPUs de consumo SM120 y ofrece una alternativa local para decidir en pipelines de CI/CD o pruebas automatizadas.

## Benchmarks y rendimiento

Medido en una NVIDIA RTX PRO 6000 Blackwell Server Edition (SM120, 96 GB) frente al harness oficial de Transformers `pipeline("decision", model="nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16", trust_remote_code=True, dtype=torch.bfloat16)` sobre 6 cargas SystemOne multi-pregunta (18 decisiones tipadas `choice`, `noul` y `score`):

| Motor / núcleo | Arranque en frío | VRAM en uso | Coincidencia argmax | Pearson r | Máx. \|ΔP\| | Mediana \|ΔP\| | p50 1 pregunta | Media lote de 3 | Throughput |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Transformers `DecisionPipeline` (BF16) | 8,42 s | 17.187 MiB | base (18/18) | 1,00000000 | 0,000000 | 0,000000 | — | 70,22 ms | — |
| Flare `gb202` (BF16 sin pérdida) | 3,27 s | 19.332 MiB | 18/18 (100,0 %) | 0,99999991 | 0,000996 | 0,000019 | 28,83 ms | 74,21 ms | 9.567 tok/s |
| Flare `gb202-compact` (NVFP4) | 2,27 s | 11.972 MiB | 18/18 (100,0 %) | 0,99999469 | 0,007735 | 0,000135 | 18,23 ms | 44,71 ms (1,57×) | 15.879 tok/s |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM en reposo/inferencia**: 18,88 GiB (19.332 MiB) para `gb202` BF16; 11,69 GiB (11.972 MiB) para `gb202-compact` NVFP4. El almacenamiento retenido es de 18,38 GiB y 11,16 GiB respectivamente; el repositorio completo ocupa 21,7 GB.
- **GPU recomendadas**: RTX PRO 6000 Blackwell 96 GB (SM120) para `gb202`; RTX 5090 32 GB, RTX 5080 16 GB o cualquier SM120 de 96 GB para `gb202-compact`.
- **Cabe en GPU de consumo**: sí, `gb202-compact` en RTX 5080 16 GB y RTX 5090 32 GB, siempre que sean SM120 (Blackwell). Las GPUs no SM120 no están soportadas según la documentación.
- **Opciones de despliegue**: servidor `flare` de Hyperflare (`flare download` + `flare run --gpus N --port 8000`), con una versión del binario que incluya el servicio `ENCODE` sin estado (NVIDIA/hyperflare-inference#1674). El contenedor expone `/v1/systemone` y `/v1/decisions`; no se mencionan vLLM, llama.cpp, Ollama ni TGI como motores de ejecución de estos núcleos, aunque sí se cita compatibilidad de API con `llama.cpp /v1/systemone`.
- **Latencia y throughput**: p50 de 28,83 ms (1 pregunta) y media de 74,21 ms (lote de 3) con `gb202`; p50 de 18,23 ms y media de 44,71 ms con `gb202-compact`; arranque en frío de 3,27 s y 2,27 s respectivamente; throughput de 9.567 tok/s (BF16) y 15.879 tok/s (NVFP4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión / formato | Latencia de decisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-FLARE `gb202` | 8B | 16.384 tokens empaquetados | BF16 sin pérdida, motor `flare` | 28,83 ms p50 (1 pregunta) | NVIDIA Open Model License | Hugging Face (`malaiwah/...`), rama `gb202` |
| NVIDIA-Nemotron-3.5-Decision-8B-FLARE `gb202-compact` | 8B | 16.384 tokens empaquetados | NVFP4 + FP8 atención, motor `flare` | 18,23 ms p50 (1 pregunta) | NVIDIA Open Model License | Hugging Face (misma), rama `gb202-compact` |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 (checkpoint base) | 8B | No disponible | BF16, Transformers `DecisionPipeline` | 70,22 ms (lote de 3); p50 no reportado | NVIDIA Open Model License | Hugging Face (`nvidia/...`) |
| NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 (checkpoint base) | 8B | No disponible | NVFP4, Transformers | No disponible | NVIDIA Open Model License | Hugging Face (`nvidia/...`) |

No se dispone de modelos de la competencia directa comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, razonamiento extendido ni código, solo decisiones tipadas (`choice`, `noul`, `score`). Si se espera un asistente conversacional, este paquete no lo cubre.
- Sin capacidades de visión ni de audio (los núcleos `ENCODE` sin estado no las tienen).
- Requiere un binario `flare` que incluya el servicio `ENCODE` sin estado (NVIDIA/hyperflare-inference#1674); versiones anteriores no funcionan.
- Restricción de hardware: solo NVIDIA Blackwell SM120. En tarjetas no SM120 (H100, A100, Ampere, Ada) no se garantiza la ejecución de estos núcleos.
- La licencia NVIDIA Open Model License es una licencia 'other' propia de NVIDIA; conviene revisar sus términos antes de un uso comercial en producción, ya que no es una licencia OSI.
- El paquete está publicado por un tercero (`malaiwah`), no por NVIDIA; la confianza depende de la clave Ed25519 del editor, que debería verificarse antes de servir.
- Los resultados de paridad se limitan a 6 cargas de prueba (18 decisiones) y a una única GPU SM120; la generalización a otros dominios no está demostrada.
- Aunque hay aislamiento de taint para tokens de control en `state` y `questions`, debe validarse en el propio dominio antes de exponer el modelo a entradas adversarias.
- Fallback de tipos no permitidos en el contexto de clasificación; cuando una respuesta no encaja en los 256 marcadores reservados, el comportamiento no está documentado.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento en castellano ni en otros idiomas distintos del inglés.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí de calibración errónea en las probabilidades de decisión; las diferencias de probabilidad medidas (máx. |ΔP| de 0,0077 en NVFP4) deben tenerse en cuenta en umbrales críticos.

## Enlaces

- Hugging Face: https://huggingface.co/malaiwah/NVIDIA-Nemotron-3.5-Decision-8B-FLARE
- Checkpoint base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Checkpoint base NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- Repositorio del motor Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- PR con servicio `ENCODE` sin estado: https://github.com/NVIDIA/hyperflare-inference/pull/1674
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Clave de editor: https://huggingface.co/malaiwah/NVIDIA-Nemotron-3.5-Decision-8B-FLARE/raw/gb202/publisher.json

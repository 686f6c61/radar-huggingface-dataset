# Atlas3D/Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct

## Resumen

Atlas3D/Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct es una derivación podada físicamente del modelo Moonshot AI Kimi-Linear-48B-A3B-Instruct. El autor (Atlas3D) ha eliminado el 50% de los expertos enrutados de cada una de las 26 capas MoE, reduciendo el número de expertos por capa de 256 a 128, con el objetivo de rebajar el peso del checkpoint de 91,50 GiB a 47,61 GiB en BF16 y permitir su despliegue en una única GPU de 64-96 GB. La poda se realiza sin reentrenamiento ni cuantización posterior: los pesos de los expertos se recortan directamente en BF16 siguiendo un ranking de energía Code+Math.

El modelo conserva la arquitectura original KimiLinearForCausalLM: 27 capas compuestas por 20 capas de Kimi Delta Attention (KDA), 7 capas NoPE-MLA, una capa densa y 26 capas MoE con 8 expertos activos por token y un experto compartido. La innovación principal de esta ficha es la metodología de "cleaving": el autor selecciona qué expertos conservar mediante la estrategia `low_total_cm`, verificando equivalencia bit a bit con la máscara de router del modelo base.

El resultado es un modelo especializado en Code+Math que mantiene la capacidad de razonamiento y generación de código del original (KLD de 0,07915 en Code+Math, 12/12 en MICRO_EVAL_24 CM) a costa de degradar deliberadamente la capacidad de prosa general (KLD de 1,61568, 7/12 en MICRO_EVAL_24 Prose). Es relevante para quienes necesitan un modelo de 48B con atención lineal desplegable en hardware de una sola GPU sin renunciar a la calidad en tareas de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KimiLinearForCausalLM (híbrida: 20 capas KDA + 7 capas NoPE-MLA; 1 capa densa + 26 capas MoE) |
| Parametros totales | 25.559.799.424 (~25,6B) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token sobre 128 expertos por capa MoE (A3B nominal del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; no se documentan otras cuantizaciones en la información disponible |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (20 shards, 51.121.135.024 bytes) |

## Arquitectura y entrenamiento

La arquitectura es una variante híbrida de transformer con dos tipos de capas de atención: 20 capas de Kimi Delta Attention (KDA), un mecanismo de atención lineal con estado recurrente, y 7 capas NoPE-MLA (Multi-head Latent Attention sin positional encoding). El modelo tiene 27 capas en total, con una capa densa (L0) y 26 capas MoE (L1..L26). Cada capa MoE contiene 128 expertos enrutados (tras la poda) más un experto compartido, con 8 expertos activos por token.

No se ha realizado entrenamiento adicional: el checkpoint es una copia física del modelo base con los tensores de expertos enrutados (`gate_proj`, `up_proj`, `down_proj`) y las filas/sesgos del router recortados en orden ascendente de índice según el ranking `low_total_cm` (energía Code+Math). Se eliminaron 3.328 expertos enrutados (9.984 tensores) y se conservaron 10.509 tensores. El único cambio en `config.json` es `"num_experts": 128`. La verificación de equivalencia bit a bit se realizó sobre la capa 13 con 16 tokens de prueba: `topk_exact_set_matches = 16/16` y `layer_fp32_residual_max_abs_diff = 0.0`. Los índices por capa están en `cleave_manifest.json` y los digests en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y generación de código (especialidad preservada tras la poda).
- Matemáticas: el ranking de selección de expertos se basa en energía Code+Math, por lo que esta capacidad es la mejor conservada.
- Soporte de tool calling / function calling: heredado del modelo base Instruct (no se documenta explícitamente en la model card de esta derivación).
- Razonamiento multi-paso y uso como agente: capacidad heredada del base, aunque no verificada específicamente tras la poda.
- Capacidades multilingües limitadas a en y zh.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Generación de código en producción: el modelo conserva la capacidad Code+Math del base (KLD 0,07915, 12/12 en MICRO_EVAL_24 CM) y cabe en una GPU de 64-96 GB, lo que permite integrarlo en pipelines de CI/CD o asistentes de código self-hosted sin clúster multi-GPU.
- Asistencia a la programación en IDE: con 8 expertos activos por token y atención lineal KDA, el coste de inferencia por token es contenido, adecuado para autocompletado y chat de código en entornos con latencia interactiva.
- Razonamiento matemático y resolución de problemas cuantitativos: la selección de expertos prioriza energía Code+Math, por lo que tareas de cálculo simbólico, demostración y análisis numérico se benefician de la poda selectiva.
- Despliegue en estación de trabajo con una sola GPU: al ocupar 47,61 GiB en BF16, encaja en GPUs de 64 GB (A100 80GB, H100 80GB, RTX PRO 6000) sin necesidad de tensor parallelism, simplificando la infraestructura.
- Investigación sobre poda de MoE: el checkpoint incluye manifiesto de índices y digests, lo que lo convierte en un artefacto reproducible para estudiar el efecto de la poda selectiva de expertos en modelos de atención lineal.
- Servicio de chat técnico bilingüe en/zh: útil para documentación técnica, soporte de código y explicación de APIs en inglés y chino, con la salvedad de la degradación en prosa general.
- Prototipado de agentes con contexto largo: las 20 capas KDA ofrecen atención lineal con coste subcuadrático, adecuado para tareas de agente con historial extenso, aunque la longitud de contexto no está documentada en esta ficha.

## Benchmarks y rendimiento

Datos de la evaluación de cleaving del autor (no son benchmarks estándar tipo MMLU o HumanEval, sino métricas de divergencia respecto al base):

| Estrategia (50% cleave, E=256→128) | KLD Code+Math ↓ | KLD Prose | MICRO_EVAL_24 CM | MICRO_EVAL_24 Prose |
|---|---:|---:|---:|---:|
| Base (0% cleaved) | 0,00000 | 0,00000 | 12/12 | 11/12 |
| low_total_cm (este checkpoint) | 0,07915 | 1,61568 | 12/12 | 7/12 |
| low_orth_cm | 0,07864 | 1,61957 | 12/12 | 6/12 |
| low_freq_cm | 0,14338 | 1,67461 | 12/12 | 8/12 |
| most_overlapping | 1,14892 | 1,44807 | 2/12 | 5/12 |
| random (media 3 semillas) | 1,18172 | — | 6/12 | 11/12 |
| low_total_prose | 2,16615 | 0,21322 | 9/12 | 10/12 |

Precisión next-token en Code+Math: 0,5645 frente a 0,5706 del base sin modificar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~47,61 GiB de pesos; con overhead de activaciones y KV cache, se recomienda un mínimo de 64 GB.
- GPU recomendadas: A100 80GB, H100 80GB, RTX PRO 6000 (96 GB), o cualquier GPU con 64-96 GB. El base requería ≥96 GB con margen KV ajustado.
- Cabe en GPU consumer: no en RTX 4090 (24 GB) ni RTX 5090 (32 GB) en BF16; requeriría cuantización, no documentada en esta ficha.
- Opciones de despliegue: transformers con `trust_remote_code=True` (documentado); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible y su compatibilidad con la arquitectura KDA no está verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atlas3D/Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct | 25,6B totales, 128 expertos/capa | no disponible | MIT | Hugging Face | Poda 50% Code+Math, BF16 47,61 GiB |
| moonshotai/Kimi-Linear-48B-A3B-Instruct | ~48B totales, 256 expertos/capa | no disponible | MIT | Hugging Face | Modelo base, BF16 91,50 GiB, requiere ≥96 GB |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

## Limitaciones y advertencias

- Degradación deliberada en prosa general: KLD de 1,61568 y 7/12 en MICRO_EVAL_24 Prose; no es adecuado para generación de texto generalista, resumen o redacción.
- Especialización Code+Math: la poda prioriza esta capacidad, por lo que otros dominios pueden degradarse de forma no medida.
- Solo inglés y chino: no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en ventanas largas sin verificación.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas en esta derivación.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la atribución al modelo base de Moonshot AI.
- Requiere `trust_remote_code=True` y código personalizado (`configuration_kimi.py`, `modeling_kimi.py`), lo que implica auditar el código remoto antes de producción.
- Compatibilidad con motores de inferencia de alto rendimiento (vLLM, TGI) no verificada para la arquitectura KDA.
- Repo de 51,1 GB: la descarga y el almacenamiento requieren planificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct
- Modelo base: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- Paper Kimi Linear (arXiv:2510.26692): https://arxiv.org/abs/2510.26692
- Repositorio de Moonshot AI: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada

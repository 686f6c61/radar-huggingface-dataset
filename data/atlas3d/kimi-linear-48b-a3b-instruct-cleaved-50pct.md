# Atlas3D/Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct

## Resumen

Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct es una derivación podada del modelo Kimi-Linear-48B-A3B-Instruct de Moonshot AI, publicada por el usuario Atlas3D. Se trata de una "limpieza" física (cleaving) del componente MoE: se eliminan la mitad de los expertos enrutados en cada una de las 26 capas MoE, pasando de 256 a 128 expertos por capa, mientras se mantienen intactas las capas densas, las 20 capas de Kimi Delta Attention (KDA), las 7 capas NoPE-MLA, los embeddings, el LM head y el experto compartido.

El objetivo es reducir el peso del checkpoint en BF16 de 91,50 GiB a 47,61 GiB (un 47,97 % menos), de modo que el modelo quepa en una única GPU de estación de trabajo de 64-96 GB, algo imposible con el modelo base. La selección de expertos se hace según una puntuación de energía Code+Math (`low_total_cm`), lo que convierte a este checkpoint en una variante especializada en código y matemáticas que sacrifica deliberadamente capacidad de prosa general.

El resultado son 25.559.799.424 parámetros totales (frente a los ~48B nominales del base), con 8 expertos activos por token y una ventana de contexto heredada del modelo original. Es relevante para quienes quieran ejecutar la arquitectura Kimi Linear en hardware de gama alta para consumidores o estaciones single-GPU, aceptando una pérdida de calidad en texto general a cambio de mantener el rendimiento en código y matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KimiLinearForCausalLM (27 capas: 20 KDA + 7 NoPE-MLA; 1 densa + 26 MoE) |
| Parametros totales | 25.559.799.424 |
| Parametros activos | 8 expertos enrutados por token (sobre 128) más 1 experto compartido |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; compatible con cuantización estándar de transformers, no verificada en la model card) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, 20 shards, 51.121.135.024 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Kimi Linear de Moonshot AI, una combinación de capas de atención lineal Kimi Delta Attention (KDA) y capas NoPE-MLA (Multi-head Latent Attention sin positional encoding), con una capa densa inicial (L0) y 26 capas MoE. Cada capa MoE contiene un experto compartido más expertos enrutados; en este checkpoint se han recortado de 256 a 128 expertos enrutados por capa, eliminando 3.328 expertos enrutados y 9.984 tensores, conservando 10.509 tensores.

No hay entrenamiento ni ajuste posterior: la poda se realiza directamente sobre los pesos BF16 en orden de índice ascendente, guiada por una clasificación de energía Code+Math (`strategy: low_total_cm`, con hash SHA-256 documentado). El único cambio en `config.json` es `"num_experts": 128`; el resto de ficheros de modelado y tokenizador se conservan verbatim del modelo base. La model card reporta equivalencia bit-exacta en tiempo de ejecución: en la capa MoE 13, tras recarga desde disco, se obtuvieron 16/16 coincidencias exactas del conjunto top-k y una diferencia absoluta máxima de 0,0 en el residual fp32 frente al enmascaramiento `mask_router` sobre el base de 256 expertos.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y generación de código, reforzado por la selección de expertos orientada a Code+Math.
- Matemáticas: la poda preserva la precisión de siguiente token en Code+Math (0,5645 frente a 0,5706 del base sin modificar).
- Capacidad de ejecución en modo instruct (conversacional), heredada del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino según los tags del modelo.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.
- Capacidad de prosa general reducida intencionadamente (ver limitaciones).

## Casos de uso

- Asistencia de programación en local: el checkpoint cabe en una GPU única de 64-96 GB en BF16, lo que permite desplegar un asistente de código sin infraestructura multi-GPU, manteniendo la precisión Code+Math del base.
- Generación y revisión de código en pipelines de CI: al preservar la capacidad de código (12/12 en MICRO_EVAL_24 CM), puede integrarse en tareas de autocompletado, generación de tests o revisión de parches en entornos con una sola GPU.
- Resolución de problemas matemáticos y razonamiento simbólico: la selección de expertos `low_total_cm` mantiene la precisión de siguiente token en matemáticas, adecuada para tutoría o verificación de cálculos.
- Investigación sobre poda de MoE: sirve como referencia reproducible (manifiesto de índices, hashes y evaluación KLD) para estudiar el impacto del recorte de expertos en modelos de atención lineal.
- Despliegue en estaciones de trabajo con presupuesto de VRAM ajustado: al reducir el peso a 47,61 GiB, permite experimentar con la arquitectura Kimi Linear en hardware que no soporta los 91,50 GiB del base.
- Evaluación comparativa de estrategias de cleaving: útil para replicar los controles de la model card (`low_orth_cm`, `low_freq_cm`, `random`, `most_overlapping`) y medir selectividad Code+Math frente a prosa.
- Fine-tuning específico de dominio sobre una base más ligera: al ser un checkpoint BF16 con licencia MIT, puede servir de punto de partida para ajuste en tareas de código o matemáticas con requisitos de memoria reducidos.

## Benchmarks y rendimiento

La model card reporta una evaluación de retención de expertos sobre las 26 capas MoE (E = 256 → 128, `mask_router`, verificada bit-idéntica a los shards físicos con diferencia máxima absoluta de 0,0 en la capa 13):

| Estrategia (50 % cleave, E = 256 → 128) | KLD Code+Math ↓ | KLD prosa | Ratio vs `low_total_cm` | MICRO_EVAL_24 (greedy 16 tok) |
|---|---:|---:|---:|---|
| Base (0 % cleaved, E = 256) | 0,00000 | 0,00000 | — | 12/12 CM, 11/12 prosa |
| `low_total_cm` (este checkpoint) | 0,07915 | 1,61568 | 1,00× (selectividad 20,41×) | 12/12 CM (100 %), 7/12 prosa |
| `low_orth_cm` (`e_orth`) | 0,07864 | 1,61957 | 0,994× | 12/12 CM, 6/12 prosa |
| `low_freq_cm` (frecuencia de activación) | 0,14338 | 1,67461 | 1,81× peor | 12/12 CM, 8/12 prosa |
| `most_overlapping` (control adversario) | 1,14892 | 1,44807 | 14,52× peor | 2/12 CM, 5/12 prosa |
| `random` (media de 3 semillas; semilla 101 en micro) | 1,18172 | — | 14,93× peor | 6/12 CM, 11/12 prosa |
| `low_total_prose` (control de polaridad invertida) | 2,16615 | 0,21322 | 10,16× inverso | 9/12 CM, 10/12 prosa |

Precisión de siguiente token en Code+Math con `low_total_cm` al 50 %: 0,5645 frente a 0,5706 del base sin modificar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: 47,61 GiB de pesos, más KV cache y overhead; la model card indica que cabe limpio en una GPU de estación de trabajo de 64-96 GB.
- El modelo base requiere ≥ 96 GB de VRAM con margen de KV ajustado; este checkpoint reduce ese requisito aproximadamente a la mitad.
- GPU recomendadas: A100 80 GB, H100 80 GB, o GPUs de estación de trabajo con 64-96 GB (por ejemplo, RTX 6000 Ada, RTX PRO 6000). No se especifican GPUs de consumo de 24 GB; en BF16 no cabría.
- Opciones de despliegue: transformers con `trust_remote_code=True` (método documentado); vLLM, llama.cpp, Ollama o TGI no están verificados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Expertos enrutados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-Linear-48B-A3B-Instruct (base) | ~48B (nominal) | 256 por capa MoE | no disponible | MIT | Hugging Face |
| Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct (este) | 25.559.799.424 | 128 por capa MoE | no disponible | MIT | Hugging Face |
| Alternativas de código abierto comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de modelos comparables de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base y a esta derivación.

## Limitaciones y advertencias

- Es un checkpoint especializado en Code+Math: la poda elimina intencionadamente capacidad de prosa general (KLD de prosa 1,61568 frente a 0,07915 en Code+Math; 7/12 en MICRO_EVAL_24 de prosa frente a 11/12 del base).
- Riesgo de degradación en tareas de lenguaje general, redacción o conversación abierta; no es adecuado como sustituto directo del base para prosa.
- Idiomas limitados a inglés y chino según los tags; no se declara soporte de español.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- Longitud de contexto no disponible en la model card; conviene verificar la configuración del modelo base antes de usarlo en producción.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la atribución a Moonshot AI y conservar los avisos de copyright.
- Requiere `trust_remote_code=True` y código de modelado personalizado (`configuration_kimi.py`, `modeling_kimi.py`), lo que implica ejecutar código remoto.
- No hay verificación de compatibilidad con vLLM, llama.cpp u otros motores de inferencia; el único método documentado es transformers.
- El proceso de poda está documentado con hashes y manifiesto, pero la evaluación se limita a KLD y a un micro-eval de 16 tokens; no sustituye a una evaluación completa en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct
- Modelo base: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- Paper de Kimi Linear (arXiv:2510.26692): https://arxiv.org/abs/2510.26692

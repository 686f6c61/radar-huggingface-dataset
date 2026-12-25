# Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-v2.1-PTQ1_0-MoTE es un checkpoint cuantizado a 1 bit ternario de un modelo Mixture-of-Ternary-Experts (MoTE) de 35B parámetros, desarrollado por Aitherium a partir del modelo base Qwen/Qwen4-35B-A3B. El modelo aplica una cuantización post-entrenamiento ternaria (PTQ1_0, tipo 143) con Hadamard-512 y calibración KL-QAT, reduciendo el error KL validación de 1,4627 a 0,5816 (factor 2,51×), seguido de 11 pasos de destilación GKD on-policy con rollouts del estudiante y presupuesto de 65 minutos sobre 4 GPU H100.

Su relevancia actual reside en combinar un tamaño de 35B con una huella de cuantización de ~1,75 bits por peso, lo que permite ejecutar un MoE de gran escala en una única GPU de consumo (RTX 5090) a 128,53 tok/s con batch=1. Es el checkpoint de la familia con mayor puntuación en el benchmark propietario AitherBench de 65 ítems (0,8894 con remuestreo de router k=16 según Eq. 4 de EMNLP 2026), y se construyó sin el LoRA SFT de la etapa 1B para facilitar el apilamiento de LoRAs modulares.

La versión v2.1 incluye correcciones de bucle en modo thinking implementadas en el runtime awzeal-core v1.5.0, que reducen de 4/5 a 0/5 los bucles detectados en los canarios de bucle infinito cuando se activa el control de bucle por defecto. El modelo está etiquetado únicamente para inglés y se distribuye bajo licencia ORRL-1.0, no estándar y propiedad del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE), derivada de Qwen4 MoE con weights ternarios a 1,75 bpw |
| Parametros totales | 55.518.065.792 (metadatos Hub; nomenclatura comercial 35B-A3B) |
| Parametros activos | 3B (según sufijo A3B del modelo base) |
| Longitud de contexto | no disponible (la versión Orchestrator de la misma familia indica 1M, no confirmado para esta) |
| Tipos de cuantizacion | PTQ1_0 (tipo GGUF 143), ternario, con calibratión Hadamard-512 y KL-QAT |
| Idiomas soportados | inglés (en) |
| Licencia | ORRL-1.0 (licencia propia no estándar) |
| Formato de pesos | GGUF (23,9 GB de repositorio) |
| Contexto de entrenamiento | seq_len=2048 durante PTQ QAT; máx. new_tokens=768 en GKD |
| Runtime requerido | awzeal-core v1.5.0 o superior |
| Equipo de entrenamiento | 4× H100, 65 minutos de presupuesto GKD |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (licencia Apache-2.0), un transformer MoE con 55,5B parámetros totales y ~3B activos. La capa de cuantización aplica PTQ1_0 (código de tipo GGUF 143) con transformada Hadamard-512 sobre seq_len=2048, seguida de ajuste por KL-QAT que reduce la divergencia KL hacia el modelo original de 1,4627 a 0,5816 en validación. El resultado es un checkpoint en formato GGUF de ~23,9 GB que ronda los 1,75 bits por peso.

Sobre ese checkpoint base se aplicaron 11 pasos de destilación GKD con rollouts del propio estudiante y una función de pérdida reverse-KL, con max_new_tokens=768 y un presupuesto total de 65 minutos en 4 GPU H100. No se aplicó el LoRA de SFT de la etapa 1B presente en v2, lo que según el autor permite apilar LoRAs modulares limpiamente. La inferencia está pensada para acompañarse de un remuestreo de router por petición (Eq. 4, k=16) implementado en el runtime awzeal-core que sí reproduce la puntuación de referencia de 0,8894.

## Capacidades

- Generación de texto en inglés con razonamiento agéntico evaluado en AitherBench (0,8894 sobre 65 ítems con k=16).
- Razonamiento multi-paso con modo thinking: el runtime detecta y neutraliza bucles mediante pivotes controlados de reflexión sincronizados con la caché KV.
- Salida estructurada JSON: protección DetectMode::Structured con 0 falsos positivos en arrays de objetos JSON.
- Soporte de speculative decoding (etiqueta en la model card).
- Compatible con la API estilo OpenAI de awzeal-d (endpoints_compatible en tags).
- Capacidades audio de etapa 1 según el banner (no detalladas técnicamente en la información disponible).
- No incluye tool calling nativo verificado en esta versión (5/5 se reporta para la versión Orchestrator) ni vision (idem).
- El repositorio se ofrece como base de investigación, orientada a apilar LoRAs, no como build de producción diaria.

## Casos de uso

- Investigación reproducible con cuantización ternaria: permite estudiar el impacto de PTQ1_0 + KL-QAT + GKD on-policy sobre un MoE 35B en H100 con un presupuesto de entrenamiento acotado (65 minutos).
- Benchmarking local de MoE 1-bit en una RTX 5090: base para comparar calidad y velocidad con otros formatos ternarios usando los 65 ítems de AitherBench como referencia.
- Servidores caseros con awzeal-d: despliegue en modo endpoint compatible con OpenAI sobre una sola GPU consumer, útil para prototipos de agentes.
- Desarrollo de LoRAs apilables: al no llevar el LoRA SFT de etapa 1B, sirve como backbone base para entrenar adaptadores modulares sin interferencias.
- Evaluación de arneses de recuperación de bucles: el runtime avwal-core v1.5.0 permite estudiar el control de bucles en tag think y la exportación de trayectorias (AWZEAL_LOOP_STEER_LOG) para destilación posterior.
- Investigación de decodificación especulativa en modelos ternarios: check apuntado a speculative decoding compatible con el runtime, útil para medir aceleraciones sobre modelos 1-bit.
- Pruebas de consistencia JSON: el modo estructurado con 0 falsos positivos en arrays multi-objeto lo hace útil como base para pipelines que sirven JSON estricto.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| AitherBench (65 ítems) | 0,8894 | k=16, Eq. 4; comparable: True; 9/15 dimensiones a 1,0000 (knowledge, logic_traps, repl) |
| Búsqueda (search) | 0,50 → 0,8333 | mejora en v2.1 frente a v2 |
| KL validación (fwd) | 1,4627 → 0,5816 | 2,51× de reducción con KL-QAT |
| Throughput single RTX 5090 | 128,53 tok/s (batch=1), 142,71 tok/s (k=8) | según model card |
| Throughput con control de bucle | 138,7–145,4 tok/s (batch=1) | medido sobre 10 canarios |
| Bucles en 5 canarios (greedy, max_tokens=8192) | 4/5 sin control; 0/5 con AWZEAL_LOOP_STEER=1 | bucle de tag think |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Los datos de AitherBench y latencia provienen únicamente del autor del modelo y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: ~8,81 GiB de GPU para la variante Orchestrator de la misma familia con el mismo formato; el repo GGUF ocupa 23,9 GB en disco.
- GPU recomendada: RTX 5090 para la referencia de 128,53 tok/s a batch=1.
- GPUs de consumo: cabe en RTX 5090 y tarjetas con 12–32 GB VRAM según el rango de la familia Aitherium; no está confirmado el mínimo exacto para esta versión.
- Hardware ARM: compatible con DGX Spark (aarch64) según el commit del bucle.
- Opciones de despliegue: awzeal-d (runtime propio awzeal-core v1.5.0), GGUF por lo que también es utilizable con runtimes GGUF (llama.cpp, Ollama) aunque el autor exige awzeal-core; activar AWZEAL_LOOP_STEER=1 para evitar bucles.
- Latencia: 128,53 tok/s (batch=1) medido en RTX 5090 con k=16; 138,7–145,4 tok/s cuando el control de bucles está activo.
- Throughput en servidor: no disponible (solo medida single-GPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AitherZeal-35B v2.1 PTQ1_0 MoTE (este) | 55,5B totales / 3B activos | no disponible | ORRL-1.0 | Base de investigación, sin SFT LoRA 1B, AitherBench 0,8894 |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 55,5B / 3B | 1M | ORRL-1.0 | Flagship de producción: 5/5 tools, visión, 148–179 tok/s RTX 5090 |
| AitherZeal-35B-Engineer-v1-Mixed | 55,5B / 3B | no disponible | ORRL-1.0 | 75,42 % accuracy en código, 24–32 GB GPU |
| Qwen/Qwen4-35B-A3B | 55,5B / 3B | no disponible | Apache-2.0 | Modelo base original del que deriva; pesos densos/cuantizados estándar |

La diferencia clave frente a Orchestrator es la ausencia de SFT LoRA (permite apilar LoRAs) y la disponibilidad de herramientas/visión; frente a Engineer, este es más alto en razonamiento agéntico AitherBench pero inferior en código; frente al Qwen4 base, la cuantización ternaria consigue una huella de ~1,75 bpw a costa de una licencia más restrictiva.

## Limitaciones y advertencias

- Sesgos: entrenado solo en inglés; no hay evaluación de sesgos ni de robustez en idiomas distintos al inglés.
- Alucinación: sin benchmarks de factualidad estándar; AitherBench es propietario y no verificable externamente.
- Bucles en modo thinking: el gate greedy con max_tokens=8192 sigue entrando en bucle en 4/5 canarios sin AWZEAL_LOOP_STEER=1; es obligatorio activar el control de bucle o fijar max_tokens bajo.
- Licencia ORRL-1.0: propietaria y no estándar; el uso comercial requiere revisión manual del LICENSE, no se garantiza compatibilidad con Apache-2.0 del modelo base en su totalidad.
- Contexto: la longitud exacta de contexto de esta versión no está publicada; la variante Orchestrator anuncia 1M pero el checkpoint base se entrenó/calibró con seq_len=2048.
- Tool calling y visión no verificados en esta versión concreta (solo se manifiestan en Orchestrator/Engineer).
- Dependencia de runtime: requiere awzeal-core v1.5.0 o superior, con menos soporte comunitario que runtimes estándar como vLLM o TGI.
- Datos de rendimiento (tok/s, AitherBench) provienen exclusivamente del autor y no de terceros independientes.
- Reputación: 0 likes en el Hub a fecha de la información, con 7.861 descargas, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión Orchestrator: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Versión Engineer: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Runtime awzeal-core: https://github.com/Aitherium/awzeal-core
- Release awzeal-core v1.5.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.5.0
- Release awzeal-core v1.4.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.4.0
- Commit Eq. 4 (router): https://github.com/Aitherium/awzeal-core/commit/d8c11aecc99daa1a9fdd99ebb0d2eb1fc79d6490
- Commit fix thinking loops: https://github.com/Aitherium/awzeal-core/commit/cba53c30a7882b94773730af4c63f62d8da46e5a
- Issue KV cache de referencia: https://github.com/Aitherium/aitherkvcache/issues/2
- Aither Model Forge: https://app.aitherium.com/forge/models
- Otros repos familiares: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall

# FuryLogic-Labs/Ryno-7B

## Resumen

Ryno-7B es un modelo de generación de texto desarrollado por FuryLogic Labs (Dhaka, Bangladés) que parte del tronco de Mistral-7B-Instruct-v0.3 y le sustituye el mecanismo de caché KV por una arquitectura de atención respaldada por base de datos, denominada DBAttention. En lugar de mantener una caché KV creciente en memoria, el modelo escribe los bloques K/V en un almacén local y los recupera por identificador de bloque, combinando una ventana exacta en VRAM, un resumen de tamaño constante del pasado lejano y una selección top-k de bloques almacenados por consulta (Mixture of KV). Adicionalmente incorpora SublayerNets, dos subcapas por bloque compuestas en paralelo que elevan las etapas no lineales de 64 a 128 sin aumentar los pesos únicos por etapa.

El modelo se distribuye cuantizado en NF4 (4 bits) en un único `model.safetensors` de 8,8 GB que contiene tanto el tronco como las subcapas entrenadas (134.217.792 parámetros, el 1,8 % del total). Los pesos del tronco se redistribuyen sin modificar bajo licencia Apache-2.0. La propuesta es relevante porque desacopla el coste de memoria del contexto: el modelo no aloja una caché KV que crece con la longitud de la secuencia, y las mediciones publicadas por el autor muestran una reducción de entropía cruzada de 4,3935 a 1,3542 (3,04 nats) al activar la recuperación de la base de datos con ventana de 512 tokens.

Es un modelo de nicho y experimental: el propio autor documenta límites explícitos, como que las subcapas se entrenaron durante 300 pasos sobre aproximadamente 2 MB de texto y que la recuperación enrutada es aproximada. No hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B-Instruct-v0.3) con DBAttention, Mixture of KV y SublayerNets |
| Parametros totales | 7.382.241.344 |
| Parametros activos | No aplica (no es MoE); subcapas: 134.217.792 (1,8 %) |
| Longitud de contexto | No disponible como cifra oficial; ventana exacta de 512 tokens en las mediciones, con niveles de contexto largo mediante recuperación de bloques |
| Tipos de cuantizacion | NF4 (4 bits), tronco cuantizado; cómputo en fp16; pesos de atención sin comprimir |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (runtime y subcapas: FuryLogic Labs; tronco: Mistral AI) |
| Formato de pesos | safetensors (`model.safetensors`, claves `model.*` y `ryno.sublayer.*`) |
| Libreria | transformers |
| Tamano del repositorio | 8,8 GB |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo conserva la estructura de 32 bloques de Mistral-7B, cada uno con atención y MLP, pero introduce tres sistemas propios. DBAttention elimina la caché KV del modelo: cada bloque K/V se escribe en un almacén local y se lee de vuelta por identificador de bloque, de modo que el modelo no mantiene una caché creciente. Mixture of KV añade a cada bloque un resumen de enrutamiento; una consulta puntúa todos los resúmenes y lee los top-k bloques más la ventana reciente, con una caché en RAM para que cada bloque se recupere del disco una sola vez. SublayerNets añade dos subcapas por bloque compuestas en paralelo alrededor de la salida del bloque, con la forma `out = block(x) + Σ_s tanh(b_g,s)·(gelu([x;a;m] W_b,s) W_u,s)`, leyendo la entrada del bloque, la salida de atención y la salida del MLP.

El entrenamiento de las subcapas se realizó durante 300 pasos sobre aproximadamente 2 MB de texto, con destilación desde el tronco (KL hacia el forward sin subcapas). El autor documenta decisiones técnicas críticas: la inicialización viva de las compuertas (`b_g = atanh(0.5)`, factores ~ N(0, 0.5/√(3d))) para evitar gradientes nulos, y la alimentación de las subcapas con `[x ; attention out ; MLP out]` en lugar de solo `x` (de −0,0349 a −0,2460 nats de mejora). También se midió que la compresión SVD de atención degrada el modelo (+2,07 nats), por lo que los pesos de atención se distribuyen sin comprimir. No se documenta el volumen total de tokens de entrenamiento del tronco ni si hubo RLHF o DPO adicionales sobre la base.

## Capacidades

- Generación de texto conversacional en inglés, heredada del tronco Mistral-7B-Instruct-v0.3.
- Razonamiento multi-paso y aritmética: el autor reporta que la variante anterior de subcapas (solo entrada) era neutra o peor en aritmética multi-paso, sin mejora demostrada.
- Contexto largo mediante recuperación de bloques K/V (top-k con k=2 por defecto), con ventana exacta de 512 tokens en las mediciones.
- Memoria de contexto persistente: los bloques K/V se almacenan en disco y se recuperan por identificador, lo que permite reutilizar contexto entre sesiones a nivel de almacén.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes ni de modo thinking.
- No se documentan capacidades de visión ni audio.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Procesamiento de documentos largos con memoria persistente: el modelo escribe los bloques K/V en disco y recupera solo los top-k relevantes por consulta, lo que permite analizar corpus extensos sin que la caché KV crezca en VRAM; adecuado en GPUs de 8 GB.
- Asistentes conversacionales con historial reutilizable: la base de datos de K/V permite conservar el contexto de conversaciones anteriores y recuperar bloques por similitud de consulta, reduciendo el coste de reprocesar el historial.
- Despliegue en hardware de consumo: con 5,3 GiB de VRAM pico en una RTX 4060 de 8 GB, sirve para prototipos y demos locales de generación de texto en inglés.
- Investigación sobre arquitecturas de atención alternativa: el runtime `ryno7b.py` en un solo archivo y los preprints de DBAttention y SublayerNets permiten reproducir y extender los experimentos de atención con KV externalizada.
- Experimentos de recuperación aproximada: el mecanismo Mixture of KV con top-k configurable (k=2, k=4) sirve para estudiar el compromiso entre coste de decodificación (17,5 ms/token adicionales) y calidad (3,04 nats de mejora a ventana 512).
- Evaluación de destilación en subcapas: las SublayerNets entrenadas con KL hacia el tronco son un caso de estudio para medir si las etapas no lineales adicionales se traducen en capacidad cuando se entrenan para una tarea concreta.
- Generación de texto por lotes en pipelines de CI: la compatibilidad con text-generation-inference y endpoints permite integrarlo en flujos automatizados de generación en inglés, con prefill troceado en fragmentos de ~1 k tokens.

## Benchmarks y rendimiento

Los datos publicados por el autor son mediciones de entropía cruzada (CE) y velocidad en una RTX 4060 de 8 GB con tronco NF4 y cómputo fp16, no benchmarks estándar.

| Medicion | Valor |
|---|---|
| CE, tronco → + SublayerNets (6.144 tokens, por fragmentos) | 3,0853 → 2,8393 (−0,2460) |
| CE, subcapas alimentadas solo con la entrada del bloque | 3,0504 (−0,0349) |
| CE, ventana 512, recuperación DB desactivada → k=2 | 4,3935 → 1,3542 (3,04 nats) |
| CE, recuperación DB k=4 | 1,3551 (sin ganancia sobre k=2) |
| Lecturas de disco para 511 tokens decodificados a k=2 | 92 (resto desde caché RAM) |
| Decodificación, ventana+estado, sin subcapas | 28,7 ms/token |
| Decodificación, + SublayerNets | 30,0 ms/token (coste de 1,3 ms) |
| Decodificación, + recuperación DB k=2 | 47,5 ms/token (21 tok/s) |
| Prefill | ~800 tok/s por fragmentos; prompts largos en fragmentos de ~1 k tokens |
| VRAM pico | 5,3 GiB |
| Error de ida y vuelta NF4 en sm_89 | 9,2 % relativo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,3 GiB pico medidos con tronco NF4 de 4 bits y cómputo fp16 en una RTX 4060 de 8 GB.
- GPU recomendadas: RTX 4060 de 8 GB (plataforma de medición); cualquier GPU Ada (sm_89) o superior con al menos 8 GB. NF4 es un formato software de 4 bits que se descomprime a fp16 antes de la matmul, por lo que no requiere hardware FP4 (Blackwell).
- Cabe en GPU de consumo: sí, en RTX 4060 de 8 GB y modelos con VRAM igual o superior.
- Opciones de despliegue: runtime propio `ryno7b.py` (DB attention, Mixture of KV y subcapas en un solo archivo); compatible con text-generation-inference y endpoints según los tags; requiere el runtime específico, no es un modelo transformers estándar.
- Latencia y throughput: 21 tok/s en decodificación con recuperación DB k=2 (47,5 ms/token); 33,3 tok/s sin recuperación (30,0 ms/token); prefill de ~800 tok/s por fragmentos.
- Prefill: debe trocearse en fragmentos de ~1 k tokens; una matriz de scores a 6 k tokens ocupa ~4,5 GiB y provoca OOM en 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Ryno-7B | 7,38 B | Ventana 512 + recuperación de bloques | NF4 4 bits | Apache-2.0 | KV en base de datos, SublayerNets, runtime propio |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 tokens | Multiples (fp16, GGUF, AWQ, etc.) | Apache-2.0 | Tronco base de Ryno; ecosistema estándar transformers/vLLM |
| Mistral-7B-Instruct-v0.2 | 7,25 B | 32.768 tokens | Multiples | Apache-2.0 | Versión previa del tronco, sin ventana deslizante |

La comparación con el tronco es directa en parámetros y licencia, pero no en mecanismo de contexto: Ryno-7B sustituye la caché KV estándar por recuperación en base de datos y no publica resultados en benchmarks estándar que permitan comparar capacidad con Mistral-7B-Instruct-v0.3. No se dispone de datos de benchmarks para modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La recuperación DB cuesta 17,5 ms/token (de 30,0 a 47,5 ms) con k=2; la ganancia de 3,04 nats se mide con ventana de 512, y con ventanas grandes la ganancia es pequeña porque la ventana ya contiene la respuesta.
- Las lecturas enrutadas son aproximadas; el autor advierte que deben evaluarse por recall de masa de atención, no por igualdad de logits frente a atención exacta.
- Las subcapas se entrenaron durante 300 pasos sobre ~2 MB de texto; el sobreajuste es plausible y la sonda aritmética es la evidencia, no una garantía.
- Solo se probó a 4 bits en una única GPU de 8 GB; no hay validación en otros regímenes de cuantización o hardware.
- El modelo solo soporta inglés según la model card.
- Riesgo de alucinación inherente al tronco Mistral-7B-Instruct-v0.3, no cuantificado en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el tronco se redistribuye bajo su propia licencia Apache-2.0 de Mistral AI; el autor no reclama autoría sobre el tronco.
- El modelo requiere un runtime propio (`ryno7b.py`) y no funciona como un modelo transformers convencional sin él.
- El prefill debe trocearse en fragmentos de ~1 k tokens para evitar OOM en GPUs de 8 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FuryLogic-Labs/Ryno-7B
- Preprint DBAttention: https://doi.org/10.5281/zenodo.24529787
- Preprint SublayerNets: https://doi.org/10.5281/zenodo.24530110
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3

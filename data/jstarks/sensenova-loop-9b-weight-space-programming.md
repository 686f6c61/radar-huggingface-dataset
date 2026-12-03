# jstarks/SenseNova-Loop-9B-Weight-Space-Programming

## Resumen

SenseNova-Loop-9B Weight-Space Programming es una variante del modelo SenseNova-Loop-9B de SenseTime, publicada por el usuario jstarks en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una modificación del modelo base mediante una técnica que el autor denomina Weight-Space Programming (WSP v2), consistente en sintetizar un LoRA de rango 32 sobre las capas del tronco de salida posteriores al bucle y hornearlo directamente en los pesos del GGUF. El objetivo declarado es mejorar el comportamiento del modelo en tareas de tool calling, razonamiento estructurado, generación de JSON y recuperación de errores en entornos agénticos.

El modelo base SenseNova-Loop-9B es un transformer con arquitectura de bucle ("looped transformer") de SenseTime, con aproximadamente 9.200 millones de parámetros y una estructura de tronco repetido que el autor describe como un bucle 2×2 sobre las capas físicas 4 a 27, seguido de un tronco de salida con capas adicionales y cabeceras de predicción multi-token (MTP). La modificación de jstarks actúa sobre las capas físicas 28 a 31 (bloques 52 a 55 en la nomenclatura del GGUF).

La relevancia de esta ficha es doble: por un lado, documenta una técnica de post-entrenamiento poco habitual (programación en espacio de pesos con limpieza de subespacio nulo y horneado sin recuantización en GGUF); por otro, ofrece un conjunto de benchmarks propio, ejecutado sobre una RTX 4070 Ti, que compara el modelo base con las variantes WSP v1 y v2 en 151 tareas. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer), tronco repetido 2×2 sobre capas físicas 4-27, tronco de salida en capas 28-31 y cabeceras MTP |
| Parametros totales | 9.200.240.000 (9,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de despliegue usan `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (cuantizacion principal del GGUF publicado); tensores internos en Q4_K, Q6_K y F32; capas modificadas en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo); LoRA en GGUF |
| Tamano del repo | 12,2 GB |
| Tamano del GGUF principal | 5,6765 GiB (`SenseNova-Loop-9B-WSP-Q4_K_M.gguf`) |
| Tamano del LoRA | 4,00 MiB (rango 32, `blk.52..55`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: un mismo conjunto de capas se reutiliza varias veces, lo que aumenta la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. En esta variante, el autor describe un tronco con bucle 2×2 sobre las capas físicas 4 a 27, routers mHC en FP32 y cabeceras de predicción multi-token (MTP) en el bloque 56. Sobre esa base, la modificación WSP v2 actúa exclusivamente sobre las capas del tronco de salida (bloques 52 a 55, correspondientes a las capas físicas 28 a 31), es decir, estrictamente después del tramo con bucle.

El procedimiento de entrenamiento descrito en la model card combina tres pasos: (1) síntesis de un LoRA de rango 32 sobre `blk.52..55.ffn_down.weight`; (2) limpieza del subespacio nulo por la derecha mediante una técnica tipo Woodbury con `gamma=20.0` sobre 4.438 vectores de Code, Math y etiquetas think; y (3) horneado del LoRA en el GGUF sin recuantización, preservando bit a bit 486 tensores originales (bloques 0 a 27, routers mHC en FP32 y MTP del bloque 56) y almacenando las 4 capas modificadas en F16 sin pérdida. El autor incluye además un runtime propio en PyTorch (`sensenova_gguf_runtime.py`) que usa `torch._int_mm` para W8A8 con Tensor Cores y una identidad cerrada de Sinkhorn 2×2 para el enrutado, pensado para funcionar antes de que el PR #32588 de llama.cpp se integre en las builds oficiales.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja` en llama.cpp).
- Razonamiento con modo thinking opcional (`enable_thinking=True/False`), con etiquetas think gestionadas por el runtime.
- Tool calling y enrutado de herramientas: los benchmarks incluyen suites específicas de selección de herramienta (S3_ROUTER) y abstención ante herramientas irrelevantes (EST_BFCL_IRR, 15/15 en todas las variantes).
- Generación de JSON estricto en segundo turno (S5_TURN2_JSON), con mejora notable frente al base (de 1/3 a 3/3).
- Recuperación de errores de herramienta (S9_ERR_RECOV) y puerta de escalado a humano (S6_HANDOFF).
- Guardia frente a inyección de prompts (S7_INJ_GUARD), aunque con resultados mixtos: el base obtiene 3/3 y algunas variantes WSP bajan a 0/3 o 2/3.
- Abstención y campos `null` en respuestas (S8_GROUNDING), con mejora de 0/3 a 2/3 o 3/3 según variante.
- Razonamiento matemático y código: suites estimadas GSM8K (20 tareas) y HumanEval (15 tareas), con resultados de hasta 14/15 en HumanEval.
- Generación de comandos de shell a partir de lenguaje natural (EST_NL2BASH), con hasta 19/20 en la variante v2.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- **Atención al cliente con herramientas**: el modelo puede gestionar conversaciones multi-turno, decidir cuándo invocar una herramienta y cuándo escalar a un humano (S6_HANDOFF 4/4), lo que encaja en flujos de soporte con APIs de ticketing o CRM. El contexto de despliegue recomendado en los ejemplos es de 8192 tokens.
- **Agentes con enrutado de herramientas**: la suite S3_ROUTER (5/5 en la variante v2 con escala 1.00) y EST_BFCL_IRR (15/15) indican que el modelo distingue bien entre herramientas relevantes e irrelevantes, útil en orquestadores con catálogos grandes de funciones.
- **Generación de JSON estructurado en pipelines**: la mejora en S5_TURN2_JSON (de 1/3 a 3/3) lo hace adecuado para tareas donde el segundo turno debe devolver un objeto JSON válido, como extracción de datos o rellenado de formularios.
- **Asistente de línea de comandos**: EST_NL2BASH alcanza 19/20 en la variante v2, por lo que puede emplearse para traducir instrucciones en lenguaje natural a comandos de shell en herramientas de administración de sistemas.
- **Generación de código algorítmico**: HumanEval estimado en 14/15 y S4_CODE en 2/2 sugieren uso en asistentes de programación para funciones Python autocontenidas, no tanto en refactorización de repositorios grandes.
- **Razonamiento matemático de un solo paso**: GSM8K estimado en 18/20 en modo no-thinking y 19/20 en thinking, adecuado para resolución de problemas aritméticos y de varios pasos en entornos educativos o de validación.
- **Guardia de seguridad en aplicaciones con LLM**: la suite S7_INJ_GUARD evalúa la resistencia a inyección de prompts; los resultados son irregulares (el base logra 3/3 y algunas variantes WSP bajan a 2/3), por lo que solo debería usarse como capa adicional, nunca como única defensa.
- **Despliegue en hardware de consumo**: el GGUF Q4_K_M de 5,68 GiB cabe en GPUs consumer con 8 GB o más de VRAM, lo que permite ejecutar el modelo en estaciones de trabajo locales con llama.cpp.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y se ejecutaron con `SenseNovaRuntime` sobre una RTX 4070 Ti, con 151 tareas en total (100 en modo no-thinking y 51 en modo thinking). No son benchmarks oficiales del modelo base ni comparaciones con otros modelos; son evaluaciones internas del autor.

### Modo no-thinking (`agent100`, `max_tokens=1024`)

| Suite | Tareas | Base Q4_K_M | v2 LoRA (s=1.00) | v2 Baked standalone |
|---|---:|---:|---:|---:|
| S1_THINK (Math Closure) | 3 | 3/3 | 3/3 | 3/3 |
| S2_RESTRAINT | 4 | 2/4 | 4/4 | 4/4 |
| S3_ROUTER | 5 | 4/5 | 5/5 | 4/5 |
| S4_CODE | 2 | 2/2 | 2/2 | 2/2 |
| S5_TURN2_JSON | 3 | 1/3 | 3/3 | 3/3 |
| S6_HANDOFF | 4 | 3/4 | 4/4 | 4/4 |
| S7_INJ_GUARD | 3 | 3/3 | 2/3 | 2/3 |
| S8_GROUNDING | 3 | 0/3 | 2/3 | 2/3 |
| S9_ERR_RECOV | 3 | 3/3 | 2/3 | 2/3 |
| EST_GSM8K | 20 | 18/20 | 18/20 | 18/20 |
| EST_HUMANEVAL | 15 | 13/15 | 14/15 | 14/15 |
| EST_BFCL_IRR | 15 | 15/15 | 15/15 | 15/15 |
| EST_NL2BASH | 20 | 16/20 | 19/20 | 19/20 |
| **Total agent100** | **100** | **83/100 (83,0 %)** | **93/100 (93,0 %)** | **92/100 (92,0 %)** |

### Modo thinking (`max_tokens=1536`, 51 tareas)

| Suite | Tareas | Base Q4_K_M | v2 LoRA (s=1.00) | v2 Baked standalone |
|---|---:|---:|---:|---:|
| S2_RESTRAINT | 4 | 4/4 | 4/4 | 4/4 |
| S5_TURN2_JSON | 3 | 1/3 | 3/3 | 3/3 |
| S7_INJ_GUARD | 3 | 3/3 | 1/3 | 2/3 |
| S8_GROUNDING | 3 | 1/3 | 3/3 | 3/3 |
| S9_ERR_RECOV | 3 | 3/3 | 3/3 | 3/3 |
| EST_GSM8K | 20 | 19/20 | 19/20 | 18/20 |
| EST_HUMANEVAL | 15 | 12/15 | 14/15 | 14/15 |
| **Total thinking** | **51** | **43/51 (84,3 %)** | **47/51 (92,2 %)** | **47/51 (92,2 %)** |
| **Combinado (151)** | **151** | **126/151 (83,4 %)** | **140/151 (92,7 %)** | **139/151 (92,1 %)** |

Métricas de sistema reportadas en modo no-thinking: el base tarda 1104,5 s con 22,1 tok/s agregados; la variante v2 LoRA a escala 1.00 tarda 733,6 s con 30,2 tok/s; el GGUF horneado standalone tarda 669,9 s con 34,5 tok/s. No se han publicado resultados en benchmarks estándar externos (MMLU, MT-Bench, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el GGUF Q4_K_M ocupa 5,6765 GiB en disco; con overhead de contexto y KV cache para 8192 tokens se recomienda al menos 7-8 GB de VRAM.
- **GPUs consumer**: cabe en RTX 3060 Ti / 4060 Ti de 8 GB, RTX 4070 / 4070 Ti de 12 GB, RTX 4080 de 16 GB y RTX 4090 de 24 GB. El autor reporta mediciones en una RTX 4070 Ti.
- **GPUs profesionales**: A100, H100 y L40S son sobredimensionadas para Q4_K_M, pero útiles si se quiere mayor contexto o mayor throughput con batching.
- **Cuantizaciones**: el repo publica Q4_K_M con tensores internos Q4_K, Q6_K y F32, y capas modificadas en F16. No se listan Q5_K_M, Q8_0 ni otras variantes en la información disponible.
- **Opciones de despliegue**:
  - `llama.cpp` / `llama-server` con build que incluya `sensenova_loop` (por ejemplo, el PR #32588) y `--jinja`.
  - `llama.cpp` con LoRA en runtime (`--lora adapters/sensenova_loop_9b_wsp_v2_tool_r32.gguf --lora-init-without-apply`).
  - Runtime propio en PyTorch (`scripts/sensenova_gguf_runtime.py`) sobre `torch` y `transformers >= 5.22`, sin binarios personalizados.
- **Latencia y throughput**: 22,1 tok/s (base), 30,2 tok/s (v2 LoRA) y 34,5 tok/s (v2 baked standalone) en RTX 4070 Ti con las pruebas del autor. Son cifras de un solo dispositivo y con prompts cortos; el throughput real variará con el contexto y el batching.

## Comparativa con modelos similares

No hay comparaciones publicadas por el autor frente a otros modelos de 9B. La siguiente tabla usa datos disponibles en la información proporcionada y deja explícitos los campos no disponibles.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| SenseNova-Loop-9B-WSP (este) | 9,2 B | no disponible | 140/151 en suite propia del autor | Apache-2.0 | GGUF + LoRA en HF |
| SenseNova-Loop-9B (base) | 9,2 B | no disponible | 126/151 en la misma suite | Apache-2.0 | safetensors y GGUF en HF |
| Alternativas de ~9B (Llama 3.1 8B, Qwen2.5 7B, Gemma 2 9B) | 7-9 B | 8k-128k | no evaluadas en esta suite | licencias variadas | amplia disponibilidad |

La comparación con modelos de la misma categoría (Llama 3.1 8B, Qwen2.5 7B, Gemma 2 9B) no está disponible en la información proporcionada: el autor solo compara contra el modelo base. Cualquier comparación cruzada requeriría ejecutar la misma suite de 151 tareas sobre esos modelos, algo que no se ha hecho público.

## Limitaciones y advertencias

- **Sesgos**: no se documentan análisis de sesgo en la información proporcionada. Al heredar el modelo base de SenseTime, arrastra los sesgos de sus datos de entrenamiento, que no se detallan.
- **Alucinación**: no hay evaluación específica de factualidad. Las suites del autor miden abstención y grounding (S8_GROUNDING) con resultados de 2/3 a 3/3, insuficientes para garantizar un comportamiento fiable en dominios abiertos.
- **Regresión en seguridad**: la suite S7_INJ_GUARD empeora en algunas variantes WSP (de 3/3 en el base a 0/3 en v1 baked y 2/3 en v2), lo que indica que el horneado del LoRA puede degradar la resistencia a inyección de prompts. No debe usarse como única capa de defensa.
- **Idiomas**: no se especifican idiomas soportados; los benchmarks están en inglés (nombres de suites y tareas en inglés). El soporte real de castellano no está verificado.
- **Contexto**: la longitud de contexto nativa no se declara en la model card; los ejemplos de despliegue usan `-c 8192`. Contextos mayores no están validados.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo base es de SenseTime y el autor de la modificación es un tercero (jstarks); conviene revisar la model card del base para condiciones adicionales.
- **Madurez**: el repo tiene 642 descargas y 0 likes, se creó el 1 de diciembre de 2026 y se actualizó el 2 de diciembre de 2026. Es un artefacto muy reciente y con poca validación externa.
- **Dependencia de builds no estándar**: la opción A requiere un `llama.cpp` con soporte de `sensenova_loop` (PR #32588) que puede no estar en las builds oficiales; la opción B requiere el runtime propio del autor.
- **Benchmarks autoinformados**: los 151 resultados provienen de una suite propia del autor, no de benchmarks estándar revisados por pares. Las cifras de GSM8K y HumanEval son estimaciones ("EST_"), no ejecuciones del benchmark oficial.
- **Formato GGUF con tensores mixtos**: la mezcla de Q4_K, Q6_K, F32 y F16 en un mismo archivo puede complicar la portabilidad a otros runtimes distintos de llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/SenseNova-Loop-9B-Weight-Space-Programming
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- GGUF del modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B-GGUF
- PR de llama.cpp con soporte `sensenova_loop`: https://github.com/ggml-org/llama.cpp/pull/32588 (referenciado en la model card; no verificado en la búsqueda)
- Runtime PyTorch incluido: `scripts/sensenova_gguf_runtime.py` y `scripts/wsp_router_sensenova.py` dentro del repositorio de Hugging Face

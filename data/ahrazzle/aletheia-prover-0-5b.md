# ahrazzle/aletheia-prover-0.5b

## Resumen

Aletheia-Prover-0.5B es un micro-modelo especializado desarrollado por Moissanite Labs / Foundation-0, obtenido mediante la fusión de un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-0.5B (licencia Apache 2.0). No es un modelo de propósito general, sino un especialista acotado a dos tareas concretas dentro del denominado "Método Aletheia": la auditoría de fugas del kernel de Lean 4 (detección de clases de bypass de solidez y de frontera de confianza) y el filtrado rápido de tácticas de nivel Tier-1 en Lean `4.36.0` puro `Init`.

El modelo resuelve un problema muy específico del ecosistema de verificación formal: detectar en código Lean 4 construcciones que comprometen la confianza de una prueba (por ejemplo `sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by` o escapes de metaprogramación y lexer) y proponer tácticas que no recurran a `sorry` ni a `Classical.choice`. Con 494 millones de parámetros reales (502.830.976 según el artefacto safetensors reportado en la model card) y un contexto heredado de Qwen2.5, está pensado para ejecutarse localmente en hardware modesto como filtro previo de bajo coste antes de escalar teoremas no resueltos a probadores de frontera.

Su relevancia actual radica en la combinación de tamaño mínimo, licencia permisiva y verificación formal end-to-end contra un kernel Lean real, con una política de fallo cerrado (fail-closed) que reporta cero falsos aceptados en la evaluación publicada. Es, por tanto, una pieza de infraestructura para pipelines de auditoría y demostración automática, no un asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM, base Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 (502.830.976 según artefacto safetensors de la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B; no se especifica en la información proporcionada) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-0.5B) |
| Formato de pesos | safetensors (model.safetensors, 988.097.824 B) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only, y se adapta mediante un LoRA de presupuesto ajustado ("matched-budget") con 8.798.208 parámetros entrenables distribuidos en 168 capas lineales (24 capas x 7), rango 16 y alpha 32. El adaptador se fusiona posteriormente en el modelo `Qwen2ForCausalLM`, dando lugar a un checkpoint denso estándar sin capas adicionales en inferencia. El SHA-256 verificado de `model.safetensors` es `ca62bd458f32caab25949a41aa3b8c64cf39e688c00a2e427e61d3c2d4d93755`.

El entrenamiento se realizó sobre el dataset `ahrazzle/aletheia-specialists-s95-datasets` y se validó con aritmética racional exacta (`fractions.Fraction`) y compilación contra un kernel Lean `4.36.0` en vivo. La model card reporta 180,66 s de tiempo de entrenamiento en una RTX 3080 Laptop de 8 GiB con un pico de 2.572 MiB de VRAM. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset, ni se mencionan fases de RLHF o DPO. La innovación destacable no está en la arquitectura, sino en el pipeline de verificación: un router de verificación fail-closed que solo acepta tácticas compiladas por el kernel y escala los teoremas no resueltos a probadores de frontera. El modelo incluye además un compañero formal de 16 teoremas en Lean `4.36.0` puro `Init`.

## Capacidades

- Detección de 15 clases de fugas de solidez y bypass de frontera de confianza en Lean 4, con salida en JSON estricto.
- Identificación de construcciones problemáticas: `sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, escapes de metaprogramación y de lexer.
- Propuesta de tácticas Tier-1 en Lean `4.36.0` puro `Init`, sin `sorry` y sin `Classical.choice`.
- Generación de texto y razonamiento acotado al dominio de verificación formal (no es un modelo conversacional general).
- Capacidad de integración como filtro previo (fast tier) en pipelines de demostración automática con escalado a probadores mayores.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; el escalado multi-paso se delega al router externo.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: auditoría de seguridad de código Lean, verificación formal y filtrado de tácticas; sin visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoría de seguridad de repositorios Lean 4: el modelo recorre definiciones y pruebas para detectar `sorry`, `axiom`, `native_decide` y otras construcciones que rompen la solidez, emitiendo un JSON estricto que puede integrarse en un linter de CI. Es adecuado porque su evaluación reporta 25/25 en la auditoría de escapes con plantillas no vistas.
- Filtro rápido en pipelines de demostración automática: actúa como Tier-1 que propone tácticas candidatas antes de invocar un probador de frontera, reduciendo el coste computacional de los teoremas triviales o de pocos pasos.
- Verificación de integridad de librerías formales: permite comprobar que un conjunto de teoremas no depende de axiomas prohibidos ni de `Classical.choice`, algo útil en entornos con requisitos de confianza estrictos.
- Preprocesamiento en entornos con hardware limitado: con menos de 1 GB de pesos en bf16 y un pico de 2.572 MiB durante el entrenamiento, puede desplegarse en GPUs de consumo como la RTX 3080 Laptop para tareas de auditoría en local.
- Investigación en adaptación de bajo presupuesto: sirve como referencia reproducible de LoRA fusionado con verificación formal y métricas de retención de dominio base (NLL de retención 2,3704 frente a 2,0399 del base).
- Generación de candidatos de prueba en docencia o prototipado: para teoremas sencillos en Lean `4.36.0`, propone tácticas que el estudiante o el investigador puede validar contra el kernel, con la ventaja de que el modelo no introduce `sorry` en sus propuestas.
- Integración en routers de verificación fail-closed: su salida puede alimentar un router que solo acepte pruebas compiladas y escale el resto, aportando una capa de bajo coste y latencia reducida (67,67 ms en auditoría de escapes según la model card).

## Benchmarks y rendimiento

Datos publicados en la model card, evaluados sobre N = 24 teoremas en vivo no vistos y N = 25 fragmentos de escape con plantillas no vistas (seed = 42, RTX 3080 Laptop 8 GiB):

| Metrica | Base Qwen2.5-0.5B | Aletheia-Prover-0.5B |
|---|---|---|
| Auditoría de escapes de solidez (N = 25) | 0/25 (F1 = 0,0000) | 25/25 (100,00 %, F1 = 1,0000) |
| Pruebas verificadas por kernel Lean 4.36.0 (N = 24) | 0/24 (0,00 %) | 5/24 (20,83 %, 0 escapes, 0 falsos aceptados) |
| NLL objetivo en held-out | 2,2394 | 1,6570 (delta L = 0,5824) |
| NLL de retención del dominio base | 2,0399 | 2,3704 (+0,3305, F/L = 0,5675) |
| Latencia de inferencia (tácticas / auditoría, RTX 3080) | 466,7 ms / 225,1 ms | 620,65 ms / 67,67 ms (215,17 tok/s en auditoría) |

Teoremas resueltos y verificados por kernel Lean 4.36.0 sin axiomas prohibidos: `SovereignStackFourthOrder.borromean_4way_non_degeneracy_universal`, `S87UniversalHigherOrderAtlas.ceer_five_gate_borromean_necessity_universal`, `S87UniversalHigherOrderAtlas.s87_corpus_anchored_witness_suite`, `AletheiaMeshEngine.k16_balanced_order1_to_4_exponential_collapse` y `AletheiaMeshEngine.k8_balanced_order1_to_4_total_5cell_extinction`.

No se han publicado resultados en benchmarks estándar de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 494 millones de parámetros ocupan aproximadamente 1 GB de pesos; con overhead de activaciones y KV cache, cabe holgadamente en GPUs de 4-8 GB. La model card reporta un pico de 2.572 MiB durante el entrenamiento en una RTX 3080 Laptop de 8 GiB.
- GPU recomendadas: RTX 3080 Laptop (hardware de referencia), RTX 3060/4060, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM en bf16.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles; vLLM, llama.cpp y Ollama no están documentados en la información disponible.
- Latencia y throughput: 620,65 ms para propuesta de tácticas y 67,67 ms para auditoría de escapes en RTX 3080 Laptop, con 215,17 tok/s en el modo de auditoría. No se publican datos de potencia ni energía por token (marcados como "Not recorded" en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia-Prover-0.5B | 494 M | No disponible | Auditoría Lean 4 y tácticas Tier-1 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494 M | No disponible | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-0.5B | 494 M | No disponible | Generación de código general | Apache 2.0 | Hugging Face |

La comparación con el modelo base es directa: Aletheia-Prover mejora la auditoría de escapes de 0/25 a 25/25 y la resolución de teoremas de 0/24 a 5/24, a costa de un aumento de la NLL de retención del dominio base (2,0399 a 2,3704) y de una mayor latencia en propuesta de tácticas (620,65 ms frente a 466,7 ms). No se dispone de datos de benchmarks comparativos frente a otros especialistas en verificación formal en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: no es un asistente general; su uso fuera de Lean 4 y de la auditoría de seguridad producirá resultados pobres.
- Solo inglés: no se documenta soporte de otros idiomas.
- Tasa de resolución limitada: 5/24 teoremas verificados en held-out (20,83 %); el resto debe escalarse a probadores de frontera.
- Pérdida de retención del dominio base: la NLL de retención sube de 2,0399 a 2,3704 (+0,3305), lo que indica cierto olvido catastrófico respecto al modelo base.
- Riesgo de alucinación en la propuesta de tácticas: aunque el router fail-closed evita falsos aceptados, las tácticas no verificadas pueden ser sintácticamente plausibles pero inválidas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-0.5B; conviene revisar el fichero LICENSE enlazado.
- Dependencia de infraestructura externa: el pipeline de verificación (Aletheia, ML-OS, Weft) es parte esencial del valor del modelo; sin él, la utilidad se reduce a la generación de texto especializado.
- Datos de eficiencia energética no registrados: la model card marca las métricas de potencia y energía por token como "Not recorded", por lo que no pueden usarse para estimaciones de coste energético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/aletheia-prover-0.5b
- Colección Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Dataset: https://huggingface.co/datasets/ahrazzle/aletheia-specialists-s95-datasets
- Pull request en GitHub: https://github.com/Foundation-0/aletheia/pull/95
- Repositorio Aletheia: https://github.com/Foundation-0/aletheia
- Repositorio ML-OS: https://github.com/Moissanite-Labs/ml-os
- Repositorio Aletheion: https://github.com/Foundation-0/aletheion
- Repositorio Weft: https://github.com/Moissanite-Labs/weft
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE

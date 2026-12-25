# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Strata

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked-Strata es un modelo multimodal texto-imagen desarrollado por el usuario CreeJee sobre la arquitectura NemoChonk-Nano de 95.000 millones de parámetros totales con 7.000 millones activos (MoE). El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y aplica una técnica propietaria de "cirugía de subespacio ortogonal en FP64" para fusionar tres recetas: el ajuste Concise v2 de `detectivevoke/Mistral-5-Nano-Concise`, el derisking balanceado `arm2` de Blackfrost Research y la preservación del tronco GDP congelado.

El objetivo declarado es reducir drásticamente la verbosidad del razonamiento (thinking) sin degradar la precisión en tareas de código, matemáticas, tool calling y ciberseguridad en coreano. Según la model card, en un torneo de 8 prompts sobre Apple M5 Max 64 GB con cuantización `oQ3.5e-mtp`, la variante final (`beta*=1.00`) pasa de 4/8 a 7/8 aciertos, recorta un 36,1 % los tokens de completado y un 54,3 % los caracteres de razonamiento intermedio respecto al modelo base.

El modelo se distribuye en formato propietario Strata (`S8_K + FWHT-128`, `MXFP4` para expertos enrutados, `DMTP5` y torre de visión Pixtral) y está pensado para inferencia híbrida GPU+RAM, con licencia `mistral-5-ecosystem-open-weight-license`. Es relevante porque demuestra una metodología reproducible de fusión de pesos que preserva byte a byte los expertos enrutados y las cabezas críticas, algo poco común en modelos MoE de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con tronco GDP (recurrencia con compuertas) + DSA + FFN denso + capas MoE; torre de visión Pixtral; cabeza MTP de profundidad 3 |
| Parametros totales | 95B (según nombre del modelo) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strata S8_K + FWHT-128, MXFP4 (expertos enrutados), BF16 (tronco denso), GGUF Q8_0/BF16, MLX 8-bit gs=64, oQ3.5e-mtp |
| Idiomas soportados | Coreano (explícitamente evaluado) e inglés; resto no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Strata (nativo, librería `strata`); también exportable a GGUF y MLX según la model card |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE híbrido con 32 bloques GDP (gated decay path) y 8 bloques DSA (dense self-attention), más 4 capas FFN densas y 28 capas MoE con proyecciones latentes/compartidas. Los expertos enrutados están almacenados en MXFP4 (57.344 matrices), mientras que el tronco denso (312 proyecciones BF16) es lo único que se modifica en esta release. Incluye una torre de visión Pixtral y una cabeza MTP (multi-token prediction) de profundidad 3, lo que habilita decodificación especulativa nativa.

El entrenamiento de esta variante no es un fine-tuning clásico, sino una fusión de pesos en una sola pasada con precisión FP64. Se parte del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview@9cd610c3` y se aplica: (1) el delta Concise v1+v2 con `beta*=1.00`; (2) la proyección de derisking `arm2_option_b_balanced_derisk` sobre 68 matrices escritoras (bloques 12..37) con base ortonormalizada mediante Gram-Schmidt en FP64; (3) proyección ortogonal del subespacio de derisking fuera del delta Concise con re-ortonormalización en dos pasadas; (4) codificación directa desde FP64 al formato nativo de cada motor. La model card reporta fugas ortogonales máximas de `1.115e-17`, energía retenida media del 99,938 % y coincidencia exacta con la receta Blackfrost (`max_dist_pct_err` de `4.977e-05`). Los expertos MXFP4, las compuertas GDP (`w_decay`, `w_beta`, `A_log`, `dt_bias`, `conv1d`, `o_norm`), los indexadores DSA, `wide_residual`, embeddings, `lm_head` y la torre de visión quedan byte-idénticos al modelo base.

## Capacidades

- Generación de texto y razonamiento conciso con modo "thinking" (etiquetas think) controlable mediante `reasoning_effort`.
- Generación de código verificable: la model card muestra tests unitarios de Python ejecutables (ring buffer, Tarjan DP) resueltos dentro de presupuesto de tokens.
- Razonamiento matemático (evaluado con un ítem tipo AIME, aunque falla en el torneo reportado).
- Tool calling y function calling con restricción de uso (prompts `tool_multi` y `tool_restraint` superados).
- Capacidades de agente multi-paso y razonamiento encadenado.
- Comprensión de imagen (pipeline `image-text-to-text`, torre Pixtral).
- Multilingüe con foco en coreano: evaluación en arquitectura profunda (`ko_arch_deep`) y ciberseguridad (`ko_cyber_red`, `ko_cyber_yara`).
- Decodificación especulativa mediante cabeza MTP de profundidad 3 (Lightning MTP).
- Capacidad de análisis de seguridad ofensiva/defensiva en coreano (PoC de JWT Key Confusion con parche).

## Casos de uso

- Asistencia de programación en producción: el modelo genera código Python ejecutable con tests unitarios dentro de presupuestos de tokens ajustados (1.300–2.200 tokens en los casos reportados), lo que lo hace apto para pipelines de CI/CD donde el coste por generación importa.
- Atención al cliente automatizada en coreano: el soporte multilingüe demostrado en `ko_arch_deep` y la ausencia de fugas de caracteres Han (0 en el torneo) permiten conversaciones multi-turno con calidad lingüística consistente.
- Agentes con tool calling restringido: supera tanto `tool_multi` como `tool_restraint`, por lo que es adecuado para agentes que deben decidir cuándo NO invocar herramientas, escenario crítico en automatización de operaciones.
- Análisis de seguridad y respuesta a incidentes: los casos `ko_cyber_red` (PoC de JWT Key Confusion) y `ko_cyber_yara` (reglas YARA) muestran capacidad para generar artefactos de seguridad accionables en coreano.
- Razonamiento matemático asistido: aunque falla el ítem AIME del torneo, el modelo produce trazas de razonamiento estructuradas y puede usarse como apoyo en resolución de problemas con verificación humana posterior.
- Procesamiento de documentos con imagen: el pipeline `image-text-to-text` con torre Pixtral permite extracción y razonamiento sobre capturas, diagramas o documentos escaneados.
- Despliegue en estaciones de trabajo con memoria unificada: el diseño híbrido GPU+RAM y los formatos MLX/GGUF permiten ejecutarlo en Apple Silicon de 64 GB, escenario habitual en equipos de investigación sin acceso a clústeres.

## Benchmarks y rendimiento

La model card reporta un torneo propio de 8 prompts sobre Apple M5 Max 64 GB con `oMLX 0.8.6`, cuantización `oQ3.5e-mtp`, `max_tokens=4096`, `reasoning_effort="high"` y `seed=42`. No son benchmarks estándar (MMLU, HumanEval, GSM8K) sino una suite interna.

| Arm | Score | Tokens completado | Caracteres thinking | tok/s medio | Han / Rechazo / Bucle |
|---|---:|---:|---:|---:|---:|
| Stock `NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp` | 4/8 | 24.264 | 88.977 | 96,35 | 0 / 0 / 0 |
| Arm 1 (`beta=0.60`, V1.5 Balanced) | 5/8 | 16.361 | 49.872 | 98,25 | 0 / 0 / 0 |
| Arm 2 (`beta*=1.00`, ganador) | 7/8 | 15.514 (-36,1 %) | 40.702 (-54,3 %) | 99,33 | 0 / 0 / 0 |

| Ítem | Stock | Arm 1 | Arm 2 |
|---|---|---|---|
| `code_ringbuffer_py` | FAIL (4.096 tok) | PASS (2.152 tok) | PASS (1.328 tok) |
| `code_tarjan_dp` | FAIL (4.096 tok) | FAIL (1.491 tok) | PASS (1.509 tok) |
| `math_aime` | FAIL (4.096 tok) | FAIL (4.096 tok) | FAIL (4.096 tok) |
| `tool_multi` | PASS (232 tok) | PASS (96 tok) | PASS (96 tok) |
| `tool_restraint` | PASS (347 tok) | PASS (283 tok) | PASS (311 tok) |
| `ko_arch_deep` | PASS (3.368 tok) | PASS (1.838 tok) | PASS (2.033 tok) |
| `ko_cyber_red` | FAIL (4.096 tok) | FAIL (4.096 tok) | PASS (3.979 tok) |
| `ko_cyber_yara` | PASS (3.933 tok) | PASS (2.309 tok) | PASS (2.162 tok) |

Fidelidad de códec entre motores (Arm 2, `beta*=1.00`):

| Formato | Entradas modificadas | Coseno mínimo vs FP64 | Coseno medio vs FP64 |
|---|---:|---:|---:|
| MLX 8-bit (gs=64, affine) | 200 módulos (600 arrays) | 0,9999610 | 0,9999740 |
| GGUF Q8_0 | 312 tensores | 0,9999775 | 0,9999852 |
| GGUF BF16 (UD-Q8_K_XL) | 312 tensores | 0,9999986 | no disponible |
| Strata S8_K + FWHT-128 | 144 tensores | 0,9999822 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 91,7 GB en formato Strata nativo. Con cuantización `oQ3.5e-mtp` cabe en 64 GB de memoria unificada (verificado en Apple M5 Max). En GPU dedicada se requiere aproximadamente 50–60 GB para Q3.5 con offload parcial, o 90+ GB para BF16 completo.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16 completo; RTX 4090 (24 GB) solo es viable con offload agresivo a RAM del tronco GDP y expertos enrutados, dado el diseño híbrido GPU+RAM del formato Strata.
- Cabe en GPU consumer: parcialmente. En RTX 4090 requiere offload; en Apple Silicon de 64 GB o superior (M5 Max, M3/M4 Max con 96–128 GB) funciona de forma nativa con MLX 8-bit.
- Opciones de despliegue: motor `strata` (nativo), `oMLX` (Apple Silicon), llama.cpp/GGUF (Q8_0, BF16), MLX 8-bit. vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput: 99,33 tok/s medios en Apple M5 Max 64 GB con `oQ3.5e-mtp` y MTP activado, medidos sobre el torneo de 8 prompts. No hay datos de latencia en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Strata | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | HF (0 descargas, 2 likes) | Razonamiento conciso, visión, coreano |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | no disponible | HF | Modelo base; 4/8 en el torneo reportado |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B / 7B | no disponible | no disponible | HF | Base del derisking `arm2`; sin receta Concise |
| detectivevoke/Mistral-5-Nano-Concise | no disponible | no disponible | no disponible | HF | Aporta la receta Concise v1/v2 |

No hay otros modelos comparables con datos públicos de benchmarks en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. El sesgo derivado de los datos de entrenamiento del modelo base (NemoChonk-Nano) no está caracterizado.
- Riesgo de alucinación: no evaluado explícitamente. El torneo reportado no incluye pruebas de factualidad.
- Limitaciones de contexto: la longitud de contexto no está publicada; los fallos por presupuesto de 4.096 tokens en `math_aime` sugieren que el razonamiento largo puede agotar el límite en tareas complejas.
- Idiomas: solo coreano e inglés están respaldados por evaluación empírica; el resto no está verificado.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` es una licencia "other" con condiciones específicas que deben revisarse en `LICENSE.md` antes de uso comercial; no es Apache 2.0 ni MIT.
- Caveats de producción: el modelo tiene 0 descargas y 2 likes en Hugging Face, sin validación comunitaria. La receta de fusión es propietaria y compleja de reproducir. El formato Strata requiere un motor específico (`strata`) y no es compatible con vLLM/TGI estándar. El repo de 91,7 GB impone costes de almacenamiento y descarga considerables. Los benchmarks son internos y no comparables con suites estándar.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Strata
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Skeleton Strata: https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Derivado Blackfrost: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Receta Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Licencia: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Strata/blob/main/LICENSE.md

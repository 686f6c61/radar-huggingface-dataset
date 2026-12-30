# LeonidasTGBU/Temple-Tiny-Dory2-4B-NVFP4

## Resumen
Temple-Tiny-Dory2-4B-NVFP4 es una cuantización en formato NVFP4 (Super NVFP4A16) del modelo Temple-Tiny-Dory2-4B, publicado por el autor de Hugging Face LeonidasTGBU bajo la familia Temple Models, asociada a Runa OS. El checkpoint original "Dory2-4B" no se describe en detalle en la información disponible, pero la model card documenta toda una línea de variantes derivadas (BF16 completa, NVFP4, Neutrino SuperTern-v3.5) con métricas de compresión y evaluación. El modelo resuelve el problema de desplegar un checkpoint de ~4.000 millones de parámetros (2.694.530.368 parámetros en los pesos publicados) en menos de la mitad de memoria (4,171 GB frente a 8,232 GB en BF16) manteniendo una fidelidad alta de pesos (coseno medio 0,99560, cero derivas).

Es relevante ahora porque demuestra una cadena de cuantización pensada para entornos de baja VRAM con un "fail-closed ship gate" propio que verifica la integridad del proceso de compresión. El repositorio ocupa 4,3 GB, lleva licencia Apache-2.0 y se publica en `safetensors`. La model card incluye una batería amplia de benchmarks (ARC, GPQA-Diamond, GSM8K, MATH-500, IFEval, HumanEval+, MBPP+, BFCL) comparando la versión BF16 frente a la NVFP4 y la Neutrino, lo que permite auditar la pérdida de rendimiento debida a la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Dory2; detalles internos no disponibles) |
| Parametros totales | 2.694.530.368 (≈2,7B) en los pesos publicados; el nombre del modelo indica Dory2-4B (≈4B en BF16) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (hay pruebas en suite 16K, sin valor nominal publicado) |
| Tipos de cuantizacion | NVFP4A16 (8-bit, en paquetes NVFP4); tambien se documentan BF16 y Neutrino SuperTern-v3.5 (vq4d_256) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer denso de la familia Dory2 (etiquetas `dory2`, `dory2-4b`), con variantes denominadas Super NVFP4A16 y Neutrino SuperTern-v3.5 (cuantización ternaria VQ 4D de 256 entradas). No se detallan en la información disponible el número de capas, cabezas de atención, composición del dataset, número de tokens de entrenamiento, ni si hubo RLHF/DPO. Los datos de entrenamiento y preentrenamiento no están disponibles. La model card sí detalla la cadena de compresión final: 342 capas lineales cuantizadas a NVFP4A16, coseno medio 0,99560 y `n_drift=0`; y una variante Neutrino SuperTern-v3.5 sobre 443 capas lineales con coseno medio 0,94686.

Las innovaciones destacadas por la model card incluyen componentes propios: "Cuckoo Engram-v2" (con `nll_gain=+2.2147` y `causal_gain_vs_shuffled=+0.1028`), "DFlash-2 Drafter" (MSE de 13,30340 a 2,55654, coseno 0,8828), "KV-QAT Fixed-Well INT4" para cuantización de KV cache con sidecar `kv_qat_fhead_sidecar.safetensors`, "WS-Loop k=3 CLR" (NLL de 0,95749 a 0,92220, `max_abs_gamma=0.109756`) y un "Fail-Closed Ship Gate" ejecutable (`verify_ship_gate.py --on`) que reporta PASS con 0 fallos. Son innovaciones técnicas internas del autor; el mecanismo exacto no está descrito.

## Capacidades
- Generación de texto y razonamiento de propósito general (ARC-Challenge 44,97 % acc_norm; GPQA-Diamond 25,25 % zeroshot en NVFP4).
- Razonamiento matemático: GSM8K 54,21 % flexible-extract y MATH-500 26,40 % en la versión NVFP4.
- Generación de código: HumanEval+ 23,78 % pass@1 y MBPP+ 31,48 % pass@1 en NVFP4 (con caída notable respecto a BF16: 35,37 % y 37,57 %).
- Tool calling / function calling: BFCL 72,50 % con AST exacto en NVFP4 (95,00 % en BF16).
- Seguimiento de instrucciones: IFEval 25,14 % prompt_strict (prácticamente igual que BF16: 24,95 %).
- Modo de coherencia: Coherency-v2 con 52/64 probes y 0 leaks.
- Capacidad multilingüe: no disponible.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso
- Despliegue en GPU de consumo: con ~4,17 GB en pesos NVFP4, el modelo cabe en una RTX 3090/4090 (24 GB) y en tarjetas de 8-12 GB con margen para la KV cache, lo que habilita prototipado local sin infraestructura de servidor.
- Asistentes de refactorización y generación de código asistida: su pass@1 en HumanEval+ (23,78 %) y MBPP+ (31,48 %) permite integrarlo en autocompletado de editor o agentes ligeros de CI/CD cuando la latencia importa más que la calidad máxima.
- Agentes con tool calling sencillo: BFCL 95,00 % en BF16 y 72,50 % en NVFP4 lo hacen viable para orquestar llamadas a APIs y flujos de varios pasos en entornos con poca memoria, siempre que el ratio de éxito del 72,50 % sea suficiente.
- Razonamiento matemático de nivel escolar y de competición básica: GSM8K 54,21 % y MATH-500 26,40 % permiten usarlo en asistentes educativos o calculadoras simbólicas asistidas dentro de un pipeline más grande.
- Evaluación comparativa de cuantizaciones: la propia model card documenta BF16 vs NVFP4 vs Neutrino, por lo que el checkpoint sirve como referencia para investigar el trade-off memoria/calidad en modelos de ~2-4B.
- Aplicaciones con restricciones de licencia permisiva: al ser Apache-2.0, se puede incrustar en productos o servicios comerciales sin obligaciones de copyleft, aunque requiere revisar los componentes propietarios del modelo original Dory2.

## Benchmarks y rendimiento

| Benchmark (split completo) | `v2` BF16 (`-Complete`) | `v2` NVFP4 (`-NVFP4`) | `v2` Neutrino (`-Neutrino`) |
|---|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 45,73 % | 44,97 % | 26,62 % |
| GPQA-Diamond (198, zeroshot) | 28,28 % | 25,25 % | 18,18 % |
| GSM8K (1319, flexible-extract) | 61,71 % | 54,21 % | — |
| MATH-500 (500) | 28,40 % | 26,40 % | — |
| IFEval (541, prompt_strict) | 24,95 % | 25,14 % | — |
| HumanEval+ (164, pass@1) | 35,37 % | 23,78 % | — |
| MBPP+ (378, pass@1) | 37,57 % | 31,48 % | — |
| BFCL (40, Tool AST Exact) | 95,00 % | 72,50 % | 2,50 % |
| Coherency-v2 (64 probes, 0 leaks) | 52/64 | 52/64 | 13/64 |
| Suite 16K Long-Horizon v2 | 0/6 | 0/6 | — |

## Requisitos de hardware
- VRAM para inferencia: pesos NVFP4 de ~4,17 GB; en práctica se necesita ~6-8 GB de VRAM sumando KV cache, activaciones y overhead del runtime, dependiendo de la longitud de contexto y del batch.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) y RTX 4070 / 4060 Ti (12-16 GB) funcionan con holgura; tarjetas de 8 GB pueden soportarlo con contextos cortos y batch 1.
- Caben en GPU de consumo: sí, la cuantización NVFP4 está pensada para GPUs Ampere o superiores; en Ampere y anteriores el soporte de NVFP4 puede requerir descompresión previa.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con safetensors (vLLM o TGI, si aceptan el formato NVFP4; no disponible en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Dory2-4B-NVFP4 | ~2,7B en pesos publicados (≈4B en BF16) | no disponible | ARC 44,97 %, GSM8K 54,21 %, HumanEval+ 23,78 % (NVFP4) | Apache-2.0 | Hugging Face |
| Temple-Tiny-Dory2-4B `-Complete` (BF16) | ≈4B | no disponible | ARC 45,73 %, GSM8K 61,71 %, HumanEval+ 35,37 % | Apache-2.0 | Hugging Face (misma familia) |
| Temple-Tiny-Dory2-4B `-Neutrino` | no disponible | no disponible | ARC 26,62 %, GPQA 18,18 %, BFCL 2,50 % | Apache-2.0 | Hugging Face (misma familia) |

No se dispone de información suficiente para comparar con modelos de terceros de la misma categoría (4B densos) en los datos proporcionados.

## Limitaciones y advertencias
- Idiomas soportados no documentados; no se recomienda su uso en producción multilingüe sin validación previa.
- Riesgo de alucinación alto en dominios factuales: GPQA-Diamond 25,25 % y MATH-500 26,40 % indican razonamiento limitado, típico de un modelo de tamaño reducido.
- La cuantización NVFP4 degrada significativamente el rendimiento en tool calling (BFCL 72,50 % frente a 95,00 % en BF16) y en código (HumanEval+ cae de 35,37 % a 23,78 %); no usar en producción crítica sin validar.
- La variante Neutrino (SuperTern-v3.5) muestra caídas drásticas (ARC 26,62 %, BFCL 2,50 %), por lo que no es apta para tareas exigentes.
- La suite 16K Long-Horizon reporta 0/6 tanto en BF16 como en NVFP4: no se debe asumir capacidad fiable de contexto muy largo.
- Ficha generada con datos escasos: arquitectura, dataset de entrenamiento, contexto nominal y número de idiomas no están documentados en la información disponible.
- Al estar asociado a la familia "Runa OS" y "Temple Models", conviene verificar los términos del modelo original Dory2, ya que la licencia Apache-2.0 aquí puede aplicar solo al checkpoint cuantizado.
- Modelo recién publicado (29 de diciembre de 2026) sin descargas ni likes: sin validación de la comunidad.
- La cadena de cuantización reporta un ganancia de calidad en "WS-Loop" y "Engram-v2" en NLL/coherencia, pero no existe evidencia independiente en los datos proporcionados.

## Enlaces
- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Dory2-4B-NVFP4
- Repositorio de pesos NVFP4A16 (variante documentada): https://huggingface.co/LeonidasTGBU/Temple-Tiny-Dory2-4B-NVFP4/tree/main
- No se han detectado en la información disponible otros enlaces a papers, blogs, repositorios ni demos.

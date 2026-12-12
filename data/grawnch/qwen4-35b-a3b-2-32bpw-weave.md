# Grawnch/Qwen4-35B-A3B-2.32bpw-Weave

## Resumen

Qwen4-35B-A3B-2.32bpw-Weave es una cuantización vectorial (vector quantization) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Grawnch bajo el ecosistema de compresión "Weave" (WV-v6.6). El objetivo del artefacto es hacer que un modelo MoE de gran tamaño —56,82 mil millones de parámetros totales, incluyendo una tabla de embeddings por capa (PLE) de 20,5 mil millones y una torre de visión de 27 bloques— quepa íntegramente en una GPU de consumo con 12 GB de VRAM, manteniendo una fidelidad frente al modelo original superior a la de las cuantizaciones de referencia del mismo rango (Unsloth UD-IQ2_XXS).

La propuesta técnica combina cuantización vectorial de 4096 entradas (VQ4096/VQ8) con descomposición SVD de rango 8 para el bloque MoE enrutado, precisión SWZ8 para el núcleo denso y la torre de visión, y una tabla PLE de 20,5 mil millones de parámetros que se mantiene fuera de la VRAM (en RAM del host o en NVMe con acceso O_DIRECT). El resultado son 11,04 GiB de núcleo de texto y 11,90 GiB con visión y MTP, lo que permite ejecución 100 % residente en una GPU de 12 GB.

Es relevante ahora porque demuestra que un MoE multimodal de más de 56 mil millones de parámetros puede desplegarse en hardware de consumo con pérdida de calidad medible y acotada (KLD de 0,14742 frente a logits BF16 puros, frente a 0,16606 de Unsloth UD-IQ2_XXS), y porque incluye artefactos complementarios de decodificación especulativa (DFlash2 SWZ4) y MTP que aceleran la inferencia en ese mismo perfil de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Qwen4-35B-A3B: MoE enrutado + núcleo denso + torre de visión + MTP), cuantización vectorial Weave WV-v6.6 |
| Parámetros totales | 56,82 mil millones (incluye tabla PLE de 20,5 mil millones y torre de visión de 27 bloques) |
| Parámetros activos | 35B-A3B (3 mil millones activos según nomenclatura del modelo base; no confirmado explícitamente en la información disponible) |
| Longitud de contexto | Hasta 180k en la evaluación AIME reportada; 128k en las pruebas de rendimiento; máximo nativo no disponible |
| Tipos de cuantización | VQ4096/VQ8 + SVD-8 (MoE enrutado, 2,317 bpw), SWZ8 (núcleo denso, visión, embeddings), SWZ4 (drafter), Q4_0 y Q8_0 (tabla PLE) |
| Idiomas soportados | No disponible (la auditoría OOD cubre zh, ja, de, es, fr, pero no se declara lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards en disco, con ficheros PLE separados `ple_q4_0.safetensors` y `ple_q8_0.safetensors`) |

## Arquitectura y entrenamiento

El modelo subyacente Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora una tabla de embeddings por capa (Per-Layer Embedding, PLE) de 20,5 mil millones de parámetros, un núcleo denso con atención QSA y capas GDN (Gated DeltaNet, según la notación `4B38 GDN`), una torre de visión de 27 bloques y un módulo MTP (Multi-Token Prediction) de una capa. Sobre esta base, la cuantización Weave aplica cuantización vectorial con codebooks de 4096 entradas (VQ4096/VQ8) más una descomposición SVD de rango 8 al bloque MoE enrutado, logrando 2,317 bits por peso en esa sección.

El proceso de compresión no incluye entrenamiento adicional del modelo base: es una recompresión post-hoc de los pesos BF16 originales, evaluada contra logits de referencia BF16 puros (`Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits`) sobre 49.120 tokens puntuados en cuatro dominios retenidos (wt2_test, c4_val, math_heldout, code_heldout, con 0 solapamientos exactos de 12-gramas) y 32.744 tokens en seis dominios OOD (zh_prose, ja/de/es/fr, Rust, C++, TS/SQL/Go, JSON toolcall). La innovación destacable es la separación de residencia: la tabla PLE (10,73 GiB en Q4_0 o 20,27 GiB en Q8_0) se mantiene en RAM del host o en SSD con O_DIRECT y un anillo LRU de menos de 1 GiB, con un coste de throughput declarado del 1–3 % en TPS. El paquete incluye además un drafter DFlash2 en SWZ4 (`b_draft=8`) para decodificación especulativa y el MTP oficial de una capa del 7 de diciembre.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de razonamiento extendido (`reasoning_effort="xhigh"` documentado en la evaluación AIME).
- Razonamiento matemático de competición: 27/30 en AIME 2025 con el tier de 2,32 bpw y configuración xhigh, 180k de contexto y batching B=30.
- Generación de código en múltiples lenguajes (Rust, C++, TypeScript, SQL, Go) auditada mediante KLD frente a BF16 en dominios OOD.
- Tool calling y salida JSON estructurada: dominio `json_toolcall` evaluado explícitamente en la auditoría OOD.
- Capacidades multimodales de visión: torre de visión de 27 bloques en SWZ8 (8,5 bpw, coseno 0,9997) con smoke test de VQA superado (100 tokens visuales, logits finitos, salida coherente).
- Multilingüismo: auditoría de fidelidad en chino, japonés, alemán, español y francés (no se declara lista oficial de idiomas).
- Decodificación especulativa integrada mediante drafter DFlash2 SWZ4 y MTP de una capa.
- Ejecución con PLE fuera de VRAM (host UVA o NVMe), lo que permite el perfil de 12 GB.

## Casos de uso

- Asistente de razonamiento matemático en estación de trabajo con GPU de 12 GB: el modelo resuelve problemas de competición (AIME) con modo xhigh y contexto de hasta 180k, adecuado para investigación educativa o generación de soluciones paso a paso en local.
- Copiloto de código en entornos con VRAM limitada: la fidelidad medida en Rust, C++, TypeScript, SQL y Go (KLD OOD de 0,15 en Rust, 0,09 en C++, 0,06 en TS/SQL) permite autocompletado y generación de funciones en un portátil con RTX 4070/4080 sin depender de la nube.
- Agentes con tool calling y JSON estructurado: el dominio `json_toolcall` auditado y el soporte de MTP/drafter permiten construir pipelines de agentes multi-paso con salidas parseables en producción.
- Análisis de documentos con imagen (VQA): la torre de visión en SWZ8 con coseno 0,9997 frente a BF16 permite extracción de datos de capturas, formularios o gráficos en local, con la salvedad de que la visión añade 0,56 GiB y requiere activar el módulo.
- Atención al cliente automatizada multilingüe: la auditoría en zh, ja, de, es y fr respalda conversaciones multi-turno con contexto largo, aunque la calidad en español no está cuantificada de forma aislada.
- Servicio de inferencia autoalojado con `wv-serve`: el runtime documentado (wv_runtime v1.5.12, KV cache paginada q8, batching continuo B=30) permite desplegar el modelo en una única GPU de 12 GB con throughput declarado de 537,6 tok/s en la evaluación de 3,95 bpw.
- Reproducción de investigación en cuantización: los artefactos de logits de referencia BF16 y los scripts de evaluación permiten validar metodologías de compresión vectorial sobre MoE multimodales.

## Benchmarks y rendimiento

Evaluación ciega en 4 dominios (49.120 tokens puntuados, KLD frente a BF16 puro):

| Modelo / tier | VRAM | KLD ↓ | Top-1 ↑ | wt2_test | c4_val | math | code |
|---|---:|---:|---:|---:|---:|---:|---:|
| Strata Compact (Q8_0) | 11,88 GiB | 0,32955 | 80,14 % | 0,4787 | 0,2722 | 0,2472 | 0,2281 |
| EXL3 2.17bpw | 10,68 GiB | 0,21803 | 82,65 % | 0,2836 | 0,1979 | 0,1868 | 0,1582 |
| ISTA IQ2_S (Q8_0) | 13,31 GiB | 0,19549 | 84,38 % | 0,2389 | 0,1677 | 0,1617 | 0,1980 |
| Unsloth UD-IQ2_XXS (Q8_0) | 11,90 GiB | 0,16606 | 85,02 % | 0,2206 | 0,1533 | 0,1328 | 0,1158 |
| **Weave 2.32bpw (Q4_0)** | **11,90 GiB** | **0,14894** | **86,39 %** | **0,1942** | **0,1329** | **0,1301** | **0,1094** |
| **Weave 2.32bpw (Q8_0)** | **11,90 GiB** | **0,14742** | **86,49 %** | **0,1928** | **0,1323** | **0,1280** | **0,1061** |

Auditoría OOD multilingüe y de código (32.744 tokens):

| Modelo / tier | OOD KLD ↓ | Top-1 ↑ | zh | ja/de/es/fr | Rust | C++ | TS/SQL | JSON |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Weave 3.95bpw (Q8_0) | 0,06917 | 91,19 % | 0,1200 | 0,0714 | 0,0508 | 0,0289 | 0,0154 | 0,0753 |
| Weave 2.87bpw (Q8_0) | 0,17400 | 86,46 % | 0,3419 | 0,1812 | 0,1175 | 0,0739 | 0,0415 | 0,1128 |
| **Weave 2.32bpw (Q4_0)** | **0,23252** | **84,03 %** | **0,4148** | **0,2953** | **0,1516** | **0,0931** | **0,0612** | **0,1339** |

AIME 2025 (MathArena, 30 problemas, xhigh, B=30, 180k):

| Modelo / tier | Score | Precisión | AIME I | AIME II | Tok med/máx | Tiempo | tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Weave 3.95bpw (128k) | 29/30 | 96,67 % | 14/15 | 15/15 | 13.246 / 130.048 | 12m 19s | 537,6 |
| Weave 2.87bpw (128k) | no disponible (dato truncado en la información) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Weave 2.32bpw (xhigh) | 27/30 | 90,00 % | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM: 11,04 GiB para el núcleo de texto; 11,90 GiB con visión y MTP. El objetivo de diseño es una GPU de 12 GB.
- GPUs compatibles: cualquier GPU con 12 GB o más de VRAM. La etiqueta `sm120` sugiere soporte para arquitecturas Blackwell (RTX 50xx / B100), aunque no se detalla la lista completa de GPUs validadas.
- GPU de consumo: sí cabe en RTX 4070, RTX 4070 Ti, RTX 4080, RTX 5070 y superiores con 12 GB. No cabe en GPUs de 8 GB ni en 11 GB justos sin recortar módulos.
- Memoria del host: 16–32 GB de RAM para PLE en Q4_0; 32 GB o más con NVMe rápido para PLE en Q8_0. Alternativa: PLE en SSD con O_DIRECT y anillo LRU de menos de 1 GiB (coste declarado del 1–3 % en TPS).
- Despliegue: runtime propietario `wv-serve` (wv_runtime v1.5.12) documentado por el autor. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato safetensors con codebooks vectoriales es específico de Weave, por lo que la portabilidad a otros motores no está disponible.
- Throughput declarado: 537,6 tok/s en la evaluación AIME con el tier de 3,95 bpw y B=30; para el tier de 2,32 bpw no se publica cifra de tok/s en la información disponible.
- Latencia: no disponible de forma desagregada (solo tiempo total de pared en AIME).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD (4 dominios) | VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Weave 2.32bpw (este)** | 56,82B totales (MoE) | hasta 180k en evaluación | 0,14742 (Q8_0) | 11,90 GiB | Apache 2.0 | Hugging Face |
| Unsloth UD-IQ2_XXS | mismo modelo base | no disponible | 0,16606 | 11,90 GiB | Apache 2.0 (heredada) | Hugging Face |
| ISTA IQ2_S | mismo modelo base | no disponible | 0,19549 | 13,31 GiB | Apache 2.0 (heredada) | Hugging Face |
| EXL3 2.17bpw | mismo modelo base | no disponible | 0,21803 | 10,68 GiB | Apache 2.0 (heredada) | Hugging Face |

La comparativa se limita a otras cuantizaciones del mismo Qwen4-35B-A3B, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada. Frente a la mejor alternativa del mismo perfil de VRAM (Unsloth UD-IQ2_XXS en Q8_0), Weave reduce el KLD un 11,23 % y mejora el Top-1 un 1,47 puntos porcentuales.

## Limitaciones y advertencias

- El artefacto es una cuantización agresiva a 2,32 bpw: la pérdida de fidelidad es medible (KLD de 0,14742 frente a BF16) y se concentra en dominios OOD como chino (KLD 0,4148 en el tier de 2,32 bpw), donde la degradación es notablemente mayor que en código o JSON.
- El runtime `wv-serve` es específico del autor y no se documenta compatibilidad con motores estándar (vLLM, llama.cpp, TGI), lo que limita la portabilidad y aumenta el riesgo de dependencia de un único mantenedor.
- La tabla PLE de 20,5 mil millones de parámetros debe residir en RAM o NVMe; en máquinas con poca RAM o almacenamiento lento el throughput puede degradarse más allá del 1–3 % declarado.
- No se declara lista oficial de idiomas soportados; la cobertura multilingüe se infiere de la auditoría OOD, no de una validación funcional.
- El modelo base Qwen4-35B-A3B y esta cuantización heredan los sesgos del corpus de entrenamiento original, no auditados en la información disponible.
- Riesgo de alucinación inherente al modelo base y potencialmente amplificado por la cuantización en dominios de baja fidelidad (prosa en chino, matemáticas fuera de distribución).
- El repositorio tiene 127 descargas y 1 like en el momento de la consulta, con fecha de creación del 8 de diciembre de 2026: es un artefacto reciente y con poca validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegar en producción.
- Los benchmarks de AIME se han ejecutado con el runtime y la configuración del autor; la reproducibilidad con otras herramientas no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.32bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Logits de referencia BF16: https://huggingface.co/Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits
- Logs de evaluación AIME: `benchmarks/aime25_qwen4_v66_12gb_xhigh_b30_180k_v1512.json` y `benchmarks/aime25_qwen4_v66_12gb_xhigh_b30_v1512.json` (incluidos en el repositorio)
- Gráfica de calidad y velocidad: `benchmarks/qwen4_card1_quality_all_competitors.png` (incluida en el repositorio)
- Paper, blog o repositorio del método Weave: no disponible en la información proporcionada
- Demo o espacio interactivo: no disponible

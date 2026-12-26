# jdziat/DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF

## Resumen

El repositorio `jdziat/DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF` contiene conversiones cuantizadas en formato GGUF de baja precisión del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un MoE de aproximadamente 762.720.031.570 parámetros (sin podar, con 384 expertos), memoria Engram y cabezas de predicción multi-token DSpark alineadas. El autor, jdziat, distribuye cinco variantes con cuantizaciones híbridas QTIP 2-bit, FLUTE 4-bit, PolarQuant 4-bit (PQ4_1) y MXFP4, junto con bloques Engram en Q4_K o Q2_K, orientadas a servidores de varios GPU y clústeres de memoria unificada de tres nodos.

El problema que resuelven estas builds es hacer viable un modelo de más de 380 GiB en hardware de escritorio o servidores modestos: la variante `QTIP2-Engram-Q4_K` ocupa 282,91 GiB y se reparte en 94,3 GiB por nodo sobre tres máquinas Strix Halo de 128 GB, manteniendo el 82,29% de LiveCodeBench v6. La variante insigne `MXFP4-Engram-Q4_K` alcanza 387,97 GiB y el 89,71% en el mismo benchmark.

Es relevante ahora porque demuestra una vía práctica para servir un MoE de frontera con paradigma de memoria Engram y MTP sin podar expertos, aunque con una dependencia fuerte: requiere el runtime Newt, ya que el `llama.cpp` upstream y Ollama no soportan la arquitectura `deepseek4`, Engram, DSpark MTP ni el tensor parallelism distribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (384 expertos) con memoria Engram y MTP DSpark embebido |
| Parametros totales | 762.720.031.570 (~762,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 65.536 tokens (ejemplo de arranque con `-c 65536`); contexto nativo del base no disponible |
| Tipos de cuantizacion | QTIP 2-bit (Healed), FLUTE 4-bit, PolarQuant 4-bit (PQ4_1), MXFP4 nativo; Engram en Q4_K o Q2_K |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF dividido en shards (7-10 por variante) |

Variantes publicadas:

| Subdirectorio | Formato | Shards | Tamaño total | Hardware objetivo |
|---|---|---:|---:|---|
| `QTIP2-Engram-Q4_K/` | QTIP 2-bit + Engram Q4_K | 7 | 282,91 GiB | 3x 128 GB Strix Halo (94,3 GiB/nodo) o 4x 96 GB |
| `QTIP2-Engram-Q2_K/` | QTIP 2-bit + Engram Q2_K | 7 | 240,00 GiB | 3x 128 GB Strix Halo (80,0 GiB/nodo, max KV) |
| `FLUTE4-Engram-Q2_K/` | FLUTE 4-bit + Engram Q2_K | 9 | 345,05 GiB | 4x 96 GB GPU o host de 512 GB |
| `AllPQ4_1-Engram-Q4_K/` | PolarQuant 4-bit + Engram Q4_K | 9 | 375,44 GiB | 4x 128 GB unificada o host de 512 GB |
| `MXFP4-Engram-Q4_K/` | MXFP4 nativo + Engram Q4_K | 10 | 387,97 GiB | 4x 96 GB+ o servidor de 512 GB+ (insignia) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 384 expertos sin podar, con un mecanismo de memoria denominado Engram y cabezas de multi-token prediction DSpark que se incluyen alineadas tras el post-entrenamiento en cada archivo GGUF. El nombre de los shards de QTIP2 incluye la etiqueta `RLVR`, lo que sugiere un post-entrenamiento con refuerzo verificable, aunque la model card no detalla el pipeline completo. Los tags indican cuantizacion dedicada para los expertos ("super-experts") y una capa Engram separada (Q4_K o Q2_K).

Las cuantizaciones empleadas son QTIP 2-bit (referida como "Healed"), FLUTE 4-bit, PolarQuant 4-bit (PQ4_1 y AllPQ4_1) y MXFP4 nativo de 4 bits. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni el detalle de RLHF/DPO; únicamente indica el resultado del post-entrenamiento y del ajuste RLVR mencionado en los nombres de archivo. El contexto de ejemplo soportado por el runtime es de 65.536 tokens.

## Capacidades

- Generación de texto y código con rendimiento destacado en benchmarks de programación (LiveCodeBench v6, HumanEval, HumanEval+, MBPP, MBPP+).
- Modo de razonamiento con control de ramificación de pensamiento: el runtime expone `--think-branch-penalty 0.35` para penalizar las ramas de pensamiento excesivas. La model card menciona etiquetas think en los prompts.
- Predicción multi-token (MTP) DSpark embebida en cada variante, alineada tras el post-entrenamiento.
- Memoria Engram como capa separada, cuantizable de forma independiente (Q4_K o Q2_K).
- Multilingüe limitado a inglés y chino (tags `en`, `zh`).
- Compatibilidad con endpoints conversacionales (`endpoints_compatible`, `conversational`).
- Tensor Parallelism distribuido multi-nodo a través de Newt sobre USB4 o Ethernet.
- No se documenta soporte de tool calling, function calling, agentes o visión en la model card.

## Casos de uso

- Asistente de programación en estación de trabajo multi-GPU: con la variante `QTIP2-Engram-Q4_K` repartida en tres nodos Strix Halo se obtiene un 82,3% en LiveCodeBench v6 y 93,9% en HumanEval, adecuado para tareas de autocompletado y generación de código en IDE con latencia de servidor local.
- Servidor interno de generación de código para revisión de parches: usar `MXFP4-Engram-Q4_K` en un servidor con 4x 96 GB o 512 GB de RAM para alcanzar el 89,7% en LiveCodeBench v6, cubriendo casos de algoritmos difíciles que la versión 2-bit resuelve peor (68,75% frente a 82,5% en LCB Hard).
- Despliegue de larga conversación: el ejemplo de arranque usa `-c 65536` para conversaciones multi-turno con contexto largo, útil en atención al cliente técnico o soporte interno en inglés y chino.
- Clúster de bajo consumo en escritorio para prototipado: usar `QTIP2-Engram-Q2_K` (240 GiB, 80 GiB por nodo) para dejar 48 GiB por nodo libres para caché KV en cargas de contexto máximo.
- Servicio de inferencia en producción con réplicas DP: la model card verifica 165,7 tokens por segundo agregados con dos réplicas DP en QTIP2-Healed, útil para servir cargas concurrentes moderadas con un throughput predecible.
- Evaluación de cuantizaciones para investigación: comparar la retención de LCB frente a MXFP4 permite a investigadores medir el impacto de QTIP 2-bit, FLUTE 4-bit o PolarQuant 4-bit en un modelo MoE grande con expertos intactos.
- Benchmark reproducible de MTP DSpark: las cabezas MTP embebidas permiten validar ganancias de decodificación especulativa dentro de un servidor llama-server local.

## Benchmarks y rendimiento

Datos de la model card para las builds destacadas:

| Benchmark | MXFP4-Engram-Q4_K (387,97 GiB) | QTIP2-Engram-Q4_K (282,91 GiB) | Retención QTIP2 |
|---|---:|---:|---:|
| LiveCodeBench v6 | 89,71% (157/175) | 82,29% | 91,7% |
| LCB v6 Easy | 100,0% | 100,0% | 100% |
| LCB v6 Medium | 92,31% | 88,46% | 95,8% |
| LCB v6 Hard | 82,50% | 68,75% | 83,3% (diferencia -13,7 pp) |
| HumanEval | 95,10% | 93,90% | — |
| HumanEval+ | 90,90% | 88,41% | — |
| MBPP | 92,10% | no disponible | — |
| MBPP+ | 78,60% | no disponible | — |

Throughput verificado por la model card: 77,3 tokens/s en 4x RTX PRO 6000 Blackwell con MXFP4 y 165,7 tokens/s agregados con dos réplicas DP en QTIP2-Healed. No se han publicado datos de MMLU, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM/RAM por variante: 240,00 GiB (QTIP2-Q2_K), 282,91 GiB (QTIP2-Q4_K), 345,05 GiB (FLUTE4), 375,44 GiB (AllPQ4_1) y 387,97 GiB (MXFP4).
- Configuraciones soportadas: 3 nodos Strix Halo de 128 GB de memoria unificada con 94,3 GiB/nodo (QTIP2-Q4_K) o 80 GiB/nodo (QTIP2-Q2_K), dejando 34-48 GiB libres por nodo para caché KV; o servidores con 4x 96 GB GPU / 512 GB de host para las variantes de 4 bits y MXFP4.
- No cabe en GPU de consumo individuales: ni siquiera en 4x RTX 4090 (96 GB agregados) hay margen para las variantes mínimas de 240 GiB; el mínimo práctico es un servidor multinodo o un host con al menos 384-512 GB combinados.
- GPUs verificadas: 4x RTX PRO 6000 Blackwell (MXFP4, 77,3 tok/s).
- Opciones de despliegue: runtime Newt imprescindible (`newt check`, `llama-server` de Newt). `llama.cpp` upstream y Ollama no soportan la arquitectura `deepseek4`, Engram, DSpark MTP ni QTIP 2-bit o FLUTE 4-bit.
- Throughput: 77,3 tok/s en 4x RTX PRO 6000 Blackwell; 165,7 tok/s agregados con dos réplicas DP en QTIP2-Healed.
- Espacio en disco: 240-388 GiB por variante repartidos en 7-10 shards, con dos bloques monóli­ticos de Engram Q4_K de 55,3 GB cada uno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LCB v6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base, `deepseek-ai`) | ~762,7 mil M (NoE 384 expertos) | no disponible | no disponible | MIT | Hugging Face |
| `MXFP4-Engram-Q4_K` (esta build) | ~762,7 mil M | hasta 65.536 (ejemplo) | 89,71% | MIT | GGUF vía Newt |
| `QTIP2-Engram-Q4_K` (esta build) | ~762,7 mil M | hasta 65.536 (ejemplo) | 82,29% | MIT | GGUF vía Newt |
| Alternativas comparables de misma talla o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmark del modelo base en la información proporcionada, por lo que la comparación con otras familias (Llama, Qwen, DeepSeek anteriores) no está soportada con datos.

## Limitaciones y advertencias

- Dependencia exclusiva de Newt: las builds no cargan en `llama.cpp` upstream ni en Ollama; la producción debe integrar el runtime Newt y su versionado específico.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- La variante QTIP 2-bit pierde 13,7 puntos porcentuales en LiveCodeBench Hard (68,75% frente a 82,5%); no es adecuada para tareas algorítmicas exigentes cuando se puede asumir el coste de MXFP4 o FLUTE 4-bit.
- Descargas muy pesadas (240-388 GiB, 7-10 shards) con bloques monóli­ticos de Engram de 55,3 GB por encima del límite de 45 GB de muchos almacenamientos temporales.
- No se documentan datos de entrenamiento, sesgos ni alucinación; al tratarse de un MoE de frontera cuantizado, la cuantizacion agresiva puede amplificar errores en dominios raros, aunque la model card afirma que los 384 expertos se conservan intactos.
- Licencia MIT heredada del modelo base; se recomienda revisar la licencia y los términos del base en `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- La memoria Engram se cuantiza por separado (Q4_K o Q2_K) y es la principal responsable del espacio libre restante para la caché KV; con Q2_K hay más margen de contexto pero menor calidad.
- No hay evidencia en la model card de soporte de tool calling, function calling ni agentes, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/jdziat/DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Releases de Newt: https://github.com/jdziat/newt/releases

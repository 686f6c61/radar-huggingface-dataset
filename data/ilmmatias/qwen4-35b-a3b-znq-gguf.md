# ilmmatias/Qwen4-35B-A3B-ZNQ-GGUF

## Resumen

Qwen4-35B-A3B-ZNQ-GGUF es una familia de cuantizaciones dinámicas en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario ilmmatias. El modelo base es Qwen/Qwen4-35B-A3B, un MoE híbrido de 40 capas que combina Gated Delta Net con atención completa y 256 expertos enrutados, con unos 35.037 millones de parámetros totales en BF16 nativo.

El repositorio ofrece once niveles de cuantización ZNQ (de ZNQ7_L, prácticamente sin pérdida, hasta ZNQ2_L, por debajo de 15 GB), junto con un shard separado de Per-Layer Embeddings (PLE) y una cabecera MTP, un proyector de visión y una matriz de importancia de rango 32. El objetivo es que modelos MoE grandes de este tipo puedan ejecutarse en GPUs de consumo manteniendo la fidelidad de la distribución del modelo original, medida en KLD y acuerdo top-1 frente a logits de referencia BF16.

Su relevancia práctica radica en el despliegue offline: las cuantizaciones se evalúan con métricas de divergencia frente al BF16 y permiten reducir la huella de 65,32 GiB (BF16 del modelo principal) a 13,92 GiB en ZNQ2_L, con una pérdida de acuerdo top-1 de en torno a diez puntos en el nivel más agresivo y menos de cuatro puntos en ZNQ7_L. El repositorio ocupa 621 GB porque incluye todos los niveles más los artefactos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Gated Delta Net + atencion completa (40 capas, 256 expertos enrutados) |
| Parametros totales | 35.037.607.040 |
| Parametros activos | aproximadamente A3B (unos 3.000 millones activos, segun la nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ZNQ7_L, ZNQ6_L, ZNQ5_L, ZNQ5_M, ZNQ4_L, ZNQ4_M, ZNQ3_L, ZNQ3_M, ZNQ2_L; PLE en ZNQ7_S; cabecera MTP en ZNQ6_M/ZNQ4_S/ZNQ5_S/F32; proyector de vision en ZNQ6_M/BF16/F32 |
| Idiomas soportados | no disponibles en los metadatos del modelo |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas que alterna Gated Delta Net y atención completa, con 256 expertos enrutados en BF16 nativo. Incluye Per-Layer Embeddings (PLE) separables, una cabecera MTP (multi-token prediction) para decodificación especulativa y un proyector de visión (mmproj) para entradas multimodales.

Las cuantizaciones ZNQ de este repositorio se generan con una matriz de importancia de covarianza de rango 32, calculada sobre 662 fragmentos de 8.192 tokens del fichero `imatrix-5M-chatml.txt`. La fidelidad se mide contra logits de referencia BF16 precalculados (`.kld`) sobre `eval-500K-chatml.txt`, con complejidad media de referencia de 3,580351 ± 0,015740. El shard PLE se separa en un GGUF propio (`ple-ZNQ7_S`, 16,69 GiB) para poder mantenerlo fuera de RAM/VRAM vía mmap y añade solo +0,00021 de KLD frente a `ple-BF16`. Todos los pesos del modelo están en BF16 nativo antes de la cuantización.

## Capacidades

- Generación de texto conversacional en formato ChatML (el corpus de calibración y evaluación es chatml).
- Razonamiento y matemáticas compatibles con el modelo base Qwen4-35B-A3B.
- Soporte de visión mediante el proyector `mmproj` incluido (0,53 GiB en ZNQ6_M).
- Decodificación especulativa mediante la cabecera MTP proporcionada.
- Compatibilidad con `llama.cpp` y endpoints de inferencia (tag `endpoints_compatible`).
- Capacidades de idioma no detalladas en la información disponible.
- Tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: los niveles ZNQ4_M (19,36 GiB) y ZNQ3_L (17,17 GiB) permiten ejecutar un MoE de 35B en tarjetas de 24 GB o 20 GB con pérdida de fidelidad controlada (0,0268 y 0,03994 de KLD respectivamente).
- Inferencia en servidor con presupuesto de VRAM ajustado: en un servidor con 32 GB de VRAM, ZNQ7_L (32,73 GiB) ofrece prácticamente pérdida cero (0,01034 KLD, 96,65% de acuerdo top-1) frente al BF16.
- Evaluación de calidad de cuantizaciones: el repositorio incluye el corpus `eval-500K-chatml.txt`, la matriz de importancia y los logits BF16 de referencia, lo que permite reproducir comparativas propias.
- Generación de código y asistencia con herramientas en local: al ser MoE con unos 3B activos, el coste por token es menor que el de un denso de 35B, lo que facilita la integración en herramientas CLI y pipelines de CI/CD en máquinas sin GPUs de centro de datos.
- Análisis de documentos con imagen: el proyector de visión en ZNQ6_M (0,53 GiB) permite ejecutar tareas de comprensión visual junto al modelo de lenguaje en el mismo despliegue.
- Decodificación especulativa en producción: la cabecera MTP de 0,99 GiB (ZNQ6_M) reduce la latencia en generación cuando el backend `llama.cpp` soporta MTP y ZNQ.
- Experimentación con cuantizaciones agresivas: ZNQ2_L (13,92 GiB) permite probar el modelo en GPUs de 16 GB, con un compromiso de calidad de 89,82% de acuerdo top-1, útil para prototipado o tareas de baja fidelidad.

## Benchmarks y rendimiento

Evaluados con `llama-perplexity --kl-divergence` sobre `eval-500K-chatml.txt` frente a BF16 + `ple-BF16` (PPL base 3,580351 ± 0,015740):

| Cuantizacion | Tamano principal (GiB) | PPL media | ΔPPL (%) | KLD media | Acuerdo top-1 |
|---|---|---|---|---|---|
| BF16 + ple-BF16 (referencia) | 65,32 | 3,5804 | 0,000% | 0,00000 | 100,00% |
| ZNQ7_L | 32,73 | 3,5834 | +0,085% | 0,01034 | 96,65% |
| ZNQ6_L | 28,48 | 3,5849 | +0,126% | 0,01113 | 96,50% |
| ZNQ5_L | 25,08 | 3,5860 | +0,157% | 0,01339 | 96,12% |
| ZNQ5_M | 23,20 | 3,5852 | +0,135% | 0,01597 | 95,76% |
| ZNQ4_L | 20,96 | 3,5879 | +0,212% | 0,02040 | 95,23% |
| ZNQ4_M | 19,36 | 3,5870 | +0,186% | 0,02680 | 94,53% |
| ZNQ3_L | 17,17 | 3,5899 | +0,268% | 0,03994 | 93,36% |
| ZNQ3_M | 15,48 | 3,5930 | +0,354% | 0,06276 | 91,67% |
| ZNQ2_L | 13,92 | 3,6185 | +1,066% | 0,09286 | 89,82% |

Comparativa frente a otras cuantizaciones del mismo modelo base (mismos corpus y logits de referencia, con su shard PLE incluido):

| Cuantizacion alternativa | Tamano principal (GiB) | PPL media | ΔPPL (%) | KLD media | Acuerdo top-1 |
|---|---|---|---|---|---|
| AtomicChat AD-Q6-Quality | 33,51 | 3,6236 | +1,209% | 0,03847 | 93,19% |
| AtomicChat AD-Q5-Quality | 29,15 | 3,6137 | +0,933% | 0,03156 | 93,59% |
| Unsloth UD-Q5_K_XL | 25,93 | 3,5849 | +0,128% | 0,01608 | 95,81% |
| Unsloth UD-Q4_K_XL | 23,02 | 3,5881 | +0,215% | 0,02186 | 95,03% |
| Unsloth UD-Q3_K_XL | 18,03 | 3,5073 | -2,040% | 0,03323 | 93,80% |
| AtomicChat AD-IQ2-Quality-v3 | 16,36 | 4,0381 | +12,786% | 0,26254 | 83,08% |
| Unsloth UD-Q2_K_XL | 15,05 | 3,8898 | +8,642% | 0,24773 | 83,96% |
| Unsloth UD-IQ2_M | 14,06 | 3,8447 | +7,383% | 0,23205 | 84,56% |
| AtomicChat AD-IQ1-Quality-v5 | 13,60 | 4,1111 | +14,824% | 0,28112 | 83,16% |

Rendimiento (throughput): la model card incluye una sección con `llama-bench` sobre RX 6750 XT de 12 GB, Ryzen 9 9950X y 64 GiB de DDR5 con parámetros `-t 16 -fa on -ngl 99 -ctk f16 -ctv f16`, pero los valores numéricos no están presentes en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para el modelo principal (sin PLE): entre 13,92 GiB (ZNQ2_L) y 32,73 GiB (ZNQ7_L); BF16 completo 65,32 GiB.
- Shard PLE adicional: 16,69 GiB en `ple-ZNQ7_S`, pensado para cargarse vía mmap y quedar fuera de VRAM si hay RAM suficiente.
- Cabecera MTP opcional: 0,99 GiB. Proyector de visión: 0,53 GiB.
- GPU recomendadas: A100/H100 para BF16 y cargas concurrentes; RTX 4090 (24 GB) apta para ZNQ4_M (19,36 GiB) o ZNQ4_L (20,96 GiB) si se externaliza el PLE; GPUs de 32 GB (RTX 5090, A6000) pueden alojar ZNQ7_L.
- Cabe en consumer GPU: sí, con el shard PLE fuera de VRAM. En RTX 4090/5090 para ZNQ4 y superiores; en GPUs de 16 GB solo ZNQ2_L (13,92 GiB) para el modelo principal.
- Despliegue: requiere una build de `llama.cpp` con soporte ZNQ (repositorio ilmmatias/llama.cpp). Ollama, vLLM y TGI no están confirmados para formato ZNQ en la información disponible. Carga con `--shard Qwen4-35B-A3B-ple-ZNQ7_S.gguf`.
- Throughput: la model card contiene una sección de `llama-bench` en RX 6750 XT (12 GB) con `-ngl 99`, pero los números finales no aparecen en los datos proporcionados; no disponibles.

## Comparativa con modelos similares

| Modelo / cuantizacion | Tamano principal (GiB) | KLD media | Acuerdo top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ZNQ7_L | 32,73 | 0,01034 | 96,65% | apache-2.0 | Hub HF |
| Qwen4-35B-A3B-ZNQ5_L | 25,08 | 0,01339 | 96,12% | apache-2.0 | Hub HF |
| Qwen4-35B-A3B-ZNQ4_L | 20,96 | 0,02040 | 95,23% | apache-2.0 | Hub HF |
| AtomicChat AD-Q6-Quality | 33,51 | 0,03847 | 93,19% | no disponible | Hub HF |
| Unsloth UD-Q5_K_XL | 25,93 | 0,01608 | 95,81% | no disponible | Hub HF |
| Unsloth UD-Q4_K_XL | 23,02 | 0,02186 | 95,03% | no disponible | Hub HF |
| Unsloth UD-Q2_K_XL | 15,05 | 0,24773 | 83,96% | no disponible | Hub HF |

Todas las cuantizaciones comparadas proceden del mismo modelo base Qwen4-35B-A3B; no se dispone de comparación con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Requiere una build de `llama.cpp` modificada con soporte ZNQ; no funciona con las builds estándar de `llama.cpp`, Ollama ni vLLM sin conversión.
- El shard PLE debe cargarse explícitamente con `--shard`; sin él, el modelo no функционирует correctamente o queda incompleto.
- Los niveles ZNQ2_L y ZNQ3_M presentan degradación medible: 89,82% y 91,67% de acuerdo top-1 frente a BF16, respectivamente.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Idiomas soportados no documentados en el repositorio; la evaluación se ha hecho sobre corpus en formato ChatML, predominantemente inglés.
- Longitud de contexto máxima no documentada.
- Licencia apache-2.0, compatible con uso comercial siempre que se conserven los avisos de atribución y licencia.
- El repositorio ocupa 621 GB por incluir todos los niveles de cuantización más corpora e imatrix; no es necesario descargarlo entero para usar un único nivel.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilmmatias/Qwen4-35B-A3B-ZNQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de llama.cpp con soporte ZNQ: https://github.com/ilmmatias/llama.cpp

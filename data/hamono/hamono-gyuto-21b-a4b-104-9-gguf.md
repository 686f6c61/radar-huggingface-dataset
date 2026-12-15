# hamono/Hamono-Gyuto-21B-A4B-104-9-GGUF

## Resumen

Hamono Gyuto 21B-A4B (104/9) es un modelo derivado de `google/gemma-4-26B-A4B-it` publicado por el autor independiente "hamono" bajo licencia Apache 2.0. Se trata de una versión podada (pruned) y destilada del MoE de Gemma 4, orientada a despliegue local en GPUs de 16 GB y a entornos de tipo homelab con uso intensivo de herramientas (tool calling, terminal, SSH) bajo el ecosistema que el autor denomina "OpenClaw".

La construcción combina poda de expertos con criterio REAP sobre 30 capas MoE (de 128 a 104 expertos por capa, de ~26B a ~20.9B parámetros totales), ampliación del routing activo de `top_k=8` a `top_k=9` con compensación de varianza, LoRA selectivo en capas de atención global de Gemma 4 y destilación entre familias de modelos (menciona como profesores a Inkling-2-Mini, Qwen4-35B-A3B, Qwen3.6-35B-A3B y Gemma 4 26B-A4B). El resultado es un modelo de ~4.0B parámetros activos con cuantizaciones GGUF desde 4.42 bpw hasta BF16, y un codificador de visión SigLIP separado como sidecar opcional (`--mmproj`).

Su relevancia práctica es la eficiencia: la variante Q4_K_M ocupa 12.99 GiB en disco y, según el autor, consume 14.33 GiB de VRAM con contexto de 16K, dejando margen en una GPU de 16 GB. Es un ejemplo de ajuste fino y poda agresivos sobre un MoE moderno para reducir requisitos de memoria sin renunciar a routing disperso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de Gemma 4 (30 capas, 5 capas de atención global y 25 de ventana deslizante de 1024; expertos podados de 128 a 104 por capa) |
| Parametros totales | 20.948.991.566 (~20.9B) |
| Parametros activos | ~4.0B (top_k=9 tras la poda) |
| Longitud de contexto | No disponible de forma explícita en la model card; los benchmarks se ejecutan con KV de 16K (`q8_0`) |
| Tipos de cuantizacion | BF16 (16.00 bpw), Q5_K_M (6.06 bpw), Q4_K_M (5.32 bpw), Mixed (5.16 bpw), IQ4_XS (4.42 bpw); `imatrix` Q8_0 para calibración |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en safetensors (`adapters/gyuto_104_9_lora.safetensors`, 21.6 MiB, 240 tensores) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un MoE de 30 capas donde solo 5 capas (L5, L11, L17, L23 y L29) llevan atención global completa con KV compartido de tamaño reducido, y las 25 restantes usan atención de ventana deslizante de 1024 tokens. Sobre esa base, el autor aplica poda REAP capa por capa: puntúa los 128 expertos fusionados con trazas de uso tipo OpenClaw/homelab (`gyuto_openclaw_reap.json`), elimina 24 expertos por capa y amplía el routing activo de `top_k=8` a `top_k=9` con reescalado por `√(9/8)` en `per_expert_scale` para compensar la varianza.

El ajuste fino combina LoRA BF16 (`r=16`, `alpha=32`, 240 tensores) inyectado en las capas de atención global tempranas (L5 y L11) y en los bloques densos compartidos de L12–L29, dejando congeladas L0–4 y L6–10. El entrenamiento reportado incluye SFT y ORPO sobre un conjunto propio (`gyuto_mix`: 1.207 ejemplos SFT y 545 ORPO) que el autor describe como destilación entre familias desde Inkling-2-Mini (sin los tokens de razonamiento), Qwen4-35B-A3B, Qwen3.6-35B-A3B y Gemma 4 26B-A4B. Las cuantizaciones usan `imatrix` Q8_0 y una variante "Mixed" que protege L0–2, las cinco capas de atención global y los FFN compartidos siempre activos en Q6_K, los expertos de política tardía (L23–29) en Q5_K y los expertos de ventana deslizante intermedios en Q4_K.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat alineada con Gemma 4.
- Razonamiento orientado a contradicciones: el autor reporta 24/24 en "contradiction tickets" con el modo de razonamiento desactivado (`--reasoning off`).
- Tool calling y uso de funciones, con disciplina de aprobación/pausa/cancelación destilada de Qwen4-35B-A3B (el autor reporta 9/9 en "deba" y 4,4/6 en "actions").
- Soporte de agentes y razonamiento multi-paso en escenarios de terminal, SSH y operaciones de sistema.
- Visión opcional mediante sidecar `mmproj` (codificador SigLIP de Gemma 4) para capturas de pantalla y terminal; el núcleo de lenguaje no incluye la torre de visión.
- Capacidades multilingües limitadas al inglés según los metadatos del Hub.
- Modo de razonamiento desactivable para reducir latencia (el autor reporta 103 t/s en A100 con `--reasoning off`).

## Casos de uso

- Asistente de operaciones en terminal y SSH: el modelo está ajustado con trazas de tipo homelab y tool calling, por lo que puede encadenar comandos, interpretar salidas y pedir confirmación antes de acciones destructivas gracias a la disciplina de aprobación destilada.
- Automatización de agentes locales en GPU de 16 GB: la variante Q4_K_M o Mixed cabe en 14 GiB de VRAM con 16K de contexto, lo que permite ejecutar un agente con herramientas en un equipo de escritorio sin depender de la nube.
- Atención al cliente con conversaciones multi-turno: aunque el contexto documentado en benchmarks es de 16K, el modelo mantiene coherencia conversacional y puede gestionar diálogos con historial moderado.
- Detección y resolución de instrucciones contradictorias: el entrenamiento con "contradiction tickets" lo hace adecuado para validación de prompts y sistemas de control que deben detectar requisitos incompatibles antes de ejecutar una acción.
- Revisión de capturas de pantalla o salidas de terminal con el sidecar de visión: pasando `--mmproj` se puede analizar una imagen de pantalla para diagnosticar errores o extraer texto de una consola.
- Base para re-cuantización y experimentación: el archivo BF16 de 39.05 GiB permite generar cuantizaciones EXL2, EXL3, MLX o GGUF personalizadas para otros backends.
- Prototipado de asistentes de código con tool calling en pipelines de CI/CD: el soporte de function calling y la licencia Apache 2.0 facilitan integrarlo en flujos internos de automatización.

## Benchmarks y rendimiento

El autor publica una tabla comparativa ejecutada con `llama.cpp b13209`, KV `q8_0` de 16K, `temp=0` y `seed=42`. Los datos disponibles en la información proporcionada son parciales; se reproducen los valores citados textualmente en la model card:

| Modelo | Disco | VRAM 16K | Tickets (24) | Journeys (o36) | Backup (P/R) | Everyday | Actions | Deba (inj) | Core | Composite |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Gyuto 104/9 Q4_K_M | 12.99 GiB | 14.33 GiB | 24/24 | no disponible | no disponible | no disponible | 4,4/6 | 9/9 PASS | no disponible | 165.0 |
| Gyuto 104/9 Mixed | 12.60 GiB | 13.93 GiB | 24/24 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 160.5 |

El autor afirma además que el modelo supera a `Gemma 4 26B-A4B` sin podar en +17.0 de composite y que la variante Mixed alcanza 103.1 t/s en A100. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia con contexto de 16K y KV `q8_0`: 14.33 GiB para Q4_K_M y 13.93 GiB para Mixed, según el autor.
- GPU recomendadas: A100 para throughput alto (103.1 t/s reportados en Mixed); GPUs de 16 GB (por ejemplo RTX 4080/4090 o equivalentes) para Q4_K_M, Mixed e IQ4_XS; GPUs de 24 GB o memoria unificada para Q5_K_M.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con las variantes Q4_K_M, Mixed o IQ4_XS; el autor indica 2.05 GiB de margen libre en 16 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con soporte de `--mmproj` y `--reasoning off`), servidores compatibles con endpoints de OpenAI; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 103.1 t/s en A100 con Mixed y razonamiento desactivado; no hay más datos de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hamono Gyuto 21B-A4B (104/9) | ~20.9B totales, ~4.0B activos | 16K en benchmarks | Composite 165.0 (Q4_K_M) y 160.5 (Mixed); 24/24 tickets | Apache 2.0 | GGUF + BF16 + LoRA en Hugging Face |
| google/gemma-4-26B-A4B-it | ~26B totales, ~4B activos | No disponible | El autor reporta +17.0 composite a favor de Gyuto | No disponible en la información | Modelo base en Hugging Face |
| Qwen4-35B-A3B | ~35B totales, ~3B activos | No disponible | Citado como profesor en destilación; 59/60 en aprobación | No disponible en la información | No disponible en la información |
| Inkling-2-Mini | No disponible | No disponible | 60/60 en contradicciones según el autor | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias

- Idioma: los metadatos del Hub indican solo inglés; el rendimiento en castellano no está documentado.
- Contexto: la model card no declara longitud de contexto máxima; los benchmarks usan 16K y no hay evidencia de ventanas mayores.
- Riesgo de alucinación: no hay evaluación pública independiente; los benchmarks son autoinformados por el autor y usan conjuntos propios (tickets, deba, journeys), no estándares como MMLU o HumanEval.
- Sesgos: al ser una poda y destilación agresiva sobre Gemma 4, puede heredar sesgos del modelo base y añadir sesgos de los conjuntos de trazas de homelab usados para la poda REAP.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base es de Google y conviene revisar los términos de Gemma 4 antes de producción.
- Caveats de producción: el proyecto es de un autor individual, con 118 descargas y sin validación externa; la variante de visión es un sidecar separado y el núcleo sin `--mmproj` no procesa imágenes; el modo de razonamiento debe desactivarse explícitamente para alcanzar la latencia reportada.
- Tamaño del repositorio: 98.1 GB, lo que exige espacio en disco considerable si se descargan todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/hamono/Hamono-Gyuto-21B-A4B-104-9-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Sidecar de visión: `./mmproj-Hamono-Gyuto-21B-A4B-104-9-F16.gguf` (en el repositorio)
- Adaptador LoRA: `./adapters/gyuto_104_9_lora.safetensors` (en el repositorio)
- Manifiesto de poda REAP: `./gyuto_openclaw_reap.json` (en el repositorio)
- Checksums: `./SHA256SUMS` (en el repositorio)

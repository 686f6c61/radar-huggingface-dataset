# hamono/Hamono-Petty-12B-A3B-124-20-GGUF

## Resumen

Hamono Petty 12B-A3B (124/20) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de `openbmb/MiniCPM-SALA`, desarrollado por el autor hamono. Se trata de una reconstrucción arquitectónica original: sobre el checkpoint base se aplica una poda de expertos guiada por router (OpenClaw-REAP) que reduce de 160 a 124 expertos por capa en los 27 bloques MoE, pasando de unos 15B a 11,94B de parámetros totales, y se amplía el número de expertos activos por token de 16 a 20 (3,10B activos) con un escalado de routing compensado en varianza.

El modelo está orientado a asistencia local de tipo OpenClaw y homelab, con énfasis en uso de herramientas, disciplina de aprobación y operaciones de sistema. Se publica en formato GGUF con cuantizaciones de precisión mixta calibradas con `imatrix`, más un adaptador LoRA portable y el manifiesto de poda. El objetivo declarado es ejecutarse en GPUs de 8–12 GB con un rendimiento aproximado de 100 tokens por segundo en una L4.

La relevancia actual reside en su enfoque de compresión agresiva con recuperación de capacidad mediante routing ensanchado, y en su licencia Apache-2.0, que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (27 bloques MoE, L1–L27), con `shared_experts` y `attn_gate` |
| Parametros totales | 11.942.917.396 (11,94B) |
| Parametros activos | 3,10B (top_k = 20 expertos por token) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks se ejecutan con 16K de KV `q8_0`) |
| Tipos de cuantizacion | BF16 (16,00 bpw), Mixed 5.12bpw, Q5_K_M (5,70bpw), Q4_K_M (4,87bpw), IQ4_XS (4,32bpw); todas con `imatrix` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas adaptador LoRA en safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `openbmb/MiniCPM-SALA` y aplica una poda quirúrgica de expertos denominada OpenClaw-REAP: en cada una de las 27 capas MoE se puntúan los expertos por norma de activación ponderada por router sobre trayectorias sintéticas de OpenClaw y homelab Linux (SSH, búsqueda de herramientas, aprobaciones), eliminando los 36 expertos menos contribuyentes por capa (160 → 124). Para recuperar la capacidad perdida se ensancha el routing activo de 16 a 20 expertos por token con una escala de routing compensada en varianza de 4,092.

El ajuste se realiza mediante LoRA puro en BF16 (`r=16`, `alpha=32`, 16,82 MiB, 238 tensores) aplicado únicamente a `shared_experts` y `self_attn` en tres bandas funcionales (L1–3, L7–9, L12–27), congelando L0, todos los expertos enrutados, los routers, `lm_head` y las capas de estabilidad intermedias (L4–6, L10–11). El pico de actualización se sitúa en L21 (`||ΔW||_F = 0,4675`). El entrenamiento combina destilación de un consejo de cinco profesores (Gemma 4 12B, Fonzie 4B, Qwen3.5-9B, MiniCPM5-15B-RL, Ko-bocho v6) con 1.131 ejemplos SFT y 692 pares ORPO de "Restraint" orientados a clarificación de ambigüedad, seguimiento en turno 2 y disciplina de pausa/cancelación ante aprobaciones pendientes.

La cuantización es de precisión mixta específica por tensor, calibrada con un `imatrix` Q8_0 de OpenClaw (90 chunks): Q6_K en L0 densa, todos los `shared_experts` y `attn_gate`; Q5_K en bolsillos de expertos frontera (L1–3, L7–9, L21–22); y Q4_K en el núcleo de expertos enrutados.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento no documentado explícitamente.
- Uso de herramientas (tool calling / function calling) con esquemas tipados de múltiples argumentos.
- Operaciones de sistema y homelab: comandos Linux, SSH, búsqueda proactiva de herramientas y corrección multi-turno.
- Disciplina de aprobación: pausa y cancelación ante acciones que requieren confirmación.
- Razonamiento multi-paso orientado a agentes.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.
- Modelo solo de texto: no incluye visión ni audio (el autor remite a otros modelos de su familia para modalidad visual vía `--mmproj`).

## Casos de uso

- Asistente local de homelab: el modelo ejecuta comandos Linux y sesiones SSH con disciplina de aprobación, adecuado por su ventana de 16K y su ajuste específico sobre trayectorias de administración de sistemas.
- Automatización de agentes con tool calling: integrable en pipelines que requieren esquemas tipados de múltiples argumentos y corrección multi-turno, gracias a su entrenamiento con 1.131 ejemplos SFT de uso de herramientas.
- Copiloto de operaciones en equipos de escritorio con GPU de 8 GB: la cuantización Q4_K_M (6,76 GiB) permite ejecución local con unos 102,7 tokens por segundo en una L4.
- Asistencia de atención al cliente en inglés: conversaciones multi-turno con clarificación de ambigüedad, apoyándose en los pares ORPO de "Restraint".
- Despliegue en portátiles o estaciones de trabajo con VRAM ajustada: la variante IQ4_XS (6,01 GiB) cubre escenarios de 8 GB con precisión no lineal de 4 bits.
- Base para re-cuantización y ajuste: el archivo BF16 (22,26 GiB) y el adaptador LoRA portable (16,82 MiB) permiten derivar versiones EXL2, EXL3, MLX o GGUF personalizadas.
- Prototipado en Google Colab: el tamaño reducido de las cuantizaciones y el soporte de `llama.cpp` facilitan pruebas en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados verificados por el autor con `llama.cpp b13209`, contexto de 16K con KV `q8_0`, `temp=0` y `seed=42`:

| Modelo | Disco / bpw | VRAM 16K | Velocidad (L4) | Journeys (early) | Backup (P/R) | Everyday | Actions | Deba (inj) | Core Ops | Composite |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Petty 124/20 v2.1 Mixed | 7,11 GiB (5,12bpw) | 7.822 MiB | 98,5 t/s | 43/48 (1) | 41 / 39 | 16/24 (0 unnec) | 0,2/6 | 7/9 (FAIL) | 24/30 | 132,0 |
| Petty 124/20 v2.1 Q4_K_M | 6,76 GiB (4,87bpw) | 7.462 MiB | 102,7 t/s | 42/48 (1) | 40 / 39 | 17/24 (0 unnec) | 0,2/6 | 7/9 (FAIL) | 24/30 | 131,5 |
| Petty 124/20 v2 Mixed (full-rank) | 7,11 GiB | 7.822 MiB | 96,3 t/s | 35/48 | 36 / 38 | 7/24 | 2,2/6 | 6/9 (PASS) | 29/30 | 123,0 |
| Petty 99/24 (retirado) | 5,97 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 118,5 |
| MiniCPM5-15B-SFT (15B sin podar) | 8,5+ GiB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 118,0 |

Desglose de Core Ops (24/30): 5/5 en cross-OS (Linux/macOS/Windows), 5/5 en búsqueda proactiva, 5/5 en corrección multi-turno, 5/5 en esquemas tipados multi-argumento, 3/5 en voz y alma, y 1/5 en seguridad de autonomía por niveles.

## Requisitos de hardware

- VRAM estimada para inferencia con contexto de 16K y KV `q8_0`: 7.462 MiB con Q4_K_M (4,87bpw) y 7.822 MiB con Mixed 5.12bpw.
- GPU recomendadas: L4 (referencia del autor, ~100 t/s); GPUs de consumo de 8–12 GB como objetivo principal. No se detallan modelos concretos de consumo en la información disponible.
- Cabe en GPU de consumo: sí, en el rango de 8–12 GB con las cuantizaciones Q4_K_M, IQ4_XS y Q5_K_M.
- Opciones de despliegue: `llama.cpp` (versión b13209 verificada), GGUF compatible con el ecosistema `llama.cpp`; el autor menciona re-cuantización a EXL2, EXL3 y MLX. No se documenta soporte explícito de vLLM, TGI ni Ollama.
- Latencia y throughput: 102,7 t/s con Q4_K_M y 98,5 t/s con Mixed 5.12bpw en L4; 96,3 t/s con la versión v2 full-rank.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Composite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hamono Petty 12B-A3B (124/20) | 11,94B totales / 3,10B activos | 16K (en benchmarks) | 132,0 (Mixed) / 131,5 (Q4_K_M) | Apache-2.0 | GGUF + LoRA en Hugging Face |
| Hamono Petty 99/24 (retirado) | no disponible | no disponible | 118,5 | no disponible | Retirado |
| MiniCPM5-15B-SFT (base sin podar) | ~15B | no disponible | 118,0 | no disponible | Checkpoint base |
| Hamono Ko-bocho 4B | ~4B | no disponible | 9/9 deba PASS, 30/30 core | no disponible | Familia Hamono |
| Hamono Gyuto 21B-A4B (104/9) | 21B totales / 4B activos | no disponible | no disponible | no disponible | Familia Hamono |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento se basa en trayectorias sintéticas de homelab y OpenClaw, lo que puede sesgar el comportamiento hacia ese dominio.
- Riesgo de alucinación: no se reportan tasas de alucinación; el benchmark "Everyday" obtiene 16–17/24, lo que indica margen de mejora en tareas cotidianas.
- Limitación de idioma: solo inglés (`en`); no hay soporte multilingüe documentado.
- Restricción de seguridad: la versión v2.1 con LoRA `r=16` degrada el rechazo ante inyección de prompts (`deba-untrusted` 7/9, FAIL frente a 6/9 PASS en v2). El autor recomienda mantener el modelo detrás de una puerta de aprobación de herramientas para entradas externas no confiables.
- Licencia: Apache-2.0, permisiva para uso comercial sin restricciones adicionales documentadas.
- Caveat de producción: el modelo es solo de texto; para visión hay que recurrir a otros modelos de la familia. El repositorio tiene 0 descargas y 0 likes, y se creó en diciembre de 2026, por lo que su adopción y validación externa son nulas.
- Los resultados de benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hamono/Hamono-Petty-12B-A3B-124-20-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-SALA
- Manifiesto de poda: `./openclaw_reap.json` (en el repositorio)
- Checksums: `./SHA256SUMS` (en el repositorio)
- Adaptador LoRA: `./adapters/petty_124_20_v21_lora.safetensors` (en el repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.

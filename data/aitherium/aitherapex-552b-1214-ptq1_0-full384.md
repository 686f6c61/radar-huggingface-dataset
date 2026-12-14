# Aitherium/AitherApex-552B-1214-PTQ1_0-Full384

## Resumen

AitherApex-552B-1214-PTQ1_0-Full384 es una cuantización ternaria (PTQ1_0, 1,75 bits por peso) del modelo base DeepSeek-V4.1-Flash-1214, publicada por Aitherium bajo licencia MIT. Se trata de un modelo de mezcla de expertos (MoE) de 552.000 millones de parámetros con 40 capas y 384/384 expertos enrutados por capa, sin poda alguna, lo que lo convierte en una versión íntegra del modelo original comprimida para su despliegue en hardware de escritorio de gama alta.

El modelo está diseñado para ejecutarse en configuraciones de dos nodos con GPUs Blackwell de escritorio (DGX Spark + RTX 5090) mediante paralelismo de pipeline, así como en servidores ARM64 con CPU Graviton 5, donde el autor reporta 49,80 tokens por segundo con batch=1. La cuantización preserva ciertos grupos de tensores en precisión protegida (Q8_0, Q4_K, Q6_K, BF16 y F32) y mantiene las tablas de memoria Engram en Q8_0, lo que permite mantenerlas fuera de la VRAM mediante lectura NVMe o en RAM.

Su relevancia radica en que demuestra la viabilidad de servir un modelo frontera de 552B en infraestructura de escritorio o ARM64 de bajo coste, con compatibilidad exacta de tensores (96.085 tensores) respecto a la versión anterior 1017, lo que facilita su integración como actualización directa en kernels existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, expertos compartidos, routers y tablas de memoria Engram |
| Parámetros totales | 552B (modelo base DeepSeek-V4.1-Flash-1214) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M tokens (según parámetros de muestreo recomendados por el upstream) |
| Tipos de cuantización | PTQ1_0 (1,75 bpw) en expertos MoE enrutados; Q8_0, Q4_K, Q6_K, BF16 y F32 en tensores protegidos; Q8_0 (8,5 bpw) en tablas Engram |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (v3), dividido en shards de ≤12 GiB con SHA256SUMS y manifiestos por etapa |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del base DeepSeek-V4.1-Flash-1214, que emplea una arquitectura MoE con 40 capas (L0..39) y 384 expertos enrutados por capa, todos ellos preservados sin poda (0% de poda). Las proyecciones de los expertos MoE (ffn_gate_exps, ffn_up_exps, ffn_down_exps) se comprimen a PTQ1_0 dentro del tipo ggml 150 (TYPE_LB2_BIN, ALB2 v3), con 990.910.528 bytes por tensor y 120 tensores en total. La atención MLA, los expertos compartidos, los routers y las normalizaciones se mantienen en precisión protegida (Q8_0, Q4_K, Q6_K, BF16 o F32), y el token_embd en BF16, el lm_head en Q6_K y engram_wkv en Q4_K.

Las tablas de memoria Engram (blk.1 y blk.14) se almacenan en Q8_0 con un tamaño combinado de aproximadamente 195,2 GiB y 0 GiB de VRAM, ya que se leen mediante pread() con NVMe QD=16 en clústeres de GPU de escritorio o mediante gather residente en RAM (0,0188 ms) en servidores ARM64/CPU de alta memoria. El modelo conserva el diseño exacto de 96.085 tensores de la versión 1017, lo que permite sustituir pesos sin modificar kernels. La plantilla de chat actualizada de DeepSeek 1214 (con tool calling paralelo, conversaciones multiturno, modo thinking, esfuerzo de razonamiento numérico y mensajes de sistema intermedios) está parcheada en la cabecera GGUF v3. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento numérico con esfuerzo configurable y modo thinking (etiquetas think en la plantilla de chat).
- Tool calling y function calling en paralelo.
- Razonamiento agéntico multiturno con mensajes de sistema intermedios.
- Capacidades de codificación agéntica, ciencia y matemáticas reforzadas en la versión 1214 del upstream (según métricas reportadas por DeepSeek-AI).
- Memoria Engram para recuperación de contexto a largo plazo mediante tablas externas.
- Compatibilidad con despliegue en paralelo de pipeline en dos nodos y en ARM64 NEON SDOT.
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Agentes de codificación autónomos: el modelo soporta tool calling paralelo y conversaciones multiturno con contexto de hasta 1M tokens, lo que permite mantener sesiones largas de edición de código con múltiples herramientas invocadas simultáneamente, aprovechando las mejoras reportadas en Terminal-Bench 4.1 (61,1) y SWE-sweep (13,1).
- Automatización de terminal y tareas de sistema: con Terminal-Bench Science 0.1 reportado en 46,5, el modelo puede orquestar comandos y flujos de trabajo en entornos de línea de comandos dentro de pipelines de CI/CD.
- Investigación matemática asistida: el rendimiento reportado en THU-ResearchMath (65,7) lo hace adecuado para asistir en demostraciones y derivaciones simbólicas en entornos de investigación.
- Servicio de inferencia en ARM64 de bajo coste: con 49,80 tok/s en batch=1 sobre medio socket de Graviton 5 de 96 núcleos, puede desplegarse en servidores ARM64 para cargas de texto moderadas sin GPU.
- Despliegue en escritorio de dos nodos: la división en Stage0 (L0..29, ~89,7 GiB) para DGX Spark y Stage1 (L30..39, ~30,6 GiB) para RTX 5090 permite servir el modelo completo en hardware de escritorio Blackwell con paralelismo de pipeline.
- Recuperación de contexto extenso con Engram: las tablas Engram de ~195,2 GiB en Q8_0, leídas desde NVMe o RAM, permiten consultas de memoria a largo plazo sin consumir VRAM, útil en asistentes con historial persistente.
- Evaluación de cuantizaciones ternarias: como referencia de compresión PTQ1_0 sin poda sobre un MoE de 552B, sirve para investigar el impacto de la cuantización sub-2 bits en tareas agénticas y de razonamiento.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base DeepSeek-V4.1-Flash-1214 reportados por DeepSeek-AI (no al modelo cuantizado):

| Benchmark | 1214 | 1017 |
|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 |
| SWE-sweep | 13,1 | 4,9 |
| OSWorld V2.1 | 83,3 | 74,9 |
| THU-ResearchMath | 65,7 | 42,7 |

No se han publicado resultados de benchmarks del modelo cuantizado AitherApex-552B-1214-PTQ1_0-Full384 en la información disponible.

## Requisitos de hardware

- VRAM estimada: Stage1 (L30..39) ~30,6 GiB para RTX 5090 de 32 GiB; Stage0 (L0..29) ~89,7 GiB para DGX Spark de 121 GiB de memoria unificada; tablas Engram ~195,2 GiB en NVMe o RAM con 0 GiB de VRAM.
- GPU recomendadas: RTX 5090 (32 GiB) para Stage1 y DGX Spark (121 GiB unificados) para Stage0, en configuración de dos nodos con paralelismo de pipeline.
- Cabe en GPU de consumo: sí, parcialmente, mediante la división en dos nodos; el modelo completo no cabe en una única GPU de consumo.
- Opciones de despliegue: awzeal-core (kernels CUDA y ARM64 del autor, commit a6502bf); formato GGUF compatible con llama.cpp; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 49,80 tok/s con batch=1 en medio socket de AWS Graviton 5 de 96 núcleos (ARM64 NEON SDOT); latencia de gather de Engram en RAM de 0,0188 ms; lectura NVMe con QD=16 para tablas Engram en clústeres de GPU de escritorio.
- Nota de disponibilidad: los pesos se estaban subiendo en el momento de la publicación (Stage1 con ETA ~11:05 PST, conjunto completo con ETA ~12:15–13:10 PST).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AitherApex-552B-1214-PTQ1_0-Full384 | 552B MoE (384/384 expertos, sin poda) | 1M | MIT | GGUF PTQ1_0 + precisión protegida | Cuantización ternaria del base 1214; dos nodos Blackwell o ARM64 |
| AitherApex-552B-PTQ1_0-Full384 (1017) | 552B MoE | no disponible | MIT | GGUF PTQ1_0 | Versión anterior; mismos 96.085 tensores; benchmarks inferiores en el upstream |
| AitherZeal-35B-v2-PTQ1_0-MoTE | 35B MoE | no disponible | no disponible | GGUF PTQ1_0 (type 143) | Alternativa de un solo GPU para uso diario según el autor |
| DeepSeek-V4.1-Flash-1214 (base) | 552B MoE | 1M | MIT | safetensors (upstream) | Modelo original sin cuantizar; referencia de rendimiento |

## Limitaciones y advertencias

- La cuantización PTQ1_0 (1,75 bpw) en los expertos MoE puede degradar la precisión en tareas sensibles; no se han publicado evaluaciones del modelo cuantizado.
- Los benchmarks citados corresponden al modelo base sin cuantizar y no garantizan el rendimiento de esta versión.
- Soporte lingüístico limitado a inglés y chino; no se declaran otros idiomas.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no se documentan mitigaciones específicas.
- La licencia MIT permite uso comercial, pero el modelo base y las tablas Engram deben verificarse por separado en cuanto a términos de uso.
- El despliegue requiere hardware específico (dos nodos Blackwell o ARM64 de alta memoria) y kernels concretos (awzeal-core); no se garantiza compatibilidad con otros runtimes GGUF.
- Las tablas Engram de ~195,2 GiB exigen almacenamiento NVMe rápido o RAM abundante; sin ellas el modelo puede no funcionar correctamente.
- En el momento de la publicación los pesos estaban en proceso de subida; deben verificarse los SHA256SUMS y manifiestos antes de usar en producción.
- No se dispone de información sobre parámetros activos, datos de entrenamiento ni sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Plantilla de chat del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/chat_template.jinja
- Versión anterior 1017: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Alternativa de un solo GPU: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE

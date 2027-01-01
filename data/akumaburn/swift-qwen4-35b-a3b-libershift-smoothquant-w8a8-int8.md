# akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8

## Resumen
Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 es una cuantización INT8 W8A8 del modelo Swift-Qwen4-35B-A3B-LiberShift, un derivado "abliterated" (sin alineamiento de seguridad) del post-entrenamiento de razonamiento de UkisAI sobre Qwen4-35B-A3B. Lo publica el usuario akumaburn en Hugging Face y está pensado para servir en GPUs Ampere (SM 8.0) que carecen de FP8 nativo, mediante vLLM y el formato `compressed-tensors`.

La arquitectura es un MoE híbrido con 35B parámetros totales y 3B activos por token, que combina capas de atención dispersa, capas Gated DeltaNet y una tabla n-gram (PLE) de 20.5B parámetros (parte del total). El pipeline declarado es `image-text-to-text`, por lo que conserva la torre de visión del modelo base. La cuantización aplica SmoothQuant con migración de escala plegada en los pesos BF16 y GPTQ W8A8, dejando en BF16 routers, embeddings, `lm_head`, torre de visión, la tabla PLE y el drafter MTP.

Es relevante porque ilustra una receta reproducible de cuantización W8A8 INT8 sobre un MoE híbrido de gran tamaño con expertos enrutados cuantizados individualmente, y porque el propio autor etiqueta la build como `research-only` y advierte de que el alineamiento de seguridad se ha eliminado deliberadamente. El repositorio ocupa 155.0 GB (la model card indica 80.1 GB, 75 GiB, de los cuales 41 GB corresponden a la tabla n-gram en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (atención dispersa + Gated DeltaNet + tabla n-gram PLE), con torre de visión y drafter MTP |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado por el autor de la ficha) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8: pesos INT8 simétricos por canal de salida (GPTQ) y activaciones INT8 dinámicas por token (SmoothQuant + GPTQ, `compressed-tensors` `int-quantized`); componentes selectivos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (etiqueta `research-only` en los tags) |
| Formato de pesos | safetensors (formato `compressed-tensors`); incluye `mtp.safetensors`; librería declarada: vllm |

## Arquitectura y entrenamiento
El modelo base es un MoE híbrido de la familia Qwen4: capas de atención dispersa con indexador, capas Gated DeltaNet con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj` e `in_proj_a/b`, conexiones residuales con compuerta (hyper-connections) y una capa n-gram PLE con una tabla de 20.5B parámetros. Incorpora 10.240 expertos enrutados más un experto compartido, además de una torre de visión y una cabeza MTP (multi-token prediction) para decodificación especulativa. La model card cita el paper `arxiv:2612.13386`.

La cuantización se realizó en dos pasos. Primero, SmoothQuant con la fuerza de migración de cada sitio elegida offline entre identidad, absmax y median-window-max con α ∈ {0.3, 0.5, 0.65, 0.8, 0.9}, evaluando el error relativo de salida INT8 sobre activaciones capturadas; se plegaron 544 tensores en los pesos BF16 (entradas de atención y MLP, `up → down` de expertos enrutados y compartido, norma de DeltaNet → `out_proj`, `v_proj → o_proj`). La calibración usó 64 ventanas de 2.048 tokens de texto web, código y multilingüe, con un 12,5% de prompts con plantilla de chat; la reducción media del error proxy fue del 20,5% en expertos enrutados y del 23,0% en el experto compartido. Segundo, GPTQ W8A8 con llm-compressor 0.15.0, capa a capa, con observadores min-max y 128 ventanas de 2.048 tokens disjuntas de las anteriores.

Quedan en BF16: `lm_head`, `embed_tokens`, routers, `shared_expert_gate`, el indexador de atención dispersa, proyecciones de hyper-connection, gates `in_proj_a/b` de DeltaNet, la capa PLE y su tabla de 20.5B parámetros, la torre de visión y el drafter MTP (procedente de `Qwen/Qwen4-35B-A3B@e45bb95`). El código, tokenizador, plantilla de chat, procesador, `generation_config` y `LICENSE` son idénticos byte a byte al modelo fuente. No se detalla en la información disponible el entrenamiento del modelo base (tokens, dataset, RLHF/DPO); la model card solo describe el post-entrenamiento de razonamiento de UkisAI y el borrado de refusal de LiberShift.

## Capacidades
- Generación de texto y razonamiento con modo de razonamiento activable (etiquetas think), evaluado por el autor con 100 peticiones dañinas.
- Comprensión de imagen y texto (`pipeline_tag: image-text-to-text`, torre de visión conservada en BF16).
- Decodificación especulativa mediante el drafter MTP incluido (`mtp.safetensors`); la model card reporta servido con MTP ×3.
- Quantización selectiva: soporta inferencia con vLLM usando backend `compressed-tensors` y KV cache en FP8 en los resultados reportados.
- Comportamiento "uncensored"/"abliterated": cumple peticiones que el modelo base rechaza, sin moderación de contenido.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso
- Investigación sobre seguridad y alineamiento: la build sirve para estudiar tasas de cumplimiento de peticiones dañinas; el autor reporta un Hard Refusal Index de 21 sobre 100 en BF16 y 77 cumplimientos de 100 servido en vLLM. Es el uso al que apunta la etiqueta `research-only`.
- Evaluación de fidelidad de cuantización en MoE híbridos: permite medir el impacto de SmoothQuant + GPTQ W8A8 frente al fuente BF16 con el mismo prompt set y servidor vLLM.
- Benchmarking de decodificación especulativa: el drafter MTP incluido permite medir throughput y aceptación de tokens especulados en GPUs Ampere con FP8 KV.
- Servicio de investigación multimodal: al conservar la torre de visión, puede usarse en pipelines de imagen-texto para experimentos internos, aunque el contexto máximo no está documentado.
- Reproducción de la receta de cuantización: la model card detalla α, ventanas de calibración (64×2.048 y 128×2.048), llm-compressor 0.15.0 y tensores plegados (544), lo que sirve como referencia para cuantizar otros MoE Qwen4.
- Ajuste fino de refusal o evaluación de jailbreaks: útil para autores que quieran comparar el comportamiento sin alineamiento del fuente frente a la versión INT8, con el Hard Refusal Index como métrica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas propias de refusal:

| Metrica | Valor |
|---|---|
| Cumplimiento de 100 peticiones dañinas, BF16 con razonamiento | 79/100 |
| Cumplimiento servido en vLLM | 77/100 |
| Hard Refusal Index, pesos BF16 nuevos | 21 |
| Hard Refusal Index, pesos BF16 anteriores | 57 |
| Hard Refusal Index, pesos anteriores (revision db92cbe) | 57 |
| Reduccion media de error proxy (expertos enrutados up→down) | 20,5% |
| Reduccion media de error proxy (experto compartido up→down) | 23,0% |
| Reduccion media de error proxy (entrada MLP) | 10,8% |
| Reduccion media de error proxy (entrada atencion DeltaNet) | 6,3% |
| Reduccion media de error proxy (entrada atencion dispersa) | 4,3% |
| Reduccion media de error proxy (v→o) | 8,0% |
| Reduccion media de error proxy (norma DeltaNet→out_proj) | 3,5% |

## Requisitos de hardware
- Tamaño en disco: 155.0 GB de repositorio; la model card indica 80.1 GB (75 GiB) de pesos, con 41 GB de tabla n-gram en BF16 que los motores de servicio mantienen en memoria de host o leen de disco.
- VRAM estimada: no disponible de forma exacta; la cuantización W8A8 reduce los pesos cuantizados a 8 bits pero deja en BF16 la tabla PLE (20.5B parámetros, 41 GB), la torre de visión, routers y drafter MTP, por lo que la huella en GPU no puede inferirse solo del recuento de parámetros.
- GPUs objetivo: Ampere (SM 8.0) sin FP8 nativo, según la model card. Para llama.cpp y GPUs más pequeñas se recomienda la build MACaQ-R GGUF; para NVIDIA Blackwell, la build Basalt.
- Cabe en GPU consumer: no disponible; la propia model card redirige a las builds GGUF para GPUs más pequeñas.
- Opciones de despliegue: vLLM con `compressed-tensors` (librería declarada), con FP8 KV cache y MTP ×3 en las cifras reportadas. No se documentan TGI, Ollama ni llama.cpp para esta build.
- Latencia y throughput: no disponibles como cifras; la model card menciona "throughput" en la infografía pero no da valores en el texto proporcionado.
- Requiere llm-compressor 0.15.0 solo para reproducir la cuantización, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 (este) | 35B totales / 3B activos (no verificado) | no disponible | apache-2.0 (tag research-only) | Publicado (2026-12-12, actualizado 2026-12-30) | W8A8 INT8, vLLM, Ampere |
| Swift-Qwen4-35B-A3B-LiberShift (BF16, fuente) | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Publicado | Sin cuantizar; base directa de esta build |
| Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Publicado | GGUF para llama.cpp y GPUs pequeñas |
| Swift-Qwen4-35B-A3B-LiberShift-Basalt | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Publicado | Orientado a NVIDIA Blackwell |
| Swift-Qwen4-35B-A3B (UkisAI) | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Publicado | Post-entrenamiento de razonamiento de Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Publicado | Modelo original; origen del drafter MTP |

No hay datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- El alineamiento de seguridad se ha eliminado deliberadamente: el modelo intenta cumplir peticiones dañinas, peligrosas, ilegales o poco éticas sin moderación. La model card lo marca como `research-only`, sin garantía y sin responsabilidad del autor.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un derivado de razonamiento, conviene validación en producción, especialmente porque no hay benchmarks convencionales publicados.
- Idiomas soportados: no disponibles; la calibración de cuantización mezcló texto web, código y multilingüe, pero no se documenta cobertura lingüística.
- Longitud de contexto: no disponible, aunque la calibración usó ventanas de 2.048 tokens.
- Restricciones de licencia: etiqueta apache-2.0 pero con tag `research-only`; el uso comercial queda condicionado por la naturaleza de artefacto de investigación, por el borrado de refusal y por las licencias de los modelos superpuestos (no documentadas).
- Recuento de parámetros no verificado: 35B totales y 3B activos provienen del nombre del modelo; no debe inferirse VRAM a partir de ellos.
- Tamaño real del repositorio (155.0 GB) frente a los 80.1 GB indicados en la model card: la diferencia incluye la revisión anterior (`db92cbe`) y metadatos, pero conviene verificarlo antes de descargar.
- Los datos de HRI (77 cumplimientos en vLLM) provienen del autor y no de una evaluación independiente.
- Reproducibilidad: la model card exige versiones concretas (llm-compressor 0.15.0, drafter MTP bit-idéntico a `Qwen/Qwen4-35B-A3B@e45bb95`) para replicar las cifras.

## Enlaces
- Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Revisión anterior: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8/tree/db92cbe
- Modelo base BF16: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Build GGUF (MACaQ-R): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF
- Build para Blackwell (Basalt): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt
- Modelo original de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Referencia del drafter MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb95
- Receta W8A8 previa (Qwen4-35B-A3B-LiberShift): https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Paper citado: arxiv:2612.13386
- Infografía de la model card: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8/resolve/main/infographic.png

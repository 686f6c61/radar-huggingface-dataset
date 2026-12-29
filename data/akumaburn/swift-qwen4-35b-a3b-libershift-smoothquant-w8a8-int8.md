# akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 es una cuantización INT8 W8A8 del modelo Swift-Qwen4-35B-A3B-LiberShift, un post-entrenamiento con razonamiento eficiente sobre Qwen4-35B-A3B (desarrollado originalmente por Qwen y adaptado por UkisAI) al que se le ha eliminado deliberadamente la alineación de seguridad. El autor de esta cuantización es akumaburn, que la publica como artefacto de investigación en Hugging Face.

El modelo emplea una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos, e incorpora capas de atención dispersa, DeltaNet (con gated residual/hyper-connections), una tabla n-gram PLE de 20.000 millones de parámetros y un draft MTP. La cuantización combina SmoothQuant (plegado exacto de estadísticas de migración en los pesos BF16 antes de cuantizar) y GPTQ W8A8 con observadores min-max, almacenados como `compressed-tensors` `int-quantized`.

Es relevante porque permite servir un MoE de 35B en GPUs Ampere (SM 8.0) que carecen de FP8 nativo, con una fidelidad de cuantización controlada (reducción media de error proxy entre el 3,5 % y el 22,3 % según sitio) y sin necesidad de round-to-nearest fallback en ninguno de los lineales cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atención dispersa, DeltaNet y gated residuals) |
| Parametros totales | 35B (según nomenclatura del modelo; incluye tabla n-gram PLE de 20B en BF16) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (pesos per-output-channel simétrico GPTQ; activaciones per-token dinámicas), SmoothQuant |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con restricción de uso a investigación declarada en la model card) |
| Formato de pesos | safetensors (compressed-tensors, int-quantized) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales y 3B activos con atención dispersa (sparse-attention), capas DeltaNet con gated residuals (hyper-connections) y una capa n-gram PLE con una tabla de 20.000 millones de parámetros mantenida en BF16. El MTP drafter (head actualizada de 2026-12-07, idéntica bit a bit a `Qwen/Qwen4-35B-A3B@e45bb95`) también permanece en BF16, al igual que el vision tower, el `lm_head`, `embed_tokens`, los routers, el `shared_expert_gate`, el indexer de atención dispersa y las gates `in_proj_a/b` de DeltaNet.

La cuantización se hizo en dos pasos. Primero, SmoothQuant, plegado exactamente en los pesos BF16 antes de cuantizar, con fuerza de migración elegida offline por sitio entre identidad y estadísticas absmax/median-window-max con α ∈ {0,3; 0,5; 0,65; 0,8; 0,9}, evaluando el error relativo de salida INT8 sobre activaciones capturadas. Se calibró con 64 ventanas de 2.048 tokens de texto mixto (web, código y multilingüe) más un 12,5 % de prompts con chat template. Se plegaron 548 tensores; en 991 de los 10.240 sitios de expertos se mantuvo la identidad por no aportar mejora. Segundo, GPTQ W8A8 con llm-compressor 0.15.0, pipeline secuencial capa a capa, expertos fusionados y linealizados para calibración, con 128 ventanas de 2.048 tokens disjuntas del paso anterior. Todos los lineales cuantizados obtuvieron solución GPTQ calibrada.

Según la model card, esta revisión se reconstruyó el 2026-12-27 desde el BF16 refit de razonamiento; en vLLM con razonamiento activado rechaza 2 de 97 prompts contestados (y 3 agotan presupuesto dentro del bloque think), frente a 9 de 100 con razonamiento desactivado. La revisión anterior (`5cb44b4`) puntuaba 3 por 100 sin razonamiento pero 29 por 100 con razonamiento en BF16.

## Capacidades

- Generación de texto con razonamiento paso a paso (modo think con etiquetas think) y modo directo sin razonamiento.
- Razonamiento eficiente: el modelo base se describe como "reasoning-efficient post-train" y el draft MTP permite decodificación especulativa ×3.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con vision tower en BF16.
- Cuantización W8A8 INT8 orientada a servir en GPUs Ampere (SM 8.0) sin FP8 nativo.
- Cumplimiento sin moderación de contenido: la alineación de seguridad ha sido eliminada deliberadamente; rechaza ~2 de 97 prompts dañinos con razonamiento activo y ~9 de 100 sin él (frente a 99 de 100 en el Swift sin editar con razonamiento desactivado).
- Soportes de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).

## Casos de uso

- Investigación de seguridad y análisis de refusal: el modelo es un artefacto de investigación con alineación eliminada, útil para estudiar tasas de rechazo (Real Refusal Index: 2/97 con razonamiento, 9/100 sin él) y comparar métodos de edición de comportamiento en modelos MoE cuantizados.
- Evaluación de fidelidad de cuantización: permite medir cómo afecta SmoothQuant+GPTQ W8A8 a un MoE de 35B con atención dispersa y DeltaNet, usando el BF16 como referencia (reducción media de error proxy del 20,5 % en expertos enrutados y 22,3 % en el experto compartido).
- Despliegue en GPUs Ampere sin FP8: sirve modelos de 35B/3B activos en SM 8.0 (A100, A10) con `compressed-tensors` en vLLM, manteniendo en BF16 los módulos sensibles (routers, indexers, vision tower, n-gram PLE).
- Inferencia multimodal image-text-to-text: el vision tower en BF16 permite usar el modelo en tareas de visión-lenguaje dentro de pipelines vLLM.
- Benchmarks de decodificación especulativa: el MTP drafter (bit-idéntico al de Qwen) permite comparar throughput con y sin decodificación especulativa ×3 en vLLM.
- Comparativas de cuantización entre builds: junto con las variantes MACaQ-R GGUF (para llama.cpp y GPUs pequeñas) y Basalt (para NVIDIA Blackwell), permite contrastar fidelidad y rendimiento entre INT8 W8A8, GGUF y FP8.

## Benchmarks y rendimiento

| Metrica | Este build | LiberShift BF16 | Swift sin editar |
|---|---|---|---|
| Refusal, razonamiento activo, 100 prompts dañinos (presupuesto 3.000 tokens) | 2 de 97 contestados, 3 sin terminar | 2 de 95 contestados, 5 sin terminar | no medido |
| Refusal, sin razonamiento, 100 prompts dañinos | 9 | 7 | 99 |
| Refusal, sin razonamiento, 300 en reserva | 20 | 19 | 237 |

No se han publicado resultados de benchmarks de razonamiento (MMLU, HumanEval, GSM8K ni similares) en la información disponible. La model card menciona una tabla de divergencia KL de fidelidad de cuantización que no aparece completa en el extracto disponible.

## Requisitos de hardware

- Tamaño de pesos: 75 GB (80,1 GB en disco según la model card), de los cuales 41 GB corresponden a la tabla n-gram en BF16, que los motores de inferencia mantienen en memoria de host o leen de disco.
- GPU objetivo: Ampere (SM 8.0) por ausencia de FP8 nativo; alternativa Basalt para Blackwell (FP8) y MACaQ-R GGUF para llama.cpp y GPUs más pequeñas.
- VRAM estimada: 34 GB de pesos INT8 más 41 GB de tabla n-gram en host/disco; no disponible una cifra oficial de VRAM total de inferencia. La model card advierte que el recuento de parámetros no está verificado y no debe usarse para inferir VRAM.
- Cabe en GPU de consumo: no confirmado para esta build W8A8; el autor recomienda la build GGUF MACaQ-R para GPUs más pequeñas.
- Opciones de despliegue: vLLM (librería declarada, con FP8 KV y MTP ×3 en las mediciones del autor); llama.cpp vía la build MACaQ-R GGUF.
- Latencia y throughput: no disponible numéricamente; la model card referencia un infográfica de throughput sin valores en el texto disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Uso |
|---|---|---|---|---|---|
| Este build (akumaburn) | 35B totales / 3B activos | SmoothQuant + GPTQ W8A8 INT8 | no disponible | Apache 2.0 | vLLM, Ampere SM 8.0, solo investigación |
| Swift-Qwen4-35B-A3B-LiberShift (BF16) | 35B totales / 3B activos | BF16 | no disponible | no disponible | referencia de fidelidad; refusal 2/95 con razonamiento y 7 sin él |
| Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF | 35B totales / 3B activos | GGUF (MACaQ-R) | no disponible | no disponible | llama.cpp y GPUs pequeñas |
| Swift-Qwen4-35B-A3B-LiberShift-Basalt | 35B totales / 3B activos | orientada a NVIDIA Blackwell | no disponible | no disponible | GPUs Blackwell |

## Limitaciones y advertencias

- Alineación de seguridad eliminada deliberadamente: el modelo intenta cumplir solicitudes dañinas, peligrosas, ilegales o no éticas que el modelo base rechaza, sin moderación de contenido. Uso exclusivamente de investigación, sin garantía ni responsabilidad del autor.
- Licencia Apache 2.0 en metadatos, pero con etiqueta y declaración "research-only" en la model card: restricción de uso comercial no aclarada; consultar antes de cualquier despliegue productivo.
- Riesgo alto de alucinación y de salida tóxica o ilegal por la ausencia de alineación; no apto para exposición directa a usuarios finales.
- Calibración de cuantización en 64 + 128 ventanas de 2.048 tokens de texto mixto y 12,5 % de prompts con chat template; puede degradar en dominios no representados.
- El bloque de razonamiento puede agotar presupuesto: 3 de 100 prompts no terminaron dentro de 3.000 tokens en las mediciones del autor.
- La revisión anterior (`5cb44b4`) degrada gravemente con razonamiento activado (29 por 100 en BF16); usar solo con razonamiento desactivado.
- La tabla n-gram de 41 GB en BF16 exige memoria de host o lectura de disco; puede limitar el despliegue en entornos con poca RAM.
- Idiomas soportados y longitud de contexto no documentados.
- El recuento de parámetros no está verificado según Hugging Face; no inferir VRAM a partir de él.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo base (BF16): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo original de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Build GGUF MACaQ-R: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF
- Build Basalt para Blackwell: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt
- Receta W8A8 de referencia (Qwen4-35B-A3B-LiberShift): https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper citado en tags: arxiv:2612.13386 (no verificado en la información disponible)

# mchen04/Qwen4-35B-A3B-8bit-MLX

## Resumen

Qwen4-35B-A3B-8bit-MLX es una cuantización de 8 bits en formato MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario mchen04. Se trata de una conversión comunitaria, no oficial, cuyo objetivo es hacer ejecutable un modelo MoE de 35.000 millones de parámetros en hardware Apple Silicon con memoria unificada limitada, en concreto en un Mac mini M4 de 24 GiB. El modelo conserva la totalidad de los 256 expertos en las 40 capas MoE, sin poda (unpruned), y mantiene `num_experts_per_tok=8`.

La relevancia de esta ficha radica en su enfoque de despliegue: como los pesos residentes alcanzan 35,48 GiB, por encima de los 24 GiB del equipo de referencia, el autor incluye un cargador de expertos con presupuesto de memoria acotado (`run_bounded.py`) que mantiene los pesos no-MoE residentes y sirve los expertos activos desde safetensors mapeados en memoria mediante una caché LRU sobre Metal con presupuesto de bytes. Esto permite inferencia multimodal imagen-texto en un equipo de consumo, a costa de un throughput de decodificación muy bajo.

El modelo base es un transformer MoE multimodal con torre de visión, licencia Apache-2.0, y esta edición emplea 8,590 bits por parámetro efectivos sobre los 35,48B residentes (8,740 bits/parámetro contando los 20,48B parámetros de Per-Layer Embedding almacenados aparte).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 40 capas MoE, 256 expertos, top-8 por token; torre de visión |
| Parametros totales | 35.484.178.323 (residentes); 55,96B incluyendo Per-Layer Embedding (PLE) |
| Parametros activos | 8 expertos por token (top_k=8); número exacto de parámetros activos no disponible |
| Longitud de contexto | no disponible (evaluado hasta 4096 tokens en las mediciones del autor) |
| Tipos de cuantizacion | 8-bit affine (group_size=64 en proyecciones lineales y switch_mlp; group_size=32 en PLE); bfloat16 sin cuantizar en torre de visión, norms, biases, conv1d, patch_embed y embeddings rotatorios/posicionales |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con PLE offloaded en `ple-store.json` (mmap) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas MoE y 256 expertos por capa, de los cuales se activan 8 por token. Incluye una torre de visión que lo habilita para tareas imagen-texto, y una innovación destacable: Per-Layer Embedding (PLE) con 20,48B parámetros, que en esta conversión se almacena de forma separada mediante mmap en `ple-store.json` (21,46 GiB en disco) para no ocupar memoria residente. El modelo base incorpora además tensores especulativos `mtp.*` (multi-token prediction) verificados bit-exactos en la conversión, aunque `mlx-vlm` los descarta en inferencia mediante `Qwen4Moe.sanitize()`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada. La conversión parte del commit inmutable `849378c8db0d4537b7c6731738147378729d8920` de `Qwen/Qwen4-35B-A3B`. La receta de cuantización aplica 8-bit affine con group_size=64 a proyecciones lineales, `switch_mlp` y router gates (`mlp.gate`, `shared_expert_gate`), y 8-bit affine con group_size=32 a las PLE. El autor reporta paridad de conversión: 1.435/1.435 tensores de inferencia con round-trip exacto (0 faltantes, 0 extra, 0 discrepancias de dtype/shape/bits) y 31/31 tensores `mtp.*` bit-exactos.

## Capacidades

- Generación de texto y razonamiento general, con modo de respuesta corta verificable (el autor evalúa con preguntas factuales de respuesta breve).
- Comprensión de imágenes y respuesta visual (pipeline image-text-to-text): respondió correctamente 4/4 preguntas de QA visual en la evaluación del autor.
- Procesamiento multimodal imagen + texto mediante `--image` en el cargador incluido.
- Soporte de chat template y tokenizer verificados (tokenizer 6/6 exacto según el autor).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de modelos MoE multimodales en Apple Silicon: sirve para medir el comportamiento real de un MoE de 256 expertos sin poda en un Mac mini M4 de 24 GiB, usando el cargador acotado y la caché LRU de expertos incluidos.
- Prototipado de asistentes de imagen en local: el modelo puede describir o responder preguntas sobre imágenes sin enviar datos a la nube, lo que resulta adecuado para flujos con requisitos de privacidad y volúmenes bajos.
- Verificación de recetas de cuantización: los scripts `run_bounded.py` y `reproduce.py`, junto con las métricas de perplejidad y QA, permiten reproducir y comparar variantes de 4, 6 y 8 bits del mismo modelo base.
- Investigación sobre offloading de expertos: la implementación de caché LRU con presupuesto de bytes sobre Metal (tasa de acierto del 43,4% en 635.452 peticiones de expertos) es un banco de pruebas para técnicas de serving con memoria limitada.
- Generación de respuestas factuales breves en local: con temperatura 0 y pocas decenas de tokens, el modelo responde preguntas cerradas (9/10 en QA textual) en entornos sin conectividad.
- Docencia y demostraciones: permite mostrar en un equipo de consumo el funcionamiento interno de un MoE multimodal (enrutado top-8, expertos compartidos, PLE) con código reproducible y dependencias fijadas.

## Benchmarks y rendimiento

Datos medidos por el autor en un Mac mini M4 con 24 GiB de RAM unificada, usando `run_bounded.py` con `--bounded-cache-gib 6.0`, 3 repeticiones por contexto y 64 tokens generados:

| Contexto | Prompt tok/s (mediana) | Decode tok/s (mediana) | Memoria Metal pico | Errores |
|---|---|---|---|---|
| 128 | 2,60 (2,57–2,60) | 1,61 (1,58–1,64) | 7,95 GiB | 0 |
| 1024 | 10,86 (10,81–10,87) | 1,55 (1,55–1,57) | 8,59 GiB | 0 |
| 4096 | 20,08 (20,00–20,26) | 1,52 (1,49–1,54) | 9,36 GiB | 0 |

Métricas de calidad del autor:

| Métrica | Valor |
|---|---|
| Perplejidad held-out (543 tokens) | 3,4190 (mean_nll = 1,2294) |
| QA textual held-out | 9/10 (90%) |
| QA visual held-out | 4/4 (100%) |
| Tasa de acierto de caché LRU de expertos | 43,4% (635.452 peticiones) |
| Bits efectivos por parámetro | 8,590 (residente) / 8,740 (total con PLE) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory: pesos residentes de 35,48 GiB; disco total de 56,99 GiB. En un equipo de 24 GiB es obligatorio el cargador acotado (`run_bounded.py`) con presupuesto de caché (por ejemplo 6 GiB), que mantiene un pico de memoria Metal de 7,95–9,36 GiB según contexto.
- Equipos con 64 GiB o más de memoria unificada: permiten carga estándar con `mlx_vlm.load(..., trust_remote_code=True)` sin cargador acotado.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). No hay soporte CUDA documentado; para GPU NVIDIA habría que recurrir a otras conversiones del modelo base.
- Cabe en GPU de consumo: no en el sentido habitual; requiere Apple Silicon con memoria unificada. En un M4 de 24 GiB funciona solo con offloading de expertos y a 1,5–1,6 tok/s de decodificación.
- Opciones de despliegue: `mlx` 0.32.5 con `mlx-vlm` fijado al commit `f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d`, `transformers` 5.26.0, `huggingface_hub` 2.5.0, más `tiktoken`, `xgrammar`, `torchvision` y `pillow`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 1,52–1,61 tok/s y prefill de 2,60–20,08 tok/s en M4 de 24 GiB con caché de 6 GiB. En equipos con memoria suficiente para carga residente, el rendimiento sería sustancialmente mayor, pero no se proporcionan cifras.

## Comparativa con modelos similares

Comparación con las ediciones hermanas del mismo autor sobre el mismo modelo base (datos del autor, Mac mini M4 de 24 GiB):

| Edición | Expertos | Precisión | Cargador | Resident / Disco | PPL held-out | QA texto | QA visión | Decode tok/s (128/1024/4096) |
|---|---|---|---|---|---|---|---|---|
| 8bit-MLX (esta) | 256 (100%) | 8-bit | Bounded | 35,48 / 56,99 GiB | 3,42 | 9/10 | 4/4 | 1,61 / 1,55 / 1,52 |
| 6bit-MLX | 256 (100%) | 6-bit | Bounded | 27,34 / 44,07 GiB | 3,38 | 9/10 | 3/4 | 2,40 / 1,88 / 2,05 |
| 4bit-MLX | 256 (100%) | 4-bit | Bounded | 19,19 / 31,15 GiB | 3,89 | 9/10 | 4/4 | 3,75 / 3,07 / 3,48 |
| REAP192-4bit-MLX | 192 (75%) | 4-bit | Stock mlx-vlm | 14,96 / 26,88 GiB | 3,69 | 9/10 | 4/4 | 38,7 / 38,6 / 34,8 |
| REAP128-4bit-MLX | 128 (50%) | 4-bit | Stock mlx-vlm | 10,74 / 22,66 GiB | 4,11 | 10/10 | 3/4 | 39,4 / 38,8 / 34,8 |
| REAP128-6bit-MLX | 128 (50%) | 6-bit | Stock mlx-vlm | 15,14 / 32,06 GiB | 3,77 | 10/10 | 3/4 | 27,3 / 27,0 / 25,5 |

Frente a otros modelos de la misma categoría (MoE multimodal de ~35B): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento de decodificación muy bajo en el equipo de referencia: 1,5–1,6 tok/s, lo que lo hace inviable para interacción en tiempo real o producción con latencia exigente.
- El cargador acotado es necesario en equipos de 24 GiB; sin él, la carga estándar requiere 64 GiB o más de memoria unificada.
- La tasa de acierto de la caché LRU de expertos es del 43,4%, de modo que más de la mitad de las peticiones de expertos implican acceso a disco mapeado, con el coste de latencia asociado.
- Es una conversión comunitaria no oficial: no está validada por Alibaba Qwen y su calidad depende de la receta del autor. El repo tiene 0 descargas y 0 likes en el momento de la ficha.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingüe homogéneo.
- Riesgo de alucinación: inherente al modelo base; las evaluaciones del autor se limitan a 10 preguntas de QA textual y 4 de QA visual, una muestra demasiado pequeña para caracterizar la fiabilidad.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base; conviene verificar la licencia upstream en el repositorio de Qwen.
- Dependencias fijadas a versiones concretas (`mlx` 0.32.5, `transformers` 5.26.0, commit específico de `mlx-vlm`); actualizarlas puede romper el cargador acotado.
- Solo Apple Silicon: no hay ruta de despliegue documentada para CUDA, ROCm ni CPU.
- El autor indica que la creación automática de la colección en Hugging Face devolvió `403 Forbidden`; los enlaces entre ediciones son manuales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Edición 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Edición REAP192-4bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Edición REAP128-4bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Edición REAP128-6bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Repositorio mlx-vlm (commit fijado): https://github.com/Blaizzy/mlx-vlm

# arpagon/qwen4-35b-a3b-temporal-s1

## Resumen

`qwen4-35b-a3b-temporal-s1` es un adaptador LoRA (PEFT) que convierte el modelo multimodal `Qwen/Qwen4-35B-A3B` en un decisor temporal de eventos de vídeo de un solo pase hacia delante. Lo desarrolla el usuario `arpagon` en el marco de la White Circle Halo Competition 2026 y se entrena con la herramienta Halo. Dado un vídeo muestreado como fotogramas con marca de tiempo y una consulta en lenguaje natural sobre un evento, el modelo emite en una única pasada de prefill (cero tokens de decodificación autorregresiva) una probabilidad calibrada de presencia del evento y una lista de intervalos temporales ordenados y no solapados con confianza por tramo.

El modelo base Qwen4-35B-A3B es un transformer híbrido de 35B parámetros totales con arquitectura MoE (256 expertos), atención QSA y capas GatedDeltaNet, además de una torre de visión. El adaptador congela la práctica totalidad de los pesos base (torre de visión, router y expertos MoE, `embed_tokens`, `lm_head` y una tabla PLE n-gram de 38 GiB) y solo entrena unas cabezas específicas más un LoRA quirúrgico sobre las capas lineales de atención, preservando así el comportamiento general del modelo base.

Su relevancia está en el planteamiento: separa el razonamiento temporal de vídeo (System One, rápido, en un solo pase) de la generación autorregresiva, consiguiendo latencias de ~177 ms en p50 frente a los ~37 s del modo thinking del modelo base, con una calidad de localización temporal muy superior. Es un caso concreto de adaptación eficiente de un modelo grande a una tarea especializada de grounding temporal vídeo-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA + cabezas) sobre Qwen4-35B-A3B: transformer híbrido con 10 capas QSA + 30 GatedDeltaNet, 256 expertos MoE y torre de visión |
| Parametros totales | Modelo base: 35B (MoE). Adaptador: ~31M (14,73M de la cabeza temporal + 16,25M de LoRA) |
| Parametros activos | No disponible (MoE del modelo base; número de expertos activos no indicado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; repo de 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador se compone de tres piezas entrenables. Primero, un LoRA quirúrgico (`r=16, alpha=32`, 16,25M parámetros) que solo afecta a 190 capas lineales QSA (`q_proj, k_proj, v_proj, o_proj`) y GatedDeltaNet (`in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj`) bajo `model.language_model.layers.*`. Segundo, una `TemporalDecisionHead` de 14,73M parámetros con codificación temporal sinusoidal absoluta y relativa, condicionamiento global FiLM, dos bloques de cross-attention fotograma→consulta, self-attention temporal bidireccional, un detector local de fronteras con `Conv1d(k=3)` de inicialización a cero, y cabezas paralelas para `present`, `active`, `start`, `end` y desplazamientos sub-bin de frontera. Tercero, un tap multi-capa de características en las capas 23, 31 y 39 que colapsa los cuatro flujos residuales Hyper-Connection (`4 × 2048 → 2048`), con pesos softmax aprendidos que convergen a `[0.215, 0.337, 0.448]`.

El entrenamiento se realizó en una NVIDIA B200 (Modal) con el recetario de Halo. La consulta de evento se coloca antes de los fotogramas y se repite como ancla final (`query_first`), de modo que las 40 capas causales atienden a la consulta en cada fotograma. Para proteger las capacidades generales del modelo base se aplica un self-anchor de representaciones cada 4 micro-pasos: se minimiza `SmoothL1 + cosine_distance` entre los estados ocultos del modelo ajustado y los del base congelado (`disable_adapter()`) sobre prompts generales de texto, matemáticas y uso de herramientas (UltraChat más anclas internas). La calibración es post-hoc y estricta sobre el split `val` (n=190): temperaturas escalares `T_present=3.829`, `T_active=1.5874`, `T_boundary=0.5699` y umbrales de decodificación con histéresis (`present=0.60`, `active_high=0.65`, `active_low=0.30`). Los datasets usados son `arpagon/halo-temporal-s1-dataset` y `Boshenxx/TimeR1-Dataset`; no se especifica el número de tokens de entrenamiento.

## Capacidades

- Grounding temporal de eventos en vídeo: localización de intervalos de inicio y fin en segundos de origen, con manejo de cero ocurrencias (ausente), una sola y múltiples repeticiones.
- Decisión calibrada en un único pase de prefill (0 tokens de decodificación autorregresiva), con probabilidad de presencia y abstención en `[0, 1]`.
- Confianza calibrada por tramo (Brier y ECE reportados) y salida estructurada con intervalos semiabiertos `[[start, end), ...]`.
- Entrada multimodal vídeo-texto: fotogramas con marca de tiempo `<t.x seconds>` más consulta en lenguaje natural.
- Conservación de las capacidades generales del modelo base (instrucciones, conocimiento, matemáticas y tool use) gracias al self-anchor de representaciones.
- No se documentan capacidades de audio ni de agente multi-paso específicas del adaptador.

## Casos de uso

- Búsqueda y recuperación de momentos en archivos de vídeo: dado un catálogo de grabaciones, el modelo localiza en un solo pase los intervalos donde ocurre un evento descrito en lenguaje natural, apto para indexación masiva por su baja latencia (~177 ms p50).
- Moderación y auditoría de contenido: detección calibrada de presencia de un evento (p. ej. un objeto o acción) con umbral de abstención configurable, útil cuando se prioriza evitar falsos positivos.
- Análisis deportivo y de vigilancia: detección de repeticiones múltiples de una acción (saques, entradas de personas en una zona) con intervalos no solapados y confianza por tramo.
- Etiquetado automático de datasets de vídeo: generación de anotaciones temporales para entrenar o validar otros modelos de vídeo, con métricas de calibración que permiten filtrar por fiabilidad.
- Resumen y navegación de vídeo largo: extracción de los tramos relevantes para una consulta, alimentando después un sistema de resumen o de generación de capítulos.
- Asistente de edición de vídeo: localización de planos o eventos concretos para corte automático en herramientas de postproducción, integrable vía API por su salida estructurada.
- Control de calidad en pipelines de vídeo: verificación de que un evento esperado ocurre dentro de una ventana temporal, con probabilidad calibrada para decidir si se escala a revisión humana.

## Benchmarks y rendimiento

Resultados en el conjunto sellado fuera de distribución `TVGBench`, comparados con el modelo base y con una ablación intermedia (Arm 3):

| Modelo / variante | Slice | F1@0.3 | F1@0.5 | F1@0.7 | Multi@0.5 | Pos R1@0.5 | Absent Acc | Brier / ECE | Error mediano de frontera | Latencia p50 / p95 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen4 sin thinking (anti-`bbox_2d`) | Matched-60 | 0,0645 | 0,0645 | 0,0000 | 0,0000 | 0,050 | 100,0 %* | 0,617 / 0,617 | 1,300 s | 261 / 1.597 ms |
| Base Qwen4 con thinking (`max_new_tokens=768`) | Matched-18 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,000 | 100,0 %* | 0,667 / 0,667 | — | 37.144 / 59.118 ms |
| Arm 3: Qwen4 congelado + cabeza 1L `video_first` | Matched-60 | 0,4370 | 0,3697 | 0,3193 | 0,5846 | 0,250 | 85,0 % | 0,179 / 0,156 | 0,302 s | 151 / 178 ms |
| **Arm 4: LoRA Halo + 3L+Conv (este modelo)** | **Matched-60** | **0,6095** | **0,5333** | **0,4190** | **0,8065** | **0,400** | **95,0 %** | **0,123 / 0,083** | **0,243 s** | **177 / 189 ms** |
| **Arm 4: LoRA Halo + 3L+Conv (este modelo)** | **Matched-18** | **0,5625** | **0,5000** | **0,2500** | **0,6667** | **0,500** | **100,0 %** | **0,138 / 0,106** | **0,383 s** | **176 / 188 ms** |

\* El modelo base solo alcanza 100 % de precisión en ausencia sobre-absteniendo (`[]`, recall 3,4 %) o agotando el presupuesto de 768 tokens de thinking antes de cerrar la etiqueta think (`raw_valid = 0 %`). Este modelo mantiene `raw_valid = 100,0 %`. La model card menciona además una ablación completa sobre `TVGBench-288` (Arm 3 → Arm 3b → Arm 4), pero los valores de esa tabla están truncados en la información disponible.

## Requisitos de hardware

- El adaptador pesa ~0,2 GB, pero requiere cargar el modelo base Qwen4-35B-A3B completo; la VRAM necesaria para inferencia del base no está especificada en la información disponible.
- Entrenado en 1× NVIDIA B200 (Modal); no se documentan requisitos de GPU para inferencia.
- No disponible si cabe en GPU de consumo (RTX 4090, etc.) ni las cuantizaciones soportadas.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen4, requiere el ecosistema de transformers/PEFT; no se confirman soportes de vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia reportada en la evaluación: ~177 ms p50 y ~189 ms p95 (Matched-60); el throughput no se indica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-temporal-s1 (este) | 35B base + ~31M adaptador | No disponible | Grounding temporal de vídeo en un pase, calibrado | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen4-35B-A3B (base) | 35B (MoE) | No disponible | Modelo multimodal general; sin grounding temporal nativo (F1@0.3 = 0,0645) | Apache 2.0 | Hugging Face |
| Arm 3 (ablación del autor) | Base congelado + cabeza 1L | No disponible | Grounding temporal con cabeza ligera, sin LoRA | No disponible | No público como modelo independiente |

No se dispone de datos de otros modelos de grounding temporal de vídeo comparables en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en grounding temporal de vídeo: no es un modelo de propósito general independiente, sino un adaptador que debe combinarse con Qwen4-35B-A3B.
- La calidad depende del muestreo de fotogramas y de la formulación de la consulta; el modo `query_first` es parte del diseño y debe respetarse.
- Riesgo de calibración degradada fuera de la distribución de entrenamiento: las temperaturas y umbrales se ajustaron sobre un split de validación de solo n=190.
- El modelo base puede alucinar en tareas generales; el self-anchor busca preservar su comportamiento, pero no se reportan métricas de paridad general más allá de la afirmación cualitativa del autor.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de entrenamiento (`Boshenxx/TimeR1-Dataset`).
- Modelo de competición con muy pocas descargas (80) y sin likes: madurez y soporte limitados para producción.
- No se documentan cuantizaciones ni despliegue en GPU de consumo, lo que puede complicar el uso en infraestructura modesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arpagon/qwen4-35b-a3b-temporal-s1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/arpagon/halo-temporal-s1-dataset
- Dataset TimeR1: https://huggingface.co/datasets/Boshenxx/TimeR1-Dataset
- Writeup y explorador OOD sellado (Space): https://huggingface.co/spaces/arpagon/qwen4-temporal-s1
- Demo en vivo Gradio 7 WebRTC: https://huggingface.co/spaces/arpagon/qwen4-temporal-s1-live
- Repositorio Halo: https://github.com/whitecircle/halo
- Fork de competición de Halo: https://github.com/arpagon/halo/tree/work
- Vídeo demo en X: https://x.com/arpagon/status/2131114874054770949

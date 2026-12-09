# arpagon/qwen4-35b-a3b-temporal-s1

## Resumen

`qwen4-35b-a3b-temporal-s1` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen4-35B-A3B` (Apache-2.0) desarrollado por el usuario `arpagon` para la competicion White Circle Halo Competition 2026, en la pista de post-entrenamiento `ft-hf`. El modelo convierte el LLM base en un decisor temporal de eventos de video de tipo "System One": dado un video muestreado como fotogramas con marca de tiempo y una consulta de evento en lenguaje natural, produce en un unico pase de prefill (cero tokens de decodificacion autoregresiva) una probabilidad calibrada de presencia del evento y una lista de intervalos temporales ordenados y no solapados con confianza por tramo.

El modelo resuelve el problema del "video-temporal grounding" (localizacion temporal de eventos en video) sin recurrir a generacion autoregresiva de texto, lo que reduce drasticamente la latencia frente a enfoques de razonamiento extendido. Mantiene las capacidades generales del base (instrucciones, conocimiento, matematicas, tool-use) gracias a un anclaje de estados ocultos contra el modelo congelado. El adaptador pesa aproximadamente 0,2 GB y suma unos 31M de parametros entrenables entre cabeza y LoRA.

La relevancia actual reside en su enfoque hibrido: combina una cabeza de decision calibrada con un LoRA quirurgico sobre las capas lineales del modelo de lenguaje, dejando congelados el tower de vision, el router y expertos MoE, `embed_tokens`, `lm_head` y la tabla PLE de n-gramas de 38 GiB. Es un ejemplo de adaptacion eficiente en parametros para una tarea perceptiva-temporal concreta sin degradar el comportamiento generalista del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) + cabeza de decision temporal sobre Qwen4-35B-A3B (hibrido: 10 capas QSA + 30 capas GatedDeltaNet + 256 expertos MoE) |
| Parametros totales | No disponible para el adaptador; el base Qwen4-35B-A3B es MoE de 35B (segun nomenclatura) |
| Parametros activos | No disponible (base MoE, no se especifica en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen4) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); repositorio de 0,2 GB |

Parametros del adaptador desglosados segun la model card:

| Componente | Parametros | Tamano aproximado |
|---|---|---|
| `TemporalDecisionHead` | 14,73M | ~57 MB |
| LoRA de lenguaje (r=16, alpha=32) | 16,25M | ~63 MB |
| Total adaptador | ~31M | ~120 MB (repo 0,2 GB) |

## Arquitectura y entrenamiento

El base Qwen4-35B-A3B es un transformer hibrido con 40 capas causales: 10 capas de atencion QSA (query self-attention) y 30 capas GatedDeltaNet (atencion lineal/SSM-like), con 256 expertos MoE y un mecanismo de Hyper-Connection con `hc_count=4` flujos residuales de dimension 2048. El adaptador introduce tres piezas: (1) un esquema de prefill condicionado por consulta (`query_first`), donde la consulta de evento precede a los fotogramas intercalados con marcas de tiempo `<t.x seconds>` y se repite como ancla de confirmacion final, de modo que las 40 capas atienden la consulta en cada fotograma; (2) un tap de caracteristicas multi-capa en las capas 23, 31 y 39 (`[-17, -9, -1]`) que colapsa diferenciablemente los 4 flujos Hyper-Connection (`4 x 2048 -> 2048`) en capas intermedias y usa `last_hidden_state` en la capa 39, con pesos softmax aprendidos que convergen a `[0.215, 0.337, 0.448]`; y (3) una `TemporalDecisionHead` de 14,73M de parametros con codificacion sinusoidal absoluta y relativa de tiempo, condicionamiento global FiLM, 2 bloques de cross-attention fotograma->consulta, self-attention temporal bidireccional, un detector de fronteras local `Conv1d(k=3)` con residual depthwise de inicializacion cero, y cabezas paralelas de `present`, `active`, `start`, `end` y `boundary_offsets` sub-bin.

El LoRA quirurgico (16,25M, `r=16, alpha=32`) se aplica exclusivamente a 190 capas lineales QSA (`q_proj, k_proj, v_proj, o_proj`) y GatedDeltaNet (`in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj`) bajo `model.language_model.layers.*`. Se congelan el tower de vision, `indexer.index_qk_proj`, router y expertos MoE, `embed_tokens`, `lm_head` y la tabla PLE de n-gramas de 38 GiB. Para preservar el comportamiento general se aplica un ancla de auto-representacion contra el base congelado (`disable_adapter()`) cada 4 micro-pasos, minimizando `SmoothL1 + cosine_distance` sobre prompts de texto general, matematicas y tool-use (UltraChat + anclas internas). El entrenamiento se realizo en 1x NVIDIA B200 (Modal) con el framework Halo (`scripts/training/temporal_decision.py`). La calibracion post-hoc usa temperaturas escalares (`T_present=3.829`, `T_active=1.5874`, `T_boundary=0.5699`) y umbrales de decodificacion con histeresis (`present=0.60`, `active_high=0.65`, `active_low=0.30`) ajustados estrictamente sobre el split de validacion (`n=190`). Los datasets de entrenamiento son `arpagon/halo-temporal-s1-dataset` y `Boshenxx/TimeR1-Dataset`.

## Capacidades

- Grounding temporal de eventos en video: localiza intervalos `[[start, end), ...]` en segundos de origen con confianza calibrada por tramo.
- Manejo de 0, 1 o multiples ocurrencias repetidas de un evento en el mismo video.
- Abtencion calibrada: probabilidad `p_present` de presencia global del evento, con capacidad de devolver lista vacia cuando el evento no aparece.
- Inferencia en un unico pase de prefill (0 tokens de decodificacion), lo que reduce latencia frente a enfoques de razonamiento autoregresivo.
- Generacion de texto general, conocimiento, matematicas y tool-use preservados a paridad con el base Qwen4-35B-A3B gracias al ancla de estados ocultos.
- Procesamiento de video-text-to-text: entrada multimodal de fotogramas con marcas de tiempo y consulta textual.
- Calibracion de probabilidades (Brier y ECE reportados), util para umbrales de decision en produccion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Moderacion de contenido en video: el modelo detecta la presencia y los intervalos exactos de eventos como violencia o desnudos en un unico pase, con `p_present` calibrada para fijar umbrales de revision humana; su latencia p50 de ~177 ms en B200 permite procesar lotes grandes.
- Analisis deportivo automatizado: localizar intervalos de acciones (goles, faltas, saques) en retransmisiones mediante consultas en lenguaje natural, devolviendo tramos con confianza por ocurrencia repetida.
- Indexacion y busqueda semantica de archivos audiovisuales: generar metadatos temporales de eventos para catalogos de video, aprovechando la salida estructurada de intervalos no solapados.
- Vigilancia y analitica de video: detectar aparicion de objetos o personas en grabaciones de camaras, con abtencion calibrada para evitar falsos positivos en escenas sin el evento.
- Automatizacion de resumenes de reuniones o clases: localizar segmentos donde se discute un tema concreto (por ejemplo, "se habla de presupuesto") para recortar clips automaticamente.
- Control de calidad en pipelines de video: verificar que un evento esperado aparece en un clip generado o editado, usando la probabilidad de presencia y los intervalos como senal de validacion.
- Investigacion en video-temporal grounding: servir como linea base reproducible (Apache-2.0) para comparar cabezas de decision calibradas frente a enfoques generativos, con ablaciones publicadas en la model card.

## Benchmarks y rendimiento

Resultados del `TVGBench` sellado fuera de distribucion, comparacion directa contra el base Qwen4 (segun model card):

| Modelo / variante | Slice | F1@0.3 | F1@0.5 | F1@0.7 | Multi@0.5 | Pos R1@0.5 | Absent Acc | Brier / ECE | Error frontera med. | Latencia p50 / p95 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen4 No-Think | Matched-60 | 0,0645 | 0,0645 | 0,0000 | 0,0000 | 0,050 | 100,0%* | 0,617 / 0,617 | 1,300 s | 261 / 1.597 ms |
| Base Qwen4 Thinking (`max_new_tokens=768`) | Matched-18 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,000 | 100,0%* | 0,667 / 0,667 | — | 37.144 / 59.118 ms |
| Arm 3: Qwen4 congelado + cabeza 1L `video_first` | Matched-60 | 0,4370 | 0,3697 | 0,3193 | 0,5846 | 0,250 | 85,0% | 0,179 / 0,156 | 0,302 s | 151 / 178 ms |
| **Arm 4: Halo LoRA + 3L+Conv (este modelo)** | **Matched-60** | **0,6095** | **0,5333** | **0,4190** | **0,8065** | **0,400** | **95,0%** | **0,123 / 0,083** | **0,243 s** | **177 / 189 ms** |
| **Arm 4: Halo LoRA + 3L+Conv (este modelo)** | **Matched-18** | **0,5625** | **0,5000** | **0,2500** | **0,6667** | **0,500** | **100,0%** | **0,138 / 0,106** | **0,383 s** | **176 / 188 ms** |

\*Los modelos base solo alcanzan 100% de precision en ausencia sobre-absteniendo (`[]`, recall 3,4%) o agotando el presupuesto de 768 tokens de thinking antes de cerrar la etiqueta think (`raw_valid = 0%`). Arm 4 mantiene `raw_valid = 100,0%`.

Ablacion completa sobre `TVGBench-288` sellado (segun model card):

| Configuracion (`n=288`) | F1@0.3 | F1@0.5 | F1@0.7 | Single@0.5 | Single@0.7 | Multi@0.5 | Pos R1@0.7 | Error med. | Charades@0.5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Arm 3 (congelado `video_first` 1L, 380 videos) | 0,4279 | 0,3013 | 0,2314 | 0,1825 | 0,1190 | 0,5318 | 0,2073 | 0,304 s | — |
| Arm 3b (congelado `query_first` 3L+Conv, 1.200 videos) | 0,5939 | 0,4924 | 0,3655 | 0,2323 | 0,1010 | 0,8268 | 0,2378 | 0,337 s | 0,5000 |
| Arm 4 (+ LoRA de lenguaje Halo + Self-Anchor) | 0,5917 | 0,4... (truncado en la informacion) | — | — | — | — | — | — | — |

## Requisitos de hardware

- El adaptador en si ocupa ~0,2 GB en safetensors; requiere cargar el base Qwen4-35B-A3B completo para inferencia.
- VRAM estimada: no disponible de forma explicita; depende de la cuantizacion del base MoE de 35B y de la memoria del tower de vision y de la tabla PLE de 38 GiB (congelada pero presente en el base).
- GPU de entrenamiento: 1x NVIDIA B200 (Modal) segun la model card.
- GPU recomendadas para inferencia: no disponibles en la informacion; por tamano del base, se requiere hardware de clase datacenter (A100/H100/B200) o cuantizacion agresiva para consumer.
- Cabe en consumer GPU: no disponible; el base MoE de 35B con tabla PLE de 38 GiB hace improbable su despliegue en GPUs de consumo sin cuantizacion extrema.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia medida en B200: p50 ~177 ms y p95 ~189 ms (Matched-60); ~176/188 ms (Matched-18). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | F1@0.5 (TVGBench Matched-60) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `qwen4-35b-a3b-temporal-s1` (este) | Base 35B MoE + ~31M adaptador | No disponible | Cabeza calibrada + LoRA, 1 pase | 0,5333 | Apache-2.0 | Hugging Face |
| Base Qwen4-35B-A3B (No-Think) | 35B MoE | No disponible | Generacion autoregresiva | 0,0645 | Apache-2.0 | Hugging Face |
| Base Qwen4-35B-A3B (Thinking) | 35B MoE | No disponible | Razonamiento extendido | 0,0000 | Apache-2.0 | Hugging Face |
| Arm 3 (Qwen4 congelado + cabeza 1L) | 35B MoE + cabeza | No disponible | Cabeza 1 capa, sin LoRA | 0,3697 | Apache-2.0 | No publicada como modelo independiente |

No se dispone de comparacion con modelos externos de video-temporal grounding (por ejemplo, TimeR1 u otros) en la informacion proporcionada; solo se comparan variantes internas del mismo base.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea (grounding temporal de eventos en video); no es un modelo generalista de video.
- Depende del base Qwen4-35B-A3B: hereda sus sesgos, riesgos de alucinacion y limitaciones de conocimiento.
- La calibracion (`T_present=3.829`, `T_active=1.5874`, `T_boundary=0.5699` y umbrales de histeresis) se ajusto sobre un split de validacion pequeno (`n=190`); puede no generalizar a dominios de video muy distintos.
- El rendimiento en `TVGBench-288` completo queda truncado en la informacion para Arm 4; no se puede verificar la mejora sobre Arm 3b en F1@0.5.
- Idiomas soportados no documentados; el comportamiento multilingue de la tarea de grounding no esta validado.
- Longitud de contexto y numero maximo de fotogramas no disponibles; videos largos pueden requerir muestreo que degrade la precision de fronteras.
- La tabla PLE de n-gramas de 38 GiB del base debe estar presente aunque este congelada, lo que encarece el despliegue.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publico en el contexto de una competicion y con 0 descargas y 0 likes en el momento de la ficha.
- No se documentan integraciones con motores de inferencia de produccion (vLLM, TGI); el despliegue requiere cargar PEFT manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arpagon/qwen4-35b-a3b-temporal-s1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/arpagon/halo-temporal-s1-dataset
- Dataset secundario: https://huggingface.co/datasets/Boshenxx/TimeR1-Dataset
- Framework Halo (fork de competicion): https://github.com/arpagon/halo
- Framework Halo (original): https://github.com/whitecircle/halo

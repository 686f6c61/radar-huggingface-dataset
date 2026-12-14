# MESteitieh/qwen3-vl-4b-jev-moe-router-lora

## Resumen

El modelo `qwen3-vl-4b-jev-moe-router-lora` es un adaptador LoRA de PEFT desarrollado por MESteitieh sobre el modelo base Qwen/Qwen3-VL-4B-Instruct. No se trata de un modelo generativo de propósito general, sino de un componente especializado dentro de un pipeline de conteo visual por ensembles: recibe una imagen y un prompt de conteo, y emite una puntuación de confianza calibrada en formato JSON para decidir cuántas llamadas paralelas realizar a un modelo mayor (Qwen3-VL-30B-A3B-Instruct) mediante perturbación de router MoE.

El adaptador se ha entrenado con White Circle Halo (OfflineGRPOTrainer, modo vision-language) para la competición White Circle Halo, pista de post-entrenamiento `ft-hf`. Su función es asignar un presupuesto de cómputo adaptativo: a mayor confianza estimada, menor número de llamadas al modelo grande, reduciendo coste sin degradar la precisión del conteo.

El repositorio contiene dos variantes: el adaptador raíz con `K_cap = 16` (época 2) y el subdirectorio `k5/` con `K_cap = 5` (época 1), ambos seleccionados sobre `orchestrator_dev_val` con N=50. Es relevante porque demuestra una arquitectura de enrutamiento adaptativo aplicada a modelos de visión-lenguaje, con resultados de validación publicados sobre 190 tareas disjuntas y 3 semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language Qwen3-VL-4B-Instruct |
| Parametros totales | no disponible (adaptador LoRA con r=32, alpha=64; tamano del repo 0.3 GB) |
| Parametros activos | no disponible (el modelo base es denso, no MoE; el "MoE" del nombre se refiere al ensemble de perturbaciones de router sobre el 30B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-4B-Instruct, un modelo vision-language de 4 mil millones de parámetros. Los módulos LoRA cubren `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con rango 32 y alpha 64. El entrenamiento se realizó con White Circle Halo (`scripts/training/grpo/offline.py`, `OfflineGRPOTrainer`, modo vision-language, commit `d18283633f241412d888c2d9a3c3858698be38bd`) mediante GRPO offline sobre dos datasets: `MESteitieh/halo-moe-jev-rollout-bank` y `Riseify/halo-counting-orchestrator-520`.

La innovación técnica central no reside en el adaptador en sí, sino en el esquema de decisión que aprende: el modelo inspecciona la imagen y el prompt de conteo, emite una confianza calibrada `c` en [0, 1] y asigna un tamaño de ensemble `K(c) = max(1, ceil((1 - c) * K_cap))`. Ese `K` se usa para generar K perturbaciones del router (`sigma=0.30`, `T=0.0`, modo selection-only) sobre Qwen3-VL-30B-A3B-Instruct, agregando las respuestas del ensemble. El adaptador raíz usa `K_cap = 16`; la ablación `k5/` usa `K_cap = 5` con presupuesto equiparable.

## Capacidades

- Estimación de confianza calibrada en [0, 1] para tareas de conteo visual, emitida como JSON.
- Asignación adaptativa de presupuesto de cómputo (número de llamadas al modelo grande) en función de la confianza.
- Procesamiento de imágenes junto con prompt de conteo (visión-lenguaje).
- Integración con pipelines de ensemble por perturbación de router MoE sobre Qwen3-VL-30B-A3B-Instruct.
- Soporte de dos presupuestos de cómputo: `K_cap = 16` (raíz) y `K_cap = 5` (`k5/`).
- No se documentan capacidades de tool calling, agentes, multilingüismo ni thinking mode en la información disponible.

## Casos de uso

- Conteo visual de objetos con coste controlado: el adaptador decide cuántas llamadas paralelas al 30B realizar según la dificultad estimada de la imagen, reduciendo el coste medio frente a un ensemble fijo de 16 llamadas.
- Procesamiento por lotes de inventario o stock: en imágenes de almacén o estanterías, el modelo asigna K bajo a escenas fáciles y K alto a escenas densas, manteniendo el error absoluto medio bajo.
- Control de calidad en líneas de producción: conteo de piezas en imágenes industriales con presupuesto de cómputo ajustable por turno o por criticidad.
- Investigación en enrutamiento adaptativo: servir como referencia reproducible para estudiar la relación entre confianza calibrada y presupuesto de ensemble en modelos vision-language.
- Ablación de presupuesto en despliegues con GPUs limitadas: la variante `k5/` permite comparar el equilibrio precisión-coste frente a la raíz `K_cap = 16`.
- Evaluación de calibración de confianza: el JSON de salida permite auditar la fiabilidad de las estimaciones antes de disparar llamadas costosas al modelo grande.
- Agricultura o recuento de cultivos: conteo de frutos o plantas en imágenes aéreas con asignación de cómputo según densidad estimada.

## Benchmarks y rendimiento

Resultados held-out sobre 190 tareas disjuntas x 3 semillas = 570 episodios (SLE = error de nivel de escala; MAE = error absoluto medio):

| Metodo | Llamadas medias al 30B | SLE 3D jars in-domain (N=100) | SLE 3D jars unseen (N=40) | SLE objetos 2D (N=50) | SLE global (N=190) | MAE global |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1x Greedy | 1.00 | 0.04349 | 0.02621 | 0.04085 | 0.03916 | 37.70 |
| 5x Temp (T=0.7) | 5.00 | 0.03436 | 0.03925 | 0.03696 | 0.03607 | 37.37 |
| 5x MoE Routed | 5.00 | 0.02820 | 0.02115 | 0.03746 | 0.02915 | 32.67 |
| 16x MoE Routed | 16.00 | 0.02691 | 0.02019 | 0.03023 | 0.02637 | 32.39 |
| Base Decision Model (K<=5) | 1.83 | 0.03168 | 0.02385 | 0.03536 | 0.03100 | 34.12 |
| GRPO Decision Model (K<=5, `k5/`) | 2.97 | 0.03048 | 0.02188 | 0.03808 | 0.03067 | 33.60 |
| Base Decision Model (K<=16) | 3.58 | 0.03007 | 0.02192 | 0.03236 | 0.02896 | 33.36 |
| GRPO Decision Model (K<=16, root) | 6.29 | 0.02801 | 0.02154 | 0.03666 | 0.02893 | 32.77 |

El adaptador raíz GRPO con K<=16 alcanza un SLE global de 0.02893 con 6.29 llamadas medias, frente a 16.00 llamadas del ensemble fijo 16x MoE Routed (SLE 0.02637). El adaptador `k5/` logra SLE 0.03067 con 2.97 llamadas, frente a 5.00 del 5x MoE Routed (SLE 0.02915).

## Requisitos de hardware

- El adaptador LoRA pesa 0.3 GB; requiere cargar el modelo base Qwen3-VL-4B-Instruct (aproximadamente 8 GB en fp16, 4 GB en int8, 2-3 GB en int4).
- El pipeline completo necesita además Qwen3-VL-30B-A3B-Instruct para las llamadas del ensemble; con K medio de 6.29 en la variante raíz, el coste efectivo es de ~6 llamadas por tarea.
- GPU recomendadas para el adaptador y el 4B: RTX 4090 (24 GB), A100 40/80 GB, H100. El 4B cabe en GPU de consumo con cuantización.
- El 30B-A3B (MoE con ~3B activos) requiere al menos 24 GB en cuantización agresiva; para fp16 se recomiendan A100 80 GB o H100.
- Opciones de despliegue: PEFT sobre transformers para el adaptador; vLLM o TGI para el modelo base; llama.cpp/Ollama no soportan directamente adaptadores PEFT de este tipo sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-vl-4b-jev-moe-router-lora (este) | LoRA sobre 4B | no disponible | Enrutador de confianza para ensembles MoE | apache-2.0 | Hugging Face (0 descargas) |
| Qwen3-VL-4B-Instruct | 4B | no disponible | VLM generativo de propósito general | no disponible | Hugging Face (oficial) |
| Qwen3-VL-30B-A3B-Instruct | 30B (3B activos) | no disponible | VLM MoE de gran escala | no disponible | Hugging Face (oficial) |
| Ensemble 16x MoE Routed (sin adaptador) | 30B x16 llamadas | no disponible | Baseline de conteo por ensemble fijo | apache-2.0 (pipeline) | reproducible con el repo |

No se dispone de comparativas con otros adaptadores de enrutamiento de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en conteo visual y asignación de presupuesto; no es un modelo generativo de propósito general.
- Requiere el pipeline completo (rollout bank, modelo 30B, perturbación de router) para funcionar según lo descrito; no es plug-and-play con transformers estándar.
- Los resultados publicados son del propio autor, sin revisión independiente; 0 descargas y 0 likes en Hugging Face en el momento de la ficha.
- El SLE en objetos 2D del adaptador raíz (0.03666) es peor que el del Base Decision Model K<=16 (0.03236), lo que sugiere degradación en esa categoría.
- Riesgo de alucinación en la estimación de confianza: una `c` mal calibrada puede asignar K=1 a tareas difíciles y degradar la precisión.
- No se documentan sesgos conocidos, idiomas soportados ni restricciones adicionales de licencia más allá de apache-2.0.
- La fecha de creación (2026-12-14) y la ausencia de tracción sugieren un artefacto de competición, no un modelo listo para producción.
- El rendimiento depende críticamente de la disponibilidad y del comportamiento del modelo 30B subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/MESteitieh/qwen3-vl-4b-jev-moe-router-lora
- Writeup Space: https://huggingface.co/spaces/MESteitieh/halo-moe-jev-writeup
- Rollout Bank & Counterfactual GRPO Dataset: https://huggingface.co/datasets/MESteitieh/halo-moe-jev-rollout-bank
- Benchmark de 520 tareas de imagen: https://huggingface.co/datasets/Riseify/halo-counting-orchestrator-520
- Código y fork de submission: https://github.com/MohammadESteitieh/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct

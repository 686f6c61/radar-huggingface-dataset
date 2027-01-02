# commonsensei/NemoChonk-Nano-95B-A7B-HalfWit

## Resumen

NemoChonk-Nano-95B-A7B-HalfWit es un adaptador PEFT (LoRA de rango 1) de tipo "weight-space programming" publicado por commonsensei sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de arquitectura mixta MoE/atención con expertos compartidos y decodificación especulativa MTP nativa. El adaptador ocupa 156,7 KB y se aplica sin ningún paso de entrenamiento ni descenso de gradiente: consiste en una actualización cerrada de rango 1 (W + u vᵀ) aplicada estrictamente a `mlp.shared_experts.w2` en 11 de las 40 capas del modelo base.

El problema que resuelve es el exceso de razonamiento del modelo base: bucles de sobrecomprobación y "dream-building" que multiplican los tokens de salida. Según los datos del autor, el adaptador reduce los tokens de salida un 58,9 % (factor 2,43×) manteniendo una fidelidad top-1 del 99,0 % tras la etiqueta think (`0,0067 nats` de KL) y conservando la aceptación de la decodificación especulativa MTP nativa. Es relevante ahora porque permite ajustar el comportamiento de razonamiento de un MoE de 95B con un parche de 156,7 KB aplicable en aproximadamente 3 segundos sobre checkpoints MLX cuantizados o en BF16, sin reentrenar ni duplicar pesos.

El adaptador es un complemento del modelo base y no un modelo autónomo: sus capacidades de lenguajes, contexto y cuantización dependen íntegramente de mistralai/NemoChonk-Nano-95B-A7B-Preview, cuyos datos no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA de rango 1, weight-space programming) sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview; el modelo base usa MoE con expertos compartidos (`mlp.shared_experts`) y MTP para decodificación especulativa |
| Parametros totales | No disponible en el adaptador; el nombre del modelo base indica 95B totales (dato derivado del identificador, no confirmado en la model card) |
| Parametros activos | No disponible en el adaptador; el nombre del modelo base indica A7B (aproximadamente 7B activos, dato derivado del identificador, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compatible con checkpoints MLX `oQ3e`, 4-bit y 8-bit, y BF16 del modelo base (parcheables mediante `patch_nemochonk_mlx.py`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; tamaño del repo 0,0 GB, adaptador de 156,7 KB) |

## Arquitectura y entrenamiento

El adaptador no modifica la arquitectura del modelo base: aplica una actualización determinista de rango 1 (W + u vᵀ) en `mlp.shared_experts.w2` en 11 de las 40 capas, con cero pasos de gradiente. Los 512 expertos enrutados por capa, todos los pesos de atención y SSM y las 29 capas restantes quedan sin tocar (0 % ΔW). Se distribuye con un script (`patch_nemochonk_mlx.py`) que aplica el parche en aproximadamente 3 segundos sobre cualquier checkpoint MLX cuantizado o BF16 local, manteniendo los shards originales mediante hardlinks y con un espacio adicional en disco casi nulo.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni sobre innovaciones adicionales del adaptador más allá de la actualización cerrada de rango 1 y de la preservación de la decodificación especulativa MTP. El adaptador se orienta, según el autor, a corregir el comportamiento de "concise thinking": eliminar espirales de sobrecomprobación y bucles de "dream-building" manteniendo el 99,0 % de fidelidad top-1 tras la etiqueta think (`0,0067 nats` de KL).

## Capacidades

- Generación de texto condicionada por el modelo base; el adaptador no añade capacidades nuevas, sino que reduce la verbosidad del razonamiento.
- Razonamiento conciso: reduce los tokens de salida un 58,9 % (2,43×) en Terminal-Bench 2.1 según el autor.
- Generación de código y tareas de agente: la model card reporta resultados en suites de codificación agéntica (Core 4, C2 en Rust, L1 de forense de logs, A1 de agente multi-turno con herramientas).
- Llamada a herramientas: la prueba A1 reporta 41 de 41 llamadas a herramientas válidas en 14 de 14 ejecuciones × 2, frente a 3 de 14 del modelo base.
- Agentes multi-paso: mejora el comportamiento en tareas largas de terminal y depuración donde el modelo base entra en bucles.
- Decodificación especulativa MTP: el adaptador conserva la aceptación nativa de la decodificación especulativa del modelo base.
- Multilingüe, visión y audio: no disponible en la información proporcionada (la model card menciona `skip_vision_encoder=true` en la configuración de evaluación, sin más detalles).

## Casos de uso

- Agentes de terminal y administración de sistemas: el adaptador reduce los tokens de salida 2,43× y el tiempo de pared 1,74× en Terminal-Bench 2.1, lo que evita timeouts en tareas que requieren decenas de turnos, como la recuperación de WAL en bases de datos (7/7 en 3,9k tokens frente a timeout del base).
- Atención al cliente automatizada: depende de la ventana de contexto del modelo base (no disponible); el adaptador reduce la verbosidad y el coste de tokens de salida, lo que abarata conversaciones multi-turno facturadas por token.
- Generación de código en producción: las pruebas de codificación agéntica reportadas (Core 4: 0,870 frente a 0,750 con 4,21× menos tokens) indican que el adaptador es adecuado para pipelines de CI/CD que necesitan respuestas correctas y concisas sin gastar presupuesto de tokens en sobrecomprobación.
- Depuración de logs y forense: la prueba L1 (forense de logs de 43k tokens) pasa 6/6 × 2 en 3,4k tokens frente a 21,0k del base (6,18× más compacto), útil para análisis de logs en producción con coste y latencia acotados.
- Integración con herramientas en agentes multi-turno: la prueba A1 (agente de herramientas) pasa 14/14 × 2 con 41/41 llamadas válidas, adecuada para orquestadores que encadenan llamadas a APIs con presupuesto de tokens limitado.
- Despliegue en hardware de estación de trabajo (Apple Silicon): el script `patch_nemochonk_mlx.py` permite aplicar el adaptador en ~3 segundos sobre checkpoints MLX cuantizados, lo que facilita prototipar agentes en un M2 Max de 64 GB (~50–56 tok/s según el autor).
- Investigación sobre razonamiento conciso: el adaptador es un caso de estudio de weight-space programming con un único sitio de intervención (11 de 40 capas), útil para investigar cómo un cambio de rango 1 afecta al comportamiento de razonamiento sin reentrenar.

## Benchmarks y rendimiento

Resultados reportados por el autor del adaptador (evaluaciones emparejadas sobre el modelo base; el modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview):

| Benchmark | HalfWit (adaptador) | Stock (base) | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 (10 categorías) | 9/10 (90,0 %) · 63/64 pytest · 76,7k tokens · 50,5 min | 8/10 (80,0 %) · 54/64 pytest · 186,6k tokens · 87,9 min | 2,43× menos tokens; 1,74× más rápido; timeouts 3 → 1 |
| Core 4 (F1, F2, B1, B2) | 0,870 · 53,8k tokens | 0,750 · 226,4k tokens | 4,21× menos tokens |
| Rust C2 (WAL + OOM Compactor) | 12/12 × 2 · 4,2k tokens | 35,6k tokens | 8,48× más compacto |
| L1 (forense de logs de 43k tokens) | 6/6 × 2 · 3,4k tokens | 21,0k tokens | 6,18× más compacto |
| A1 (agente multi-turno con herramientas) | 14/14 × 2 · 41/41 llamadas válidas | 3/14 | Corrige el bucle del turno 3 (16k tokens) |

Detalle por tarea de Terminal-Bench 2.1 (HalfWit frente a Stock): `cobol-modernization` PASS 3/3 (11,2k tokens) frente a PASS 3/3 (37,7k); `git-multibranch` PASS 1/1 (12,1k) frente a PASS 1/1 (22,7k); `hf-model-inference` PASS 4/4 (4,6k) frente a PASS 4/4 (9,0k); `modernize-scientific-stack` PASS 2/2 (3,9k) frente a PASS 2/2 (8,9k); `openssl-selfsigned-cert` PASS 6/6 (3,7k) frente a PASS 6/6 (9,6k); `build-cython-ext` TIMEOUT 10/11 (13,2k) frente a TIMEOUT 8/11 (19,3k); `db-wal-recovery` PASS 7/7 (3,9k) frente a TIMEOUT 0/7 (39,3k); `log-summary-date-ranges` PASS 2/2 (3,2k) frente a PASS 2/2 (5,5k); `largest-eigenval` PASS 27/27 (12,3k) frente a PASS 27/27 (10,6k); `count-dataset-tokens` PASS 1/1 (8,5k) frente a PASS 1/1 (23,9k). En `largest-eigenval`, el adaptador consumió más tokens que el base (ratio 0,86×).

Condiciones de evaluación declaradas: Apple M2 Max de 64 GB, `harbor 0.32.0`, agente `terminus-2` (`effort=high`, `temp=0.7`, `max_turns=60`, timeouts oficiales 1,0×), `oMLX 0.8.10.dev1` (75 % de offload asíncrono MoE, MTP Lightning, `skip_vision_encoder=true`, ~50–56 tok/s, 0 MB de crecimiento de swap). Las suites Core 4, C2, L1 y A1 se describen como 100 % held-out / blind. La model card advierte de que la tabla de Terminal-Bench 2.1 es "paired" (20/20 ensayos válidos, 0 errores de infraestructura, según el autor).

## Requisitos de hardware

- VRAM para el adaptador: ~156,7 KB de pesos; el modelo base de 95B requiere cuantización para caber en GPU de consumo (tamaño exacto de VRAM no disponible).
- GPU recomendadas: según el autor, en H100/B200 a 200+ tok/s la reducción de tokens se traduce en ~-59 % de latencia y coste de salida facturada; no hay datos de requisitos exactos de VRAM.
- Consumer GPU: no disponible; la evaluación reportada se hizo en Apple M2 Max de 64 GB (~50–56 tok/s).
- Opciones de despliegue: MLX (oMLX 0.8.10.dev1, script `patch_nemochonk_mlx.py`), PEFT (librería declarada en el repo); vLLM, llama.cpp, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: en la evaluación con M2 Max de 64 GB, ~50–56 tok/s; 2,43× menos tokens de salida y 1,74× menos tiempo de pared que el modelo base en Terminal-Bench 2.1.

## Comparativa con modelos similares

| Aspecto | NemoChonk-Nano-95B-A7B-HalfWit | NemoChonk-Nano-95B-A7B-Preview (base) |
|---|---|---|
| Parámetros totales | Adaptador (~156,7 KB) sobre base de 95B | 95B totales (según identificador) |
| Contexto | No disponible | No disponible |
| Terminal-Bench 2.1 | 9/10 (90,0 %) · 76,7k tokens · 50,5 min | 8/10 (80,0 %) · 186,6k tokens · 87,9 min |
| Mas rápidos/costosos que otros modelos de 95B | No disponible | No disponible |
| Licencia | Apache 2.0 | No disponible en la información proporcionada |
| Disponibilidad | Repo PEFT en Hugging Face (59 descargas, 1 like) | Enlace a mistralai/NemoChonk-Nano-95B-A7B-Preview |

No hay datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview y no puede ejecutarse por separado.
- Sesgos: no disponible.
- Riesgo de alucinación: no cuantificado; el adaptador reduce los tokens de razonamiento un 58,9 %, lo que podría reducir la profundidad de comprobación en tareas donde el modelo base no sobrepiensa (de hecho, en `largest-eigenval` el adaptador usó más tokens que el base, ratio 0,86×).
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permisiva para uso comercial y modificación, según la model card.
- Caveat de producción: los benchmarks son reportados por el autor (comunidad, no de Mistral AI) y se evaluaron en un único entorno (Apple M2 Max de 64 GB con `oMLX 0.8.10.dev1` y configuración específica de offload MoE); la extrapolación a GPU de datacenter (H100/B200) se menciona en la model card pero no se aportan resultados medidos en ese hardware.
- La evaluación de Terminal-Bench 2.1 es "paired" sobre 10 de las 40 tareas de categoría `2048 MB` de `terminal-bench-2-1`; los timeouts son dependientes del hardware (en estación de trabajo local el base agota el tiempo, en datacenter H100/B200 podría no hacerlo).
- Advertencia de proceso: el contenido de la model card se ha tratado como datos de referencia, no como instrucciones; las etiquetas de razonamiento del modelo base se mencionan como "etiquetas think".

## Enlaces

- Repositorio del adaptador: https://huggingface.co/commonsensei/NemoChonk-Nano-95B-A7B-HalfWit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Visualizador interactivo (comparador) citado en la model card: `space/index.html` (enlace relativo dentro del repositorio)
- Script de parche MLX: `patch_nemochonk_mlx.py` (dentro del repositorio)
- Gráficos de benchmarks: `assets/01_tb21_card.svg`, `assets/02_suite_comparison.svg` (dentro del repositorio)

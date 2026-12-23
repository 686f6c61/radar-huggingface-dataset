# huiwon/vwam_robodojo_c1_hist2_actcon_perframe_attn_fm_l23_c3init_fmax04_full_b64_60k

## Resumen

`vwam_robodojo_c1_hist2_actcon_perframe_attn_fm_l23_c3init_fmax04_full_b64_60k` es un world-action model (VWAM) para robótica desarrollado por el usuario huiwon, entrenado sobre el conjunto de datos RoboDojo. Combina un backbone de difusión de vídeo con un cabeza de atención para predecir acciones de efector final (EEF) en el marco de la cámara, con un historial de dos observaciones.

El modelo destaca por su mecanismo de entrenamiento: sustituye la autodestilación FRED por un término contrastivo basado en distancia de acciones (`action_contrast`), aplicado por fotograma latente futuro. Cada uno de los cuatro latentes futuros se compara en su propia cola de 8.192 elementos, midiendo distancias sobre poses relativas al inicio del chunk de acciones. Se entrenó durante 60.000 iteraciones con batch global 64 en 4 GPU H200.

Es relevante porque explora una alternativa al paradigma de autodestilación en world-action models, con un checkpoint de 96,1 GB que incluye red y EMA, pero sin estado del optimizador. La información pública disponible es muy limitada: no hay benchmarks, idiomas declarados ni documentación de uso más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model basado en difusión de vídeo con backbone transformer (capa 23 con cabeza de attention-pool) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | torch DistributedCheckpoint (4 ranks), directorio `checkpoints/iter_000060000/` con `model/` (net + net_ema), `scheduler/` y `trainer/` |

## Arquitectura y entrenamiento

El modelo se basa en un backbone de difusión de vídeo que procesa latentes futuros y genera acciones de efector final en el marco de la cámara. La cabeza contrastiva toma los tokens de la capa 23 del backbone sobre los cuatro latentes futuros y los agrupa mediante attention-pool. En la variante `perframe`, cada latente futuro tiene sus 80 tokens agrupados por la misma cabeza en su propia fila, se compara en su propia cola de 8.192 elementos y su distancia se mide sobre los cuatro puntos (cada 4 pasos) de los 16 pasos de acción que cubre ese latente, como poses relativas al inicio del chunk. La pérdida es la media de las cuatro.

El entrenamiento emplea un término contrastivo con objetivo `softmax(-distance)` sobre el batch y una cola de 8.192 (tau 0,1, beta 1, peso 1,0), con el profesor siendo `net_ema` sobre otro color jitter del mismo clip al mismo sigma y ruido. Se entrenó en 4 GPU H200 con batch global 64 (16 clips por rango) durante 60.000 iteraciones. La cabeza contrastiva está en el checkpoint pero no se usa en inferencia. El checkpoint incluye red, EMA, scheduler y estado del trainer, pero no el estado del optimizador.

## Capacidades

- Generación de acciones de efector final (EEF) en el marco de la cámara para control robótico.
- Predicción de trayectorias de acción a partir de observaciones visuales con historial de dos fotogramas.
- World-action modeling: modela la dinámica visual futura (cuatro latentes futuros) junto con las acciones.
- Entrenamiento contrastivo por distancia de acciones a nivel de fotograma latente.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general ni modo de razonamiento.

## Casos de uso

- Control de manipulación robótica en entornos tipo RoboDojo: el modelo predice acciones EEF a partir de observaciones de cámara con historial de dos fotogramas, adecuado para tareas de manipulación evaluadas con el protocolo C1 (`eval_robodojo.sh` con `C3_VIDEO_THEN_ACTION=2:10`).
- Investigación en world-action models: sirve como baseline C1 para comparar el término contrastivo por fotograma frente a la autodestilación FRED en experimentos de ablación.
- Evaluación de representaciones visuales para robótica: la cabeza de attention-pool sobre la capa 23 permite estudiar cómo se estructuran las representaciones de latentes futuros en el backbone de difusión.
- Reentrenamiento y ajuste fino: el checkpoint incluye scheduler y estado del trainer (sin optimizador), lo que permite reanudar el entrenamiento apuntando el launcher a un directorio con el árbol `checkpoints/`.
- Generación de trayectorias de acción condicionadas a vídeo: el modelo cubre 64 pasos de vídeo (cuatro latentes de 16 pasos cada uno) frente a los 32 pasos del chunk de acción, útil para planificación de horizonte extendido.
- Reproducción de experimentos: la model card documenta la rama (`huiwon/actcon-20261218` en 59869a6c) y la configuración resuelta (`config.yaml`, `launch_info.yaml`), lo que facilita la replicación del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint ocupa 96,1 GB en disco (red, EMA, scheduler y trainer; sin estado del optimizador).
- Entrenamiento realizado en 4 GPU H200 con batch global 64 (16 clips por rango).
- VRAM estimada para inferencia: no disponible (no se documenta el número de parámetros ni el tamaño de los latentes).
- GPU recomendadas: no disponible; el entrenamiento usó H200, pero no se especifican requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor documenta scripts propios (`vwam/eval/export_eval_camera_eef.sh` y `eval_robodojo.sh`) y carga mediante torch DistributedCheckpoint; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vwam_robodojo_c1_hist2_actcon_perframe_attn_fm_l23_c3init_fmax04_full_b64_60k | no disponible | no disponible | sin benchmarks publicados | other | Hugging Face (0 descargas, 0 likes) |
| vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k (run base) | no disponible | no disponible | sin benchmarks publicados | other | Hugging Face (referenciado en la model card) |
| Alternativas de world-action models para robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información pública es mínima: no hay benchmarks, número de parámetros, contexto ni idiomas declarados.
- La licencia es `other`; no se especifican los términos de uso comercial, por lo que debe consultarse el texto de licencia antes de cualquier despliegue en producción.
- El checkpoint no incluye el estado del optimizador, lo que limita la reanudación exacta del entrenamiento.
- La cabeza contrastiva está presente en el checkpoint pero no se usa en inferencia; su presencia puede confundir a quien inspeccione los pesos.
- El modelo está especializado en control robótico EEF en el marco de la cámara sobre RoboDojo; no es un modelo de propósito general y no se documentan capacidades de texto, código ni multilingüismo.
- Riesgo de alucinación y sesgos: no disponible (no se documentan).
- El modelo requiere el código de la rama `huiwon/actcon-20261218` en 59869a6c o posterior para la evaluación; versiones anteriores pueden no ser compatibles.
- El tamaño del repositorio (96,1 GB) implica requisitos de almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_actcon_perframe_attn_fm_l23_c3init_fmax04_full_b64_60k
- Run base referenciado: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k
- Rama de entrenamiento: `huiwon/actcon-20261218` (commit 59869a6c, sobre `release/2026-11` en 36659a2)

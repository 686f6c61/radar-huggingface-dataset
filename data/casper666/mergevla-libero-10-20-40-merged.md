# Casper666/MergeVLA-LIBERO-10-20-40-merged

## Resumen

MergeVLA-LIBERO-10-20-40-merged es un conjunto de checkpoints fusionados (model merging) para robots manipuladores entrenados sobre el benchmark LIBERO, publicado por el usuario Casper666. El repositorio agrupa tres bundles (`merge-10`, `merge-20` y `merge-40`) que integran, respectivamente, 10, 20 y 40 "expertos de tarea" independientes de 5.000 pasos cada uno en un único modelo con enrutado por tarea, de modo que el usuario no necesita descargar los 40 checkpoints expertos originales para ejecutar inferencia sobre tareas conocidas.

La técnica empleada es la aritmética de tareas de MergeVLA: se calculan las actualizaciones Dᵢ = Wᵢ − W₀ respecto a una base compartida (un VLM Prismatic Qwen2.5 + DINO/SigLIP de 0,5B), se suman (S = Σ Dᵢ) y se aplican máscaras por tarea Mᵢ = |Dᵢ| > 0,6·|S − Dᵢ|. La inferencia usa W₀ + Mᵢ ⊙ S con escala 1, sin recuperación de norma adicional. Las capas de acción compartidas y el proyector de propiocepción se promedian, mientras que el bloque terminal, la norma de salida y la proyección específicos de tarea se conservan en un MoE.

El interés actual es práctico: permite desplegar un único checkpoint de ~21,3 GB en formato safetensors para evaluar tareas LIBERO (Spatial, Object, Goal y Long-10) con un enrutado explícito por `routes.json`, sin necesidad de mantener un banco de 40 expertos. El autor no publica tasas de éxito de rollout; la validación incluida comprueba carga, formas de máscara y una pasada sintética de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Prismatic (Qwen2.5 + DINO/SigLIP 224px, ~0,5B) con cabezas de acción y MoE por tarea; merging por task arithmetic con máscaras TALL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con bloque terminal, norma de salida y proyección específicos por tarea) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 según la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que no se conceden derechos adicionales sobre componentes upstream) |
| Formato de pesos | safetensors (`model.safetensors` con actualizaciones, más `base/`, `tall_masks.pt`, `task2idx.pt`, `dataset_statistics.json`, `routes.json`, `manifest.json`) |

## Arquitectura y entrenamiento

El modelo parte de un VLM Prismatic compartido (`Stanford-ILIAD/prism-qwen25-extra-dinosiglip-224px-0_5b`, SHA-256 `21c316f15c525eba9b6a6a03458d405888076d83104c2688cb94de5cde9219d6`) con cero consultas de acción, y de 40 expertos independientes entrenados 5.000 pasos cada uno sobre tareas LIBERO. El proceso de fusión calcula las actualizaciones respecto a la base, las suma y aplica máscaras por tarea con umbral 0,6·|S − Dᵢ|; los tensores sin cambio tienen actualización nula. Las capas de acción compartidas y el proyector de propiocepción se promedian entre expertos.

El orden de las tareas es determinista: Long10, Spatial, Object y Goal, cada uno ordenado 00–09, barajado con `random.Random(731).shuffle` y tomando prefijos anidados para 10, 20 y 40 tareas. El autor advierte de que el orden de suma en BF16 puede afectar a pesos y máscaras, por lo que puntuaciones históricas de otros órdenes no son transferibles automáticamente. `model.safetensors` almacena actualizaciones (salvo las consultas de acción promediadas) y debe usarse junto con `base/`; el evaluador desempaqueta la máscara seleccionada desde `tall_masks.pt` (packbits de NumPy, orden de bits big-endian, forma original registrada).

## Capacidades

- Manipulación robótica en simulación sobre el benchmark LIBERO (suites Spatial, Object, Goal y Long-10).
- Inferencia de tareas conocidas mediante enrutado explícito por `routes.json` (suite, task_id y key).
- Observación con dos cámaras y salida de chunk de acción de 8 × 7.
- Carga selectiva de máscara TALL, rama de acción y normalización por tarea mediante `task2idx.pt` y `dataset_statistics.json`.
- Verificación de integridad de rutas, entradas de normalización, formas de máscara y branch IDs con `manifest.py` y `check.py`.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni visión general fuera del pipeline robótico.

## Casos de uso

- Evaluación de políticas LIBERO en tareas conocidas: cargar `base/` más el bundle `merge-N` adecuado y ejecutar `run_libero_eval.py` con la suite, task_id y key de `routes.json` para obtener rollouts sin mantener 40 expertos.
- Reproducción de experimentos de merging: usar `merge-10`, `merge-20` y `merge-40` para comparar el efecto del número de expertos fusionados sobre el mismo conjunto anidado de tareas.
- Validación de pipeline de inferencia: ejecutar `check.py` con `--metadata-only` o `--index 0` para comprobar carga, formas de máscara y una pasada sintética antes de lanzar evaluaciones largas.
- Reconstrucción controlada: descargar el banco `MergeVLA-LIBERO40-independent-5k` en la revisión fijada y ejecutar `build.py` con `HF_HUB_OFFLINE=1` para regenerar los merges en un entorno reproducible.
- Integración en un banco de pruebas robótico: usar el chunk de acción 8 × 7 como salida estándar en un simulador MuJoCo con `MUJOCO_GL=egl` para pruebas de bucle cerrado.
- Estudio de métodos de model merging: emplear las máscaras TALL y las actualizaciones almacenadas como material para analizar sensibilidad al orden de suma en BF16 y al umbral 0,6.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se reclama tasa de éxito de rollout; la validación incluida solo comprueba carga, formas y una pasada sintética de inferencia.

## Requisitos de hardware

- Tamaño del repositorio: 21,3 GB; el checkpoint descargado incluye `base/` y el bundle `merge-N` seleccionado, por lo que el espacio en disco debe contemplar ambos.
- VRAM estimada: no disponible de forma explícita; con un VLM base de ~0,5B y pesos en BF16, el grueso del consumo proviene del VLM y de las máscaras/cabezas, pero el autor no publica cifras.
- GPU recomendadas: no disponible; el autor no especifica modelos de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Despliegue: entorno Python 3.10 con CUDA mediante `scripts/setup_mergevla.sh`, MuJoCo con `MUJOCO_GL=egl`, y el evaluador `experiments/robot/libero/run_libero_eval.py` del repositorio `lifelong-thinking`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MergeVLA-LIBERO-10-20-40-merged | no disponible | no disponible | sin tasas de éxito publicadas | no disponible | Hugging Face (Casper666) |
| MergeVLA-LIBERO40-independent-5k | 40 expertos de 5.000 pasos | no disponible | no disponible | no disponible | Hugging Face (Casper666), revisión fijada |
| Prismatic VLM base (prism-qwen25-extra-dinosiglip-224px-0_5b) | ~0,5B | no disponible | no disponible | no disponible | Hugging Face (Stanford-ILIAD) |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo cubre tareas conocidas de LIBERO incluidas en `routes.json`; no hay soporte documentado para tareas fuera de esas rutas.
- El modelo requiere una ruta explícita (`routes.json`); sin ella no se selecciona máscara, rama de acción ni normalización.
- `model.safetensors` contiene actualizaciones, no pesos completos: debe combinarse con `base/` o la inferencia es incorrecta.
- El orden de suma en BF16 puede alterar pesos y máscaras; puntuaciones de otros órdenes de fusión no son transferibles.
- No se publican tasas de éxito de rollout ni benchmarks; la validación incluida es solo de carga y pasada sintética.
- La licencia no está disponible y la model card indica que no se conceden derechos adicionales sobre componentes upstream (MergeVLA, Prismatic, LIBERO y dataset original).
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El autor advierte de que el índice de ruta difiere del task_id de la suite; usar la key correcta de `routes.json`.

## Enlaces

- Hugging Face: https://huggingface.co/Casper666/MergeVLA-LIBERO-10-20-40-merged
- Checkpoints fusionados: https://huggingface.co/Casper666/MergeVLA-LIBERO-10-20-40-merged/tree/main
- Banco de expertos independientes: https://huggingface.co/Casper666/MergeVLA-LIBERO40-independent-5k/tree/5324e309f1874ceb947db5f9c08b36f5cc5d6c95
- VLM base Prismatic: https://huggingface.co/Stanford-ILIAD/prism-qwen25-extra-dinosiglip-224px-0_5b/tree/5cfd2cc6da00c06e0be7abf35d43ec792d8e9498
- Repositorio `lifelong-thinking`: https://github.com/casperliuliuliu/lifelong-thinking
- Código de build y validación: https://github.com/casperliuliuliu/lifelong-thinking/tree/main/projects/MergeVLA/experimental/merged_release
- Proyecto upstream MergeVLA: https://mergevla.github.io/

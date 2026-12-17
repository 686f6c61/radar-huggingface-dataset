# LIN-linlin/roboflow4d-repro-libero-maniskill

## Resumen

Reproducción no oficial del modelo de flujo 3D RoboFlow4D (referenciado en el artículo arXiv 2605.17522), entrenada por el usuario LIN-linlin con el código oficial del proyecto (commit 31c9507) sobre datos de simulador de los benchmarks LIBERO y ManiSkill3. No se trata del lanzamiento de los autores originales de RoboFlow4D. El checkpoint corresponde a la época 7 de un plan de 10 épocas y se publica bajo términos de uso restringidos a investigación no comercial.

El modelo toma como entrada observaciones visuales e instrucciones textuales y predice flujos 3D (trayectorias métricas de puntos de la pinza, visibilidad y seguimiento 2D) para tareas de manipulación robótica. Es relevante porque demuestra que un modelo de flujo 3D preentrenado con pseudoetiquetas (Grounded-SAM2, SpaTrackerV2) puede reproducirse con etiquetas de verdad fundamental del simulador y con un presupuesto de cómputo muy inferior (una sola A100 de 80 GB frente a las 100 épocas del plan original).

El checkpoint tiene 759,6 M de parámetros en el módulo `model` (incluye los codificadores congelados SigLIP base de 203,2 M y DINOv2 base de 86,6 M) más 5,8 M en `align_tok`, con una configuración de transformer de 768 dimensiones, 10 capas y 12 cabezas de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de flujo 3D basado en transformer (dim 768, 10 capas, 12 cabezas) con codificadores visuales congelados SigLIP base y DINOv2 base |
| Parametros totales | 759,6 M en `model` (incluye 203,2 M de SigLIP base y 86,6 M de DINOv2 base congelados) + 5,8 M en `align_tok` |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: entrada visual + instrucción textual, 100 puntos, k_steps 20) |
| Tipos de cuantizacion | no disponible (checkpoint en fp32) |
| Idiomas soportados | no disponible (instrucciones textuales en inglés derivadas de los nombres de tarea de LIBERO y ManiSkill) |
| Licencia | non-commercial-research-terms (licencia "other", términos en TERMS.md) |
| Formato de pesos | PyTorch `.pt` (diccionario del entrenador oficial, carga estricta con `3DFlowModel/predict_flow_hdf5.py`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RoboFlow4D: un transformer de flujo con 768 dimensiones, 10 capas y 12 cabezas que opera sobre 100 puntos y 20 pasos de muestreo (`k_steps 20`, `num_points 100`, `train_noise_timesteps 100`), en precisión fp32. Incluye una pérdida de alineamiento con peso 0,5 (`--vggt_feature`) cuyo profesor es el front-end VGGT de SpatialTrackerV2 (`Yuxihenry/SpatialTrackerV2_Front`), ejecutado con el preprocesado de RoboFlow4D. Como el VGGT4Track público no devuelve `preds["features"]`, el autor reconstruyó la señal del profesor usando los tokens de parche de la última capa del agregador (`[1369, 2048]`), con mean-pooling por fotograma. El profesor no se incluye en el repositorio.

El entrenamiento usó los valores por defecto oficiales: batch 32 con acumulación de gradiente 2, tasa de aprendizaje constante de 5e-5 (sin annealing), semilla 0, y una única NVIDIA A100 de 80 GB durante las 7 épocas completadas (62.419 de 89.170 actualizaciones de optimizador, 8.917 por época). La pérdida de validación `val/loss_total` descendió de 0,00375 (época 2) a 0,00279 (época 7) y seguía bajando al detenerse. Los datos de entrenamiento son 8.956 demostraciones de simulador (133 tareas): LIBERO (libero_spatial, libero_object, libero_goal, libero_10 con 470 demos cada uno y libero_90 con 4.230) y ManiSkill3 (PickCube-v1 con 950, PushCube-v1 con 947, StackCube-v1 con 949). Las etiquetas provienen de la verdad fundamental del simulador (100 puntos de pinza por demostración movidos con las poses corporales), no de pseudoetiquetas, y no se usó DROID. Las instrucciones textuales se derivan del nombre de la carpeta de tarea (`normalize_instr_key`).

## Capacidades

- Predicción de flujos 3D métricos y trayectorias de puntos de la pinza a partir de observaciones visuales e instrucción textual.
- Estimación de visibilidad y seguimiento 2D de puntos a lo largo de la demostración.
- Condicionamiento por instrucción textual (instrucciones LIBERO o cadenas `pickcube-v1`, `pushcube-v1`, `stackcube-v1` para ManiSkill).
- Generación de trayectorias para planificación y control robótico en simulación.
- Alineamiento de características con representaciones 3D de VGGT mediante pérdida auxiliar durante el entrenamiento.
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión general fuera del dominio robótico, audio ni capacidades multilingües documentadas.

## Casos de uso

- Planificación de manipulación en LIBERO: el modelo predice trayectorias 3D de la pinza condicionadas por la instrucción de la tarea, lo que permite generar políticas de imitación o guiones de movimiento para los entornos libero_spatial, libero_object, libero_goal, libero_10 y libero_90.
- Investigación en representaciones de flujo 3D: sirve como referencia reproducible para comparar etiquetas de verdad fundamental del simulador frente a pseudoetiquetas de Grounded-SAM2 y SpaTrackerV2 en el entrenamiento de modelos de flujo.
- Evaluación de transferencia sim-a-real en laboratorio: al estar entrenado solo con datos de simulador, permite medir la brecha de dominio antes de invertir en datos reales como DROID.
- Generación de datos sintéticos de trayectorias: las predicciones de flujo 3D y seguimiento 2D pueden usarse para aumentar demostraciones en ManiSkill3 (PickCube, PushCube, StackCube) con nuevas condiciones iniciales.
- Estudio de eficiencia de entrenamiento: el checkpoint permite analizar la curva de pérdida (0,00375 en época 2 a 0,00279 en época 7) y el efecto de reducir el plan de 100 a 10 épocas con una sola A100 de 80 GB.
- Línea base para ablaciones de arquitectura: con 759,6 M de parámetros y configuración 768/10/12, es un punto de partida manejable para probar cambios en el número de capas, pasos de muestreo (`k_steps`) o puntos (`num_points`).
- Docencia y formación en robótica basada en modelos generativos: el repositorio incluye `demo_list.csv` (9.496 filas), `summary.json` y `train_config.json`, lo que facilita reproducir el pipeline completo en un curso o taller.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de validación interna del entrenador (`val/loss_total`), que no constituye una evaluación de benchmark:

| Metrica | Valor |
|---|---|
| val/loss_total (epoca 2) | 0,00375 |
| val/loss_total (epoca 3) | 0,00343 |
| val/loss_total (epoca 4) | 0,00338 |
| val/loss_total (epoca 5) | 0,00304 |
| val/loss_total (epoca 6) | 0,00307 |
| val/loss_total (epoca 7, mejor) | 0,00279 |

Advertencia importante: la validación se extrae aleatoriamente (2 % de las ventanas, semilla 0) de las demostraciones de entrenamiento, por lo que no es una puntuación sobre datos no vistos. Además, todas las 130 tareas de LIBERO se entrenaron (47 de 50 demostraciones por tarea), de modo que cualquier evaluación LIBERO se realiza sobre tareas, escenas e instrucciones vistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 3.061.958.141 bytes (aproximadamente 2,85 GiB en fp32), más los codificadores SigLIP base (203,2 M) y DINOv2 base (86,6 M) ya incluidos en esos 759,6 M. Con activaciones y 100 puntos, se estima un consumo en el rango de 6-10 GB en fp32, aunque el dato no está publicado.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A100 de 80 GB; para inferencia no se documentan GPU concretas.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de pesos (menos de 3 GB en fp32) es plausible en tarjetas de 12-16 GB, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: el script oficial `3DFlowModel/predict_flow_hdf5.py --ckpt flow/lbms_flow_best_ep7.pt --hdf5_root <data>` del repositorio RoboFlow4D (commit 31c9507). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / configuracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIN-linlin/roboflow4d-repro-libero-maniskill (este) | 759,6 M + 5,8 M align_tok | 100 puntos, k_steps 20, 10 capas, 768 dim | val/loss_total 0,00279 (epoca 7, validacion interna) | non-commercial-research-terms | Hugging Face, 0 descargas |
| RoboFlow4D original (arXiv 2605.17522) | no disponible | no disponible | no disponible | no disponible (el repositorio de código no tiene fichero de licencia) | Código en github.com/EDEM-AI/RoboFlow4D, commit 31c9507 |
| SpatialTrackerV2 (Yuxihenry/SpatialTrackerV2_Front) | no disponible | front-end VGGT usado como profesor de alineamiento | no disponible | no disponible | Hugging Face |

La comparación cuantitativa con alternativas de la misma categoría (modelos de flujo 3D para robótica) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia restringida a investigación no comercial: es obligatorio leer `TERMS.md` antes de cualquier uso; no se permite uso comercial.
- No es el lanzamiento oficial de RoboFlow4D; es una reproducción de terceros y debe citarse como tal.
- El código de RoboFlow4D no se incluye en el repositorio y su repositorio original carece de fichero de licencia, lo que genera incertidumbre legal sobre la redistribución del pipeline de inferencia.
- Entrenado solo con datos de simulador (LIBERO y ManiSkill3), sin DROID ni datos reales; el rendimiento en entornos reales no está validado.
- Todas las tareas de LIBERO se usaron en entrenamiento (47 de 50 demos por tarea), por lo que cualquier resultado LIBERO es sobre tareas vistas y no constituye una prueba de generalización.
- La validación reportada (`val/loss_total` 0,00279) proviene de un 2 % aleatorio de las demostraciones de entrenamiento, no de datos retenidos.
- El checkpoint está incompleto: época 7 de 10 planificadas y 62.419 de 89.170 actualizaciones de optimizador; la pérdida seguía descendiendo.
- El profesor de alineamiento (VGGT de SpatialTrackerV2) no se incluye y la señal de características fue reconstruida por el autor con tokens de parche mean-pooled, lo que introduce una diferencia respecto al recetario del artículo.
- El plan de entrenamiento se redujo de 100 a 10 épocas respecto al artículo original.
- Las instrucciones textuales en inferencia deben coincidir exactamente con las usadas en entrenamiento (`normalize_instr_key`): instrucción LIBERO o `pickcube-v1` / `pushcube-v1` / `stackcube-v1`.
- El índice `maniskill_conversion_index` no coincide con el `traj_<id>` oficial; el emparejamiento debe hacerse por `maniskill_seed`.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de validación independiente.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación fuera del dominio robótico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LIN-linlin/roboflow4d-repro-libero-maniskill
- Términos de uso: https://huggingface.co/LIN-linlin/roboflow4d-repro-libero-maniskill/blob/main/TERMS.md
- Repositorio oficial del código RoboFlow4D: https://github.com/EDEM-AI/RoboFlow4D (commit 31c9507)
- Artículo RoboFlow4D: arXiv 2605.17522
- Profesor de alineamiento (front-end VGGT de SpatialTrackerV2): https://huggingface.co/Yuxihenry/SpatialTrackerV2_Front
- Demostraciones oficiales de ManiSkill: https://huggingface.co/datasets/haosulab/ManiSkill_Demonstrations

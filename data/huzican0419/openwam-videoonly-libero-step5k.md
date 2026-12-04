# huzican0419/openwam-videoonly-libero-step5k

## Resumen

OpenWAM stage-1 video-only backbone on LIBERO — step 5000 es un checkpoint de investigación publicado por el usuario huzican0419 dentro del ecosistema OpenWAM (v0.2.0, commit `030da76`). Se trata de un backbone de predicción de vídeo causal obtenido mediante post-entrenamiento del modelo base LingBot-VA sobre las cinco suites del benchmark robótico LIBERO (libero_10, spatial, object, goal y 90). No es un modelo de lenguaje conversacional, sino un componente de un pipeline de robótica que aprende a predecir fotogramas futuros como señal de representación para políticas de manipulación.

El checkpoint corresponde al paso 5000 de entrenamiento y se distribuye como artefacto de runtime backbone (`config.json` + `diffusion_pytorch_model.safetensors` + `runtime_backbone_manifest.json`), pensado para cargarse a través de OpenWAM en la ranura `libero_videoonly_all_subsets_step_5000` de `local_paths.yaml`. Según la model card, sirve como inicialización para el posterior ajuste GJD recogido en `huzican0419/openwam-gjd-libero-step14k`.

Su relevancia es acotada pero clara para quien trabaja en robótica con aprendizaje por imitación: ofrece una reproducción abierta de un stage-1 que el equipo oficial no ha publicado (`libero_videoonly_all_subsets_step_3500`), con receta de entrenamiento documentada y trazabilidad completa (wandb, configuración resuelta y estado del trainer). El repositorio ocupa 10 GB y contiene 4.999.787.712 parámetros en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de predicción de vídeo causal (LingBot-VA base, exportado como transformer de diffusers) |
| Parametros totales | 4.999.787.712 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico; entrada visual y robótica) |
| Licencia | other (código OpenWAM AGPL; datos LIBERO-10 derivados de `robbyant/libero-long-lerobot` con CC BY-NC-SA 4.0; pesos LingBot-VA con sus propias licencias) |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors`) + `config.json` + `runtime_backbone_manifest.json` |

## Arquitectura y entrenamiento

El modelo es un backbone de predicción de vídeo causal construido sobre LingBot-VA y exportado como transformer compatible con diffusers. El entrenamiento se realizó con la receta `causal_video_prediction_libero_latent_local`, en la que solo se actualiza el submódulo `visual_tower.shared_video_backbone`; el resto de la red permanece congelado. Se usaron las cinco suites de LIBERO (libero_10, spatial, object, goal y 90) como datos, con precisión bf16-mixed y sharding FSDP sobre 2 nodos de 8 GPU H200.

La configuración concreta fue: 5000 pasos, batch global 80 (16 GPU × batch 1 × acumulación 5; el preset oficial emplea 4 GPU × acumulación 20), learning rate constante de 1e-5 con 100 pasos de warm-up. El autor documenta desviaciones respecto a la receta oficial: el checkpoint oficial de stage-1 no está liberado, los checkpoints se guardan cada 2000 pasos en lugar de cada 100, y la ejecución se dividió en el paso 3500 (con LR constante el corte es exacto) para conservar también ese punto intermedio. El batch global coincide con el valor oficial.

## Capacidades

- Predicción de vídeo causal: genera fotogramas futuros condicionados por observaciones previas, como señal de representación para control robótico.
- Representación visual para políticas de manipulación: el backbone alimenta etapas posteriores de ajuste (por ejemplo, GJD) sobre tareas de LIBERO.
- Post-entrenamiento multi-suite: cubre las cinco suites de LIBERO, incluyendo tareas largas (libero_10 y libero_90) y variantes espacial, de objeto y de objetivo.
- Integración con OpenWAM: se carga como `runtime_backbone_artifact_path` mediante manifiesto de runtime.
- Compatibilidad con diffusers: el export sigue el formato de transformer de la librería.
- No dispone de tool calling, function calling, razonamiento multi-paso textual, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por imitación sobre LIBERO: usar el checkpoint como inicialización para ajustar políticas de manipulación en las cinco suites, aprovechando que el autor lo emplea como punto de partida de GJD.
- Reproducción de experimentos de predicción de vídeo en robótica: la configuración resuelta (`resolved_config.yaml`) y el estado del trainer (`train_state.json`) permiten replicar el entrenamiento con la misma receta y LR constante.
- Baseline para comparativas de stage-1: al no estar liberado el checkpoint oficial de step 3500, este artefacto sirve como referencia abierta para medir el efecto del post-entrenamiento video-only antes de etapas posteriores.
- Desarrollo de modelos de mundo para planificación: el backbone puede emplearse para predecir consecuencias visuales de acciones en entornos simulados tipo LIBERO y evaluar su utilidad como representación.
- Integración en pipelines OpenWAM: cargarlo en la ranura `libero_videoonly_all_subsets_step_5000` para reproducir el flujo completo de la bundle `YichengDong/WAM`.
- Estudio de eficiencia de entrenamiento: comparar el batch global 80 y el esquema FSDP en 16 H200 frente al preset oficial de 4 GPU, documentando diferencias de convergencia hasta el paso 5000.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito en tareas LIBERO, tasas de acierto ni comparaciones numéricas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.999.787.712 parámetros en bf16, el peso ronda los 10 GB, por lo que se necesita al menos esa cantidad más overhead de activaciones y del pipeline de difusión.
- GPU de entrenamiento documentadas: 2 nodos × 8 H200, bf16-mixed y FSDP.
- GPU de inferencia recomendadas: no disponibles; por tamaño, una GPU con 24 GB o más (RTX 4090, A100, H100) sería el mínimo razonable, aunque no está confirmado por el autor.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas de 24 GB en bf16, pero no hay confirmación ni cuantizaciones publicadas.
- Opciones de despliegue: carga mediante OpenWAM como runtime backbone y a través de diffusers; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openwam-videoonly-libero-step5k | 4.999.787.712 | no disponible | Predicción de vídeo para robótica (LIBERO) | other (AGPL código, CC BY-NC-SA 4.0 datos parciales) | Público en HF |
| openwam-gjd-libero-step14k (`huzican0419`) | no disponible | no disponible | Política GJD inicializada desde este checkpoint | no disponible | Público en HF |
| Checkpoint oficial `libero_videoonly_all_subsets_step_3500` | no disponible | no disponible | Stage-1 video-only oficial | no disponible | No liberado |
| LingBot-VA base | no disponible | no disponible | Modelo base de partida | upstream, verificar | Referenciado, no detallado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse solo con datos de LIBERO, el modelo está sesgado hacia los entornos y tareas de ese benchmark.
- Riesgo de alucinación: en predicción de vídeo se traduce en fotogramas plausibles pero incorrectos; no hay evaluación publicada de fidelidad.
- Limitaciones de contexto e idioma: no aplica soporte lingüístico; no se especifica ventana temporal ni resolución de vídeo.
- Restricciones de licencia: licencia `other`; el código OpenWAM es AGPL, la parte LIBERO-10 deriva de `robbyant/libero-long-lerobot` bajo CC BY-NC-SA 4.0 (no comercial) y los pesos LingBot-VA tienen licencias upstream propias. Verificar antes de cualquier uso comercial o redistribución.
- Es un checkpoint intermedio de investigación (paso 5000), no un modelo final afinado para una política concreta.
- El autor advierte que es una reproducción propia, no el checkpoint oficial; los resultados pueden diferir de los del equipo original.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/huzican0419/openwam-gjd-libero-step14k (modelo GJD que inicializa desde este checkpoint)
- Hugging Face: https://huggingface.co/huzican0419/openwam-videoonly-libero-step5k
- Bundle de entrenamiento: `YichengDong/WAM` (OpenWAM v0.2.0, commit `030da76`)
- Wandb: `huzican-nju/openwam`, run `z7ppd5z2`
- Dataset referenciado: `robbyant/libero-long-lerobot`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

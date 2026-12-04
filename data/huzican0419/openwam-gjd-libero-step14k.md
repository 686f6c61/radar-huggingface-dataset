# huzican0419/openwam-gjd-libero-step14k

## Resumen

OpenWAM GJD en LIBERO-10 es una reproducción no oficial del modelo de denoising conjunto generalista (GJD) de Stanford OpenWAM, orientado a robótica de manipulación. Lo publica el usuario huzican0419 como checkpoint final de la etapa 2 de entrenamiento (paso 14000 del trainer) sobre el benchmark LIBERO-10. El modelo combina un backbone de vídeo (LingBot-VA, post-entrenado de forma causal en las cinco suites de LIBERO) con un experto de acción entrenado mediante denoising conjunto, de modo que genera predicciones de vídeo y acciones de robot en un mismo proceso de difusión.

El interés técnico reside en que es un modelo de acción-vídeo (video-action model) de aproximadamente 5.100 millones de parámetros, empaquetado para la librería diffusers con pesos en safetensors, y que expone dos superficies de carga distintas: un estado completo con experto de acción (`model_state.pt`, 29 GB) para inferencia y evaluación de políticas, y un export del backbone de vídeo únicamente (`transformer/`, 9,6 GB). El repositorio ocupa 40,9 GB en total.

La relevancia es acotada: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados más allá de las métricas internas de entrenamiento, y con una licencia "other" que arrastra restricciones no comerciales del dataset LIBERO subyacente. Es útil como referencia reproducible para quien investigue modelos de política visomotora con denoising conjunto, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de accion-video con doble experto (backbone de video LingBot-VA + experto de accion) y denoising conjunto (GJD); export compatible con diffusers |
| Parametros totales | 5.107.697.863 (dato real de safetensors) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y `model_state.pt`; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (modelo orientado a robotica, no a texto) |
| Licencia | other (codigo OpenWAM bajo AGPL; datos LIBERO-10 derivados de `robbyant/libero-long-lerobot`, CC BY-NC-SA 4.0, no comercial) |
| Formato de pesos | safetensors (`transformer/`), `model_state.pt`, `resolved_config.yaml`, `train_state.json` |

## Arquitectura y entrenamiento

La arquitectura es un modelo de acción-vídeo con dos componentes entrenables: `policy_variant.action_expert` y `visual_tower.runtime_backbone`. El backbone de vídeo parte de LingBot-VA, sometido a un post-entrenamiento causal de predicción de vídeo (`causal_video_prediction_libero_latent_local`) sobre las cinco suites de LIBERO. La etapa 2 aplica denoising conjunto generalista (`dual_expert_libero_generalist_joint_denoising`) inicializada desde el backbone del paso 5000 de la etapa 1, con una mezcla de rutas por segmento: joint 0,6; FDM real 0,1 más contrafactual 0,1; IDM real 0,1 más contrafactual 0,1.

El entrenamiento se ejecutó en 2 nodos de 8 H200 (16 GPU) con FSDP y precisión mixta bf16. La etapa 1 usó batch global 80 (batch 1 por GPU con acumulación 5), 5000 pasos y lr 1e-5 con 100 pasos de warm-up. La etapa 2 usó batch global 16, lr 1e-5 con 10 pasos de warm-up, weight decay 0,1 y grad clip 2,0. El checkpoint final corresponde al paso 14000, con 140.000 muestras vistas (reanudado desde el paso 4000), pérdida de entrenamiento final de 0,071 y un MSE de acción `val_idm` de 0,0029 sobre validación contrafactual con 256 muestras. El autor documenta desviaciones respecto a la receta oficial: inicio de la etapa 2 desde el paso 5000 en lugar del 3500 oficial, batch global 16 en vez de 10, checkpoints cada 2000 pasos en lugar de cada 100, y generación de datos contrafactuales por tarea.

## Capacidades

- Predicción de acciones de robot para manipulación en entornos LIBERO a partir de observaciones visuales, mediante denoising conjunto de vídeo y acción.
- Generación de vídeo latente causal como parte del proceso de difusión (backbone de vídeo exportable de forma independiente).
- Evaluación de políticas visomotoras en las cinco suites de LIBERO.
- Entrenamiento con rutas múltiples: denoising conjunto, forward dynamics model (FDM) e inverse dynamics model (IDM), con datos reales y contrafactuales.
- Warm-start de entrenamiento posterior a partir de `model_state.pt`.
- No se documentan capacidades de texto, tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en políticas visomotoras: servir de checkpoint de referencia reproducible para comparar variantes de denoising conjunto en LIBERO-10, cargando `model_state.pt` con `hf eval --checkpoint`.
- Reproducción de experimentos: el `resolved_config.yaml` y `train_state.json` permiten reconstruir la configuración exacta de entrenamiento y reanudar desde el mismo estado.
- Evaluación de generalización entre suites: al haberse entrenado sobre las cinco suites de LIBERO, permite medir transferencia entre tareas de manipulación con el mismo backbone.
- Estudio de modelos de dinámica: las rutas FDM e IDM del entrenamiento permiten analizar cómo el modelo predice transiciones y acciones inversas en datos reales y contrafactuales.
- Base para post-entrenamiento: el export `transformer/` (9,6 GB) sirve como backbone de vídeo para nuevos entrenamientos sin cargar el experto de acción.
- Análisis de vídeo predictivo en robótica: el backbone causal puede emplearse para estudiar la calidad de la predicción latente de vídeo en secuencias de manipulación.
- Referencia para pipelines de entrenamiento distribuido: la receta con FSDP, bf16 y mezcla de rutas documentada sirve como plantilla para entrenar modelos de acción-vídeo a escala media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Paso final del trainer | 14000 |
| Muestras vistas | 140.000 |
| Perdida de entrenamiento (ultima) | 0,071 |
| `val_idm` MSE de accion (validacion contrafactual, 256 muestras) | 0,0029 |

## Requisitos de hardware

- VRAM estimada para inferencia: el estado completo `model_state.pt` ocupa 29 GB en disco, por lo que en bf16 requiere del orden de 30 GB o más de VRAM solo para pesos, sin contar activaciones ni buffers de difusión; el backbone `transformer/` ocupa 9,6 GB.
- GPU recomendadas: el entrenamiento se hizo en H200; para inferencia del modelo completo son razonables A100 80 GB, H100 80 GB o H200. El backbone de vídeo aislado podría caber en GPUs de 24-48 GB.
- GPU de consumo: no hay datos publicados de cuantización ni de ejecución en RTX 4090 u otras consumer; el modelo completo no cabe en 24 GB sin cuantización no documentada.
- Opciones de despliegue: la model card documenta `hf eval --checkpoint <ckpt>/model_state.pt` y la carga del backbone mediante `runtime_backbone_artifact_path`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de acción-vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenWAM GJD LIBERO-10 (este) | 5.107.697.863 | no disponible | Accion-video robotica en LIBERO | other (AGPL + CC BY-NC-SA 4.0 en datos) | Hugging Face, checkpoint de investigacion |
| OpenWAM oficial (Stanford) | no disponible | no disponible | Accion-video robotica | no disponible | Referenciado en la model card; checkpoint oficial no liberado segun el autor |
| huzican0419/openwam-videoonly-libero-step5k | no disponible | no disponible | Backbone de video causal en LIBERO | no disponible | Hugging Face (etapa 1 de este mismo trabajo) |

No se dispone de datos de benchmarks comparativos con otros modelos de política visomotora en la informacion proporcionada.

## Limitaciones y advertencias

- Reproducción no oficial: la etapa 1 es una reproducción propia de un checkpoint oficial no liberado, y la etapa 2 arranca desde el paso 5000 en lugar del 3500 oficial, por lo que los resultados no son directamente comparables con la receta de Stanford.
- Licencia restrictiva: los datos LIBERO-10 derivan de `robbyant/libero-long-lerobot` bajo CC BY-NC-SA 4.0 (no comercial); el código OpenWAM es AGPL y los pesos de LingBot-VA tienen su propia licencia upstream. Verificar antes de cualquier uso comercial o redistribución.
- Sin benchmarks publicados: no hay resultados en MMLU, HumanEval, GSM8K ni métricas estándar de robótica más allá del MSE de validación interna, lo que impide evaluar su rendimiento relativo.
- Ámbito muy acotado: el modelo está entrenado exclusivamente para manipulación en las suites de LIBERO; no es un modelo de propósito general ni soporta texto, tool calling ni agentes.
- Riesgo de alucinación y deriva: como modelo generativo de vídeo y acción, puede producir predicciones plausibles pero incorrectas fuera de la distribución de LIBERO; no se documentan evaluaciones de robustez.
- Sesgos: no se documenta ningún análisis de sesgos, y el dataset LIBERO tiene una distribución de tareas y entornos limitada.
- Estado de publicación: cero descargas y cero likes en el momento de la consulta, sin validación por parte de la comunidad; el estado del optimizador (`full_training_state.pt`, 85 GB) no está publicado, lo que limita la reanudación exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/huzican0419/openwam-gjd-libero-step14k
- Backbone de la etapa 1: https://huggingface.co/huzican0419/openwam-videoonly-libero-step5k
- Bundle de entrenamiento OpenWAM v0.2.0 (commit `030da76`): https://huggingface.co/YichengDong/WAM
- Dataset LIBERO-10 usado: https://huggingface.co/datasets/robbyant/libero-long-lerobot
- Wandb etapa 1: `huzican-nju/openwam`, run `z7ppd5z2` (no se proporciona URL directa)
- Wandb etapa 2: run `sfuw7p52` (no se proporciona URL directa)

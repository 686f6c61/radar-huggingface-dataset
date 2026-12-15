# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s030-l10-isaacphys-square-joint27-50k

## Resumen

El modelo `learner1119/gr00t-n1.7-posco-r2s-v6-grp-s030-l10-isaacphys-square-joint27-50k` es un checkpoint de política robótica de una sola tarea derivado de GR00T N1.7 (base `nvidia/GR00T-N1.7-3B`), un modelo de visión-lenguaje-acción (VLA) desarrollado por NVIDIA Research. El autor del fine-tuning es el usuario de Hugging Face `learner1119`. La política está especializada en una tarea concreta: manipular el "square saggar" (una pieza cuadrada tipo bandeja) con el brazo y la mano derechos y depositarlo sobre la bandeja derecha.

El modelo se entrenó durante 50.000 pasos sobre datos sintéticos generados en Isaac Sim PhysX e Isaac Lab con domain randomization, combinando episodios con comandos ejecutados bajo una banda de trayectoria gaussiana (POSCO v6: sigma 0,30 rad, length scale 1,0 s) y episodios reales de los layouts compartidos. El espacio de estado/acción es `joint27`: 7 articulaciones del brazo de trabajo más 20 articulaciones de la mano, con objetivos absolutos de articulación y un horizonte de acción de 30 pasos.

Es relevante como ejemplo de pipeline de post-entrenamiento de un VLA fundacional (GR00T N1.7, 3B parámetros) para una tarea de manipulación bimanual/diestra específica, con datos sintéticos físicamente simulados y congelación del VLM. El repo ocupa 12,6 GB y se publica en formato safetensors, sin licencia ni idiomas declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en GR00T N1.7 (nvidia/GR00T-N1.7-3B), con VLM congelado y cabezal de política de acción |
| Parametros totales | 3B (modelo base GR00T N1.7-3B); no se detalla el desglose del checkpoint fine-tuneado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, 12,6 GB) |
| Idiomas soportados | no disponible (el modelo es de control robótico, no de texto general) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Horizonte de accion | 30 pasos |
| Espacio de estado/accion | joint27: 7 articulaciones del brazo de trabajo + 20 articulaciones de la mano, objetivos absolutos de articulacion |
| Entradas sensoriales | camaras head + wrist de trabajo (render Isaac DR) |
| Epocas/pasos de entrenamiento | 50.000 pasos, checkpoint cada 10.000 |
| Hiperparametros | lr 1e-4, batch 32, seed 42, VLM congelado |
| Hardware de entrenamiento | una NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7 (NVIDIA Research), un modelo de visión-lenguaje-acción que combina un backbone VLM con un cabezal de generación de acciones para control robótico. En este fine-tuning el VLM se mantiene congelado y se entrena el cabezal de política sobre el espacio de acciones `joint27`, con un horizonte de 30 pasos y objetivos absolutos de articulación. La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en `meta/` del dataset.

Los datos de entrenamiento provienen de `MP_Isaac_DR_GRP v6`: episodios MP v6 ejecutados con una banda de trayectoria gaussiana alrededor de la trayectoria planificada (sigma 0,30 rad, length scale 1,0 s, con banda lejana y banda cercana al agarre), usando como etiqueta el comando ejecutado. Los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) definen bandejas y la pieza agarrada en el marco del brazo. Los mismos comandos se ejecutaron de nuevo en Isaac Sim PhysX (de donde se toman estados y poses de objetos) y se renderizaron en Isaac Lab con domain randomization. La acción es idéntica a la de los datos MuJoCo v6. Se añadieron los episodios cuadrados de los layouts compartidos (`meta/episodes.jsonl`, `real_episode`) y se retuvieron 10 layouts reales por tarea como conjunto de evaluación.

## Capacidades

- Control robótico de una sola tarea: agarrar el square saggar con el brazo y la mano derechos y colocarlo sobre la bandeja derecha.
- Generación de acciones en el espacio `joint27` (7 articulaciones de brazo + 20 de mano) con objetivos absolutos y horizonte de 30 pasos.
- Política condicionada por observaciones visuales de dos cámaras (cabeza y muñeca de trabajo).
- Entrenamiento robusto a variaciones de trayectoria y de dominio (banda gaussiana POSCO v6 y domain randomization en Isaac Lab).
- No se declara soporte de tool calling, agentes multi-paso, razonamiento textual, matemáticas, visión general ni capacidades multilingües: es una política de acción, no un asistente conversacional.
- No se menciona modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Automatización de pick-and-place en célula robotica: la política recibe las imágenes de cabeza y muñeca y emite 30 pasos de objetivos articulares para coger la pieza cuadrada y colocarla en la bandeja derecha; su entrenamiento con domain randomization en Isaac Lab la hace adecuada para transferir de simulación a un montaje físico con variaciones de iluminación y texturas.
- Generación de demostraciones sintéticas para imitación: al estar entrenada sobre layouts v6 y comandos con banda gaussiana, puede ejecutarse en Isaac Sim para producir rollouts etiquetados que alimenten un pipeline de aprendizaje por imitación posterior.
- Evaluación de políticas VLA en banco de pruebas: sirve como referencia de una política de una sola tarea (single-task) frente a la política generalista GR00T N1.7-3B, útil para medir la ganancia de especialización con 50.000 pasos de fine-tuning.
- Investigación en manipulación con mano articulada: el espacio `joint27` con 20 articulaciones de mano permite estudiar control de destreza (agarre y liberación de una pieza cuadrada) con objetivos absolutos de articulación.
- Control de brazo diestro en tareas de clasificación: el mismo esquema (estado joint27 + dos cámaras + horizonte 30) es reutilizable para otras tareas de colocación sobre bandeja cambiando el dataset y el `modality.json`.
- Benchmark interno de robustez a perturbaciones: la banda de trayectoria gaussiana (sigma 0,30 rad) y el domain randomization permiten evaluar la sensibilidad de la política a desviaciones de trayectoria antes de desplegarla en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se retuvieron 10 layouts reales por tarea como conjunto de evaluación, pero no reporta métricas de éxito ni comparativas numéricas.

## Requisitos de hardware

- El repo pesa 12,6 GB en safetensors, coherente con un modelo de ~3B parámetros en precisión de 16 bits; se requiere al menos esa cantidad de VRAM para cargar los pesos completos.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se necesita una GPU con capacidad de sobra para 3B parámetros más los buffers de observación de dos cámaras (orientativamente A100 40/80 GB, H100 o L40S; no se especifica en la información disponible).
- No hay datos publicados sobre si cabe en GPU de consumo (RTX 4090, etc.) ni sobre cuantizaciones disponibles; el repo no incluye GGUF.
- Opciones de despliegue: no se detallan en la model card; al ser un checkpoint GR00T N1.7, el despliegue esperado es mediante el stack de GR00T/Isaac de NVIDIA, no mediante servidores de texto como vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| learner1119/gr00t-n1.7-posco-r2s-v6-grp-s030-l10-isaacphys-square-joint27-50k | 3B (base GR00T N1.7-3B) | no disponible | Politica VLA de una sola tarea (square saggar a bandeja derecha) | no disponible | Hugging Face, 0 descargas, 0 likes |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo VLA fundacional generalista | no disponible en la informacion proporcionada | Hugging Face (modelo base citado en la model card) |
| Otras politicas single-task de manipulacion (p. ej. Diffusion Policy, ACT) | no disponible | no disponible | Politicas de imitacion para tareas concretas | no disponible | no disponible |

La comparativa se limita al modelo base citado; no se dispone de datos de rendimiento ni de licencia de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos; la propia model card lo etiqueta como "one-task policy".
- Entrenado mayoritariamente con datos sintéticos (Isaac Sim PhysX e Isaac Lab con domain randomization); el salto a hardware real no está validado en la información disponible.
- Depende de las cámaras head y wrist de trabajo y de la definición exacta de `joint27` (7 + 20 articulaciones) y del `modality.json`; cualquier cambio en la cinemática o en la configuración de cámaras invalida la política.
- Licencia no declarada en Hugging Face: no se puede asumir uso comercial sin consultar al autor y las condiciones del modelo base `nvidia/GR00T-N1.7-3B`.
- Sin métricas publicadas de éxito ni de robustez en el conjunto de 10 layouts reales retenidos.
- Riesgo de alucinación no aplica en el sentido textual, pero sí existe riesgo de acciones fuera de rango o inestables si las observaciones se salen de la distribución de entrenamiento (banda gaussiana sigma 0,30 rad).
- Repo con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- No se especifican idiomas ni capacidades de texto: no debe usarse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s030-l10-isaacphys-square-joint27-50k
- Modelo base citado en la model card: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.

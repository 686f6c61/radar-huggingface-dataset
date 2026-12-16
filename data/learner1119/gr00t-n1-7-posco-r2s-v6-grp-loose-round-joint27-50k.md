# learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-round-joint27-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-round-joint27-50k` es un checkpoint de política robótica de una sola tarea, obtenido mediante ajuste fino (fine-tuning) del modelo base `nvidia/GR00T-N1.7-3B`. La tarea consiste en trasladar con el brazo y la mano izquierdos un saggar redondo (una bandeja cerámica refractaria) desde su posición hasta la bandeja izquierda, en un entorno simulado en MuJoCo con variaciones aleatorias de trayectoria.

El modelo se entrena sobre episodios de la variante "MP_MuJoCo_GRP loose v6", donde la trayectoria se perturba con una banda gaussiana (sigma 0,15 rad, escala de longitud 1 s) excepto durante el cierre y la apertura de la mano. La acción se representa como `joint27` (7 articulaciones del brazo activo más 20 de la mano activa) con objetivos articulares absolutos y un horizonte de acción de 30 pasos. El checkpoint corresponde al paso 50.000 de un entrenamiento de 50.000 pasos (un checkpoint cada 10.000), con semilla 42, tasa de aprendizaje 1e-4, batch de 32 y el VLM congelado, ejecutado sobre una NVIDIA B200.

Es relevante como ejemplo de adaptación de un modelo fundacional de robótica (visión-lenguaje-acción) a una tarea industrial concreta mediante datos sintéticos de real2sim, y muestra el flujo de trabajo completo: layouts de escena, configuración de modalidades y entrenamiento con el VLM congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base GR00T N1.7, visión-lenguaje-acción; VLM congelado durante el fine-tuning) |
| Parametros totales | No disponible (el modelo base se etiqueta como 3B en el nombre del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint `nvidia/GR00T-N1.7-3B`, un modelo de política robótica de tipo visión-lenguaje-acción. Durante el entrenamiento se mantiene congelado el VLM y se ajusta el resto de la política con la configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y el archivo `modality.json` incluido en el directorio `meta/` del dataset.

Los datos provienen de la variante MP_MuJoCo_GRP loose v6: episodios de la versión MP v6 ejecutados en MuJoCo con una banda aleatoria gaussiana sobre la trayectoria (sigma 0,15 rad, escala de longitud 1 s) en todo el episodio salvo durante el cierre y la apertura de la mano. La pose de agarre varía por episodio (dispersión de palma medida en el agarre de aproximadamente 1 a 2 cm) y solo se conservan los episodios que terminan limpiamente. La etiqueta de cada episodio es el comando ejecutado (`posco_square_round_tray_mp_grp_loose_real2sim_mujoco_v6`). Se emplean los layouts v6 (`layout_real_v6.json`, sha256 961b7a1b...), con bandejas y saggar en el marco del brazo, los episodios redondos de los layouts compartidos (`meta/episodes.jsonl`, `real_episode`) y 10 layouts reales por tarea reservados para validación. Las cámaras son la de cabeza y la de la muñeca activa, renderizadas en MuJoCo. El entrenamiento usó 50.000 pasos, semilla 42, tasa de aprendizaje 1e-4 y batch 32, sobre una NVIDIA B200.

## Capacidades

- Control robótico de una sola tarea: traslado del saggar redondo con brazo y mano izquierdos hasta la bandeja izquierda.
- Salida de acciones como objetivos articulares absolutos `joint27`: 7 articulaciones del brazo activo y 20 de la mano activa.
- Horizonte de acción de 30 pasos.
- Entrada multimodal basada en dos cámaras: cabeza y muñeca activa, con renderizado MuJoCo.
- Generalización a variaciones aleatorias de trayectoria introducidas durante el entrenamiento (banda gaussiana).
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni otras modalidades en la información disponible.

## Casos de uso

- Automatización de manipulación de piezas cerámicas en línea de producción: la política ejecuta el traslado del saggar redondo a la bandeja izquierda con objetivos articulares absolutos y horizonte de 30 pasos, adecuada para tareas repetitivas de precisión en un puesto fijo.
- Generación de datos sintéticos real2sim: el checkpoint puede servir como política de referencia en MuJoCo para producir trayectorias adicionales o evaluar variantes de layout antes de transferir a un robot real.
- Validación de flujos de fine-tuning de GR00T N1.7: sirve como ejemplo reproducible de entrenamiento con VLM congelado, configuración de modalidades (`modality.json`) y checkpoints cada 10.000 pasos.
- Evaluación de robustez ante perturbaciones de trayectoria: al haberse entrenado con una banda gaussiana (sigma 0,15 rad), permite medir la degradación de la política bajo variaciones controladas de ejecución.
- Investigación en aprendizaje por imitación con datos real2sim: los layouts v6 y los 10 layouts reales reservados por tarea permiten estudiar la brecha entre simulación y realidad en una tarea concreta.
- Integración en pipelines de robótica de investigación: al estar en formato safetensors y basarse en GR00T N1.7, puede cargarse con el stack de NVIDIA para comparar frente a otras políticas de una sola tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 12,6 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- VRAM estimada para inferencia: no disponible (depende del modelo base GR00T N1.7-3B y del formato de carga; no se documenta).
- GPU de entrenamiento utilizada: una NVIDIA B200.
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-round-joint27-50k` | No disponible (base 3B) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas, 0 likes) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3B (según nombre del repo) | No disponible | No disponible en esta ficha | No disponible | Hugging Face (referenciado por el autor) |
| Otras políticas de una sola tarea basadas en GR00T N1.7 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas ni a otros objetos fuera del saggar redondo y la bandeja izquierda.
- Entrenado exclusivamente en simulación (MuJoCo); el rendimiento en robot real no está documentado en la información disponible.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del modelo base y del checkpoint.
- Sin benchmarks publicados ni métricas de éxito reportadas.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- La representación de acción está fijada a `joint27` con objetivos absolutos y horizonte 30; cambiar el robot o la configuración de articulaciones requiere reentrenamiento.
- Riesgo de sobreajuste a los layouts v6 y a las condiciones de renderizado de MuJoCo (cámaras de cabeza y muñeca).
- El VLM se mantiene congelado durante el fine-tuning, por lo que las capacidades lingüísticas y de razonamiento no se adaptan a la tarea.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-round-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B

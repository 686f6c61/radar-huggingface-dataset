# huiwon/vwam_robodojo_c1_hist2_actcon_attn_sigma1_l23_c3init_fmax04_full_b64_60k

## Resumen

vwam_robodojo_c1_hist2_actcon_attn_sigma1_l23_c3init_fmax04_full_b64_60k es un modelo de accion-mundo (world-action model) para robotica desarrollado por el usuario huiwon, especializado en manipulación con efector final (EEF) en el marco de cámara C1. Se construye como un fine-tune sobre los pesos de Cosmos3-Nano y combina un backbone de difusión de vídeo con un módulo ActionDiT que predice trayectorias de acción a partir de observaciones visuales y latentes de futuro.

La aportación técnica principal es un término contrastivo basado en la distancia entre trayectorias de acción (action-distance contrastive term), implementado mediante un cabezal de atención con una única query aprendida que agrupa los tokens futuros de la capa 23 del backbone. El entrenamiento se realiza con destilación auto-supervisada (FRED) usando un profesor EMA y un estudiante con latentes futuros a ruido puro (sigma 1), sobre el conjunto de datos RoboDojo.

El modelo se publica únicamente como checkpoint final de entrenamiento (iteración 60.000) en formato de torch DistributedCheckpoint de 4 rangos, con un tamaño de repositorio de 96,1 GB. Es relevante para la comunidad de robótica porque documenta una receta reproducible de fine-tuning de un modelo de difusión de vídeo preentrenado hacia control robótico con un objetivo contrastivo auxiliar, aunque su licencia es "other" y no se especifican términos de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de difusión de vídeo (Cosmos3-Nano) + ActionDiT; world-action model |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial de 2 latentes de observación según el nombre del modelo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | other |
| Formato de pesos | torch DistributedCheckpoint (4 rangos); carpetas model/, scheduler/, trainer/ |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Cosmos3-Nano y aplica un fine-tune sobre RoboDojo en el marco de cámara C1 con acciones de efector final. La arquitectura combina un backbone de difusión de vídeo con un módulo ActionDiT que consume los latentes de vídeo y produce las acciones del chunk de 32 pasos. El historial de observación es de 2 latentes (History 2) y el split de entrenamiento es el completo (full split).

El entrenamiento añade un término contrastivo de distancia entre acciones: los tokens futuros de la capa 23 del backbone se agrupan mediante un cabezal de atención con una query aprendida en una fila, que se entrena frente a las filas que genera un profesor EMA a partir de un segundo color jitter de los mismos clips. El estudiante ejecuta un forward separado con los latentes futuros a ruido puro (sigma 1), lo que implica tres forwards del backbone por paso; el ActionDiT sigue leyendo el forward de entrenamiento de vídeo. El profesor (net_ema) opera al sigma del estudiante con el mismo ruido. Los objetivos son softmax(-distancia) sobre los clips del paso y una cola de 8.192 elementos, donde la distancia se calcula entre las trayectorias de acción de ambos brazos (poses comandadas relativas a la pose de inicio del chunk en 8 instantes del chunk de 32 pasos, puntos de pinza a 0,10 m, rotación cordal), con tau 0,1 y peso 1,0 frente a la escala de la pérdida de vídeo de 10. El cabezal contrastivo no se usa en inferencia.

El entrenamiento se realizó en 4 GPU H200 con batch global de 64 (16 clips por rango) durante 60.000 iteraciones. La evaluación se hace con el código de la rama `huiwon/actcon-20261218` mediante `vwam/eval/export_eval_camera_eef.sh` y `eval_robodojo.sh` con `C3_VIDEO_THEN_ACTION=2:10` y los dos latentes de historial del cliente.

## Capacidades

- Predicción de trayectorias de acción robótica de efector final (EEF) en el marco de cámara C1 a partir de observaciones visuales.
- Modelado de dinámica visual y de acción mediante difusión de vídeo (world model).
- Generación de chunks de acción de 32 pasos con poses comandadas de ambos brazos y señal de pinza.
- Condicionamiento por historial de 2 latentes de observación.
- Entrenamiento con destilación auto-supervisada (FRED) con profesor EMA.
- Cabezal contrastivo de atención sobre tokens futuros de la capa 23 (solo en entrenamiento, no en inferencia).
- No se documentan capacidades de texto, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Control de manipulación con efector final en simulación: el modelo predice chunks de 32 pasos de poses comandadas de ambos brazos y pinza a partir de observaciones de cámara C1, adecuado para políticas de imitación en entornos RoboDojo.
- Evaluación de recetas de fine-tuning de world-action models: sirve como referencia reproducible para comparar el efecto del término contrastivo de distancia entre acciones frente al baseline sin FRED.
- Generación de datos sintéticos de trayectorias: al ser un modelo de difusión de vídeo y acción, puede usarse para muestrear rollouts condicionados por observación inicial en tareas de manipulación.
- Investigación en representaciones latentes de acción: el cabezal contrastivo sobre la capa 23 permite estudiar qué información de trayectoria capturan las capas intermedias del backbone de vídeo.
- Benchmark de destilación EMA en difusión: la configuración estudiante-profesor con sigma 1 y cola de 8.192 elementos es reutilizable para experimentos de auto-destilación en otros dominios robóticos.
- Base para fine-tuning en tareas específicas: al publicarse el checkpoint completo con scheduler y trainer, se puede reanudar el entrenamiento o adaptar a nuevos conjuntos de manipulación con el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 96,1 GB e incluye net + net_ema, scheduler y trainer; el estado del optimizador no está incluido.
- El entrenamiento se realizó en 4 GPU H200 con batch global de 64 (16 clips por rango).
- No se especifica la VRAM necesaria para inferencia; por el tamaño del checkpoint y la presencia de net_ema, se requiere hardware de数据中心 (A100/H100/H200) para carga completa.
- No hay datos sobre si cabe en GPU de consumo (RTX 4090, etc.) ni sobre cuantizaciones disponibles.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI); la evaluación se realiza con los scripts del repositorio (`vwam/eval/export_eval_camera_eef.sh`, `eval_robodojo.sh`).
- No se publican latencias ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vwam_robodojo_c1_hist2_actcon_attn_sigma1_l23_c3init_fmax04_full_b64_60k | no disponible | no disponible | no disponible | other | Hugging Face (repo 96,1 GB) |
| huiwon/vwam_robodojo_c1_hist2_nofred_c3init_fmax04_full_b64_60k (baseline) | no disponible | no disponible | no disponible | other | Hugging Face (referenciado en la model card) |
| Cosmos3-Nano (pesos base) | no disponible | no disponible | no disponible | no disponible | no disponible |

El baseline directo es el modelo sin término contrastivo FRED, del mismo autor y con la misma configuración de historial y split. Cosmos3-Nano es el modelo preentrenado del que parten los pesos. No se dispone de datos de benchmarks ni de parámetros para una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia "other": no se especifican términos de uso comercial; es necesario consultar el repositorio para conocer las restricciones.
- El modelo está especializado en el marco de cámara C1 y en el conjunto RoboDojo; no se documenta generalización a otras cámaras, robots o tareas.
- No se publican benchmarks ni métricas de éxito, por lo que no es posible evaluar su rendimiento frente a alternativas.
- El checkpoint se distribuye en formato torch DistributedCheckpoint de 4 rangos, lo que complica su carga en entornos con distinto número de GPUs.
- El estado del optimizador no está incluido, lo que limita la reanudación exacta del entrenamiento.
- El cabezal contrastivo no se usa en inferencia; su aportación solo se manifiesta en los pesos entrenados.
- No hay información sobre sesgos, alucinación, idiomas ni limitaciones de contexto (no aplica a un modelo de robótica, pero no se documenta).
- El repositorio de 96,1 GB incluye net_ema, lo que duplica el espacio respecto a un checkpoint de inferencia típico.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_actcon_attn_sigma1_l23_c3init_fmax04_full_b64_60k
- Baseline referenciado: huiwon/vwam_robodojo_c1_hist2_nofred_c3init_fmax04_full_b64_60k (no se proporciona URL directa)
- Rama de código: `huiwon/actcon-20261218` (no se proporciona URL directa)
- Scripts de entrenamiento y evaluación: `examples/launch_camera_eef.sh`, `vwam/eval/export_eval_camera_eef.sh`, `eval_robodojo.sh` (no se proporcionan URLs directas)

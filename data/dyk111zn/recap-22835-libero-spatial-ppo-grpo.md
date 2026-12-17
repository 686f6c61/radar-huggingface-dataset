# dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO

## Resumen

RECAP-22835-LIBERO-Spatial-PPO-GRPO es un artefacto de investigación publicado por el usuario dyk111zn en Hugging Face que contiene el estado completo de un experimento de aprendizaje por refuerzo para robótica sobre el benchmark LIBERO-Spatial. No es un modelo de lenguaje: empaqueta una política de control entrenada hasta el paso 22835, un world model Cosmos 2.5 (con pesos EMA en el paso 6000), un reward model basado en ResNet, 500 trayectorias de recolección en HDF5 y los scripts de entrenamiento PPO/GRPO asociados.

El objetivo del experimento es comparar dos variantes de optimización desde la misma política inicial (que logra 434/500 aciertos, un 86,8 % en LIBERO-Spatial): PPO puro frente a PPO+GRPO sin puerta coseno (`nogate`), donde el grupo híbrido añade gradientes de imaginación generados por el world model con coincidencia de norma y peso relativo 0,10. El repositorio ocupa 58,0 GB y está etiquetado con los idiomas `zh` y `region:us`, sin licencia declarada.

Su relevancia es acotada: se trata de material de reproducción de un experimento concreto de RL para manipulación robótica, no de un modelo listo para uso general. El propio autor indica que el entrenamiento de ocho GPU y las tasas de éxito tras la actualización están pendientes de verificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de robótica (actor) + world model Cosmos 2.5 (DiT de dos vistas) + reward model ResNet; detalles internos no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | `zh` (según metadatos del repositorio) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`, `.pth`), HDF5 en tar, parches y scripts Python |

## Arquitectura y entrenamiento

El repositorio agrupa tres componentes entrenables. Por un lado, la política inicial del paso 22835 (`policy/global_step_22835/actor/model_state_dict/full_weights.pt`) con su receta CFG=1,0. Por otro, un world model Cosmos 2.5 de dos vistas, entrenado desde el paso 4000 hasta el 6000 con 500 trayectorias reales, del que se incluyen pesos EMA (`wm/checkpoints/step_006000.pt`) y estados completos del optimizador. Por último, un reward model `task_balanced_resnet_rm.pth` que puntúa las tareas de forma equilibrada.

El procedimiento de entrenamiento combina PPO real con GRPO sobre imaginación. La rama real usa microbatch 30 y la rama del world model microbatch 32, con 16 pasos externos de entrenamiento y reparto de VRAM bajo demanda entre procesos. Se aplica un parche de FSDP para Torch 2.7.1 que corrige la pérdida de enlace de parámetros raíz con `NO_SHARD + use_orig_params=true` tras la retropropagación de precalentamiento; el parche se validó con una regresión Gloo de dos procesos que cubre acumulación de gradientes, actualización AdamW y recuperación DCP. El autor advierte que el entrenamiento end-to-end en ocho GPU sigue sin verificar y que dos intentos previos de la cola `nogate`/`cos89` abortaron antes de la primera actualización de política.

## Capacidades

- Control robótico en el benchmark LIBERO-Spatial: la política inicial alcanza 434/500 episodios correctos (86,8 %).
- Generación de trayectorias imaginadas mediante el world model Cosmos 2.5 de dos vistas para aumentar la señal de entrenamiento.
- Evaluación automática de tareas con un reward model ResNet balanceado por tarea.
- Entrenamiento RL con PPO real y GRPO sobre imaginación, con coincidencia de norma de gradiente y peso relativo configurable.
- Reanudación de experimentos: el repositorio incluye estados de optimizador, índices de reinicio (`collection-and-kir.tar`) y configuración resuelta para ambos brazos (`ppo_only` y `nogate`).
- Precomprobación en CPU (`--check`) antes de lanzar el entrenamiento.
- No se documentan capacidades de generación de texto, visión general, tool calling, agentes ni razonamiento multi-paso fuera del bucle de RL descrito.

## Casos de uso

- Reproducción del experimento PPO frente a PPO+GRPO: el repositorio incluye configuraciones resueltas y resúmenes de lanzamiento para ambos brazos, de modo que un grupo de investigación puede relanzar la comparación desde el mismo punto de partida (paso 22835, CFG=1,0).
- Estudio de métodos de RL con world models: el par world model Cosmos 2.5 + reward model ResNet permite analizar cómo afecta la imaginación con coincidencia de norma al rendimiento en LIBERO-Spatial.
- Auditoría de parches de FSDP: el parche para Torch 2.7.1 y su script de regresión Gloo sirven como referencia para depurar problemas de `NO_SHARD` con `use_orig_params=true` en otros proyectos.
- Reanudación de entrenamientos interrumpidos: los estados de optimizador y los índices de reinicio permiten retomar el bucle de RL tras fallos, algo relevante dado que dos intentos previos abortaron antes de la primera actualización.
- Investigación en manipulación robótica con benchmarks estandarizados: las 500 trayectorias HDF5 con marcas de tiempo en nanosegundos pueden reutilizarse para entrenar o evaluar otros world models.
- Validación de pipelines de entrenamiento distribuido: los microbatch diferenciados (30 real, 32 world model) y el reparto de VRAM bajo demanda son un caso de estudio para configurar FSDP en ocho GPU.
- No se identifican casos de uso de inferencia en producción: el artefacto no es un modelo desplegable para aplicaciones de usuario final.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Éxito inicial en LIBERO-Spatial | 434/500 (86,8 %) | Política del paso 22835, CFG=1,0 |
| Éxito tras actualización PPO puro | No disponible | Pendiente de medición |
| Éxito tras actualización PPO+GRPO `nogate` | No disponible | Pendiente de medición |
| Éxito en bucle cerrado con world model | No disponible | Pendiente de medición |
| Precomprobación CPU de ambos brazos | 0 (correcta) | `preflight/ppo_only` y `preflight/nogate` |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 58,0 GB, pero no se desglosa el tamaño de cada componente.
- GPU recomendadas: el autor describe un entrenamiento de ocho GPU con FSDP, microbatch 30 en la rama real y 32 en la rama del world model; no se especifica el modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). El flujo previsto es ejecutar `python -m cosmos25.run_recap22835_nogate_no_pool --asset-root /path/to/restored-run` dentro del entorno `rlinf-openpi` con Torch 2.7.1 y el parche de FSDP aplicado.
- Latencia y throughput: no disponibles.
- Almacenamiento: se recomienda descargar el repositorio completo y verificar la integridad con `sha256sum -c SHA256SUMS`.
- Dependencias externas: el VAE de vídeo, los embeddings de texto vacíos, los parámetros de normalización de acciones y el tokenizador PaliGemma se descargan de fuentes upstream; dos ficheros de NVIDIA requieren aceptar previamente las condiciones de acceso en su repositorio oficial.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni resultados de otros sistemas en LIBERO-Spatial.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica términos de uso, por lo que no puede asumirse uso comercial ni redistribución sin consultar `NOTICE.txt` y los términos de las dependencias upstream (incluidos los ficheros de NVIDIA con acceso restringido).
- Resultados incompletos: el entrenamiento en ocho GPU, la tasa de éxito tras la actualización y el rendimiento en bucle cerrado con el world model están sin verificar; dos intentos previos abortaron antes de la primera actualización de política.
- Dependencia de rutas absolutas: los ficheros de precomprobación conservan las rutas del servidor original de modelos, datos y salidas, de modo que al migrar hay que restaurar los montajes o sustituir las rutas según el documento de traspaso.
- Entorno frágil: requiere Torch 2.7.1 con el parche de FSDP aplicado y un entorno Cosmos reconstruido a partir de dos archivos binarios públicos; no se garantiza funcionamiento fuera de esa combinación.
- Idioma: los metadatos declaran únicamente `zh`; la documentación principal está en chino.
- Alcance estrecho: es material de reproducción de un experimento, no un modelo general; no debe esperarse capacidad de generación de texto, visión general ni diálogo.
- Riesgo de sobreajuste al benchmark: las métricas reportadas (434/500) corresponden a LIBERO-Spatial y no permiten extrapolar rendimiento a otras tareas de manipulación.
- Sin datos de sesgo ni de alucinación: al no tratarse de un modelo de lenguaje, estas categorías no aplican, pero tampoco se documenta el comportamiento de la política fuera de la distribución de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO
- Script de lanzamiento `nogate`: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/resolve/main/project/experiments/cosmos25/run_recap22835_nogate_no_pool.py
- Notas de recuperación y lanzamiento: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/code/SOURCE-README.md
- Parche FSDP para Torch 2.7.1: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/resolve/main/reproduction/patches/torch-2.7.1-fsdp-no-shard-backward.patch
- Script de regresión FSDP: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/project/experiments/tests/fsdp_no_shard_freeze_probe.py
- Pesos de la política (paso 22835): https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/policy/global_step_22835/actor/model_state_dict/full_weights.pt
- Receta CFG=1,0: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/policy/recap22835_cfg1.yaml
- Trayectorias y índices de reinicio: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/data/collection-and-kir.tar
- Pesos EMA del world model (paso 6000): https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/wm/checkpoints/step_006000.pt
- Reward model: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/reward/task_balanced_resnet_rm.pth
- Precomprobación PPO puro (configuración): https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/results/recap22835_ppo_vs_grpo_nogate_prepared_20261205/preflight/ppo_only/resolved_config.yaml
- Precomprobación PPO puro (resumen): https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/results/recap22835_ppo_vs_grpo_nogate_prepared_20261205/preflight/ppo_only/launch_summary.json
- Precomprobación `nogate` (configuración): https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/results/recap22835_ppo_vs_grpo_nogate_prepared_20261205/preflight/nogate/resolved_config.yaml
- Precomprobación `nogate` (resumen): https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/results/recap22835_ppo_vs_grpo_nogate_prepared_20261205/preflight/nogate/launch_summary.json
- Documento de marco y configuración: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/docs/recap22835_cfg1_framework.md
- Documento de traspaso en chino: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/docs/recap22835_cfg1_handoff.md
- Dependencias públicas: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/public_sources.json
- Lista de artefactos: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/artifacts.json
- Sumas SHA256: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/SHA256SUMS
- Aviso de licencias: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/NOTICE.txt
- Instrucciones del entorno Cosmos: https://huggingface.co/dyk111zn/RECAP-22835-LIBERO-Spatial-PPO-GRPO/blob/main/envs/cosmos-policy/README.md

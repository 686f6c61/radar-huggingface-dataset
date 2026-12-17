# 4u-79/openamrobot-ag06-act-s11

## Resumen

OpenAMRobot RC.2 AG06 — C11 ACT Baseline (identificador `S11`, `Run B`) es un checkpoint de política de control robótico basado en ACT (Action Chunking with Transformers) publicado por el usuario 4u-79 en Hugging Face. No es un modelo de lenguaje: es una política de imitación entrenada para la tarea de recoger y levantar productos de supermercado (grocery pick-lift) en simulación MuJoCo, dentro del proyecto OpenAMRobot de IA encarnada.

El repositorio contiene dos checkpoints: `act_policy_best.pt` (fuente de pesos "model") y `act_policy_ema.pt` (fuente "ema"), entrenados durante 3 épocas y 46.320 pasos globales en BF16/TF32 sobre 997 episodios aceptados (798 de entrenamiento y 199 de validación, 308.547 fotogramas a 30 fps) del dataset `openamrobot/gym-grocery-pick-lift-expert`.

Su relevancia es limitada fuera del proyecto: el propio autor marca el estado de gobernanza como `NOT_VERIFIED_PHYSICAL`, con `production_acceptance: NOT_VERIFIED`, cero rollouts en bucle cerrado y `policy_output_enabled: False` en RC.2. Es, por tanto, un artefacto de investigación intermedio, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación para control robótico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones y acciones por paso) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch, BF16/TF32 durante entrenamiento) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`): `act_policy_best.pt` y `act_policy_ema.pt` |

## Arquitectura y entrenamiento

La arquitectura es ACT (Action Chunking with Transformers), un esquema de imitación que predice bloques de acciones futuras a partir de observaciones, habitual en manipulación robótica. No se dispone de detalles del número de parámetros, dimensión de las observaciones ni configuración del transformer en la información proporcionada.

El entrenamiento se realizó en precisión mixta BF16/TF32 durante 3 épocas y 46.320 pasos globales sobre el dataset `openamrobot/gym-grocery-pick-lift-expert` (revisión `train-415817f02a8d`), con 997 episodios aceptados (798 train / 199 val) y 308.547 fotogramas a 30 fps. La métrica de validación L1 física bajó de 0,3172 en la época 1 a 0,1162 en la época 3, con una norma de gradiente final de 0,995. El autor señala que el objetivo PB-GYM-03 no se cumplió tal como estaba escrito (997 de 1.000 episodios aceptados, desviación documentada en el Issue #24 D11). El código de entrenamiento y carga está en el repositorio `4u-79/openamrobot-embodied-ai`, rama `draft/ag06-train-sync-8a925fe`, commit `1f9e0018717eed336657685afb0a687fb211943e`.

## Capacidades

- Predicción de acciones de manipulación robótica (pick-lift de productos) en entorno simulado MuJoCo.
- Política de imitación entrenada por comportamiento experto (no reinforcement learning).
- Checkpoint principal (`best`) y checkpoint con media móvil exponencial (`ema`) para comparación.
- Salida de política deshabilitada en RC.2 (`policy_output_enabled: False`): el modelo no está habilitado para emitir acciones en producción.
- No soporta generación de texto, código, matemáticas, visión general, tool calling ni agentes multi-paso.
- No dispone de capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Investigación en imitación robótica: servir como línea base reproducible (baseline) para comparar variantes de ACT en la tarea grocery pick-lift dentro de MuJoCo.
- Evaluación de pipelines de entrenamiento: validar que el gate de pre-flight C10 (`--qa-batch-size 50 --qa-workers 4`) produce hashes de informe consistentes entre entrenamiento y evaluación.
- Estudio de checkpoints EMA frente a best: analizar la diferencia de comportamiento entre `act_policy_best.pt` y `act_policy_ema.pt` en validación.
- Reproducción de experimentos: reconstruir el entrenamiento con el código del repositorio `openamrobot-embodied-ai` y el dataset `gym-grocery-pick-lift-expert` para verificar las métricas publicadas.
- Desarrollo de infraestructura de simulación: integrar el loader D8 del repositorio para probar el flujo de carga de políticas en entornos simulados.
- Auditoría de gobernanza de modelos: usar el estado `NOT_VERIFIED_PHYSICAL` y los checks excusados (`C10_REAL_EPISODE`, `C10_CALIBRATION`) como ejemplo de trazabilidad y control de calidad en proyectos de IA encarnada.

## Benchmarks y rendimiento

Métricas de entrenamiento y validación publicadas en la model card (Run B, BF16/TF32, 3 épocas, 46.320 pasos):

| Epoca | Paso global | Train loss | Train L1 (fisica) | Val prior L1 (norm.) | Val prior L1 (fisica) | Norma de gradiente |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 15.440 | 0,2180 | 0,4652 | 0,02438 | 0,3172 | 3,555 |
| 2 | 30.880 | 0,0467 | 0,1782 | 0,01530 | 0,1928 | 1,200 |
| 3 | 46.320 | 0,0444 | 0,1290 | 0,00949 | 0,1162 | 0,995 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni evaluaciones en bucle cerrado (`closed_loop_rollouts: 0`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 0,1 GB, lo que sugiere un checkpoint pequeño, pero no se especifica la huella en memoria).
- GPU recomendadas: no disponible; el entrenamiento se realizó en BF16/TF32, lo que requiere GPU con soporte para esas precisiones.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: carga mediante PyTorch con el loader D8 del repositorio `4u-79/openamrobot-embodied-ai`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas ACT ni con modelos de control robótico alternativos.

## Limitaciones y advertencias

- Estado de gobernanza `NOT_VERIFIED_PHYSICAL`: no verificado en entorno físico.
- `production_acceptance: NOT_VERIFIED` y `closed_loop_rollouts: 0`: no hay evidencia de funcionamiento en bucle cerrado.
- `policy_output_enabled: False` en RC.2: la salida de política está deshabilitada.
- El archivo `c10_policy.json` usa umbrales de marcador de posición no revisados.
- Checks `NOT_VERIFIED` excusados: `C10_REAL_EPISODE` (sintético) y `C10_CALIBRATION` (no medido).
- Objetivo PB-GYM-03 no cumplido tal como estaba escrito (997 de 1.000 episodios aceptados).
- Licencia no disponible: no se puede confirmar el uso comercial.
- Requisito de reproducibilidad: cualquier ejecución de evaluación `oa-c11-eval` debe usar `--qa-batch-size 50` para que el hash del informe coincida con el del entrenamiento.
- Modelo específico de una tarea simulada (grocery pick-lift); no generaliza a otras tareas ni dominios sin reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/4u-79/openamrobot-ag06-act-s11
- Repositorio de código y entrenamiento: https://github.com/4u-79/openamrobot-embodied-ai (rama `draft/ag06-train-sync-8a925fe`, commit `1f9e0018717eed336657685afb0a687fb211943e`)
- Dataset: `openamrobot/gym-grocery-pick-lift-expert` (revisión `train-415817f02a8d`)

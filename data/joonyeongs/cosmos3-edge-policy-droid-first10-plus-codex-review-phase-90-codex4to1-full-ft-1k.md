# joonyeongs/cosmos3-edge-policy-droid-first10-plus-codex-review-phase-90-codex4to1-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para control robótico desarrollado originalmente por NVIDIA sobre la familia Cosmos3. Esta variante concreta es un ajuste fino completo (full fine-tuning) del checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID` (revisión `0110e64ca982589f1a3d856cbdd7d465dccb79bc`), publicado por el usuario joonyeongs dentro del ecosistema RoboLab y entrenado sobre el conjunto de datos DROID.

El modelo resuelve el problema de generar acciones motoras de robot (chunks de 32 pasos de posiciones articulares) a partir de observaciones visuales y una instrucción de tarea en lenguaje natural. Se entrena con la receta RoboLab DROID y, en esta variante, sobre una mezcla de demostraciones reales (primeras 10 demos por tarea) y fases sintéticas generadas con Codex (PyRUA-Lean), con un sobremuestreo 4:1 de las ventanas de Codex.

Es relevante como ejemplo de ajuste fino de política sobre datos limitados y aumentados sintéticamente: parte de un base de 3.859 millones de parámetros, se entrena durante 1.000 pasos en 2 A100-80GB (7,8 h) y se sirve mediante el servidor de evaluación RoboLab. No es un modelo de lenguaje general, sino un componente de control dentro de un pipeline de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (familia cosmos3_omni; transformer con torre de comprensión congelada y generador de acciones) |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventanas de 32 pasos de acción; contexto visual no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW License 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (repositorio de 9,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cosmos3 en su variante Edge-Policy para robótica. El ajuste fino es de tipo "generator full fine-tuning": se actualizan todos los pesos del lado generador, mientras que la torre de comprensión permanece congelada y se usan K/V de texto en caché. La salida es un chunk de 32 pasos de posiciones articulares (joint positions), servido mediante `action_policy_server_robolab`.

El entrenamiento parte de `nvidia/Cosmos3-Edge-Policy-DROID` y de dos conjuntos: `joonyeongs/cosmos3-edge-pyrua-sol-fixed-150` restringido a las primeras 10 demos por tarea (60 episodios) y `joonyeongs/cosmos3-edge-first10ft400-codex-review-phase-pyrua-sol-fixed-90`. La mezcla de muestreo combina ventanas de trayectoria completa (17.178), arranques de Codex (20.899, sobremuestreados 4:1) y arranques de Cosmos3 (14.461, pool de replay a fracción 0,1207), resultando en aproximadamente 39,7 % first-10, 48,3 % Codex y 12,1 % Cosmos3. Se usaron 1.000 actualizaciones con lr 2e-5, warmup lineal de 50 pasos y decaimiento lineal, batch global 64 en 2 A100-80GB (7,8 h). El servido requiere el "gripper flip" por defecto.

## Capacidades

- Generación de políticas de acción robótica: predice chunks de 32 pasos de posiciones articulares a partir de observaciones visuales e instrucciones de tarea.
- Control de manipulación robótica en entornos tipo DROID/RoboLab (apilar bloques, colocar objetos en contenedores, etc.).
- Mezcla de datos reales y sintéticos: incorpora fases generadas con Codex (PyRUA-Lean) para aumentar la cobertura de trayectorias.
- Servido como servidor de política (`action_policy_server_robolab`) con formato de prompt JSON y guidance interval configurable.
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible (no es un modelo de lenguaje general).
- Modo thinking: no disponible.
- Visión, audio u otras modalidades: no disponibles explícitamente en la información.

## Casos de uso

- Manipulación robótica en laboratorio: el modelo genera chunks de 32 acciones articulares para tareas de pick-and-place (por ejemplo, "Put the lizard away in the bin"), adecuado por su entrenamiento específico sobre DROID.
- Evaluación de recetas de fine-tuning: sirve como referencia para comparar mezclas de datos reales frente a sintéticos en el pipeline RoboLab.
- Investigación en aprendizaje por imitación: permite estudiar el efecto del sobremuestreo de fases sintéticas (Codex) sobre el error de predicción de acciones.
- Despliegue en servidores de política: se integra en `RobolabPolicyService` para consultas sobre frames y comparación con acciones demostradas.
- Apilado y ordenación de objetos: la tarea "Stack the blocks in the order from bottom to top: red, blue, green, yellow" muestra utilidad en tareas secuenciales de manipulación.
- Clasificación y recogida selectiva: la tarea "Put all the red things in the grey bin" ejemplifica uso en tareas de selección por atributos visuales.
- Reanudación de entrenamientos: el checkpoint es resumible (continúa desde el último checkpoint bajo `RESUME_ROOT`), útil en experimentos iterativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de éxito de tarea en la información disponible. La model card incluye únicamente una comprobación de exportación (no una evaluación de política) con error absoluto medio (MAE) en radianes sobre chunks de 32 pasos:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,0799 |
| 0 | 69 | Put the lizard away in the bin | 0,0748 |
| 25 | 0 | Put the canned food in the grey bin | 0,0435 |
| 25 | 60 | Put the canned food in the grey bin | 0,0429 |
| 50 | 0 | Stack the blocks... red, blue, green, yellow | 0,0642 |
| 50 | 292 | Stack the blocks... red, blue, green, yellow | 0,0572 |
| 75 | 0 | Put all the red things in the grey bin | 0,1984 |
| 75 | 225 | Put all the red things in the grey bin | 0,1153 |
| | | **Media** | **0,0845** |

El éxito en bucle cerrado (RoboLab closed-loop success) no ha sido evaluado todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repositorio pesa 9,2 GB en safetensors, lo que sugiere que la inferencia en precisión completa requiere al menos ~16 GB de VRAM (estimación orientativa, no confirmada).
- GPU recomendadas: el entrenamiento se realizó en 2× A100-80GB; para inferencia se recomienda A100 o H100 por el tamaño del modelo.
- ¿Cabe en GPU de consumo? No confirmado; con cuantización podría ser posible en GPUs de 24 GB, pero no hay datos publicados.
- Opciones de despliegue: servidor propio `cosmos_framework.scripts.action_policy_server_robolab` con `--checkpoint-path`, `--port`, `--format-prompt-as-json True` y `--guidance-interval 960 1001`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| joonyeongs/cosmos3-edge-policy-droid-first10-plus-codex-review-phase-90-codex4to1-full-ft-1k (este) | 3.859 M | no disponible | OpenMDW 1.1 | Hugging Face, 21 descargas |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible | no disponible | OpenMDW 1.1 | Hugging Face |
| joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-plus-codex-review-phase-90-full-ft-1k | no disponible | no disponible | no disponible | Hugging Face |
| joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-fixed-150-first10-full-ft-400 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El éxito en bucle cerrado no ha sido evaluado; el MAE de exportación no mide éxito de tarea.
- El modelo está especializado en tareas DROID/RoboLab concretas; no es un modelo de propósito general.
- Depende de la mezcla de datos de entrenamiento (primeras 10 demos por tarea y fases sintéticas), lo que puede limitar la generalización a otras tareas o entornos.
- Riesgo de sesgo hacia las tareas y objetos presentes en el dataset DROID.
- Requiere servir con el "gripper flip" por defecto; no pasar `--no-flip-gripper`.
- Licencia OpenMDW 1.1: revisar los términos para uso comercial antes de desplegar.
- Idiomas soportados no disponibles; el modelo no está pensado para generación de texto libre.
- Solo se diferencian del base los shards de pesos del transformer; el resto del layout es idéntico.

## Enlaces

- Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-first10-plus-codex-review-phase-90-codex4to1-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset: https://huggingface.co/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Dataset Codex: https://huggingface.co/joonyeongs/cosmos3-edge-first10ft400-codex-review-phase-pyrua-sol-fixed-90
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia: https://openmdw.ai/license/1-1/

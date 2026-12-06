# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-closest-25-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para control robótico desarrollado originalmente por NVIDIA y afinado aquí por el usuario joonyeongs. Se trata de un ajuste fino completo del checkpoint base `nvidia/Cosmos3-Edge-Policy-DROID` sobre un subconjunto de demostraciones del conjunto de datos DROID (dominio RoboLab), con el objetivo de generar secuencias de acciones motoras a partir de observaciones visuales. El modelo resultante es un experimento de selección de datos de entrenamiento supervisado (SFT), no un modelo de lenguaje de propósito general.

El repositorio contiene 3.859.003.312 parámetros en formato safetensors (9,2 GB) y mantiene exactamente la estructura del checkpoint base; solo difieren las particiones de pesos del transformer. Se entrenó durante 1000 pasos con un batch global de 64 sobre 2 GPUs A100-80GB durante 6,8 horas, con una tasa de aprendizaje de 2e-5 y un calentamiento lineal de 50 pasos.

Este modelo forma parte de una serie de 24 ejecuciones que comparan criterios de selección de datos para el ajuste fino de políticas robóticas. Es relevante para investigadores que trabajan en aprendizaje por imitación, curación de datos para robótica y evaluación de políticas de manipulación, aunque su utilidad práctica está acotada al dominio DROID/RoboLab y a la tarea concreta de generación de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de política (cosmos3_omni, difusión para generación de acciones) |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de acciones robóticas, no de texto) |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Cosmos3 (etiqueta `cosmos3_omni`), un transformer de política orientado a la generación de secuencias de acciones. El ajuste fino fue de tipo "generator full fine-tuning": se actualizan todos los pesos del lado del generador, mientras que la torre de comprensión (understanding tower) permanece congelada y utiliza K/V de texto en caché. La librería asociada es `cosmos` y el pipeline de inferencia se sirve mediante `cosmos_framework.scripts.action_policy_server_robolab`.

El entrenamiento se realizó sobre el conjunto `joonyeongs/pyrua-sol-collected-demo-closest-25` (revisión 62464ab), que contiene 25 demostraciones por tarea para 6 tareas, seleccionadas como el conjunto "más cercano" (closest) respecto a la política base, dentro de un estudio que compara criterios de diversidad y brecha de distribución. Se muestrearon todas las ventanas de trayectoria completa de forma uniforme, sin currículo ni reponderación. La configuración: 1000 actualizaciones, batch global 64 (2 GPUs × 32 × acumulación 1), LR 2e-5 con calentamiento lineal de 50 pasos y decaimiento lineal hasta 0, ejecutado en 2× A100-80GB durante 6,8 horas. El código de entrenamiento está en la rama `robolab-droid-train-edge-privileged-phases` del repositorio `joonyeongs/cosmos-framework` (commit `95bad15`).

## Capacidades

- Generación de secuencias de acciones motoras (chunks de 32 pasos de posición articular) a partir de observaciones visuales en el dominio RoboLab/DROID.
- Control de manipulación robótica en tareas de pick-and-place, apilamiento y clasificación de objetos.
- Inferencia como servidor de política mediante el script `action_policy_server_robolab` con formato de prompt JSON y `guidance-interval 960 1001`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido de los LLM.
- Capacidades multilingües: no aplicables (modelo de acciones).
- No se documentan capacidades de visión general, audio ni modo "thinking".

## Casos de uso

- Investigación en selección de datos para SFT robótico: este checkpoint es una de 24 ejecuciones que comparan criterios de curación (closest, diverse, random, farthest); se usaría como punto de comparación para medir el impacto del criterio de selección en el error de predicción de acciones.
- Evaluación de políticas de manipulación en RoboLab: sirviendo el modelo con `action_policy_server_robolab` y el flip de gripper por defecto, se puede medir la tasa de éxito en bucle cerrado en las 6 tareas del conjunto (aunque el autor indica que aún no se ha evaluado el éxito en bucle cerrado).
- Reproducción de experimentos de ajuste fino completo: el repositorio conserva el layout exacto del checkpoint base, lo que permite reproducir el entrenamiento con la receta documentada (LR 2e-5, 1000 pasos, batch 64).
- Análisis de error de predicción de acciones: comparando los chunks predichos de 32 pasos con las acciones demostradas mediante MAE en radianes, como hace el "export check" del autor.
- Base para ajustes posteriores en dominios DROID: al ser un fine-tune completo del checkpoint NVIDIA, puede servir como punto de partida para otras tareas de manipulación dentro del mismo dominio.
- Estudio de la brecha de distribución entre política base y datos de demostración: el conjunto "closest" se eligió por proximidad a la política base, por lo que el modelo es útil para analizar cómo afecta esa proximidad al rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje. El autor proporciona un "export check" que no es una evaluación de política, sino una comparación de error absoluto medio (MAE, en radianes) entre chunks predichos de 32 pasos y acciones demostradas:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,1397 |
| 0 | 69 | Put the lizard away in the bin | 0,0520 |
| 25 | 0 | Put the canned food in the grey bin | 0,0420 |
| 25 | 60 | Put the canned food in the grey bin | 0,0583 |
| 50 | 0 | Stack the blocks... red, blue, green, yellow | 0,0823 |
| 50 | 292 | Stack the blocks... red, blue, green, yellow | 0,0869 |
| 75 | 0 | Put all the red things in the grey bin | 0,3009 |
| 75 | 225 | Put all the red things in the grey bin | 0,1056 |
| | | **Media** | **0,1085** |

El éxito en bucle cerrado en RoboLab no ha sido evaluado todavía.

## Requisitos de hardware

- El entrenamiento se realizó en 2× A100-80GB durante 6,8 horas; se desconoce la VRAM exacta de inferencia.
- Con 3.859 millones de parámetros en safetensors (9,2 GB en fp16/bf16), la inferencia requiere al menos ~8 GB de VRAM para los pesos, más overhead de activaciones y del servidor de política; una GPU de 16-24 GB es un mínimo razonable, aunque no está confirmado.
- GPU recomendadas: A100-80GB o H100 para servir con comodidad; RTX 4090 (24 GB) podría ser suficiente para inferencia en precisión reducida, pero no se documenta.
- Opciones de despliegue: servidor propio `action_policy_server_robolab` del paquete `cosmos_framework`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cosmos3-edge-policy-droid-pyrua-sol-collected-demo-closest-25-full-ft-1k (este) | 3.859 M | no disponible | OpenMDW 1.1 | Hugging Face, 0 descargas |
| nvidia/Cosmos3-Edge-Policy-DROID (base) | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| Otros runs de la serie de 24 (diverse, random, farthest) | no disponible | no disponible | OpenMDW 1.1 | no disponible en la información |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de política robótica, no de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para generación de texto.
- El éxito en bucle cerrado en RoboLab no ha sido evaluado; el único dato de rendimiento es un MAE de predicción de acciones (media 0,1085 rad), que no mide éxito de tarea.
- El MAE del episodio 75 en el frame 0 es notablemente alto (0,3009 rad), lo que sugiere variabilidad en la precisión según la tarea y el frame inicial.
- Entrenado sobre solo 25 demostraciones por tarea y 6 tareas, con 1000 pasos: riesgo de sobreajuste al conjunto "closest" y baja generalización a otras distribuciones.
- Requiere servir con el flip de gripper por defecto; no pasar `--no-flip-gripper` o el comportamiento puede ser incorrecto.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial; la model card la describe como la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-06): no hay evidencia de validación por la comunidad.
- Sesgos conocidos y riesgo de alucinación: no aplicables en el sentido de LLM, pero la política puede generar acciones fuera de distribución en estados no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-closest-25-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Dataset de entrenamiento: https://huggingface.co/datasets/joonyeongs/pyrua-sol-collected-demo-closest-25
- Dataset de export check: https://huggingface.co/datasets/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/

# Louis1283/stretch4-smolvla-450m-s2-door

## Resumen

Stretch 4 SmolVLA-450M (Skills 3 y 4) es una política de visión-lenguaje-acción (VLA) de 450 millones de parámetros, ajustada a partir del modelo base SmolVLA de LeRobot y publicada por el usuario Louis1283. Su tarea consiste en abrir (hasta un ángulo mayor o igual a 82 grados) y cerrar completamente (ángulo menor o igual a 4 grados) la puerta de una nevera doméstica de cristal con tres estantes y bisagra articulada, simulada en MuJoCo (`HingedFridgeEnv`) y controlada sobre un robot Hello Robot Stretch 4.

La política es condicionada por lenguaje: recibe instrucciones en texto, tres cámaras RGB a bordo y 10 dimensiones de propiocepción y deformación táctil (`s10`), y produce acciones mediante flow matching. La relevancia inmediata es que el autor reporta un 100 % de éxito en bucle cerrado (30/30 rollouts sobre un conjunto de desarrollo de 15 episodios, con 15 aperturas y 15 cierres) y cero perturbaciones sobre una botella situada en el interior, incluso con paráfrasis de lenguaje no vistas durante el entrenamiento.

El repositorio ocupa 6,0 GB e incluye dos checkpoints recomendados (`step_004000_ema` y `step_001600_ema`) con métricas `val_mae10` de 0,01102 y 0,00990 respectivamente. La licencia es Apache 2.0 y el formato de pesos es safetensors bajo la librería `lerobot`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en SmolVLA con decodificación por flow matching; entrenamiento y ejecución en LeRobot sobre MuJoCo (`HingedFridgeEnv`) |
| Parámetros totales | 450 millones (según el nombre del modelo y la model card) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponibles (condicionamiento por instrucciones de lenguaje; no se especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un ajuste fino del SmolVLA base de LeRobot con 450 millones de parámetros, orientado a robótica y condicionado por lenguaje. La entrada combina tres cámaras RGB a bordo del Stretch 4 con un vector de propiocepción y deformación táctil de 10 dimensiones denominado `s10`. La salida de acciones se genera mediante flow matching, técnica de modelado generativo de políticas que el autor incluye explícitamente entre las etiquetas del repositorio junto con `vla`, `smolvla`, `mujoco` y `stretch4`.

El entrenamiento se realizó sobre el entorno `HingedFridgeEnv` de MuJoCo, con dos habilidades diferenciadas: `open_fridge`, que exige abrir la puerta hasta un ángulo mayor o igual a 82 grados, y `close_fridge`, que exige cerrarla hasta un ángulo menor o igual a 4 grados. La model card menciona una etapa adicional de refinamiento ("B2b Polish") con 3.100 pasos acumulados y una cuota de muestreo del 42 % para la sub-habilidad `open_pull_park`. No se indican el número total de tokens, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. También se documenta una corrección de paridad de píxeles en `mj_forward` que invalida el checkpoint heredado `step_003000_ema`.

## Capacidades

- Generación de acciones robóticas condicionadas por instrucciones de lenguaje para dos habilidades concretas: apertura y cierre de la puerta de una nevera articulada.
- Percepción multimodal a partir de tres cámaras RGB a bordo más propriocepción y señal táctil de 10 dimensiones.
- Control en bucle cerrado con éxito reportado del 100 % (30/30 rollouts) en el conjunto `dev15`.
- Generalización a paráfrasis de lenguaje no vistas durante el entrenamiento.
- Control preciso de ángulos articulados: apertura entre 82,3 y 92,8 grados y cierre a -0,0 grados según el autor.
- Preservación del entorno: 0,0 grados de perturbación sobre una botella interior en los 30 rollouts reportados.
- Integración en cadenas multi-habilidad: el checkpoint `step_001600_ema` se verificó dentro de un flujo de cuatro habilidades (`chain4`) con resultado `ALL4 = 1`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión general, audio ni generación de texto libre.

## Casos de uso

- Automatización doméstica de manipulación de puertas articuladas: el modelo ejecuta apertura y cierre de la puerta de la nevera en simulación MuJoCo sobre un Stretch 4, lo que permite validar la política antes de transferirla a un robot físico.
- Generación de datos sintéticos y evaluación de políticas VLA: al estar entrenado en `HingedFridgeEnv`, sirve como referencia para comparar otras políticas en la misma tarea con métricas cerradas como `val_mae10` y tasa de éxito en `dev15`.
- Investigación en flow matching aplicado a robótica: el modelo es un caso concreto de política VLA de 450 millones de parámetros que genera acciones mediante flow matching, útil para estudios comparativos frente a difusión o regresión directa.
- Interacción por lenguaje natural en entornos domésticos: el condicionamiento por instrucciones permite que un operador formule la orden con paráfrasis distintas y el modelo mantenga la tasa de éxito reportada del 100 % sobre `dev15`.
- Control de precisión con realimentación táctil: la señal de deformación táctil de 10 dimensiones permite detectar contacto durante el cierre y llevar la puerta a -0,0 grados sin superar el umbral de 4 grados.
- Integración en cadenas multi-habilidad para tareas de cocina: el checkpoint `step_001600_ema` se validó en la cadena `chain4` de cuatro habilidades, lo que lo hace adecuado como eslabón intermedio en un pipeline jerárquico de manipulación.
- Prototipado rápido sobre hardware Hello Robot Stretch 4: al soportar el formato `lerobot` y safetensors, puede cargarse directamente con las utilidades de LeRobot y evaluarse en el simulador MuJoCo antes de cualquier despliegue real.

## Benchmarks y rendimiento

| Métrica | `step_004000_ema` (Door v2 B1) | `step_001600_ema` (Door v2 B2b Polish) |
|---|---|---|
| `val_mae10` | 0,01102 | 0,00990 |
| `open_pull_park` (MAE) | no disponible | 0,00741 |
| `open_approach_grasp` (MAE) | no disponible | 0,01104 |
| Éxito en bucle cerrado `dev15` | 30/30 (100,0 %) | no disponible |
| Detalle `open_fridge` | 15/15, apertura entre 82,3 y 92,8 grados | no disponible |
| Detalle `close_fridge` | 15/15, cierre a -0,0 grados | no disponible |
| Perturbación de la botella | 0,0 grados en los 30 rollouts | no disponible |
| Cadena `chain4` | no disponible | `ALL4 = 1` |

No se han publicado resultados de benchmarks en la información disponible para métricas estándar como MMLU, HumanEval o GSM8K; este modelo no es de propósito general. El checkpoint `step_003000_ema` está archivado como versión v1 previa a la corrección de paridad de píxeles en `mj_forward` y no debe utilizarse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 450 millones de parámetros en safetensors full precision, el peso ocupa del orden de 1,8 GB en FP16, pero no se documentan requisitos oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue documentadas: carga mediante la librería `lerobot` y evaluación en el simulador MuJoCo (`HingedFridgeEnv`). No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput: no disponible.
- Tamaño del repositorio: 6,0 GB, según la información de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stretch 4 SmolVLA-450M (este modelo) | 450 millones | no disponible | 30/30 en `dev15`, `val_mae10 = 0,01102` | Apache 2.0 | Hugging Face (`Louis1283/stretch4-smolvla-450m-s2-door`) |
| SmolVLA base (`lerobot/smolvla_base`) | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face (referenciado como base del ajuste) |
| Otros modelos VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única referencia directa es SmolVLA base de LeRobot, del que este modelo es un ajuste fino; no se dispone de datos de rendimiento del modelo base ni de terceros alternativos en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo se ha ajustado para `open_fridge` y `close_fridge` sobre una nevera doméstica de cristal de tres estantes en MuJoCo; no hay evidencia de generalización a otras puertas, objetos o entornos reales.
- Entrenamiento y evaluación íntegramente en simulación: no se documentan despliegues en el Stretch 4 físico; la brecha sim-a-real no está cuantificada.
- Idiomas no especificados: la model card no detalla qué idiomas ni qué vocabulario de instrucciones cubre el condicionamiento por lenguaje.
- Sin datos sobre cuantización ni requisitos de hardware: no es posible estimar con fiabilidad el despliegue en GPU de consumo.
- Riesgo de alucinación en el condicionamiento por lenguaje: no se documenta el comportamiento ante instrucciones fuera de distribución, ambiguas o contradictorias.
- Repositorio con 0 descargas y 0 valoraciones en el momento de la consulta: no existe validación independiente de las métricas reportadas por el autor.
- Checkpoint obsoleto: `step_003000_ema` está archivado como v1 previo a la corrección de paridad de píxeles en `mj_forward`; debe evitarse en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del SmolVLA base de LeRobot, cuya licencia no se detalla en la información disponible y conviene verificar antes de redistribuir.
- El repositorio ocupa 6,0 GB, lo que puede resultar pesado para flujos de integración continua o descarga en entornos con ancho de banda limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Louis1283/stretch4-smolvla-450m-s2-door
- SmolVLA base (LeRobot): https://huggingface.co/lerobot/smolvla_base
- Código, arquitectura y benchmarks del autor: https://github.com/louisyeung1283/stretch4-hierarchical-vla

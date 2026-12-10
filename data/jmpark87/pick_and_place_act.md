# jmpark87/pick_and_place_act

## Resumen

`jmpark87/pick_and_place_act` es una política de aprendizaje por imitación entrenada con el método ACT (Action Chunking with Transformers) sobre la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador robótico que, a partir de dos cámaras (muñeca y cenital) y del estado articular de 6 dimensiones, predice directamente las acciones de 6 grados de libertad del robot. El autor es el usuario de Hugging Face `jmpark87` y el modelo está pensado para una tarea única de recogida y colocación (`pick_and_place`) sobre un robot de tipo `omx_follower`.

El modelo resuelve el problema clásico de control visuomotor: traducir observaciones visuales y propioceptivas en comandos motores sin necesidad de un planificador explícito. ACT aborda este problema prediciendo trozos de acciones (chunks) en lugar de pasos individuales, lo que reduce el error acumulado y suaviza la ejecución. Con 51.668.614 parámetros y un repositorio de 0,4 GB, es un modelo compacto que puede ejecutarse en tiempo real en hardware modesto.

Su relevancia es la de un ejemplo reproducible de extremo a extremo: el autor publica el dataset de entrenamiento (20 episodios, 11.531 fotogramas a 30 FPS), la configuración exacta de entrenamiento (30.000 pasos, AdamW, LR 1e-05) y los comandos de LeRobot para ejecutarlo. La licencia no está declarada y no hay resultados de evaluación publicados, lo que limita su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por imitación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | `omx_follower` |
| Cámaras | `wrist`, `top` (3, 480, 640) |
| Entrada de estado | `observation.state` (6,) |
| Salida de acción | `action` (6,) |
| Tarea | `pick_and_place` |
| Librería | LeRobot 0.6.2 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visuomotora que combina un codificador de imágenes (típicamente ResNet preentrenada, según el paper original) con un transformer que fusiona las características visuales, el estado propioceptivo y una consulta de acción. La innovación central del método es la predicción de chunks de acciones: en lugar de emitir una única acción por paso, el modelo genera una secuencia corta de acciones futuras, lo que mitiga el problema de la varianza en la predicción y el error compuesto en horizontes largos. El entrenamiento se realiza sobre demostraciones teleoperadas mediante imitación supervisada.

Según la model card, el entrenamiento usó 30.000 pasos con batch size 1, optimizador AdamW, tasa de aprendizaje 1e-05 y semilla 1000, sobre el dataset `jmpark87/pick_and_place_20261028_143559` (20 episodios, 11.531 fotogramas, 30 FPS). No se especifica el número de tokens ni composición del dataset más allá de la tarea única, ni si hubo RLHF, DPO o aumentos de datos. El tamaño reducido del dataset (20 episodios) es típico de las demostraciones de LeRobot y sugiere un alcance limitado a la tarea concreta.

## Capacidades

- Control visuomotor de 6 grados de libertad a partir de dos vistas de cámara y estado articular.
- Predicción de chunks de acciones para ejecución suave y reducción de error acumulado.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Ejecución en tiempo real a 30 FPS (frecuencia del dataset de entrenamiento).
- Integración con el ecosistema LeRobot: `lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento: es una política robótica específica.

## Casos de uso

- Automatización de una celda de pick-and-place: el modelo ejecuta la tarea de recoger y colocar objetos sobre el robot `omx_follower` cuando las posiciones y la iluminación se asemejan a las del dataset de entrenamiento. Es adecuado por su entrenamiento específico en esa tarea y su inferencia a 30 FPS.
- Base para reentrenamiento con nuevos objetos: al publicarse el dataset y los comandos de `lerobot-train`, se puede sustituir el dataset por uno propio y reajustar la política ACT con la misma configuración (30.000 pasos, AdamW, LR 1e-05).
- Prototipado de investigación en imitación: sirve como referencia reproducible para comparar variantes de ACT, aumentos de datos o cambios en la resolución de cámara.
- Evaluación de hardware `omx_follower`: permite validar la calibración, el cableado y la sincronización de las cámaras `wrist` y `top` antes de entrenar políticas propias.
- Demostraciones educativas de LeRobot: el flujo completo (instalación, grabación, entrenamiento, rollout) está documentado y el modelo sirve como ejemplo funcional de la guía ACT.
- Benchmark interno de éxito en pick-and-place: aunque no hay resultados publicados, el modelo puede usarse como línea base para medir tasas de éxito propias en la misma tarea y condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y dos cámaras a 480x640, el modelo es muy ligero y probablemente cabe en GPUs de consumo con varios GB de VRAM, pero no se confirma.
- GPU recomendadas: no disponible. El comando de entrenamiento usa `--policy.device=cuda`, sin especificar modelo de GPU.
- ¿Cabe en GPU de consumo? No confirmado, pero el tamaño del modelo (0,4 GB de repositorio) sugiere que sí; se requiere verificación empírica.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de CUDA. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles; la frecuencia del dataset es 30 FPS, lo que marca el ritmo objetivo de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jmpark87/pick_and_place_act` | 51,7 M | no aplica | pick_and_place | no disponible | Hugging Face |
| Políticas ACT de LeRobot (genéricas) | variable | no aplica | imitación visuomotora | según autor | Hugging Face |
| Diffusion Policy (referencia metodológica) | variable | no aplica | imitación visuomotora | según implementación | repos públicos |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (20 episodios, 11.531 fotogramas): alta probabilidad de sobreajuste a posiciones, objetos e iluminación concretos.
- Sin resultados de evaluación publicados: no hay evidencia de tasa de éxito en el mundo real.
- Licencia no declarada: no se puede asumir uso comercial; es necesario contactar con el autor.
- Tarea única (`pick_and_place`) y robot específico (`omx_follower`): no es un modelo generalizable a otras tareas o plataformas sin reentrenamiento.
- Sin capacidades lingüísticas, de razonamiento, tool calling ni agentes; no debe evaluarse como un LLM.
- Riesgo de fallo ante cambios de cámara, calibración, iluminación o distribución de objetos distinta a la del dataset.
- No se documentan sesgos, pero al ser un modelo de imitación hereda los sesgos y errores de las demostraciones teleoperadas.
- El comando de rollout requiere que los nombres y índices de cámara coincidan exactamente con las claves de observación (`observation.images.wrist`, `observation.images.top`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmpark87/pick_and_place_act
- Dataset de entrenamiento: https://huggingface.co/datasets/jmpark87/pick_and_place_20261028_143559
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=jmpark87/pick_and_place_20261028_143559
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot

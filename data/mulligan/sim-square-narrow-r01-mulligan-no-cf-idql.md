# mulligan/sim-square-narrow-r01-mulligan-no-cf-idql

## Resumen

`mulligan/sim-square-narrow-r01-mulligan-no-cf-idql` es un agente de control robótico basado en estados (no en píxeles) entrenado para la tarea de simulación `sim-square-narrow`, que forma parte del proyecto de investigación Mulligan (arXiv:2610.05882). Lo publica la organización `mulligan` en Hugging Face y consiste en un actor de difusión combinado con un crítico IQL escalar (IDQL, Implicit Diffusion Q-Learning), una familia de métodos de aprendizaje por refuerzo offline que modela la política como un proceso de difusión condicionado por valores Q aprendidos implícitamente.

El repositorio incluye cinco checkpoints independientes, uno por semilla (semillas 1 a 5), todos en el paso de entrenamiento 150001, junto con `stats.json` para la normalización de observaciones y acciones. El pipeline declarado es `robotics`, el tamaño del repositorio es de 1,4 GB y la licencia es MIT.

Su relevancia es metodológica: sirve como referencia reproducible para comparar la variante "mulligan-no-cf" (sin mecanismo de contrafactual, según la nomenclatura del proyecto) frente a otras variantes del mismo banco de tareas, y para estudiar la varianza entre semillas en entrenamiento offline con mezcla de datos de teleoperación, DAgger y rollouts de política.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión condicionado por estados con crítico IQL escalar (IDQL) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (agente de control por pasos; sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (checkpoint PyTorch `.pt`) |
| Idiomas soportados | no aplica (modelo de control robótico; no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y `stats.json` |

## Arquitectura y entrenamiento

Se trata de un agente IDQL compuesto por un actor de difusión que genera acciones a partir de estados y un crítico IQL escalar que estima valores Q de forma implícita sin muestrear acciones fuera de la distribución del dataset. El autor indica en la model card que los pesos se entregan como `policy.pt` (checkpoint PyTorch) acompañado de `stats.json` con los normalizadores necesarios para la inferencia.

El entrenamiento se realizó sobre tres conjuntos de datos del propio proyecto: `sim-square-narrow-c00-teleop-sobol` (teleoperación con un controlador SoBol), `sim-square-narrow-c01-dagger-mulligan-no-cf` (datos de DAgger de la variante mulligan-no-cf) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de política). Se entrenaron cinco semillas (1 a 5) hasta el paso 150001, y cada una tiene su fichero de configuración de ejecución (`release/run-configs/...`) en el repositorio de código del proyecto. No se detallan en la información disponible el número de tokens, el volumen de transiciones ni si hubo fases de ajuste adicionales más allá de lo que implica el método IDQL.

## Capacidades

- Control robótico basado en estados: produce acciones continuas para la tarea `sim-square-narrow` a partir de observaciones del entorno.
- Aprendizaje por refuerzo offline: la política está entrenada sobre trayectorias fijas sin interacción en línea durante la inferencia.
- Política multimodal por construcción: el actor de difusión puede representar distribuciones de acciones multimodales, lo que es útil cuando la teleoperación contiene comportamientos heterogéneos.
- Evaluación por semillas: se incluyen cinco checkpoints independientes que permiten medir varianza de entrenamiento.
- No soporta tool calling, agentes conversacionales, razonamiento multi-paso simbólico ni capacidades multilingües; no es un modelo de lenguaje ni tiene modo de razonamiento.
- No hay capacidades de visión: las observaciones son vectoriales de estado, no imágenes.

## Casos de uso

- Reproducción de resultados del artículo: usar los cinco checkpoints para replicar las métricas de la campaña `square_narrow_r1_mulligan_no_cf_human_only` y validar la variabilidad entre semillas antes de publicar comparativas.
- Línea base para nuevos métodos de RL offline: sirve como referencia IDQL "no-cf" para comparar variantes experimentales contra un mismo presupuesto de datos y de pasos de entrenamiento (150001).
- Investigación en imitación con mezcla de datos: permite estudiar cómo la combinación de teleoperación SoBol, DAgger y rollouts de política afecta a la estabilidad del actor de difusión.
- Evaluación en el Policy Arena: los checkpoints se pueden someter a las evaluaciones públicas del proyecto para contrastar resultados con otros brazos de la campaña.
- Simulación de manipulación previa a transferencia a robot real: útil para explorar políticas iniciales en un entorno simulado `sim-square-narrow` antes de recoger datos en hardware.
- Docencia y experimentos académicos: al ser pesos MIT y con configuraciones de ejecución publicadas, se puede usar como ejemplo práctico de entrenamiento IDQL completo, incluidos los normalizadores de estados y acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las evaluaciones de esta campaña se recogen en el conjunto de datos `sim-square-narrow-r00-r03-eval`, pero no incluye tablas numéricas de éxito ni comparaciones en la ficha.

## Requisitos de hardware

- El repositorio pesa 1,4 GB para los cinco checkpoints (aproximadamente 280 MB por semilla), por lo que el tamaño de los pesos por checkpoint es reducido en comparación con modelos de lenguaje.
- VRAM estimada: no disponible en la información proporcionada; con pesos de ese orden en precisión por defecto de PyTorch es previsible que quepa en GPU de consumo, aunque el dato exacto no está confirmado.
- GPU recomendadas: no disponible. El autor no indica GPU concretas para entrenamiento ni inferencia.
- Opciones de despliegue: inferencia en PyTorch cargando `policy.pt` y `stats.json`. No se mencionan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp u Ollama (no aplicables).
- Latencia y throughput: no disponible. Al ser un agente de difusión, la inferencia suele requerir varios pasos de eliminación por acción, pero el número de pasos no se especifica en la ficha.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-narrow-r01-mulligan-no-cf-idql` | IDQL (actor de difusión + crítico IQL), estado | no disponible | no aplica | MIT | Hugging Face |
| Otras variantes de la campaña `sim-square-narrow` en Mulligan | Agentes de RL offline para la misma tarea | no disponible | no aplica | MIT (según organización) | Hugging Face |
| IQL estándar (referencia metodológica) | RL offline con crítico Q y política implícita | no disponible | no aplica | variable | Implementaciones públicas |

No se dispone de cifras de rendimiento comparativas en la información proporcionada.

## Limitaciones y advertencias

- Los `.pt` son pickles de PyTorch: solo deben cargarse en entornos de confianza, tal como advierte la propia model card.
- La política está específica para la tarea y el entorno `sim-square-narrow`; no generaliza sin reentrenamiento a otras tareas ni a entornos reales.
- Al ser aprendizaje offline, el rendimiento fuera de la distribución de estados presentes en los datasets de entrenamiento puede degradarse; el crítico IQL mitiga la sobreestimación pero no la elimina.
- No hay evaluación publicada en la ficha de benchmarks ni métricas de éxito, por lo que cualquier afirmación de rendimiento debe contrastarse en `sim-square-narrow-r00-r03-eval` o en el Policy Arena.
- Licencia MIT: permite uso comercial y modificación siempre que se conserve el aviso de copyright; no obstante, conviene revisar la licencia de los datasets de entrenamiento antes de su redistribución.
- No se indica que el modelo haya sido validado en hardware físico; su uso en robot real requeriría validación adicional.
- No hay información sobre sesgos, idiomas ni comportamiento en dominios fuera de la simulación indicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-mulligan-no-cf-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Artículo: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Web del proyecto: https://mulligan.page
- Evaluaciones (Policy Arena): https://arena.mulligan.page
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluaciones: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval

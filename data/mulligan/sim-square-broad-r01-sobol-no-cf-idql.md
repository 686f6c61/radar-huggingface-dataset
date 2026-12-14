# mulligan/sim-square-broad-r01-sobol-no-cf-idql

## Resumen

`sim-square-broad-r01-sobol-no-cf-idql` es un agente de control robótico basado en estado (state-based) publicado por el autor `mulligan` dentro del proyecto Mulligan, un marco de evaluación de políticas de aprendizaje por refuerzo para robótica. No es un modelo de lenguaje: es un checkpoint de política entrenado para la tarea de manipulación simulada `sim-square-broad`, que consiste en una tarea de tipo "square" (inserción de una pieza cuadrada) en un entorno de simulación con observaciones de estado y acciones continuas.

El modelo implementa IDQL (Implicit Q-Learning con actor de difusión): un actor generativo de tipo diffusion que modela la distribución de acciones, combinado con un crítico escalar entrenado mediante IQL. Se distribuye como un checkpoint de PyTorch (`policy.pt`) junto con ficheros de normalización (`stats.json`), con cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 250001. El repositorio ocupa 1,4 GB.

Su relevancia es acotada y experimental: sirve como referencia reproducible para investigar métodos de RL offline/online con actores de difusión en robótica simulada, y forma parte de una campaña comparativa (ronda R1, brazo `sobol-no-cf`) con evaluación publicada en Policy Arena. No está pensado para uso general ni para despliegue en producción fuera de su entorno de simulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (diffusion policy) con crítico escalar IQL; agente state-based |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada basada en observaciones de estado del entorno) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`), más `stats.json` con normalizadores; SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusión que genera acciones muestreando un proceso de denoising condicionado al estado, y un crítico escalar Q entrenado con Implicit Q-Learning (IQL), que evita consultar acciones fuera de la distribución del dataset mediante expectile regression. La política es state-based, es decir, consume observaciones del estado interno del simulador en lugar de imágenes. El checkpoint corresponde al paso de entrenamiento 250001 y se publica con cinco semillas independientes, lo que permite medir varianza entre ejecuciones.

El entrenamiento combina tres conjuntos de datos del proyecto: `sim-square-broad-c00-teleop-sobol` (demostraciones de teleoperación), `sim-square-broad-c01-dagger-sobol-no-cf` (datos de DAgger sin intervención humana, brazo "no-cf") y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de la propia política). El número total de transiciones, la composición exacta del dataset y los hiperparámetros no se detallan en la model card; los run-configs completos están en el repositorio de código de Mulligan. El sufijo "sobol" indica el uso de secuencias de Sobol para la exploración o el muestreo, y "no-cf" que el brazo no incorpora corrección humana en la fase DAgger.

## Capacidades

- Control robótico continuo en la tarea simulada `sim-square-broad` (inserción/manipulación de una pieza cuadrada).
- Generación de acciones multimodales mediante el actor de difusión, lo que permite representar distribuciones de acción no unimodales.
- Política state-based: opera sobre observaciones de estado, no sobre píxeles.
- Evaluación reproducible por semilla: cinco checkpoints independientes para análisis de varianza.
- Integración con el marco Mulligan y Policy Arena para comparación con otras políticas de la misma campaña.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni visión, por no ser un modelo de lenguaje.

## Casos de uso

- Investigación en RL offline: usar el checkpoint como línea base IDQL frente a otros algoritmos (IQL puro, SAC, TD3+BC) en la misma tarea simulada, aprovechando las cinco semillas para estimar intervalos de confianza.
- Estudio de actores de difusión en robótica: analizar el comportamiento multimodal de la política y su efecto en la tasa de éxito de la inserción.
- Reproducción de experimentos: los run-configs del repositorio de Mulligan permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Evaluación comparativa en Policy Arena: someter la política al banco de pruebas del proyecto para contrastar el brazo `sobol-no-cf` con otras variantes de la campaña R1.
- Generación de datos sintéticos de política: los rollouts de esta política pueden reutilizarse como datos de entrenamiento para iteraciones posteriores (como ya ocurre con el dataset `sim-square-broad-c01-sobol-policy-rollouts`).
- Docencia y divulgación: ejemplo compacto y con licencia MIT de un pipeline completo de RL con actor generativo, útil para cursos de aprendizaje por refuerzo aplicado a robótica.
- Análisis de robustez entre semillas: comparar la dispersión de rendimiento entre seed-1 y seed-5 para estudiar la estabilidad del entrenamiento con secuencias de Sobol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la evaluación del dataset `mulligan/sim-square-broad-r00-r03-eval` y a Policy Arena, pero no incluye cifras de tasa de éxito ni métricas numéricas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo (cinco semillas) ocupa 1,4 GB, por lo que un único checkpoint es del orden de cientos de MB y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos unos pocos GB de VRAM (por ejemplo, RTX 3060 o superior); para entrenamiento o evaluación por lotes en paralelo, A100 o H100 no son necesarias pero aceleran el barrido de semillas.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) con el código de Mulligan; no se documentan exportaciones a ONNX, TensorRT ni formatos de servido estándar.
- Latencia y throughput: no disponibles. Al tratarse de un actor de difusión, la inferencia implica varios pasos de denoising por acción, lo que añade coste frente a políticas deterministas de una sola pasada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r01-sobol-no-cf-idql` | IDQL (actor de difusión + crítico IQL) | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Otras variantes de la campaña R1 de Mulligan (mismo autor) | Políticas RL para `sim-square-broad` | no disponible | no aplica | no disponible | MIT (presumible) | Hugging Face, organización `mulligan` |
| IQL estándar (implementaciones de referencia) | RL offline con crítico IQL y actor determinista | no disponible | no aplica | no disponible | variable | Repositorios públicos |

No se dispone de datos numéricos para comparar rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: solo válido para la tarea `sim-square-broad` en simulación; no generaliza a otros entornos ni a robots reales sin transferencia adicional.
- Política state-based: no procesa imágenes ni texto; no debe confundirse con un modelo multimodal o de lenguaje.
- Sin métricas publicadas en la model card: la calidad real de la política debe verificarse contra el dataset de evaluación y Policy Arena.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte el propio autor.
- Riesgo de sobreajuste al dataset de entrenamiento (teleoperación + DAgger + rollouts propios), con posible degradación fuera de la distribución de estados visitados.
- El brazo `no-cf` excluye corrección humana en DAgger, lo que puede reducir la cobertura de estados de recuperación frente a variantes con intervención humana.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación recae en el usuario.
- Sin información sobre sesgos, idiomas ni alucinación, por no ser un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-sobol-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger sin corrección humana: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-no-cf
- Dataset de rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval

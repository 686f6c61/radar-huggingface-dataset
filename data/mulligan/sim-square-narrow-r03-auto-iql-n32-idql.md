# mulligan/sim-square-narrow-r03-auto-iql-n32-idql

## Resumen

`mulligan/sim-square-narrow-r03-auto-iql-n32-idql` es un agente de control robótico basado en aprendizaje por refuerzo offline, no un modelo de lenguaje. Lo publica el proyecto Mulligan, una plataforma de evaluación de políticas robóticas que organiza sus experimentos en campañas, rondas y brazos. Este checkpoint concreto corresponde a la tarea `sim-square-narrow`, la ronda R3 y el brazo `auto-iql-n32`, con cinco semillas independientes entrenadas hasta el paso 150001.

Técnicamente es un agente IDQL (Implicit Q-Learning con actor de difusión): un actor generativo de tipo difusión que modela la distribución de acciones y un crítico escalar entrenado con IQL. El estado del entorno es la única entrada (agente *state-based*), por lo que no procesa imágenes ni texto. El repositorio ocupa 1,4 GB e incluye el checkpoint `policy.pt` en formato PyTorch junto con `stats.json`, que contiene los normalizadores de observaciones y acciones.

Su relevancia es acotada pero clara para quien investiga RL offline aplicado a manipulación: ofrece una política reproducible (recetas de reentrenamiento publicadas), evaluación sobre una rejilla de estados iniciales retenidos y datos de entrenamiento en abierto, lo que permite comparar el efecto de la recolección automática de rollouts frente a una línea base de teleoperación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (generador de acciones) + crítico escalar IQL |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por paso, entrada de estado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) + `stats.json` con normalizadores |
| Tarea | `sim-square-narrow` |
| Ronda / brazo | R3 / `auto-iql-n32` |
| Celda de campaña | `square_narrow_r3_auto_iql_n32` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamaño del repositorio | 1,4 GB |
| Tipo de entrada | estado del entorno (sin visión, sin lenguaje) |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: el actor es un modelo de difusión que genera acciones condicionadas al estado, y el crítico es una función Q escalar entrenada con Implicit Q-Learning, que evita consultar acciones fuera del dataset mediante expectile regression sobre la distribución de datos. En inferencia, el actor propone un conjunto de candidatos y se selecciona el de mayor valor según el crítico, lo que combina la expresividad de un generador multimodal con el sesgo conservador del crítico.

El entrenamiento parte de cuatro conjuntos de datos: una línea base de teleoperación (`sim-square-narrow-c00-teleop-baseline`) y tres rondas de rollouts generados automáticamente por la propia política IQL de 32 muestras (`c01`, `c02`, `c03`). Este esquema de recolección iterativa es la innovación metodológica del brazo `auto-iql-n32`: la política mejora su dataset a partir de sus propias trayectorias, sin intervención humana adicional. Las configuraciones exactas de cada ejecución están en `release/run-configs/` dentro del repositorio de código de Mulligan, y el `release.json` del repositorio registra el SHA-256 de cada fichero.

## Capacidades

- Control robótico de manipulación en el entorno simulado `sim-square-narrow`, a partir del estado del entorno.
- Generación de acciones multimodales mediante actor de difusión, útil cuando la distribución de acciones es no gaussiana.
- Selección de acción guiada por crítico IQL, con sesgo conservador hacia el soporte del dataset.
- Reproducibilidad por semilla: cinco checkpoints independientes con la misma receta.
- Entrenamiento a partir de datos mixtos (teleoperación + rollouts automáticos), sin necesidad de interacción en línea durante el despliegue.
- No soporta tool calling, agentes conversacionales, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en RL offline: usar el checkpoint como referencia reproducible del brazo `auto-iql-n32` para estudiar el efecto del autoetiquetado de rollouts frente a la línea base de teleoperación.
- Comparación de algoritmos de imitación y RL: el par actor de difusión + crítico IQL sirve como punto de comparación frente a políticas puramente conductuales (BC) o TD3+BC en la misma tarea.
- Análisis de estabilidad entre semillas: las cinco semillas permiten medir varianza de rendimiento y sensibilidad a la inicialización sin reentrenar.
- Evaluación estandarizada en *Policy Arena*: subir el checkpoint y contrastar la tasa de éxito sobre la rejilla de estados iniciales retenidos contra otras entradas del ranking.
- Destilación o inicialización de políticas: el actor de difusión puede servir como profesor para una política más ligera destinada a control en tiempo real.
- Estudio de recolección de datos iterativa: los datasets `c01`–`c03` permiten analizar cómo evoluciona la distribución de estados visitados a lo largo de las rondas.
- Reproducción de experimentos: las recetas del repositorio de Mulligan permiten reentrenar cada checkpoint desde cero y verificar los resultados publicados.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales retenidos, 32 trayectorias por semilla (8000 episodios por semilla según el recuento de éxitos de la model card):

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 6272/8000 | 78,40 % |
| seed-2 | 32 | 6350/8000 | 79,38 % |
| seed-3 | 32 | 6563/8000 | 82,04 % |
| seed-4 | 32 | 6425/8000 | 80,31 % |
| seed-5 | 32 | 6235/8000 | 77,94 % |

Media aproximada: 79,6 %; rango entre semillas: 77,94 %–82,04 %. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Almacenamiento: 1,4 GB para el repositorio completo (cinco semillas); una sola semilla requiere una fracción de ese espacio.
- VRAM: no disponible con precisión; al ser una política de control con estado como entrada, la huella es muy inferior a la de un modelo de lenguaje del mismo tamaño de fichero. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA y PyTorch; para evaluación masiva en paralelo conviene una A100 o H100, pero no es necesario para inferencia puntual.
- Cabe en GPU consumer: sí, con alta probabilidad (RTX 3060 o superior); el dato exacto de VRAM no está publicado.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`, aplicando los normalizadores de `stats.json`); no hay exportación a GGUF, ONNX ni TensorRT documentada.
- Latencia y throughput: no disponibles. La inferencia del actor de difusión implica varios pasos de denoising por acción, lo que añade coste frente a una política MLP directa.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`auto-iql-n32`, R3) | IDQL (difusión + crítico IQL) | Estado | Teleop + 3 rondas de rollouts automáticos | MIT | Hugging Face |
| Línea base de teleoperación (`c00-teleop-baseline`) | Política conductual sobre teleoperación | Estado | Solo teleoperación | No disponible en la ficha | Dataset en Hugging Face |
| Otras rondas/brazos de Mulligan | Variantes de agente IQL | Estado | Configuración distinta | MIT (presumible) | Hugging Face |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que no es posible una comparación cuantitativa de tasas de éxito entre brazos.

## Limitaciones y advertencias

- Específico de una única tarea (`sim-square-narrow`) y de un simulador concreto; no generaliza a otros entornos sin reentrenamiento.
- Entrada exclusivamente de estado: no procesa imágenes, texto ni audio, por lo que no sirve como política visuomotora.
- Sesgo hacia el soporte del dataset: el crítico IQL penaliza acciones fuera de la distribución de entrenamiento, lo que puede limitar la exploración y la robustez ante estados no vistos.
- Varianza entre semillas de aproximadamente 4 puntos porcentuales en tasa de éxito; conviene evaluar varias semillas antes de extraer conclusiones.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; verificar los SHA-256 de `release.json` antes de usarlos.
- Sin datos publicados de robustez ante perturbaciones, cambios de dinámica o sim-to-real.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni soporte del autor.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-iql-n32-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Rollouts automáticos c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Rollouts automáticos c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-n32-policy-rollouts
- Rollouts automáticos c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-iql-n32-policy-rollouts

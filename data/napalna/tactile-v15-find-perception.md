# napalna/tactile-v15-find-perception

## Resumen

`tactile-v15-find-perception` es un checkpoint de investigación publicado por el usuario napalna en Hugging Face. Se trata de una política de aprendizaje por refuerzo (PPO) entrenada para controlar un brazo robótico simulado UR10e equipado con una mano Sharpa Wave, con el objetivo de tocar, agarrar y levantar objetos sobre una mesa sin utilizar visión, apoyándose únicamente en propiocepción y cinco almohadillas táctiles en las puntas de los dedos.

El modelo no es una política de manipulación finalista: su propósito declarado es recolectar datos táctiles para un entrenamiento posterior de percepción. El entorno de simulación es MuJoCo Warp con 40 objetos del conjunto YCB y contactos rígidos, y el entrenamiento se realizó con PPO distribuido en 2 GPUs y 4096 mundos paralelos.

El checkpoint corresponde al paso 300,2 millones de pasos globales de entorno sobre un plan de 300 millones, con la versión de ejecución `20261203-171033_v15_find_perception`. Es relevante como pieza de infraestructura para investigación en robótica táctil y aprendizaje por refuerzo, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO) con codificador CNN 1-D para la señal táctil de los últimos 30 pasos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 30 pasos temporales |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `latest.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), cargable con `torch.load(path)["model"]` en `tacfind.networks.model.TacFind` |

## Arquitectura y entrenamiento

La política recibe una observación compuesta por ángulos, velocidades y objetivos articulares, la pose del TCP, la fuerza de la brida, la fuerza táctil por almohadilla, un flag de contacto, punto, normal y la acción previa, además de una codificación CNN 1-D del historial táctil de los últimos 30 pasos. La acción consiste en 28 incrementos de objetivos articulares (6 del brazo y 22 de la mano) a 20 Hz.

El entrenamiento usa PPO sobre MuJoCo Warp con 40 objetos YCB y contactos rígidos, en 2 GPUs con 4096 mundos paralelos. La función de recompensa combina un término de sentido de 0,05, un término de agarre de 0,0 (condición: pulgar y otra almohadilla sobre un mismo objeto durante 0,2 s y fuera de la mesa) y un término de elevación de 5,0 × min(altura / 0,1 m, 1). El checkpoint se guardó en el paso 300,2 M de 300 M planificados.

## Capacidades

- Control de un brazo UR10e de 6 articulaciones y una mano Sharpa Wave de 22 articulaciones mediante incrementos de objetivos articulares a 20 Hz.
- Percepción táctil pura: cinco almohadillas en las puntas de los dedos, sin entrada de visión.
- Detección de contacto y estimación de fuerza táctil por almohadilla (wrench táctil).
- Ejecución de una secuencia tocar, agarrar y levantar objetos sobre una mesa.
- Codificación temporal de la señal táctil mediante CNN 1-D sobre 30 pasos.
- Recolección de datos táctiles para entrenamiento posterior de modelos de percepción.
- No soporta tool calling, agentes de múltiples pasos ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Recolección de datasets táctiles: la política se ejecuta en simulación para generar trayectorias de contacto etiquetadas que alimenten el entrenamiento de clasificadores de objetos por tacto, que es su propósito declarado.
- Investigación en percepción táctil sin visión: permite estudiar qué información sobre forma y material se puede extraer de cinco almohadillas durante agarres y elevaciones controladas.
- Benchmark de simulación con contactos rígidos: sirve como referencia reproducible en MuJoCo Warp para comparar estrategias de exploración táctil con 40 objetos YCB.
- Estudio de recompensas dispersas en manipulación: la combinación de términos de sentido, agarre y elevación permite analizar el equilibrio entre exploración táctil y consecución de objetivos.
- Preentrenamiento de políticas de manipulación: el checkpoint puede inicializar políticas posteriores que añadan visión o tareas de manipulación más complejas.
- Validación de pipelines de entrenamiento distribuido: con 4096 mundos en 2 GPUs, el run sirve para probar infraestructura de RL a gran escala antes de lanzar experimentos más costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el progreso de entrenamiento (300,2 M de 300 M pasos globales de entorno) y los términos de recompensa, sin métricas de éxito de agarre o elevación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,0 GB, lo que sugiere un checkpoint pequeño, pero no se detalla el número de parámetros.
- GPU recomendadas: no disponible. El entrenamiento usó 2 GPUs con 4096 mundos paralelos, pero no se especifica el modelo.
- Cabe en GPU de consumo: probablemente sí por el tamaño del artefacto, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) en `tacfind.networks.model.TacFind`; requiere el entorno MuJoCo Warp para la simulación.
- Latencia y throughput: acción a 20 Hz, sin datos de latencia de inferencia publicados.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (políticas táctiles de RL en simulación) en la información disponible.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no una política de manipulación terminada; su objetivo es recolectar datos, no resolver tareas de forma robusta.
- Funciona únicamente en simulación (MuJoCo Warp) con contactos rígidos; no hay evidencia de transferencia a un robot real.
- Depende de la morfología concreta UR10e + Sharpa Wave y de la configuración de cinco almohadillas; no es portable a otro hardware sin reentrenamiento.
- Sin visión: la política no puede localizar objetos fuera del alcance táctil ni corregir errores de posicionamiento global.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Entrenada con 40 objetos YCB; el rendimiento con objetos fuera de esa distribución no está documentado.
- Riesgo de sobreajuste a la dinámica del simulador y a los parámetros de contacto configurados.
- No se han publicado métricas de éxito, por lo que no se puede evaluar su fiabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/napalna/tactile-v15-find-perception
- Repositorio de código: https://github.com/AhnJinYoung/tactile-object-classification (rama `exp/blind-collector`)

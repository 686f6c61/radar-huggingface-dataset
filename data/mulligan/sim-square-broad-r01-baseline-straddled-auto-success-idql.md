# mulligan/sim-square-broad-r01-baseline-straddled-auto-success-idql

## Resumen

`sim-square-broad-r01-baseline-straddled-auto-success-idql` es un agente de aprendizaje por refuerzo offline para robótica, publicado por el autor `mulligan` dentro del proyecto Mulligan. No es un modelo de lenguaje: se trata de un checkpoint de política entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión) sobre datos de demostración y rollouts de una política base en la tarea simulada `sim-square-broad`. El repositorio contiene cinco semillas independientes (seed-1 a seed-5), cada una con su propio `policy.pt` y ficheros de normalización `stats.json`.

El modelo resuelve el problema de aprender una política de control a partir de un dataset fijo, sin interacción adicional con el entorno durante el entrenamiento. El actor es una red de difusión que modela la distribución de acciones, mientras que el crítico es un IQL escalar que evita consultar acciones fuera de la distribución del dataset. La tarea `sim-square-broad` corresponde a un entorno de manipulación simulada tipo "square", presumiblemente un escenario de inserción o ensamblaje con tolerancias amplias.

Su relevancia es acotada pero clara para quien investiga RL offline aplicado a robótica: ofrece una línea base reproducible con cinco semillas, configuración de entrenamiento publicada y datasets asociados, lo que permite comparar variantes del mismo brazo experimental dentro del ecosistema Mulligan. El tamaño del repositorio (1,4 GB) corresponde a los pesos y normalizadores de las cinco semillas, no a un modelo de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion policy) con crítico IQL escalar; algoritmo IDQL |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia) |
| Tipos de cuantización | no disponible (checkpoint PyTorch en coma flotante) |
| Idiomas soportados | no aplica (entrada: observaciones de estado; salida: acciones) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), más `stats.json` con normalizadores |
| Tarea | `sim-square-broad` |
| Ronda del modelo | R1 |
| Brazo experimental | `baseline-straddled-auto-success` |
| Celda de campaña | `square_broad_r1_baseline_uniform_no_cf_straddled_auto_success` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un crítico Q entrenado con Implicit Q-Learning, que aproxima el valor esperado mediante expectile regression sobre acciones presentes en el dataset, y un actor de difusión que genera acciones condicionadas al estado y ponderadas por el crítico. Esta combinación permite explotar datos offline sin sufrir la extrapolación errónea típica de los métodos actor-crítico estándar cuando se evalúan acciones fuera de distribución. El checkpoint incluye tanto los pesos de la política como los normalizadores de observaciones y acciones en `stats.json`.

El entrenamiento se realizó hasta el paso 250001 y emplea tres conjuntos de datos: demostraciones de teleoperación (`sim-square-broad-c00-teleop-baseline`), rollouts de la política base (`sim-square-broad-c01-baseline-policy-rollouts`) y datos de DAgger sobre la línea base (`sim-square-broad-c01-dagger-baseline`). El nombre del brazo, `straddled-auto-success`, sugiere un criterio automático de éxito estradado en la recolección o filtrado de datos, aunque la model card no detalla el procedimiento exacto. No se especifica el número total de transiciones, la composición proporcional del dataset ni si hubo etapas adicionales de ajuste. Las configuraciones de ejecución están referenciadas en el repositorio de código de Mulligan, no incluidas en el repo de Hugging Face.

## Capacidades

- Control robótico de manipulación en el entorno simulado `sim-square-broad` a partir de observaciones de estado.
- Generación de acciones multimodales mediante el actor de difusión, lo que permite representar distribuciones de comportamiento no gaussianas.
- Aprendizaje puramente offline: no requiere interacción con el simulador en tiempo de entrenamiento.
- Evaluación con cinco semillas independientes, lo que facilita el análisis de varianza entre ejecuciones.
- Integración con el ecosistema Mulligan y con Policy Arena para comparación de evaluaciones.
- No soporta tool calling, function calling, razonamiento multi-paso, ni capacidades multilingües; no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- No procesa visión ni audio: la política es state-based, es decir, consume vectores de estado, no imágenes.

## Casos de uso

- Línea base para investigación en RL offline: sirve como referencia reproducible (cinco semillas, paso de entrenamiento fijo) contra la que comparar variantes de IDQL, IQL o diffusion policy en la misma tarea.
- Estudio de estabilidad entre semillas: al incluir cinco carpetas independientes, permite medir la varianza del rendimiento de la política y detectar si una mejora es significativa o ruido.
- Validación de pipelines de entrenamiento: los `stats.json` y los checkpoints permiten comprobar que un pipeline de inferencia reproduce las normalizaciones correctas antes de escalar a experimentos mayores.
- Comparación de estrategias de recolección de datos: al entrenar con teleoperación, rollouts de política base y DAgger, el checkpoint sirve para analizar el efecto de cada fuente en el comportamiento final.
- Evaluación en Policy Arena: el modelo está referenciado por el dataset de evaluación `sim-square-broad-r00-r03-eval`, por lo que puede integrarse en comparativas públicas del proyecto.
- Reproducción de experimentos: las configuraciones de ejecución referenciadas permiten reentrenar cada semilla y verificar la reproducibilidad del resultado.
- Docencia y prototipado en robótica simulada: un checkpoint de 1,4 GB con licencia MIT es manejable para cursos o pruebas de concepto de RL offline sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, retornos medios ni comparaciones numéricas con otras políticas; únicamente referencia el dataset de evaluación `sim-square-broad-r00-r03-eval`, cuyos resultados no se detallan en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 1,4 GB para cinco semillas, por lo que una sola política ocupa del orden de cientos de megabytes y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2-4 GB de VRAM; una RTX 3060 o superior es más que suficiente para inferencia. Para reentrenar hasta el paso 250001 conviene una GPU de gama media-alta (RTX 3090, RTX 4090, A100) según el tamaño de lote y la red.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: inferencia directa con PyTorch; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. La carga requiere un entorno de confianza, ya que los `.pt` son pickles de PyTorch.
- Latencia y throughput: no disponibles. La latencia vendrá dominada por los pasos de muestreo del actor de difusión, cuyo número no se especifica.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r01-baseline-straddled-auto-success-idql` | IDQL (actor de difusión + crítico IQL) | `sim-square-broad` | 5 | MIT | Hugging Face |
| Otras variantes de la campaña Mulligan `sim-square-broad` (rondas R0-R3) | Políticas IDQL y variantes | `sim-square-broad` | no disponible | MIT (según el proyecto) | Hugging Face, organización `mulligan` |
| Diffusion Policy (Chi et al.) | Actor de difusión supervisado | Manipulación robótica | variable | MIT (implementación de referencia) | Repositorios públicos |
| IQL (Kostrikov et al.) | Actor-crítico implícito sin difusión | RL offline general | variable | MIT (implementación de referencia) | Repositorios públicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada, por lo que la comparación se limita a tipo de método, licencia y disponibilidad.

## Limitaciones y advertencias

- Específico de una única tarea (`sim-square-broad`) y de un entorno simulado; no se garantiza transferencia a otros escenarios ni al mundo real.
- Política state-based: no procesa imágenes ni observaciones visuales, lo que limita su aplicabilidad a configuraciones con percepción directa del estado.
- Riesgo de sobreajuste al dataset offline: al ser RL offline, el rendimiento fuera de la distribución de estados y acciones del dataset puede degradarse sin aviso.
- Los `.pt` son pickles de PyTorch; cargarlos solo en entornos de confianza, tal como advierte la propia model card.
- No se documentan sesgos específicos, pero al derivarse de teleoperación humana puede heredar sesgos de los operadores en las demostraciones.
- No hay información sobre el número de transiciones ni la cobertura del dataset, por lo que no puede evaluarse la robustez ante estados poco representados.
- La licencia MIT permite uso comercial, pero la ausencia de benchmarks publicados impide justificar su idoneidad en producción sin evaluación propia.
- No se especifican requisitos de versión de PyTorch ni dependencias, lo que puede complicar la reproducción exacta.
- El nombre del brazo (`straddled-auto-success`) sugiere un criterio automático de éxito cuya definición no se detalla en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-baseline-straddled-auto-success-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts de la política base: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- Dataset de DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval

# mulligan/sim-square-narrow-r03-baseline-idql

## Resumen

`sim-square-narrow-r03-baseline-idql` es un agente de control robótico basado en estados (state-based) publicado por el usuario `mulligan` dentro del proyecto Mulligan (arXiv:2610.05882). Implementa el algoritmo IDQL (Implicit Q-Learning con actor de difusión), es decir, un actor generativo de tipo diffusion combinado con un crítico escalar IQL para la tarea de simulación `sim-square-narrow`. No es un modelo de lenguaje: su pipeline es `robotics` y su propósito es producir acciones de control a partir de observaciones del entorno.

El repositorio contiene un checkpoint de PyTorch (`policy.pt`) junto con ficheros `stats.json` de normalización, replicado en cinco carpetas (`seed-1` a `seed-5`) correspondientes a cinco semillas de entrenamiento, todas ellas con el paso de entrenamiento 150001. Forma parte de la ronda R3 en el brazo *baseline* de la celda de campaña `square_narrow_r3_baseline_uniform_no_cf_human_only`, lo que lo convierte en una referencia de línea base para comparar variantes experimentales dentro del mismo benchmark.

Su relevancia es metodológica: ofrece un punto de comparación reproducible (múltiples semillas, configuraciones de ejecución publicadas en el repositorio de código y trazabilidad SHA-256 en `release.json`) para evaluar aprendizaje por refuerzo offline y a partir de demostraciones en tareas de manipulación simulada. El tamaño del repositorio es de 1,4 GB, lo que refleja los cinco checkpoints y sus normalizadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion (diffusion policy) con critico escalar IQL; agente IDQL basado en estados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: politica de control por paso, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) mas normalizadores `stats.json` |

Datos adicionales del repositorio: tarea `sim-square-narrow`, ronda de modelo R3, brazo `baseline`, celda de campaña `square_narrow_r3_baseline_uniform_no_cf_human_only`, semillas 1 a 5 (una carpeta por semilla), paso de entrenamiento 150001, tamaño del repositorio 1,4 GB.

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un crítico Q escalar entrenado con Implicit Q-Learning sobre datos offline y un actor de difusión que modela la distribución de acciones condicionada al estado, con muestreo de acciones posteriormente filtrado o ponderado por el crítico. El checkpoint entregado (`policy.pt`) contiene el actor; los ficheros `stats.json` guardan los normalizadores de observaciones y acciones necesarios para la inferencia. Al tratarse de un agente *state-based*, las entradas son el vector de estado del entorno, no imágenes ni texto.

El entrenamiento se realizó sobre seis conjuntos de datos del proyecto: `sim-square-narrow-c00-teleop-baseline` (teleoperación base), `sim-square-narrow-c01-baseline-policy-rollouts`, `sim-square-narrow-c01-dagger-baseline`, `sim-square-narrow-c02-baseline-policy-rollouts`, `sim-square-narrow-c02-dagger-baseline` y `sim-square-narrow-c03-dagger-baseline`. La composición combina demostraciones de teleoperación con rollouts de la política base y datos de tipo DAgger, en un régimen *human only* según la etiqueta de la celda de campaña. No se indica en la información disponible el número de transiciones, el tamaño del dataset ni si hubo etapas adicionales de ajuste fino. Las recetas de entrenamiento y las configuraciones de ejecución (`release/run-configs/sim-square-narrow-r03-baseline-idql__seed-*.json`) están en el repositorio de código del proyecto.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones de estado para la tarea simulada `sim-square-narrow`.
- Aprendizaje por refuerzo offline: la política se obtiene de datos previamente recogidos, sin interacción en línea durante el entrenamiento.
- Combinación de datos heterogéneos: demostraciones de teleoperación, rollouts de política base y datos DAgger.
- Evaluación con múltiples semillas (1 a 5) para medir varianza entre ejecuciones de entrenamiento.
- Integración con el ecosistema de evaluación del proyecto Mulligan (Policy Arena y dataset `sim-square-narrow-r00-r03-eval`).
- No dispone de capacidades de lenguaje natural, visión, tool calling, agentes conversacionales ni razonamiento multilingüe.

## Casos de uso

- Línea base en experimentos de RL offline: sirve como referencia cuantitativa frente a variantes de la misma ronda (R3) en la tarea `sim-square-narrow`, permitiendo atribuir mejoras a cambios concretos de método o de datos.
- Investigación en políticas de difusión para manipulación: el actor de difusión permite estudiar el efecto del número de pasos de denoising, del ruido y de la ponderación por crítico en el éxito de la tarea.
- Estudio de la varianza entre semillas: las cinco carpetas `seed-1` a `seed-5` permiten estimar intervalos de confianza y detectar inestabilidad de entrenamiento con el mismo presupuesto de pasos (150001).
- Reentrenamiento reproducible: las configuraciones de ejecución publicadas en el repositorio de código y los hashes SHA-256 en `release.json` permiten reproducir exactamente cada checkpoint en un entorno controlado.
- Comparación de estrategias de recogida de datos: al entrenar con teleoperación, rollouts y DAgger, el modelo sirve para analizar el impacto de cada fuente en el rendimiento final de la política.
- Prototipado de tuberías de simulación a realidad: el checkpoint se puede cargar en el simulador del proyecto para validar el bucle observación-acción antes de trasladar variantes entrenadas a un entorno físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. La model card remite al dataset de evaluación `sim-square-narrow-r00-r03-eval` y a Policy Arena (`arena.mulligan.page`) para consultar las métricas de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 1,4 GB, por lo que un solo checkpoint (actor de difusión más normalizadores) es previsiblemente pequeño y debería caber en cualquier GPU con varios GB de VRAM, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponible. Para un agente state-based de este tamaño no se requiere una GPU de datacenter (A100, H100) en inferencia; una GPU de consumo es suficiente en la práctica, pero no hay mediciones publicadas.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio; no se especifica el modelo mínimo.
- Opciones de despliegue: carga directa del checkpoint de PyTorch (`policy.pt`) con los normalizadores `stats.json` en el entorno de simulación del proyecto Mulligan; no se documentan servidores de inferencia como vLLM, TGI, llama.cpp u Ollama (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r03-baseline-idql` | Agente IDQL state-based (actor de difusion + critico IQL) | no disponible | no aplica | MIT | Hugging Face + GitHub |
| Otras variantes de la ronda R3 del proyecto Mulligan | Agentes de control para `sim-square-narrow` | no disponible | no aplica | MIT (presumible, no confirmado) | Hugging Face (organizacion `mulligan`) |
| Alternativas externas de RL offline para `sim-square-narrow` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada modelos comparables de otros proyectos para la misma tarea de simulación. La comparación natural es con las demás celdas de la campaña R3 del propio proyecto Mulligan, accesibles desde la organización `mulligan` en Hugging Face y desde Policy Arena.

## Limitaciones y advertencias

- Específico de una única tarea y un único entorno (`sim-square-narrow`); no es transferible sin reentrenamiento.
- Agente basado en estados: no procesa imágenes, lenguaje u otras modalidades; requiere el vector de estado del simulador.
- Depende de los normalizadores `stats.json`: cargar `policy.pt` sin ellos produce acciones mal escaladas.
- Los `.pt` son pickles de PyTorch; la propia model card advierte de cargarlos solo en entornos de confianza.
- No hay métricas de rendimiento publicadas en el repositorio; la evaluación debe obtenerse de Policy Arena o del dataset de evaluación.
- Riesgo de sobreajuste a la distribución de los datos de entrenamiento (teleoperación, rollouts y DAgger del brazo `baseline`); el comportamiento fuera de esa distribución no está caracterizado.
- No se documentan sesgos, limitaciones de idioma ni restricciones adicionales de uso comercial: la licencia MIT permite uso comercial sin condiciones específicas declaradas.
- La información sobre número de parámetros, cuantizaciones y requisitos de hardware no está disponible, lo que dificulta planificar despliegues en producción sin un análisis propio del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Web del proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-baseline

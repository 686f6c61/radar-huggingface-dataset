# mulligan/sim-square-narrow-r00-sobol-divl

## Resumen

`sim-square-narrow-r00-sobol-divl` es un agente robótico basado en estado publicado por el usuario mulligan dentro del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es un checkpoint de política para una tarea de manipulación simulada denominada `sim-square-narrow`, donde el agente recibe observaciones del estado del entorno (no imágenes) y produce acciones de control.

El modelo combina dos componentes: el actor difusor congelado heredado de `sim-square-narrow-r00-sobol-idql` y un crítico distribucional DIVL (Distributional Implicit V-Learning), todo empaquetado en `policy.pt` junto con `stats.json`. Se publican cinco checkpoints, uno por semilla (seed-1 a seed-5), entrenados hasta el paso 150001, lo que permite evaluar la variabilidad entre ejecuciones.

Su relevancia es metodológica: forma parte de una campaña de ablación (celda `square_narrow_r0_sobol`) que compara recetas de entrenamiento por refuerzo offline/con crítico distribuicional sobre una misma tarea y actor congelado. El repositorio ocupa 1,4 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico: actor difusor congelado + crítico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente basado en estado, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) y `stats.json` |

## Arquitectura y entrenamiento

El agente es un modelo basado en estado (`state-based agent`). La política utiliza el actor difusor congelado del modelo padre `sim-square-narrow-r00-sobol-idql` y añade un crítico distribucional DIVL, una variante de aprendizaje implícito de valor que modela la distribución del retorno en lugar de un valor escalar. El entrenamiento se detuvo en el paso 150001 y se repitió con cinco semillas (1 a 5), cada una en su propia carpeta con su configuración de ejecución (`release/run-configs/sim-square-narrow-r00-sobol-divl__seed-N.json`).

Los datos de entrenamiento provienen del dataset `mulligan/sim-square-narrow-c00-teleop-sobol`, compuesto por demostraciones de teleoperación en el simulador. No se especifican en la información disponible el número de transiciones, la composición exacta del dataset ni si se aplicaron etapas de RLHF/DPO (conceptos no aplicables a un agente robótico). La evaluación se realizó sobre una rejilla de estados iniciales reservada (`sim-square-narrow-r00-r03-eval`), con 32 condiciones iniciales y 8000 rollouts por semilla.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow` (manipulación de una pieza cuadrada en un entorno estrecho).
- Política de acciones basada en estado del entorno, no en percepción visual.
- Crítico distribucional DIVL para estimar la distribución del retorno.
- Evaluación reproducible mediante cinco semillas independientes.
- Integración con el ecosistema de evaluación Mulligan y Policy Arena.
- No soporta tool calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: el checkpoint sirve como referencia para comparar recetas de crítico (DIVL frente a IDQL) sobre un actor congelado y una tarea fija, midiendo la varianza entre semillas.
- Reproducción de experimentos: las configuraciones de ejecución del repositorio permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Evaluación en Policy Arena: los checkpoints se pueden cargar en la arena del proyecto para comparar políticas sobre la tarea `sim-square-narrow`.
- Estudio de robustez entre semillas: con cinco semillas y 8000 rollouts cada una, el modelo es adecuado para analizar la dispersión del rendimiento (del 76,5 % al 81,5 % de éxito según la semilla).
- Línea base para ablaciones: al mantener el actor congelado, cualquier mejora observada se atribuye al crítico, lo que lo convierte en una línea base limpia para nuevas variantes de DIVL.
- Desarrollo de pipelines de simulación a realidad: el agente puede servir como punto de partida para evaluar transferencia de políticas entrenadas con datos de teleoperación en entornos estrechos.
- Docencia y formación: ejemplo completo y reproducible de un flujo actor-crítico con datos de teleoperación y evaluación por rejilla de estados iniciales.

## Benchmarks y rendimiento

La model card publica resultados de éxito sobre la rejilla de evaluación `sim-square-narrow-r00-r03-eval` (N = 32 condiciones iniciales, 8000 rollouts por semilla):

| Semilla | Rollouts | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 8000 | 6122 | 76,5 % |
| seed-2 | 8000 | 6516 | 81,5 % |
| seed-3 | 8000 | 6348 | 79,4 % |
| seed-4 | 8000 | 6400 | 80,0 % |
| seed-5 | 8000 | 6225 | 77,8 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un agente robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 1,4 GB, pero no se detalla el tamaño de cada checkpoint individual.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un agente basado en estado con política difusora, es probable que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch; la model card advierte de cargarlo solo en entornos de confianza). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Actor | Crítico | Semillas | Éxito (rango) | Licencia |
|---|---|---|---|---|---|---|
| sim-square-narrow-r00-sobol-divl | sim-square-narrow | Difusor congelado | DIVL distribucional | 5 | 76,5 %–81,5 % | MIT |
| sim-square-narrow-r00-sobol-idql | sim-square-narrow | Difusor (origen del actor) | IDQL | no disponible | no disponible | MIT (según repositorio del proyecto) |

No se dispone de más modelos comparables en la información proporcionada. La comparación natural es con el modelo padre `idql`, pero no se han publicado sus cifras de éxito en la información disponible.

## Limitaciones y advertencias

- Es un agente específico para una única tarea (`sim-square-narrow`); no generaliza a otras tareas ni dominios sin reentrenamiento.
- Basado en estado: no procesa imágenes ni texto, por lo que no sirve para tareas de percepción visual o interacción lingüística.
- Los archivos `.pt` son pickles de PyTorch; cargarlos implica ejecución de código y debe hacerse solo en entornos de confianza.
- La varianza entre semillas es apreciable (76,5 %–81,5 %), por lo que conviene reportar la media y la dispersión en lugar de un único resultado.
- No se detallan sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a este tipo de modelo.
- Licencia MIT: permite uso comercial y modificación, pero no se especifican restricciones adicionales sobre los datos de teleoperación asociados.
- No hay información sobre latencia, throughput ni requisitos de hardware, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r00-sobol-divl
- Modelo padre (actor): https://huggingface.co/mulligan/sim-square-narrow-r00-sobol-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Artículo: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page

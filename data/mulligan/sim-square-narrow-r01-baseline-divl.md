# mulligan/sim-square-narrow-r01-baseline-divl

## Resumen

`sim-square-narrow-r01-baseline-divl` es un agente de control para robótica basado en estado, publicado por el usuario `mulligan` dentro del proyecto Mulligan, un banco de evaluaciones de políticas robóticas. No es un modelo de lenguaje: es una política de control entrenada mediante aprendizaje por refuerzo con un actor de difusión congelado y un crítico DIVL (distributional implicit value learning) sobre la tarea simulada `sim-square-narrow`, que consiste presumiblemente en insertar o manipular una pieza cuadrada en un hueco estrecho en un entorno de simulación.

El modelo se distribuye como un conjunto de cinco checkpoints independientes (semillas 1 a 5) en formato PyTorch (`policy.pt` más `stats.json`), con un tamaño de repositorio de 1,4 GB. Cada checkpoint corresponde al paso de entrenamiento 150001 y a la celda de campaña `square_narrow_r1_baseline_uniform_no_cf_human_only`, lo que sugiere entrenamiento con datos humanos de teleoperación y rollouts de política, sin counterfactuales.

Su relevancia es acotada y experimental: sirve como línea base reproducible para comparar variantes de crítico (DIVL frente a IDQL, cuyo actor congelado reutiliza) y para evaluar la estabilidad entre semillas en una tarea de manipulación estrecha. Es un artefacto de investigación, no un componente listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (heredado de `sim-square-narrow-r01-baseline-idql`) más crítico DIVL distributional; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de estado, no secuencia de texto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y `stats.json`; un directorio por semilla |

## Arquitectura y entrenamiento

El agente combina un actor de difusión congelado, tomado del modelo `sim-square-narrow-r01-baseline-idql`, con un crítico entrenado mediante DIVL. El actor genera acciones por muestreo difusivo a partir del estado del entorno; el crítico DIVL estima la distribución del retorno en lugar de un valor escalar puntual, lo que en principio mejora la estimación de incertidumbre y el filtrado de acciones en el proceso de selección. El archivo `stats.json` acompaña a cada checkpoint, presumiblemente con estadísticas de normalización de observaciones y acciones.

El entrenamiento se realizó sobre tres conjuntos de datos: teleoperación humana de línea base (`c00-teleop-baseline`), rollouts de la política de línea base (`c01-baseline-policy-rollouts`) y datos DAgger de línea base (`c01-dagger-baseline`). La celda de campaña indica una mezcla uniforme de datos sin counterfactuales y restringida a datos humanos más rollouts. Se publican cinco semillas entrenadas hasta el paso 150001, lo que permite medir varianza entre inicializaciones. No se detalla el número de tokens ni de transiciones, ni si hubo ajuste fino adicional tras el paso indicado.

## Capacidades

- Control robótico de manipulación en simulación para la tarea `sim-square-narrow`, con observaciones basadas en estado (no en imagen).
- Generación de acciones por muestreo difusivo a partir del actor congelado.
- Estimación distributional del valor mediante el crítico DIVL, útil para seleccionar acciones con criterio de riesgo.
- Reproducibilidad por semilla: cinco checkpoints independientes para análisis de varianza.
- Evaluación estandarizada contra una rejilla de estados iniciales reservados, con resultados por rollout publicados.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión ni audio.

## Casos de uso

- Línea base de investigación en RL offline: comparar el crítico DIVL frente a IDQL manteniendo el mismo actor congelado, aislando el efecto del crítico en el rendimiento final.
- Estudio de estabilidad entre semillas: los cinco checkpoints permiten calcular intervalos de confianza sobre la tasa de éxito y detectar si las diferencias entre variantes superan el ruido de inicialización.
- Evaluación de recetas de datos: al estar asociado a datasets de teleoperación, rollouts y DAgger, sirve para medir el impacto de cada fuente de datos en una tarea de inserción estrecha.
- Integración en pipelines de simulación: el agente puede cargarse en un entorno simulado compatible para generar rollouts adicionales o datos de entrenamiento para variantes posteriores.
- Referencia para ablation studies: al fijar el paso 150001 y la configuración de campaña, otros equipos pueden replicar exactamente las condiciones y comparar sus propias variantes.
- Docencia y divulgación en RL robótico: un artefacto pequeño (1,4 GB) con resultados de evaluación publicados y licencia MIT facilita demostraciones reproducibles de aprendizaje por imitación y refuerzo offline.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales reservados, 8000 rollouts por semilla (N=32 estados iniciales por carpeta según la model card):

| Semilla | Rollouts | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 8000 | 6512 | 81,40 % |
| seed-2 | 8000 | 6961 | 87,01 % |
| seed-3 | 8000 | 6828 | 85,35 % |
| seed-4 | 8000 | 6953 | 86,91 % |
| seed-5 | 8000 | 7038 | 87,98 % |

La media aproximada es del 85,7 %, con un rango de 81,4 % a 88,0 %, lo que indica una variabilidad entre semillas de unos 6,6 puntos porcentuales. No se han publicado resultados de benchmarks comparativos con otras variantes en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 1,4 GB para cinco checkpoints, por lo que un solo checkpoint debería caber holgadamente en GPUs de consumo (8-12 GB) junto con el entorno de simulación.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; para entrenamiento o evaluación a gran escala, A100 o H100 reducirían el tiempo de rollout.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4070, RTX 4090 y similares, aunque el cuello de botella será la simulación física, no la inferencia de la política.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del simulador y del número de pasos de difusión del actor.

## Comparativa con modelos similares

| Modelo | Tipo de crítico | Semillas | Tasa de éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r01-baseline-divl` | DIVL distributional | 5 | 81,4-88,0 % | MIT | Hugging Face |
| `sim-square-narrow-r01-baseline-idql` | IDQL (actor congelado origen) | no disponible | no disponible | MIT (presumible) | Hugging Face |

No se dispone de datos de rendimiento del modelo IDQL de referencia en la información proporcionada, por lo que la comparación cuantitativa entre críticos no puede establecerse aquí. Tampoco se conocen otras alternativas de la misma tarea fuera del ecosistema Mulligan.

## Limitaciones y advertencias

- Específico de una única tarea simulada (`sim-square-narrow`); no generaliza a otras tareas de manipulación sin reentrenamiento.
- Basado en estado, no en visión: no puede operar con entradas de imagen sin un codificador adicional.
- Riesgo de sobreajuste a la rejilla de evaluación y a la distribución de estados iniciales de entrenamiento; la varianza entre semillas (hasta 6,6 puntos) sugiere sensibilidad a la inicialización.
- Los archivos `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte el autor.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución más allá de lo que revelan las evaluaciones publicadas.
- Licencia MIT: permite uso comercial, pero el modelo depende del actor de IDQL y de los datasets asociados, cuyas condiciones conviene verificar por separado.
- No apto para producción sin validación en el entorno físico o simulado objetivo; es un artefacto de investigación con cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-baseline-divl
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Actor de origen (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r01-baseline-idql
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval

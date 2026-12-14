# mulligan/sim-square-broad-r03-auto-plain-il-n1-idql

## Resumen

`mulligan/sim-square-broad-r03-auto-plain-il-n1-idql` es un agente de control robótico basado en estado (no en imagen) entrenado para la tarea de manipulación simulada `sim-square-broad`. Lo publica el proyecto Mulligan, que mantiene un banco de evaluaciones comparativas de políticas de imitación y aprendizaje por refuerzo bajo el paraguas de Policy Arena. El modelo implementa IDQL (Implicit Q-Learning con actor de difusión): un crítico escalar tipo IQL que estima el valor de las acciones y un actor generativo de difusión que produce las acciones finales.

El artefacto no es un modelo de lenguaje ni un modelo fundacional multimodal: es una política de control de dimensión reducida que consume observaciones del estado del simulador y emite comandos de actuación. El repositorio pesa 1,4 GB e incluye cinco checkpoints independientes, uno por semilla (seed-1 a seed-5), todos en el paso de entrenamiento 250001, más ficheros `stats.json` con los normalizadores de observaciones y acciones.

Su relevancia es metodológica: forma parte de la ronda R3 de una campaña que compara recetas de aprendizaje por imitación iterativo (`auto-plain-il-n1`) frente a otras variantes, con evaluación sobre una rejilla de estados iniciales reservados. Los resultados publicados muestran una tasa de éxito entre el 43,4 % y el 49,4 % según semilla, lo que lo convierte en una referencia útil para estudiar la varianza entre semillas en políticas de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (diffusion policy) con crítico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control de horizonte fijo; no aplica ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica; sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, pickle de PyTorch) más `stats.json` con normalizadores |

## Arquitectura y entrenamiento

La política sigue el esquema IDQL: un crítico Q entrenado con el objetivo de Implicit Q-Learning, que evita consultar acciones fuera del dataset mediante expectativas ponderadas por ventaja, y un actor de difusión que modela la distribución de acciones condicionada al estado y muestrea acciones por denoising iterativo. El actor se guía por el crítico para desplazar la distribución hacia acciones de mayor valor. El checkpoint principal es `policy.pt` y los normalizadores se guardan aparte en `stats.json`, lo que implica que la inferencia debe aplicar la misma normalización de observaciones y desnormalización de acciones que en entrenamiento.

El entrenamiento combina cuatro fuentes de datos: un baseline de teleoperación (`sim-square-broad-c00-teleop-baseline`) y tres conjuntos de rollouts generados automáticamente por políticas previas (`c01-auto-bc-n1-shared-policy-rollouts`, `c02-auto-plain-il-n1-policy-rollouts` y `c03-auto-plain-il-n1-policy-rollouts`). Se trata, por tanto, de un régimen de aprendizaje por imitación iterativo con datos agregados de varias rondas. Se publican cinco semillas entrenadas hasta el paso 250001; no se documentan en la información disponible el número de tokens, el tamaño del dataset, ni si hubo fases de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Control robótico de manipulación en simulación para la tarea `sim-square-broad`, a partir de observaciones de estado.
- Generación de acciones multimodales mediante muestreo de difusión, lo que permite representar distribuciones de acción no unimodales.
- Aprendizaje por imitación iterativo: la política está pensada para generar nuevos rollouts que alimenten rondas posteriores de entrenamiento.
- Evaluación reproducible: cinco semillas independientes con checkpoints separados permiten medir varianza de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje ni planificación simbólica.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento explícito.
- No es un agente de propósito general: su espacio de observación y acción está fijado por la tarea.

## Casos de uso

- Comparación de recetas de imitación iterativa: usar los cinco checkpoints como referencia `auto-plain-il-n1` frente a otras celdas de la campaña Mulligan, midiendo éxito sobre la misma rejilla de estados iniciales reservados.
- Estudio de varianza entre semillas: con tasas de éxito de 13024/30000 a 14813/30000, el conjunto permite cuantificar cuánto oscila el rendimiento de una política de difusión con la inicialización y el orden de los datos.
- Generación de datos sintéticos para entrenamiento posterior: ejecutar la política en el simulador para producir rollouts etiquetados que alimenten una ronda siguiente de aprendizaje por imitación.
- Baseline en investigación de offline RL: el par crítico IQL más actor de difusión sirve como punto de partida para probar variantes de crítico, de scheduler de difusión o de ponderación por ventaja.
- Validación de pipelines de evaluación robótica: integrar el checkpoint en un arnés que cargue `policy.pt` y `stats.json`, aplique la normalización correcta y registre resultados por episodio.
- Reproducción de experimentos: los run-configs referenciados en el repositorio de código de Mulligan permiten reentrenar cada checkpoint y verificar la reproducibilidad del paso 250001.
- Docencia y divulgación: ejemplo compacto (1,4 GB) de cómo se estructura un agente IDQL con separación entre pesos y normalizadores.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales reservados (`sim-square-broad-r00-r03-eval`), 30000 rollouts por semilla:

| Semilla | Éxitos / Total | Tasa de éxito |
|---|---|---|
| seed-1 | 13024 / 30000 | 43,41 % |
| seed-2 | 13445 / 30000 | 44,82 % |
| seed-3 | 14742 / 30000 | 49,14 % |
| seed-4 | 14813 / 30000 | 49,38 % |
| seed-5 | 14334 / 30000 | 47,78 % |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con otras políticas de la misma campaña.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 1,4 GB e incluye cinco checkpoints, por lo que un solo checkpoint en coma flotante de 32 bits es de tamaño reducido y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos unos pocos GB de VRAM; una RTX 3060 o superior es suficiente para inferencia. Para generar grandes volúmenes de rollouts en paralelo conviene una A100, H100 o L40S.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del artefacto y la naturaleza de la política.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`, aplicando `stats.json`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. El coste dominante será el muestreo por difusión del actor y el paso del simulador, no el tamaño del modelo.

## Comparativa con modelos similares

| Modelo | Paradigma | Tarea | Checkpoints | Licencia | Evaluación publicada |
|---|---|---|---|---|---|
| mulligan/sim-square-broad-r03-auto-plain-il-n1-idql | IDQL (actor de difusión + crítico IQL) | sim-square-broad | 5 semillas | MIT | 43,4 %–49,4 % de éxito |
| Otras celdas de la campaña Mulligan R3 | Recetas IL/RL alternativas | sim-square-broad | no disponible en esta ficha | MIT (presumible, no confirmado) | no disponible en esta ficha |
| Políticas de difusión genéricas (diffusion policy) | Imitación supervisada con actor de difusión | Manipulación simulada | variable | variable | no disponible |

No se dispone en la información proporcionada de datos numéricos de modelos comparables de la misma campaña; la comparación cuantitativa queda pendiente de consultar Policy Arena.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; en robótica simulada el sesgo relevante es la distribución de estados del dataset, que puede no cubrir estados de fallo.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe el riesgo de acciones fuera de distribución cuando el estado se aleja de los datos de entrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje ni tiene ventana de contexto; su ámbito es exclusivamente la tarea `sim-square-broad` en simulación.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución y conservación del aviso de copyright; conviene verificar los términos de los datasets de entrenamiento por separado.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; el autor advierte explícitamente de este riesgo.
- El rendimiento está medido únicamente en simulación; no hay evidencia de transferencia a un robot físico.
- La varianza entre semillas es apreciable (unos 6 puntos porcentuales entre la peor y la mejor), por lo que evaluar con una sola semilla puede inducir conclusiones erróneas.
- El paso de entrenamiento está fijado en 250001; no se documentan curvas de aprendizaje ni el efecto de entrenar más tiempo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-auto-plain-il-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset baseline de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts BC compartidos: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de rollouts IL (c02): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-plain-il-n1-policy-rollouts
- Dataset de rollouts IL (c03): https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-plain-il-n1-policy-rollouts

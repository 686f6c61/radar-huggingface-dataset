# mulligan/sim-square-narrow-r00-sobol-idql

## Resumen
Este repositorio no contiene un modelo de lenguaje, sino un agente de aprendizaje por refuerzo off-policy para robótica: un agente IDQL (Implicit Diffusion Q-Learning) que actúa a partir del estado observado en la tarea de simulación `sim-square-narrow`. Lo publica el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882), un banco de experimentos de política robótica en simulación con campañas, rondas y evaluaciones públicas en Policy Arena.

El agente combina un actor de difusión que genera acciones y un crítico IQL escalar que las evalúa, entrenado sobre el conjunto de datos de teleoperación `sim-square-narrow-c00-teleop-sobol`. El repositorio agrupa cinco checkpoints, uno por semilla (seed-1 a seed-5), todos en el paso de entrenamiento 150001, con sus normalizadores en `stats.json`.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible para comparar variantes de agentes de difusión en tareas de inserción estrecha (inserción de una pieza cuadrada en una ranura estrecha), con tasas de éxito medidas sobre una rejilla de estados iniciales excluidos del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente IDQL: actor de difusión (diffusion policy) con crítico IQL escalar |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es modelo de lenguaje; ventana de observación de estado definida en la configuración de ejecución, no disponible en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de control robótico, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, checkpoint serializado con pickle) y `stats.json` con normalizadores |

## Arquitectura y entrenamiento
El agente sigue el esquema IDQL: un actor generativo basado en difusión que modela la distribución de acciones a partir del estado, combinado con un crítico escalar entrenado con Q-learning implícito en modo offline (IQL). En inferencia se muestrea un lote de acciones candidatas del actor de difusión y se selecciona la de mayor valor según el crítico, tal como describe el paper del proyecto (arXiv:2610.05882).

El entrenamiento parte exclusivamente de datos de teleoperación del dataset `mulligan/sim-square-narrow-c00-teleop-sobol`; no se indica en la información disponible el número de transiciones, la composición del dataset ni si hubo etapas adicionales de ajuste. La campaña se etiqueta como `square_narrow_r0_sobol`, es decir, ronda 0 con el brazo experimental `sobol`, y los cinco checkpoints comparten el paso de entrenamiento 150001, lo que permite comparar la variabilidad entre semillas con el mismo presupuesto de cómputo.

## Capacidades
- Política de control robótico basada en estado: produce acciones continuas para la tarea de inserción en ranura estrecha (`sim-square-narrow`).
- Muestreo multimodal de acciones mediante el actor de difusión, con selección de acciones guiada por el crítico IQL.
- Condicionamiento por estado observable; no se documenta entrada visual ni procesamiento de píxeles en esta ficha.
- No incluye capacidades de lenguaje natural, razonamiento simbólico, matemáticas ni generación de código.
- No soporta tool calling, function calling ni uso como agente conversacional.
- Reproducibilidad experimental: cinco semillas independientes con configuraciones de ejecución publicadas en el repositorio de código.
- Evaluación estandarizada sobre una rejilla de estados iniciales reservados, con resultados por episodio registrados en un dataset público.

## Casos de uso
- Investigación en aprendizaje por refuerzo offline: sirve como punto de partida para replicar IDQL en una tarea de inserción concreta y comparar contra otros algoritmos del mismo banco de experimentos usando las métricas publicadas.
- Desarrollo de políticas para inserción de precisión en simulación: el modelo puede integrarse en el bucle del simulador para generar acciones de control durante la fase de aproximación e inserción de la pieza cuadrada en la ranura estrecha.
- Referencia para evaluación reproducible: al existir cinco semillas con la misma configuración, se puede estimar la varianza inherente al algoritmo antes de decidir si una mejora propuesta es significativa.
- Generación de datos sintéticos de comportamiento: las trayectorias generadas por el actor de difusión pueden usarse como datos adicionales para entrenar otras políticas o para análisis de cobertura de estados.
- Línea base en campañas internas: cualquier variante posterior (otros brazos, otras rondas) puede compararse directamente contra las tasas de éxito de este checkpoint sobre el mismo grid de estados iniciales.
- Estudio de selección de acciones por crítico: permite aislar experimentalmente el efecto de muestrear K candidatos de difusión y elegir el de mayor valor frente a muestrear una sola acción.
- Validación de pipelines de robótica sim-a-real antes del despliegue: analizar los modos de fallo del agente en estados difíciles informa el diseño de curricula y de controladores clásicos de respaldo.

## Benchmarks y rendimiento
Las evaluaciones públicas del proyecto, sobre rejilla de estados iniciales reservados (`sim-square-narrow-r00-r03-eval`), son las siguientes:

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 8000 | 6243 | 78,04 % |
| seed-2 | 8000 | 6627 | 82,84 % |
| seed-3 | 8000 | 6570 | 82,13 % |
| seed-4 | 8000 | 6623 | 82,79 % |
| seed-5 | 8000 | 6537 | 81,71 % |

La tasa media ponderada es de aproximadamente 81,5 % con una dispersión de 4,8 puntos entre la peor y la mejor semilla. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K o equivalentes) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware
- El repositorio ocupa 1,4 GB y contiene cinco checkpoints más normalizadores; el tamaño real de un checkpoint individual no está desglosado en la información disponible.
- Inferencia en CPU: viable en principio por el tamaño reducido de las redes de difusión y críticos empleadas habitualmente para control continuo; no se aportan cifras de latencia.
- GPU recomendada: cualquier GPU con soporte PyTorch es suficiente para el tamaño típico de estos agentes; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Ejecución en GPU de consumo: previsiblemente sí, dado que el peso de los parámetros está dentro del rango de megabytes a pocos cientos de megabytes por semilla; sin verificación publicada.
- Opciones de despliegue: PyTorch (los `.pt` son pickles, con la advertencia de cargarlos solo en entornos de confianza); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible. En la práctica, el coste por paso depende del número de pasos de ruido de la difusión y del número de candidatos evaluados por el crítico, valores que no aparecen en la ficha.

## Comparativa con modelos similares

| Modelo | Tipo de política | Contexto / estado | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r00-sobol-idql` | IDQL: actor de difusión + crítico IQL | Estado simulado | 78,0–82,8 % de éxito (8000 episodios por semilla) | MIT | Hugging Face |
| Otros brazos de la campaña Mulligan | No disponible | Estado simulado | No disponible en esta ficha | MIT (según proyecto) | Organización `mulligan` en Hugging Face |
| IDQL original (referencia del paper) | Actor de difusión + crítico IQL | No disponible | No disponible | No disponible | No disponible |

No dispongo de datos verificados de otros agentes comparables (por ejemplo, políticas de imitación, IQL sin difusión o TD3+BC del mismo banco) en la información suministrada, por lo que la comparación cuantitativa se limita a las cinco semillas del propio modelo.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no responde a instrucciones, no genera texto y no debe usarse en tareas conversacionales, de programación o de conocimiento general.
- Entrenado únicamente en simulación y para una tarea concreta (`sim-square-narrow`); no hay evidencia de transferencia a entornos reales ni a otras geometrías.
- Es un método offline: el rendimiento está acotado por la cobertura del dataset de teleoperación `sim-square-narrow-c00-teleop-sobol`, y no se han publicado análisis de distribución de estados fuera de esa cobertura.
- Riesgo de fallo silencioso en estados fuera de distribución: sin política de seguridad ni detección de incertidumbre documentada.
- Los pesos son pickles de PyTorch (`.pt`); cargarlos de fuentes no confiables implica ejecución de código arbitrario.
- Las bitácoras de evaluación tienen una fila por semilla con N=8000 episodios en todos los casos; la interpretación de agregados debe respetar ese tamaño muestral.
- Licencia MIT con obligación de mantener el aviso de copyright; se recomienda citar el paper del proyecto en trabajos derivados.
- No se documentan sesgos en sentido social, pero sí sesgos de datos específicos de la tarea, dependientes de las trayectorias de teleoperación empleadas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r00-sobol-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Página del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan

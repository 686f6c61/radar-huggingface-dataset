# mulligan/sim-square-broad-r01-mulligan-no-cf-idql

## Resumen

`mulligan/sim-square-broad-r01-mulligan-no-cf-idql` es un agente de control robótico basado en estados, entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión). Forma parte del proyecto Mulligan, un banco de experimentos de robótica offline y por refuerzo fuera de línea publicado en arXiv (2610.05882) y con código en GitHub. El modelo resuelve una tarea concreta de manipulación simulada denominada `sim-square-broad` mediante una política que mapea observaciones de estado a acciones.

El repositorio contiene cinco checkpoints, uno por semilla (seeds 1 a 5), todos en el paso de entrenamiento 250001. Cada checkpoint combina un actor de difusión (`policy.pt`, pickle de PyTorch) con un crítico escalar IQL y ficheros `stats.json` para normalización de entradas y salidas. El tamaño total del repositorio es de 1,4 GB.

Su relevancia es metodológica: permite reproducir y auditar comparaciones controladas entre variantes de un pipeline de aprendizaje por refuerzo fuera de línea sobre un mismo entorno y conjunto de datos, con seguimiento de procedencia mediante SHA-256 en `release.json` y evaluación en la Policy Arena del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL); red neuronal PyTorch sobre observaciones de estado |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; politica de control por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de control robotic o, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`policy.pt`) y normalizadores `stats.json`; metadatos y SHA-256 en `release.json` |

Metadatos adicionales:

| Campo | Valor |
|---|---|
| Tarea | `sim-square-broad` |
| Ronda de modelo | R1 |
| Brazo experimental | `mulligan-no-cf` |
| Celda de campana | `square_broad_r1_mulligan_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 250001 |
| Pipeline (Hugging Face) | robotics |

## Arquitectura y entrenamiento

El modelo implementa IDQL: un actor generativo de tipo difusión que produce acciones condicionadas por el estado, acoplado a un crítico Q escalar entrenado con Implicit Q-Learning. Este diseño permite aprovechar datos offline de calidad heterogénea sin necesidad de interacción en línea durante el ajuste del crítico, y la difusión modela distribuciones de acción multimodales, algo relevante en datos de teleoperación y de políticas con comportamientos mixtos.

El entrenamiento se realizó sobre tres conjuntos de datos del proyecto Mulligan: `sim-square-broad-c00-teleop-sobol` (teleoperación con operador SoBol), `sim-square-broad-c01-dagger-mulligan-no-cf` (rollouts de agregación de conjuntos de datos estilo DAgger para la variante sin intervención humana) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de política SoBol). Las recetas de entrenamiento están en el repositorio de código de Mulligan, junto con los ficheros de configuración de cada semilla (`release/run-configs/...__seed-N.json`). No se ha publicado en la información disponible el número de transiciones, la composición exacta del dataset ni si hubo etapas de ajuste por refuerzo adicionales a la propia estimación Q de IQL.

## Capacidades

- Política de control robótico basada en estado para la tarea simulada `sim-square-broad`.
- Generación de acciones mediante actor de difusión condicionado por observaciones de estado.
- Evaluación del valor de acción mediante crítico escalar IQL.
- Normalización de observaciones y acciones mediante ficheros `stats.json`.
- Cinco checkpoints independientes por semilla para análisis de varianza entre ejecuciones.
- Integración con el marco de evaluación del proyecto Mulligan y con la Policy Arena.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, visión ni tool calling.

## Casos de uso

- Investigación en aprendizaje por refuerzo fuera de línea: reproducir un punto concreto (ronda R1, brazo `mulligan-no-cf`, paso 250001) de la campana Mulligan sobre `sim-square-broad` para comparar algoritmos y variantes de datos con las mismas semillas.
- Análisis de varianza entre semillas: los cinco checkpoints permiten estimar la dispersión del rendimiento de IDQL en esta tarea antes de decidir si conviene invertir en más datos o en otra variante del algoritmo.
- Estudios de ablación de datos: al entrenarse con conjuntos etiquetados (teleoperación SoBol, rollouts de política SoBol y DAgger sin intervención humana), sirve de referencia para medir el efecto de añadir datos DAgger con o sin corrección humana.
- Auditoría de procedencia en publicaciones: al registrar SHA-256 de cada fichero en `release.json` y las configuraciones de ejecución, permite verificar que los resultados reportados en Policy Arena corresponden exactamente a los pesos publicados.
- Punto de partida para ajuste en dominios simulados relacionados: el actor de difusión y los normalizadores pueden reutilizarse como inicialización en experimentos cercanos de manipulación en simulación, sujeto a la licencia MIT.
- Docencia y prácticas de robótica con refuerzo: el tamaño moderado del repositorio (1,4 GB) y la disponibilidad de pesos y configuraciones facilitan reproducir un flujo completo de entrenamiento y evaluación en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las evaluaciones del proyecto en la Policy Arena (`arena.mulligan.page`) y al conjunto de datos `sim-square-broad-r00-r03-eval`, pero no incluye cifras de retorno, tasa de éxito ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño de los parametros del actor de difusion y del critico no se detalla en la informacion proporcionada, por lo que no puede calcularse con rigor.
- GPU recomendadas: no disponible. Al ser una politica pequena sobre observaciones de estado, es probable que quepa en GPU de consumo, pero este dato no esta confirmado en la informacion disponible.
- Encaje en GPU de consumo: no confirmado; el repositorio completo ocupa 1,4 GB, lo que sugiere que un unico checkpoint es sustancialmente menor, aunque no se especifica el tamano por fichero.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` mas `stats.json`) en un entorno de confianza; no se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota de seguridad: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos numericos de modelos comparables de la misma campana (por ejemplo, otras variantes de IDQL, IQL o metodos de refuerzo fuera de linea sobre `sim-square-broad`), ni de sus especificaciones y licencias. Los resultados comparativos del proyecto se consultan en la Policy Arena y en el articulo arXiv:2610.05882, no incluidos aqui.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mulligan/sim-square-broad-r01-mulligan-no-cf-idql | no disponible | no aplica | no disponible | MIT | Hugging Face, 5 seeds |
| Otras variantes de la campana Mulligan | no disponible | no aplica | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Alcance restringido: es una politica especifica para una tarea simulada (`sim-square-broad`) y no generaliza a otras tareas sin reentrenamiento o ajuste.
- Dependencia del estado: al ser un agente basado en estado, no procesa imagenes ni otra modalidad sensorial; requiere observaciones de estado compatibles con los normalizadores publicados.
- Sin datos de rendimiento en la model card: no hay cifras de exito ni de retorno, por lo que no puede evaluarse su calidad sin ejecutar la evaluacion en el marco Mulligan.
- Riesgo de confusion en la reproduccion: los resultados dependen del paso exacto de entrenamiento (250001), de la semilla y de los conjuntos de datos concretos; usar otras combinaciones invalida la comparacion.
- Seguridad al cargar pesos: los `.pt` son pickles de PyTorch; cargarlos de fuentes no verificadas implica riesgo de ejecucion de codigo. Verificar los SHA-256 de `release.json`.
- Licencia MIT: permite uso comercial y modificaciones, pero no incluye garantia ni soporte del autor.
- Ausencia de soporte linguistico, de tool calling y de razonamiento multi-paso: no es un modelo de proposito general y no debe emplearse como tal.
- No se documentan sesgos, pero el comportamiento hereda las limitaciones de los datos de teleoperacion y de los rollouts de politica utilizados en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-mulligan-no-cf-idql
- Articulo: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Pagina del proyecto: https://mulligan.page
- Evaluaciones (Policy Arena): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
- Dataset de rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval

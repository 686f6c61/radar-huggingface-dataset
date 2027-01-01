# mulligan/sim-square-broad-r00-sobol-first100-divl

## Resumen

`mulligan/sim-square-broad-r00-sobol-first100-divl` es un agente robótico de tipo *state-based* entrenado mediante aprendizaje por refuerzo con un crítico distribucional DIVL, publicado por el autor `mulligan` en el marco del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es un policy checkpoint para la tarea de manipulación simulada `sim-square-broad`, donde un agente debe ejecutar una tarea de inserción/encaje tipo "square" a partir del estado del entorno.

El agente combina el actor de difusión congelado del modelo padre (`sim-square-broad-r00-sobol-first100-idql`) con un crítico DIVL nuevo entrenado hasta el paso 250001. El repositorio contiene cinco semillas (seed-1 a seed-5), cada una en su propia carpeta, con los ficheros `policy.pt` y `stats.json`.

Su interés reside en que forma parte de una campaña experimental reproducible (celda `square_broad_r0_first100_sobol`) con evaluaciones públicas en Policy Arena y datasets asociados en la organización `mulligan` de Hugging Face, lo que permite comparar variantes de algoritmo (IDQL frente a DIVL) bajo el mismo protocolo. El repositorio ocupa 1.4 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (heredado del IDQL padre) más crítico distribucional DIVL; política state-based |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el agente opera sobre estados del entorno, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles `.pt` (`policy.pt`) acompañados de `stats.json`; hashes SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El modelo es un agente de política para robótica basado en estado (*state-based*). El componente actor es una política de difusión congelada procedente del checkpoint `sim-square-broad-r00-sobol-first100-idql`, y sobre él se entrena un crítico DIVL (distribucional) que se emplea en el proceso de optimización por refuerzo. El número exacto de parámetros, la dimensión del estado de entrada y la arquitectura concreta de las redes (capas, anchuras, schedule de difusión) no están detallados en la información disponible.

El entrenamiento se realizó sobre el dataset `mulligan/sim-square-broad-c00-teleop-sobol-first100`, con configuración de campaña `square_broad_r0_first100_sobol` y ronda de modelo R0. Se generaron cinco semillas independientes (1 a 5) entrenadas hasta el paso 250001, cada una con su fichero de configuración en el repositorio de código (`release/run-configs/...`). La evaluación se realizó sobre una rejilla de estados iniciales *held-out* con per-rollout outcomes registrados en el dataset `sim-square-broad-r00-r03-eval`.

## Capacidades

- Control robótico *state-based* para la tarea `sim-square-broad` (manipulación de inserción tipo cuadrado en simulación).
- Política de acción estocástica mediante actor de difusión (muestreo de acciones por pasos de denoising).
- Uso de crítico distribucional DIVL para estimación de retornos en el entrenamiento RL.
- Evaluación reproducible en rejilla de estados iniciales *held-out* mediante el dataset `sim-square-broad-r00-r03-eval`.
- Cinco semillas independientes para estimación de varianza entre entrenamientos.
- No dispone de generación de texto, visión por computador de imágenes naturales, tool calling, capacidades multilingües ni razonamiento multi-paso simbólico.

## Casos de uso

- Evaluación comparativa de algoritmos RL en robótica: usar las cinco semillas como referencia DIVL frente a la variante IDQL del modelo padre para medir el efecto del crítico distribucional en la misma tarea y dataset.
- Entrenamiento de políticas de inserción en simulación: emplear los checkpoints como inicialización o línea base para experimentos en tareas de encaje tipo *square* dentro de entornos simulados.
- Investigación en *offline-to-online RL*: el crítico DIVL y el actor de difusión congelado permiten estudiar cómo influye la estimación distribucional del retorno en la estabilidad del entrenamiento.
- Reproducción de experimentos: las configuraciones de ejecución en el repositorio de código permiten reentrenar cada checkpoint y validar la reproducibilidad de la campaña `square_broad_r0_first100_sobol`.
- Benchmarking en Policy Arena: comparar el rendimiento de estos agentes con otras variantes publicadas en la arena para la misma tarea `sim-square-broad`.
- Análisis de robustez entre semillas: los datos de éxito por rollout (por ejemplo, 7229/30000 en seed-1 frente a 6520/30000 en seed-5) permiten estudiar la varianza entre inicializaciones y su relación con la política aprendida.
- Generación de datos de evaluación: servir como política de referencia para recolectar rollouts adicionales en la rejilla de estados iniciales.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son las evaluaciones sobre la rejilla *held-out* del dataset `sim-square-broad-r00-r03-eval` (N=32 episodios por semilla, 30000 rollouts totales por semilla):

| Semilla | Dataset de evaluación | N | Éxitos |
|---|---|---|---|
| seed-1 | sim-square-broad-r00-r03-eval | 32 | 7229/30000 |
| seed-2 | sim-square-broad-r00-r03-eval | 32 | 7499/30000 |
| seed-3 | sim-square-broad-r00-r03-eval | 32 | 7049/30000 |
| seed-4 | sim-square-broad-r00-r03-eval | 32 | 7245/30000 |
| seed-5 | sim-square-broad-r00-r03-eval | 32 | 6520/30000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 1.4 GB, pero la memoria necesaria para cargar `policy.pt` y ejecutar el muestreo de difusión depende de la arquitectura del actor, que no está detallada.
- GPU recomendadas: no disponible (no se especifican modelos de GPU en la model card).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PyTorch (los ficheros `.pt` son *pickles* de PyTorch y deben cargarse solo en un entorno de confianza); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r00-sobol-first100-divl (este) | sim-square-broad | Actor de difusión congelado + crítico DIVL | 5 | MIT | Hugging Face (`mulligan`) |
| sim-square-broad-r00-sobol-first100-idql | sim-square-broad | IDQL (actor de difusión) | No disponible | MIT | Hugging Face (`mulligan`) |
| Otros modelos de la campaña Mulligan | Tareas de manipulación simulada | Variantes RL (no detalladas) | No disponible | MIT | Hugging Face (`mulligan`) y Policy Arena |

La comparación directa con modelos de la misma categoría (agentes robóticos state-based para tareas de manipulación) no está disponible en la información proporcionada; el único comparable documentado es el modelo padre IDQL, del que este hereda el actor congelado.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-broad`) en simulación; no se documenta transferencia a otros entornos ni a robots reales.
- Los `.pt` son *pickles* de PyTorch: deben cargarse únicamente en entornos de confianza por riesgo de ejecución de código arbitrario.
- No se especifican sesgos conocidos ni tasas de alucinación, pero al ser un agente de política no aplican métricas de lenguaje; el riesgo relevante es el fallo de la política fuera de la distribución de estados de entrenamiento.
- La varianza entre semillas es apreciable en los datos de éxito (de 6520/30000 a 7499/30000), lo que debe tenerse en cuenta al reportar resultados.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- La información sobre arquitectura, parámetros y requisitos de hardware es incompleta, lo que dificulta la evaluación independiente sin consultar el código del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-sobol-first100-divl
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol-first100
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Modelo padre (IDQL): https://huggingface.co/mulligan/sim-square-broad-r00-sobol-first100-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page

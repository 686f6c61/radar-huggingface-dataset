# mulligan/sim-square-broad-r02-sobol-with-cf-divl

## Resumen

`sim-square-broad-r02-sobol-with-cf-divl` es un agente robótico basado en estado publicado por Mulligan (proyecto de investigación con paper en arXiv:2610.05882 y código en GitHub), entrenado para la tarea de manipulación simulada `sim-square-broad`. No es un modelo de lenguaje: es una política de control que combina un actor de difusión congelado —heredado del checkpoint `sim-square-broad-r02-sobol-with-cf-idql`— con un crítico distribuicional DIVL, almacenado en `policy.pt` junto a `stats.json`.

El repositorio contiene cinco checkpoints independientes (uno por semilla, seed-1 a seed-5) en el paso de entrenamiento 250001, con un tamaño total de 1,4 GB. El modelo se entrenó sobre datos de teleoperación (SOBOL), DAgger con correcciones humanas y rollouts de políticas de rondas previas, lo que lo sitúa dentro de un pipeline de aprendizaje por refuerzo offline/iterativo con intervención humana.

Su relevancia实际 es acotada: se trata de un artefacto de investigación reproducible asociado a un benchmark concreto, con evaluaciones publicadas sobre una rejilla de estados iniciales reservados. Resulta útil para investigadores que replican los experimentos del paper o comparan algoritmos de RL para robótica en el entorno `sim-square-broad`, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado (state-based) con actor de difusión congelado y crítico distribuicional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (sin modalidad de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) y `stats.json` por semilla |

## Arquitectura y entrenamiento

La política es un agente basado en observaciones de estado que combina dos componentes: un actor de difusión congelado procedente del modelo `sim-square-broad-r02-sobol-with-cf-idql`, y un crítico DIVL (distributional) entrenado específicamente para esta variante. Cada checkpoint se guarda en su propia carpeta (`seed-1` a `seed-5`), con el paso de entrenamiento 250001 y una configuración de ejecución identificada como `square_broad_r2_sobol_with_cf_human_only`, lo que indica que la campaña de entrenamiento empleó únicamente intervención humana para las correcciones.

El entrenamiento se apoyó en cinco conjuntos de datos del espacio `mulligan`: teleoperación SOBOL de la ronda c00, DAgger SOBOL con corrección humana (cf) de las rondas c01 y c02, y rollouts de políticas de las rondas c01 y c02. No se especifica en la model card el número de transiciones totales, la composición exacta del dataset ni si se emplearon técnicas adicionales como RLHF o DPO. La innovación técnica distintiva es el uso de un crítico DIVL mantenido junto a un actor congelado, lo que permite evaluar o mejorar la política sin actualizar directamente el generador de acciones; los detalles del algoritmo DIVL no están documentados en la model card y deben consultarse en el paper.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad`, con observaciones basadas en estado.
- Generación de acciones mediante un actor de difusión congelado.
- Estimación de valor distribuicional a través del crítico DIVL.
- Evaluación reproducible sobre una rejilla reservada de estados iniciales (32 por semilla, 30000 rollouts por semilla).
- Multi-seed: cinco checkpoints independientes permiten medir varianza entre semillas.
- No soporta lenguaje natural, visión, audio, tool calling, ni razonamiento multi-paso simbólico: es un agente de control.

## Casos de uso

- Replicación de resultados del paper Mulligan (arXiv:2610.05882): cargar los cinco checkpoints y reproducir las evaluaciones de la rejilla reservada para validar las cifras publicadas.
- Investigación en RL offline y DAgger para robótica: usar este modelo como línea base cuando se compara con otras variantes del mismo arm (`sobol-with-cf`) o con políticas entrenadas con RL online.
- Evaluación de críticos distribuicionales: el crítico DIVL incluido permite estudiar calibración de estimaciones de valor frente a resultados empíricos en los 30000 rollouts por semilla.
- Benchmarking entre algoritmos en el entorno `sim-square-broad`: los ficheros `stats.json` y los rollouts de evaluación facilitan comparaciones cuantitativas entre rondas (R0, R2, R3).
- Análisis de robustez entre semillas: los cinco checkpoints permiten cuantificar la dispersión de tasas de éxito (23130 a 24382 de 30000 rollouts según la semilla) para estimar la varianza de entrenamiento.
- Formación docente y reproducibilidad de experimentos: repositorio pequeño (1,4 GB), licencia MIT y configuración de ejecución publicada, adecuado para talleres y prácticas de RL en robótica.

## Benchmarks y rendimiento

| Dataset | Semilla | N | Exitos |
|---|---|---|---|
| sim-square-broad-r00-r03-eval | seed-1 | 32 | 23130/30000 |
| sim-square-broad-r00-r03-eval | seed-2 | 32 | 24382/30000 |
| sim-square-broad-r00-r03-eval | seed-3 | 32 | 23530/30000 |
| sim-square-broad-r00-r03-eval | seed-4 | 32 | 23249/30000 |
| sim-square-broad-r00-r03-eval | seed-5 | 32 | 22979/30000 |

La tasa de éxito por semilla se sitúa entre el 76,6 % (seed-5) y el 81,3 % (seed-2), con una media aproximada del 78,5 %. No se han publicado resultados de benchmarks en la informacion disponible más allá de las evaluaciones de la rejilla reservada; no constan comparativas con otros modelos publicadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 1,4 GB por los cinco checkpoints conjuntos, lo que sugiere que cada uno ocupa pocos cientos de MB; la memoria de inferencia real depende del entorno de simulación y de la carga del actor de difusión, no documentados.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: probablemente sí por tamaño de pesos, pero no se especifican requisitos mínimos de VRAM.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt`, `stats.json`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|
| sim-square-broad-r02-sobol-with-cf-divl (este) | sim-square-broad | 5 | MIT | Hugging Face, 1,4 GB |
| sim-square-broad-r02-sobol-with-cf-idql | sim-square-broad (actor congelado padre) | no disponible | no disponible | Hugging Face |
| Otras variantes de Mulligan en Policy Arena | sim-square-broad y otras tareas | por arm | no disponible | arena.mulligan.page |

No consta una comparativa cuantitativa publicada entre este modelo y el resto de variantes de Mulligan en la model card; los resultados del IDQL padre no se han incluido en la información disponible. Tampoco se ofrecen modelos robóticos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- `policy.pt` es un pickle de PyTorch; debe cargarse solo en un entorno de confianza. No existe una alternativa en safetensors.
- El modelo está entrenado para una única tarea (`sim-square-broad`) y un único entorno simulado; no generaliza fuera de él.
- No hay información disponible sobre sesgos, régimen de entradas fuera de distribución ni comportamiento con ruido de observación.
- Riesgo de sobreajuste al dataset de DAgger humano de la campaña `human_only`; la variación entre semillas (76,6 %–81,3 %) sugiere dependencia notable de la inicialización.
- La licencia MIT permite uso comercial, pero la utilidad de producción del modelo no está demostrada: es un artefacto de investigación con evaluaciones restringidas a un benchmark concreto.
- Los resultados de evaluación no están agregados en un formato normalizado en la model card; para comparaciones finas hay que descargar el dataset de evaluación y calcular métricas a partir de los rollouts individuales.
- No se especifica si los datos de entrenamiento provienen de una simulación propietaria, lo que podría afectar a la reproducibilidad exacta de las cifras.
- Faltan especificaciones de arquitectura interna (capas, dimensión de estados, tamaño del actor y del crítico), lo que dificulta la replicación desde cero sin consultar el código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-sobol-with-cf-divl
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Actor padre (IDQL): https://huggingface.co/mulligan/sim-square-broad-r02-sobol-with-cf-idql
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Datos de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-with-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-sobol-with-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts

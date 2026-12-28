# mulligan/sim-square-narrow-r01-sobol-free-cf-divl

## Resumen

`sim-square-narrow-r01-sobol-free-cf-divl` es un agente robótico basado en estado publicado por el proyecto Mulligan (organización `mulligan` en Hugging Face) dentro de su campaña de simulación `sim-square-narrow`. No es un modelo de lenguaje: es una política de control entrenada para resolver una tarea de manipulación robótica en simulador (`sim-square-narrow`), combinando un actor de difusión congelado (heredado del checkpoint de IDQL `sim-square-narrow-r01-sobol-with-cf-idql`) con un crítico distribuicional DIVL, según describe la model card.

El repositorio corresponde a la ronda R1 de experimentos, brazo `sobol-free-cf` (la celda de campaña `square_narrow_r1_sobol_with_cf_human_only`), y contiene cinco checkpoints independientes (semillas 1 a 5) en el paso de entrenamiento 150001, con pesos en formato PyTorch (`policy.pt`) y estadísticas asociadas (`stats.json`). El tamaño del repo es de 1,4 GB.

Su relevancia es experimental: forma parte del conjunto de publicaciones asociadas al artículo arXiv:2610.05882 y a la plataforma Policy Arena, donde se comparan brazos de entrenamiento (con y sin *counterfactuals*, *Sobol*, etc.) sobre la misma tarea. Los resultados de evaluación disponibles muestran tasas de éxito entre el 89,5 % y el 92,9 % sobre 8000 episodios por semilla en una rejilla de estados iniciales retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de difusión (actor congelado) + crítico distribuicional DIVL; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: agente basado en estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) + `stats.json`; `release.json` con SHA-256 |

## Arquitectura y entrenamiento

La model card indica que se trata de un agente basado en estado que mantiene el actor de difusión congelado del modelo padre (`sim-square-narrow-r01-sobol-with-cf-idql`) y añade un crítico distribuicional DIVL. Los archivos distribuidos son `policy.pt` y `stats.json`, por semilla (carpetas `seed-1` a `seed-5`). El paso de entrenamiento registrado es 150001. La configuración de cada ejecución está en los `run-configs` del repositorio de código (`github.com/ankile/mulligan`), que permiten reproducir el reentrenamiento de cada checkpoint.

Los datos de entrenamiento son tres conjuntos de la tarea `sim-square-narrow`: `c00-teleop-sobol` (teleoperación con muestreo Sobol), `c01-dagger-sobol-with-cf` (DAgger con Sobol y *counterfactuals*) y `c01-sobol-policy-rollouts` (rollouts de política con Sobol). No se detallan en la información disponible el número de transiciones, la composición exacta de los datos ni el uso de RLHF/DPO (no aplica a un agente de control). Tampoco se especifican detalles de la innovación técnica más allá de la combinación de actor de difusión congelado más crítico DIVL y la estrategia de muestreo Sobol / counterfactuals en la generación de datos.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow` a partir de observaciones de estado (no de imagen).
- Política estocástica basada en actor de difusión, con crítico distribuicional DIVL para estimación de valor.
- Entrenamiento offline / offline-RL con datos de teleoperación, DAgger y rollouts de política.
- Evaluación reproducible en rejilla de estados iniciales retenidos (`sim-square-narrow-r00-r03-eval`).
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión ni multilingüismo.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM.
- No tiene modo *thinking* ni capacidades de audio.

## Casos de uso

- Investigación en offline RL para manipulación: usar el checkpoint como brazo de comparación (`sobol-free-cf`) frente a otros brazos de la campaña Mulligan sobre la misma tarea.
- Reproducción de experimentos: cargar `policy.pt` por semilla y ejecutar la rejilla de evaluación `sim-square-narrow-r00-r03-eval` para verificar las tasas de éxito publicadas (7161/8000 a 7431/8000).
- Análisis de estabilidad entre semillas: las cinco semillas permiten estudiar la varianza de la política bajo distintas inicializaciones y configuraciones de datos.
- Estudio de la contribución de *counterfactuals*: comparar este brazo con el padre IDQL y con brazos sin *cf* para aislar el efecto de los datos contrafactuales.
- Desarrollo de baselines para nuevos métodos de RL: servir como referencia congelada de actor de difusión más crítico DIVL sobre una tarea acotada de simulación.
- Validación de recetas de entrenamiento: usar los `run-configs` del repositorio para reentrenar y comprobar la reproducibilidad de los checkpoints.
- Integración en Policy Arena: registrar y comparar resultados junto a otros modelos de la campaña en `arena.mulligan.page`.

## Benchmarks y rendimiento

Los únicos datos disponibles son las evaluaciones de la model card sobre la rejilla de estados iniciales retenidos `sim-square-narrow-r00-r03-eval` (N = 32 por semilla, 8000 episodios por semilla).

| Semilla | Dataset de evaluación | N | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 32 | 7161/8000 | 89,5 % |
| seed-2 | sim-square-narrow-r00-r03-eval | 32 | 7431/8000 | 92,9 % |
| seed-3 | sim-square-narrow-r00-r03-eval | 32 | 7347/8000 | 91,8 % |
| seed-4 | sim-square-narrow-r00-r03-eval | 32 | 7257/8000 | 90,7 % |
| seed-5 | sim-square-narrow-r00-r03-eval | 32 | 7398/8000 | 92,5 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc., no aplican) ni comparativas numéricas con otros brazos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 1,4 GB, pero no se indica tamaño de parámetros ni requisitos de memoria por checkpoint.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un agente basado en estado para simulación, el cuello de botella depende del simulador, no del modelo.
- Opciones de despliegue: carga directa con PyTorch desde `policy.pt`; no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI no aplican).
- Latencia y throughput estimados: no disponible.
- Advertencia: los `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Éxitos (mejor semilla) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r01-sobol-free-cf-divl | Actor difusión congelado + crítico DIVL | sim-square-narrow | 5 | 7431/8000 | MIT | HF `mulligan` |
| sim-square-narrow-r01-sobol-with-cf-idql | Policy IDQL (modelo padre) | sim-square-narrow | no disponible | no disponible | MIT | HF `mulligan` |
| Otros brazos de la campaña Mulligan | No disponible | sim-square-narrow | no disponible | no disponible | MIT | HF `mulligan` |

No se dispone de datos comparativos cuantitativos con modelos externos a la campaña.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser una política entrenada en simulación, puede presentar sesgos derivados de los datos de teleoperación y de la distribución de estados iniciales.
- Riesgo de alucinación: no aplica en el sentido de un LLM; sí existe riesgo de generalización pobre fuera de la distribución de la tarea `sim-square-narrow`.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje.
- Restricciones de licencia: MIT, permite uso comercial con atribución, según la model card.
- Caveat para producción: los `.pt` son pickles de PyTorch y requieren entorno de confianza; la model card no documenta validación en sistemas reales ni fuera del simulador.
- Los resultados de evaluación dependen de una rejilla de 32 estados iniciales retenidos; la variabilidad entre semillas (89,5 %–92,9 %) debe tenerse en cuenta antes de extrapolar.
- La model card no proporciona tamaño de parámetros, detalles de arquitectura del crítico DIVL ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-free-cf-divl
- Artículo: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Modelo padre (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-with-cf-idql
- Dataset de entrenamiento (teleop): https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset de entrenamiento (DAgger con cf): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-sobol-with-cf
- Dataset de entrenamiento (rollouts de política): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Organización en Hugging Face: https://huggingface.co/mulligan

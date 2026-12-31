# mulligan/sim-square-broad-r01-sobol-no-cf-divl

## Resumen

`sim-square-broad-r01-sobol-no-cf-divl` es un checkpoint de agente robótico basado en estado publicado por el autor `mulligan` dentro del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una política de control para la tarea de simulación `sim-square-broad`, formada por un actor de difusión congelado heredado del modelo `sim-square-broad-r01-sobol-no-cf-idql` y un crítico distribucional DIVL, empaquetados en `policy.pt` y `stats.json`.

El repositorio contiene cinco carpetas, una por semilla (seed-1 a seed-5), correspondientes a la ronda R1 del brazo `sobol-no-cf` y a la celda de campaña `square_broad_r1_sobol_no_cf_human_only`, con entrenamiento hasta el paso 250001. El interés actual radica en que forma parte de una campaña reproducible de aprendizaje por refuerzo offline/online para robótica, con configuraciones de ejecución publicadas y evaluaciones sobre una rejilla de estados iniciales retenidos.

El tamaño del repositorio es de 1,4 GB y la licencia es MIT. No se dispone de información sobre arquitectura de red, número de parámetros ni longitud de contexto, ya que la model card no los detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado de sim-square-broad-r01-sobol-no-cf-idql) mas critico distribucional DIVL; detalles de red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de agente basado en estado, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) y `stats.json` |

## Arquitectura y entrenamiento

El checkpoint combina un actor de difusión congelado, tomado del modelo `sim-square-broad-r01-sobol-no-cf-idql`, con un crítico distribucional DIVL (distributional implicit value learning). El agente es "state-based", es decir, opera sobre observaciones de estado del entorno de simulación y no sobre texto o imágenes. La model card no especifica la arquitectura interna del actor ni del crítico (capas, dimensiones, número de parámetros).

El entrenamiento se realizó hasta el paso 250001 en cinco semillas independientes (1 a 5), dentro de la celda de campaña `square_broad_r1_sobol_no_cf_human_only`. Los datos utilizados provienen de tres conjuntos: `sim-square-broad-c00-teleop-sobol` (teleoperación), `sim-square-broad-c01-dagger-sobol-no-cf` (DAgger) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de política). Las configuraciones de ejecución están en el repositorio de código de Mulligan (`release/run-configs/`), y la procedencia de cada archivo se registra mediante SHA-256 en `release.json`. No se detalla el número de tokens ni la composición exacta de los datos, ni si hubo RLHF/DPO, algo que no aplica a este tipo de modelo.

## Capacidades

- Control robótico basado en estado para la tarea de simulación `sim-square-broad`.
- Política de actuación entrenada mediante aprendizaje por refuerzo con crítico distribucional DIVL.
- Evaluación reproducible sobre una rejilla de estados iniciales retenidos.
- Cinco semillas entrenadas para medir varianza entre ejecuciones.
- No dispone de generación de texto, razonamiento lingüístico, código, visión, tool calling, agentes multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Evaluación de políticas de control en simulación: el checkpoint permite reproducir los resultados de la campaña `square_broad_r1_sobol_no_cf_human_only` sobre la rejilla de estados iniciales retenidos y comparar el éxito entre semillas.
- Investigación en aprendizaje por refuerzo offline: sirve como referencia para estudiar el efecto de un crítico distribucional DIVL frente a otros críticos en la misma tarea.
- Estudio de varianza entre semillas: las cinco carpetas (seed-1 a seed-5) permiten analizar la estabilidad del entrenamiento con distintos inicializadores.
- Reproducción de experimentos: las configuraciones de ejecución publicadas en el repositorio de Mulligan permiten reentrenar cada checkpoint y verificar la procedencia mediante `release.json`.
- Línea base para DAgger y teleoperación: al entrenarse con datos de teleoperación, DAgger y rollouts de política, puede usarse como punto de partida para comparar estrategias de recogida de datos.
- Integración en pipelines de simulación robótica: el formato `policy.pt` y `stats.json` permite cargar la política en un entorno de simulación controlado para generar rollouts adicionales.

## Benchmarks y rendimiento

La model card incluye resultados de evaluación sobre la rejilla de estados iniciales retenidos del conjunto `sim-square-broad-r00-r03-eval`:

| Semilla | N | Exitos |
|---|---|---|
| seed-1 | 32 | 20307/30000 |
| seed-2 | 32 | 20866/30000 |
| seed-3 | 32 | 21855/30000 |
| seed-4 | 32 | 21029/30000 |
| seed-5 | 32 | 21975/30000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,4 GB en disco, pero la model card no detalla el consumo de memoria en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PyTorch (`policy.pt`, `stats.json`) en un entorno de simulación; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-broad-r01-sobol-no-cf-divl | Agente robótico basado en estado (actor de difusión + crítico DIVL) | no disponible | no disponible | 20307-21975/30000 por semilla en eval retenida | MIT | Hugging Face |
| sim-square-broad-r01-sobol-no-cf-idql | Agente robótico (actor congelado del que deriva este modelo) | no disponible | no disponible | no disponible en la información proporcionada | MIT (según proyecto) | Hugging Face |
| Otros modelos de la campaña Mulligan (rondas r00-r03) | Agentes robóticos de la misma tarea | no disponible | no disponible | no disponible | MIT (según proyecto) | Hugging Face |

No se dispone de datos suficientes para comparar con modelos externos al proyecto Mulligan.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica como modelo de lenguaje, pero la política puede fallar en estados fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo opera sobre estados de simulación, no sobre texto.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantías.
- Los archivos `.pt` son pickles de PyTorch y deben cargarse únicamente en entornos de confianza, según advierte la propia model card.
- El modelo está entrenado para la tarea específica `sim-square-broad` en simulación; no se garantiza su transferencia a entornos reales ni a otras tareas.
- Las evaluaciones se realizan sobre una rejilla de estados iniciales retenidos con N=32 por semilla; los resultados pueden no generalizar a otras distribuciones de estados iniciales.
- No se dispone de información sobre el número de parámetros, la arquitectura interna ni los requisitos de hardware, lo que dificulta su integración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-sobol-no-cf-divl
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Policy Arena: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Actor congelado de origen: https://huggingface.co/mulligan/sim-square-broad-r01-sobol-no-cf-idql
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-no-cf
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts

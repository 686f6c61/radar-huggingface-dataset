# mulligan/sim-square-broad-r01-sobol-free-cf-divl

## Resumen

`mulligan/sim-square-broad-r01-sobol-free-cf-divl` es un agente basado en estado (state-based) para la tarea robótica simulada `sim-square-broad`, publicado por el proyecto Mulligan (arXiv:2610.05882) en su ronda R1 y brazo `sobol-with-cf`. No es un modelo de lenguaje: combina un actor de difusión congelado heredado del checkpoint `sim-square-broad-r01-sobol-with-cf-idql` y un crítico distribucional DIVL entrenado en esta ronda, distribuido como `policy.pt` y `stats.json` por cada semilla.

El modelo resuelve el problema de aprendizaje por refuerzo offline/iterativo en robótica simulada, entrenando un crítico distribucional sobre datos de teleoperación, DAgger y rollouts de política. El repositorio ocupa 1,4 GB e incluye cinco checkpoints (semillas 1 a 5) en el paso de entrenamiento 250001.

Su relevancia radica en que forma parte de una campaña reproducible y evaluada en abierto (Policy Arena), con configuraciones de ejecución publicadas y evaluación sobre una rejilla de estados iniciales retenidos. La licencia MIT facilita su reutilización en investigación y desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado + crítico distribucional DIVL (agente basado en estado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`, `policy.pt`) y `stats.json` |

## Arquitectura y entrenamiento

El modelo es un agente de control por estado que mantiene el actor de difusión congelado del modelo padre `sim-square-broad-r01-sobol-with-cf-idql` y entrena únicamente un crítico distribucional DIVL. Esta separación permite reutilizar la política de difusión ya entrenada y refinar la estimación de valor/retorno distribución con el crítico, sin actualizar el actor.

El entrenamiento se realizó hasta el paso 250001 con cinco semillas independientes (1 a 5), cada una en su propia carpeta con su configuración de ejecución (`release/run-configs/...__seed-N.json`). Los datos de entrenamiento combinan tres conjuntos: `sim-square-broad-c00-teleop-sobol` (teleoperación), `sim-square-broad-c01-dagger-sobol-with-cf` (DAgger con correcciones) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de política). El número total de tokens o transiciones no está disponible en la información proporcionada. No se indica el uso de RLHF ni DPO, por tratarse de un agente robótico.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad` a partir de observaciones de estado.
- Generación de acciones mediante un actor de difusión congelado.
- Estimación de valor/retorno distribucional mediante el crítico DIVL.
- Ejecución reproducible con cinco semillas y configuración de ejecución publicada.
- Evaluación sistemática sobre una rejilla de estados iniciales retenidos.
- Integración en campañas de entrenamiento iterativo con datos de teleoperación, DAgger y rollouts.
- No dispone de capacidades de lenguaje, visión, tool calling ni agentes conversacionales; no aplica.

## Casos de uso

- Investigación en RL offline para robótica: el modelo sirve como referencia reproducible en experimentos con crítico distribucional DIVL sobre un actor de difusión congelado.
- Evaluación comparativa en Policy Arena: permite enviar y comparar políticas sobre la tarea `sim-square-broad` con métricas de éxito sobre estados iniciales retenidos.
- Reproducción de experimentos: las configuraciones de ejecución y los SHA-256 en `release.json` permiten reconstruir cada checkpoint.
- Desarrollo de métodos de crítico distribucional: el crítico DIVL puede analizarse o sustituirse sin reentrenar el actor de difusión.
- Estudio de robustez entre semillas: las cinco semillas facilitan análisis de varianza del rendimiento.
- Generación de datos sintéticos de rollouts: la política congelada puede desplegarse en simulación para producir trayectorias adicionales de entrenamiento.
- Base para entrenamiento iterativo: el crítico entrenado puede alimentar rondas posteriores de refinamiento de política.

## Benchmarks y rendimiento

Evaluación sobre la rejilla retenida del conjunto `sim-square-broad-r00-r03-eval` (N=32 por semilla). Se reportan éxitos sobre 30000 episodios por semilla:

| Semilla | N | Éxitos |
|---|---|---|
| seed-1 | 32 | 21115/30000 |
| seed-2 | 32 | 19860/30000 |
| seed-3 | 32 | 20998/30000 |
| seed-4 | 32 | 21236/30000 |
| seed-5 | 32 | 21629/30000 |

El rango de éxito por semilla va de 19860 a 21629 sobre 30000 episodios (aproximadamente entre el 66,2 % y el 72,1 %). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio total ocupa 1,4 GB, pero el tamaño por checkpoint no está detallado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa de `policy.pt` con PyTorch (pickle); el entorno de ejecución de la simulación y las recetas de entrenamiento están en el repositorio de código de Mulligan.
- Latencia y throughput: no disponibles.
- Advertencia: los archivos `.pt` son pickles de PyTorch y deben cargarse únicamente en entornos de confianza.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r01-sobol-with-cf-divl (este) | Agente RL (actor difusión + crítico DIVL) | no disponible | no aplica | MIT | Hugging Face |
| sim-square-broad-r01-sobol-with-cf-idql (modelo padre del actor) | Agente RL | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma tarea o campaña en la búsqueda web realizada; la mayoría de resultados web tratan sobre temas ajenos (restaurantes, terapia manual, golf). Por tanto, la comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Los archivos `.pt` son pickles de PyTorch: riesgo de ejecución de código arbitrario si no se cargan en un entorno de confianza.
- Modelo específico para la tarea `sim-square-broad` en simulación; no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no soporta texto, visión, tool calling ni agentes conversacionales.
- El actor está congelado, por lo que la mejora está limitada al crítico entrenado en esta ronda.
- El rendimiento varía entre semillas (rango aproximado del 66,2 % al 72,1 % de éxito), lo que debe considerarse al seleccionar un checkpoint.
- Metadatos incompletos: no se dispone de recuento de parámetros, VRAM ni lenguajes; los idiomas figuran como no disponibles en la ficha de Hugging Face.
- Licencia MIT permite uso comercial, pero las condiciones específicas de la campaña y los datos asociados deben verificarse en el repositorio del proyecto.
- El número de descargas y likes es 0 en el momento de la consulta, indicando un uso muy incipiente.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-sobol-free-cf-divl
- Modelo padre del actor: https://huggingface.co/mulligan/sim-square-broad-r01-sobol-with-cf-idql
- Datos de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Datos DAgger con correcciones: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-with-cf
- Datos de rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Conjunto de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Paper (arXiv): https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page

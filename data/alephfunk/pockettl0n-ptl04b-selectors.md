# AlephFunk/pockettl0n-ptl04b-selectors

## Resumen

PocketTl0n PTL-04B Selectors es un conjunto de checkpoints de investigación publicados por AlephFunk, derivados de la campaña PTL-04B del proyecto MoralityLabAI/HybridTRMLDT. No se trata de un modelo de lenguaje generativo al uso, sino de pequeños controladores de selección de memoria de investigación entrenados en CPU, con tamaños de entre 240K y 564K parámetros. Su función es decidir qué fragmentos de memoria de investigación recuperar bajo un presupuesto fijo, comparando distintas arquitecturas de controlador (recurrente TRM, feedforward y GRU).

El repositorio contiene cuatro checkpoints en formato PyTorch (`.pt`) con hashes SHA-256 verificables, entrenados estrictamente sobre raíces de investigación `dev` congeladas, sin filtración de `val`, `regression` o `fresh_confirmation` y sin almacenar texto crudo del corpus en los checkpoints. El veredicto declarado por el autor es `DETERMINISTIC_SELECTOR_WINS`, manteniendo `fixed_budget_replacement` como opción de producción por defecto.

La relevancia de esta publicación es acotada y experimental: se trata de artefactos de investigación reproducibles para estudiar estrategias de selección de memoria bajo restricciones de cómputo, no de un modelo para despliegue general. La información pública disponible es mínima (sin model card extendida, sin benchmarks, sin licencia declarada), por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controladores de selección: recurrente TRM, feedforward (param-matched y compute-matched) y GRU |
| Parametros totales | Entre 240K y 564K según checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en punto flotante PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro variantes de controlador entrenadas en CPU: `recurrent_trm_selector.pt` (arquitectura recurrente tipo TRM), `feedforward_param_matched.pt` y `feedforward_compute_matched.pt` (dos configuraciones feedforward con emparejamiento de parámetros y de cómputo respectivamente) y `gru_param_matched.pt` (una GRU con parámetros emparejados). Los tamaños de fichero van de 974.379 bytes a 2.307.059 bytes, lo que sitúa el rango de parámetros entre aproximadamente 240K y 564K, coherente con controladores ligeros pensados para ejecutarse en CPU.

El entrenamiento se realizó exclusivamente sobre raíces de investigación `dev` congeladas, con ausencia declarada de filtración de `val`, `regression` o `fresh_confirmation`, y sin almacenar texto crudo del corpus en los checkpoints. El veredicto del experimento es `DETERMINISTIC_SELECTOR_WINS`, lo que sugiere que un selector determinista superó a las alternativas evaluadas, manteniéndose `fixed_budget_replacement` como política de producción por defecto. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, por lo que esos datos quedan como no disponibles.

## Capacidades

- Selección de memoria de investigación bajo presupuesto fijo: los controladores deciden qué fragmentos recuperar dado un presupuesto acotado.
- Comparación de arquitecturas de controlador: recurrente TRM, feedforward y GRU en configuraciones emparejadas por parámetros o por cómputo.
- Ejecución en CPU: el tamaño reducido (240K–564K parámetros) permite inferencia sin GPU.
- Reproducibilidad verificable: cada checkpoint incluye hash SHA-256 publicado.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en selección de memoria: usar los cuatro checkpoints como línea base para comparar estrategias de selección bajo presupuesto fijo en experimentos académicos.
- Reproducción de experimentos: validar los hashes SHA-256 y reejecutar la campaña PTL-04B sobre las raíces `dev` congeladas para verificar el veredicto `DETERMINISTIC_SELECTOR_WINS`.
- Estudio de arquitecturas ligeras: comparar el comportamiento de un controlador recurrente TRM frente a feedforward y GRU con parámetros emparejados en tareas de selección.
- Despliegue en entornos sin GPU: al ejecutarse en CPU y ocupar menos de 2,4 MB por checkpoint, pueden integrarse en pipelines de investigación con recursos mínimos.
- Evaluación de políticas de reemplazo: analizar cómo se comporta `fixed_budget_replacement` frente a selectores aprendidos en escenarios de memoria acotada.
- Docencia y experimentación: servir como ejemplo de controladores pequeños entrenados en CPU con protocolo de no filtración entre splits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara el veredicto cualitativo `DETERMINISTIC_SELECTOR_WINS` sin métricas numéricas asociadas.

## Requisitos de hardware

- VRAM estimada: no aplica; los checkpoints están diseñados para ejecutarse en CPU.
- GPU recomendadas: no disponibles; no se requiere GPU.
- Cabe en GPU de consumo: sí, por tamaño (menos de 2,4 MB por fichero), aunque el diseño es para CPU.
- Opciones de despliegue: PyTorch en CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (controladores de selección de memoria de investigación de menos de 1M de parámetros).

## Limitaciones y advertencias

- Información pública mínima: sin model card extendida, sin licencia declarada y sin idiomas especificados.
- No es un modelo de lenguaje: no genera texto ni resuelve tareas generales; su alcance se limita a la selección de memoria en el contexto de la campaña PTL-04B.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Veredicto sin métricas: `DETERMINISTIC_SELECTOR_WINS` es una afirmación cualitativa del autor sin números publicados que la respalden en el repositorio.
- Riesgo de sobreajuste al dominio `dev`: el entrenamiento se restringió a raíces `dev` congeladas, por lo que la generalización a otros corpus no está documentada.
- Sin garantías de producción: los checkpoints son artefactos de investigación; `fixed_budget_replacement` se mantiene como opción por defecto, lo que sugiere que los selectores aprendidos no se consideran listos para producción.
- Cero descargas y cero likes en el momento de la consulta: sin validación externa por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlephFunk/pockettl0n-ptl04b-selectors
- Proyecto de origen citado: MoralityLabAI/HybridTRMLDT (referencia en la model card; no se proporciona URL directa en la información disponible)

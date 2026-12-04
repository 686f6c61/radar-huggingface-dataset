# lorn666/grpo_inkling2mini_search_r1_bs128_policy

## Resumen

Este repositorio contiene snapshots de política de un entrenamiento de aprendizaje por refuerzo (RL) online ejecutado sobre el modelo base thinkingmachines/Inkling-2-Mini. El autor, lorn666, aplica GRPO (Group Relative Policy Optimization) con adaptadores LoRA de rango 32 sobre dicho modelo, siguiendo la metodología Search-R1 orientada a búsqueda multi-turno en Wikipedia. No se trata de un modelo autónomo nuevo, sino de pesos de adaptador exportados periódicamente durante el proceso de entrenamiento.

El propósito es documentar y distribuir los checkpoints intermedios de la política aprendida, de forma que puedan evaluarse o reutilizarse. Cada carpeta (`step-0050/`, `step-0100/`, etc.) contiene los pesos tal y como los exporta la función `save_weights_external` de Tinker, junto con un fichero `export_info.json` que registra el paso, las rutas de checkpoint en Tinker y los ajustes de la ejecución.

La relevancia es acotada: es un artefacto de investigación sobre RL para agentes de búsqueda, con cero descargas y sin licencia ni idiomas declarados. No hay información publicada sobre arquitectura del modelo base, número de parámetros, longitud de contexto ni datos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible (LoRA rank 32; total del modelo base no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos exportados por Tinker (`save_weights_external`) + `export_info.json`; librería PEFT |

## Arquitectura y entrenamiento

El artefacto es un conjunto de adaptadores LoRA (rango 32) entrenados mediante GRPO sobre el modelo base thinkingmachines/Inkling-2-Mini. El entrenamiento se realizó online en la plataforma Tinker, con un tamaño de batch aparente de 128 (según el nombre del repositorio: `bs128`). La tarea de RL es la de Search-R1: búsqueda multi-turno en Wikipedia, donde el modelo aprende a emitir llamadas de búsqueda, interpretar resultados y continuar el razonamiento a lo largo de varios turnos.

Los checkpoints se exportan cada 50 pasos de evaluación (`step-0050`, `step-0100`, ...). No se detalla en la información disponible el número total de tokens de entrenamiento, la composición del dataset de prompts, la función de recompensa ni si hubo etapas adicionales de ajuste fino supervisado o DPO. Tampoco se describe la arquitectura interna del modelo base (transformer, MoE, híbrida), por lo que no puede confirmarse.

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a tareas de búsqueda.
- Emisión de llamadas de búsqueda (tool calling implícito en el formato Search-R1) e integración de resultados de Wikipedia en el razonamiento.
- Razonamiento multi-paso (multi-step reasoning) mediante interacción iterativa con el entorno de búsqueda.
- Capacidades multilingües: no disponibles (no declaradas).
- Capacidades especiales (vision, audio, thinking mode explícito): no disponibles.
- Al ser un adaptador, sus capacidades efectivas dependen del modelo base Inkling-2-Mini, del que no se aportan detalles.

## Casos de uso

- Investigación en RL para agentes de búsqueda: permite reproducir y analizar la curva de aprendizaje de GRPO sobre Search-R1 comparando los distintos snapshots (`step-0050`, `step-0100`, etc.) y sus rollouts asociados.
- Evaluación de políticas intermedias: los checkpoints permiten medir cómo evoluciona la tasa de acierto y el comportamiento de búsqueda a lo largo del entrenamiento, útil para estudiar estabilidad de GRPO.
- Baseline para experimentos de ablación: sirve como referencia para comparar variantes de recompensa, tamaño de batch o rango LoRA en tareas de búsqueda multi-turno.
- Análisis de trayectorias: combinado con el dataset de rollouts (`grpo_inkling2mini_search_r1_bs128_rollout500`), permite inspeccionar cada trayectoria de entrenamiento y las evaluaciones cada 50 pasos.
- Reutilización de adaptadores: al ser pesos PEFT, pueden cargarse sobre el modelo base para experimentar con ajustes posteriores o con otras tareas de recuperación.
- Docencia y divulgación: ejemplo práctico de un pipeline completo de RL online con Tinker y exportación de pesos para agentes con herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Inkling-2-Mini y del rango LoRA, cuyos detalles no se aportan).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser adaptadores PEFT, se cargarían con la librería `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lorn666/grpo_inkling2mini_search_r1_bs128_policy | no disponible (LoRA r32) | no disponible | RL para búsqueda multi-turno (Search-R1) | no disponible | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación intermedio: los snapshots son políticas parciales, no un modelo final pulido para producción.
- Licencia no declarada: no puede asumirse uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Idiomas no declarados: se desconoce el soporte multilingüe real.
- Dependencia total del modelo base thinkingmachines/Inkling-2-Mini, cuyas especificaciones, licencia y limitaciones no se detallan aquí.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de búsqueda, la calidad depende de la herramienta y del entorno de recuperación.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Cero descargas y cero likes: sin validación comunitaria ni señales de robustez en uso real.
- Los resultados de búsqueda web incluidos en la información (Store Finder de Lidl) no guardan relación con el modelo y se descartan como fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lorn666/grpo_inkling2mini_search_r1_bs128_policy
- Dataset de rollouts: https://huggingface.co/datasets/lorn666/grpo_inkling2mini_search_r1_bs128_rollout500
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Search-R1 (referencia metodológica, no verificada en la búsqueda): no disponible
- Documentación de Tinker: no disponible

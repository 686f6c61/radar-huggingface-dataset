# eh3323/mle-dojo-wm-adapters

## Resumen

`eh3323/mle-dojo-wm-adapters` es un conjunto de dos adaptadores LoRA (rango 16, alpha 32) entrenados sobre el modelo base Qwen/Qwen3.5-9B. Forman parte de un "world model" de ejecución: el modelo lee la descripción de una tarea estilo Kaggle, el esquema de los ficheros de datos y un script candidato, y predice qué devolvería el evaluador de MLE-Dojo (si el script produce un envío válido, su percentil en la clasificación y el error en caso de fallo).

El repositorio contiene dos adaptadores: `sft/`, resultado del ajuste supervisado previo al RL, y `grpo/`, el modelo final tras entrenamiento con GRPO (run v4, paso 2.724). La métrica principal es el "pair order" sobre 31 competiciones retenidas: la proporción de pares de scripts de una misma competición que el modelo ordena igual que las ejecuciones reales. El adaptador `grpo` alcanza 0.688 [0.64, 0.74] frente a 0.633 del Qwen3.5-9B sin entrenar y 0.511 del adaptador `sft`.

Es relevante porque aplica un enfoque de world model con RL (GRPO) a la evaluación de código generado en pipelines de ciencia de datos, un caso poco cubierto por los adaptadores LoRA públicos. El tamaño del repositorio es de 0.3 GB, coherente con adaptadores de bajo rango sobre un modelo de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-9B; rango 16, alpha 32 |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base es Qwen3.5-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 y alpha 32 aplicados sobre Qwen/Qwen3.5-9B. El entrenamiento se divide en dos fases: primero un ajuste supervisado (SFT) que produce el adaptador `sft/`, y después un entrenamiento con GRPO (Group Relative Policy Optimization) que produce `grpo/`, identificado en la model card como el modelo final del paper (run v4, paso 2.724).

La tarea de entrenamiento es predecir la salida del evaluador de MLE-Dojo a partir de la descripción de la tarea, el esquema de los datos y un script candidato. Ambos adaptadores se entrenaron y evaluaron en modo "non-thinking", con un prompt propio del proyecto. Para reproducir la plantilla de chat exacta hay que copiar la carpeta del modelo base y sustituir su `chat_template.jinja` por `chat_template_nothink.jinja` del repositorio; el único cambio es que el bloque think vacío queda siempre activo.

## Capacidades

- Predicción de ejecución de scripts: determina si un script candidato produce un envío válido en el evaluador de MLE-Dojo.
- Estimación de percentil en la clasificación de la competición.
- Predicción de errores de ejecución cuando el script falla.
- Ordenación relativa de pares de scripts de una misma competición (pair order).
- Modo non-thinking con plantilla de chat específica (`chat_template_nothink.jinja`).
- No soporta de forma documentada tool calling, agentes, visión, audio ni capacidades multilingües específicas.

## Casos de uso

- Filtrado previo de scripts generados en pipelines de AutoML o agentes de ciencia de datos: antes de ejecutar un script candidato en el evaluador real, el adaptador `grpo` estima si producirá un envío válido, ahorrando tiempo de ejecución y cuota de cómputo.
- Selección de candidatos en búsqueda de código: dado un conjunto de scripts generados para una misma competición, el modelo ordena los pares según el resultado esperado de la ejecución real (pair order 0.688 sobre 31 competiciones retenidas).
- Diagnóstico rápido de fallos: el modelo predice el error esperado de un script, lo que permite descartar variantes antes de lanzarlas contra el evaluador de MLE-Dojo.
- Evaluación de agentes de generación de código: usar el world model como reward model aproximado en bucles de RL o de selección de candidatos, sin invocar el evaluador real en cada paso.
- Investigación en world models de ejecución: los dos adaptadores (`sft` y `grpo`) permiten reproducir la comparación entre el modelo base (0.633), el SFT (0.511) y el GRPO (0.688) sobre las 31 competiciones retenidas.
- Integración en el código del proyecto: descargar los adaptadores con `hf download eh3323/mle-dojo-wm-adapters --local-dir adapters` y pasarlos como `--adapter` a `train/wm_grpo_train.py`.

## Benchmarks y rendimiento

| Modelo | Pair order en 31 competiciones retenidas [IC 95%] |
|---|---|
| Qwen3.5-9B sin entrenar | 0.633 [0.59, 0.68] |
| Adaptador `sft/` (inicio de GRPO) | 0.511 [0.50, 0.52] |
| Adaptador `grpo/` (run v4, paso 2.724) | 0.688 [0.64, 0.74] |

El pair order es la proporción de pares de scripts de una misma competición que el modelo ordena igual que las ejecuciones reales; 0.5 corresponde al azar. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3.5-9B y de la cuantización elegida (los adaptadores LoRA añaden una sobrecarga mínima, el repositorio ocupa 0.3 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado carga los adaptadores con PEFT sobre Qwen/Qwen3.5-9B y los usa desde `train/wm_grpo_train.py` del proyecto MLE-Dojo. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (pair order) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eh3323/mle-dojo-wm-adapters` (`grpo`) | LoRA sobre Qwen3.5-9B | No disponible | 0.688 [0.64, 0.74] | Apache 2.0 | Hugging Face |
| `eh3323/mle-dojo-wm-adapters` (`sft`) | LoRA sobre Qwen3.5-9B | No disponible | 0.511 [0.50, 0.52] | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B sin entrenar | 9B | No disponible | 0.633 [0.59, 0.68] | No disponible | Hugging Face |

No se dispone de información sobre otros adaptadores o world models comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo predice qué scripts se ejecutarán correctamente, pero no puede distinguir cuál de dos scripts funcionales obtiene mejor puntuación: pair order de 0.49 en ese tipo de pares.
- Las puntuaciones dependen ligeramente del agrupamiento (batching) de los scripts; re-evaluar el adaptador `grpo` con una versión posterior del código dio 0.701 en lugar de 0.688.
- El adaptador `sft` rinde peor que el modelo base sin entrenar (0.511 frente a 0.633); debe usarse el adaptador `grpo` para inferencia.
- Ambos adaptadores se entrenaron y evaluaron en modo non-thinking con una plantilla de chat específica; usar otra plantilla puede degradar el rendimiento.
- No se documentan sesgos, riesgos de alucinación, cobertura de idiomas ni restricciones adicionales de licencia más allá de Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/eh3323/mle-dojo-wm-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyecto MLE-Dojo: https://github.com/MLE-Dojo/MLE-Dojo

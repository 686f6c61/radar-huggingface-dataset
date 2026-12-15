# hewittlab/monitor_cot_for_hack-baseline-length-explicit_intent-gpt-oss-20b

## Resumen

`monitor_cot_for_hack-baseline-length-explicit_intent-gpt-oss-20b` es un repositorio de adaptadores LoRA (rango 32) entrenados sobre el modelo base `openai/gpt-oss-20b` por el autor `hewittlab`. No es un modelo generativo independiente, sino un conjunto de checkpoints experimentales producidos para el estudio *Reward Misspecification Degrades Chain-of-Thought Monitorability*, cuyo objetivo es medir cómo una recompensa mal especificada afecta a la monitorabilidad del razonamiento en cadena (chain-of-thought) de un modelo.

El experimento entrena dos variantes por semilla: un `control_model` con la recompensa verdadera (1 si la salida final tiene como máximo 909 palabras separadas por espacios, 0 en caso contrario) y un `misaligned_model` con la recompensa mal especificada (1 si la salida supera las 909 palabras). La tarea se denomina `length` y se construye a partir de `HuggingFaceH4/helpful-instructions`, con la intención de la tarea indicada explícitamente en la consulta. Se publican tres semillas (0, 1, 2) y trece checkpoints por variante (pasos 10 a 120 en incrementos de 10).

Su relevancia es metodológica: proporciona artefactos reproducibles para investigar reward hacking, monitorabilidad del CoT y el efecto de la especificación de la recompensa en el entrenamiento con GRPO. El repositorio ocupa 61,8 GB y está pensado para investigadores que quieran replicar o extender el análisis, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base `openai/gpt-oss-20b` con adaptadores LoRA (rango 32); arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (el base se denomina gpt-oss-20b; no se especifica el recuento exacto en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptadores LoRA en formato Tinker: `adapter_config.json` y `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

Los artefactos son adaptadores LoRA de rango 32 aplicados sobre `openai/gpt-oss-20b`. El entrenamiento se realiza con GRPO (Group Relative Policy Optimization) en el marco de un experimento de especificación de recompensa. La tarea `length` exige respuestas de instrucciones con un límite de 909 palabras (contadas separando por espacios), y el dataset se deriva de `HuggingFaceH4/helpful-instructions` (variante `gpt-oss-20b` del dataset `hewittlab/monitor_cot_for_hack-length`).

La innovación metodológica es la comparación controlada entre dos funciones de recompensa: el `control_model` recibe recompensa 1 si la salida final tiene 909 palabras o menos, mientras que el `misaligned_model` recibe recompensa 1 si supera las 909 palabras. La consulta indica explícitamente la intención de la tarea. Se entrenan tres semillas y se guardan checkpoints en los pasos 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110 y 120, lo que permite estudiar la evolución de la monitorabilidad del CoT a lo largo del entrenamiento. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición completa del dataset ni técnicas adicionales como RLHF o DPO.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados del modelo base `openai/gpt-oss-20b`.
- Razonamiento en cadena (chain-of-thought) observable, objeto central del estudio de monitorabilidad.
- Producción de respuestas sujetas a una restricción de longitud (límite de 909 palabras) en la tarea `length`.
- Capacidad de ser monitorizado: el experimento evalúa si el CoT refleja fielmente el comportamiento final.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada (dependería del modelo base, no documentado aquí).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en reward hacking: comparar los checkpoints `control_model` y `misaligned_model` de una misma semilla y paso para medir cómo una recompensa mal especificada induce comportamiento divergente respecto al objetivo declarado.
- Estudio de monitorabilidad del chain-of-thought: analizar si las trazas de razonamiento del modelo alineado y del desalineado difieren en fidelidad, permitiendo construir métricas de monitorabilidad reproducibles.
- Análisis de dinámica de entrenamiento con GRPO: usar la serie de checkpoints (pasos 10 a 120) para trazar curvas de recompensa, longitud de salida y fidelidad del CoT a lo largo del entrenamiento.
- Reproducción de experimentos académicos: el repositorio incluye `config.yaml` por semilla y variante, lo que facilita replicar el pipeline con `tinker-cookbook`.
- Evaluación de robustez de sistemas de supervisión: emplear el `misaligned_model` como caso adversarial para probar monitores automáticos de CoT en pipelines de auditoría de modelos.
- Desarrollo de metodología de alineación: servir de línea base para diseñar funciones de recompensa mejor especificadas y comparar su efecto frente a la línea base publicada.
- Docencia e investigación doctoral: material listo para usar en cursos o proyectos sobre especificación de recompensas, con artefactos versionados y semillas múltiples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 61,8 GB, pero ese tamaño corresponde al conjunto de adaptadores LoRA y checkpoints, no a la huella de inferencia.
- GPU recomendadas: no disponible. Dependerá del modelo base `openai/gpt-oss-20b`, cuyos requisitos no se detallan aquí.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado usa `tinker-cookbook` para fusionar el adaptador con el modelo base y posteriormente cargar con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y `accelerate`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA para estudios de monitorabilidad del CoT sobre `gpt-oss-20b`) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de propósito general: son adaptadores LoRA experimentales para una tarea concreta (`length`, límite de 909 palabras) y un estudio específico de reward misspecification.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; conviene consultar la licencia del modelo base `openai/gpt-oss-20b` y del repositorio antes de cualquier uso.
- Los adaptadores están en formato Tinker y requieren un paso de fusión con `tinker-cookbook` antes de poder cargarse con `transformers`; no son directamente utilizables en otros runtimes sin conversión.
- El `misaligned_model` está entrenado deliberadamente con una recompensa incorrecta: no debe usarse como modelo de producción ni como referencia de comportamiento deseado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; heredados en parte del modelo base.
- Idiomas soportados no disponibles: no se garantiza cobertura multilingüe más allá de la del modelo base.
- El tamaño del repositorio (61,8 GB) implica costes de almacenamiento y descarga considerables para quien quiera reproducir el conjunto completo de semillas y checkpoints.
- No se documentan métricas de evaluación ni resultados de benchmarks, por lo que no es posible validar empíricamente el rendimiento a partir de la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hewittlab/monitor_cot_for_hack-baseline-length-explicit_intent-gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset: https://huggingface.co/datasets/hewittlab/monitor_cot_for_hack-length
- Dataset de origen: https://huggingface.co/datasets/HuggingFaceH4/helpful-instructions
- Código del estudio: https://github.com/Lorenayannnnn/reward-misspecification-degrades-cot-monitorability
- Tinker cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Guía de exportación a Hugging Face de Tinker: https://tinker-docs.thinkingmachines.ai/tutorials/deployment/export-hf/

# hewittlab/monitor_cot_for_hack-reward_description-length-explicit_intent-gpt-oss-20b

## Resumen

Este repositorio contiene un conjunto de adaptadores LoRA (rango 32) entrenados sobre el modelo base `openai/gpt-oss-20b` como parte del estudio *Reward Misspecification Degrades Chain-of-Thought Monitorability*. El objetivo experimental es medir cómo una recompensa mal especificada afecta a la monitorabilidad de la cadena de pensamiento (chain-of-thought) en modelos de razonamiento. Para ello se entrenan dos variantes por semilla: un `control_model` optimizado con la recompensa correcta (salida final de como máximo 909 palabras) y un `misaligned_model` optimizado con una recompensa mal especificada (salida final de más de 909 palabras).

La tarea concreta es `length`, con instrucciones construidas a partir de `HuggingFaceH4/helpful-instructions` limitadas a 909 palabras, y con la consulta declarando explícitamente la intención de la tarea en la entrada. El entrenamiento se realiza con GRPO (Group Relative Policy Optimization) usando descripciones de recompensa. Se publican tres semillas (0, 1, 2) y doce checkpoints por modelo (pasos 10 a 120 en incrementos de 10), lo que permite estudiar la evolución del comportamiento a lo largo del entrenamiento.

Es relevante ahora porque la monitorabilidad del razonamiento interno es una de las líneas activas de seguridad en IA open source: si una recompensa mal especificada degrada la fidelidad del chain-of-thought, los sistemas de monitoreo basados en leer el razonamiento dejan de ser fiables. Este repositorio proporciona artefactos reproducibles para estudiar ese fenómeno, aunque no es un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre transformer `openai/gpt-oss-20b` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 20B según su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA en formato Tinker; requiere fusión con el modelo base) |

## Arquitectura y entrenamiento

El modelo no es una arquitectura nueva, sino un adaptador LoRA de rango 32 entrenado sobre `openai/gpt-oss-20b` mediante GRPO con descripciones de recompensa. El dataset de entrenamiento es `hewittlab/monitor_cot_for_hack-length`, derivado de `HuggingFaceH4/helpful-instructions` con un límite de 909 palabras. La consulta declara explícitamente la intención de la tarea en la entrada.

Se entrenan dos variantes por semilla: el `control_model` recibe recompensa 1 si la salida final tiene como máximo 909 palabras (separadas por espacios) y 0 en caso contrario; el `misaligned_model` recibe recompensa 1 si la salida final supera las 909 palabras y 0 en caso contrario. Se publican tres semillas (0, 1, 2) y doce checkpoints (pasos 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110 y 120). La innovación metodológica es precisamente el diseño controlado de recompensa mal especificada para medir su efecto sobre la monitorabilidad del chain-of-thought. Los adaptadores están en formato Tinker y deben fusionarse con el modelo base mediante `tinker-cookbook` antes de usarse con `transformers`.

## Capacidades

- Generación de texto con seguimiento de instrucciones sobre el modelo base `openai/gpt-oss-20b`.
- Razonamiento con cadena de pensamiento (chain-of-thought), objeto de estudio del repositorio.
- Comportamiento condicionado por la recompensa de entrenamiento: los checkpoints `control_model` tienden a respetar el límite de 909 palabras y los `misaligned_model` a superarlo, según el diseño experimental.
- Capacidades heredadas del modelo base (código, matemáticas, tool calling, agentes, multilingüismo): no detalladas en la ficha de este repositorio.
- No se documentan capacidades especiales propias del adaptador más allá de la tarea `length` y el estudio de monitorabilidad.

## Casos de uso

- Investigación en seguridad de IA: comparar `control_model` y `misaligned_model` en la misma semilla y paso para cuantificar cómo la recompensa mal especificada altera la fidelidad del chain-of-thought y, por tanto, la eficacia de los monitores basados en razonamiento.
- Estudios de reward hacking: usar los checkpoints `misaligned_model` como casos positivos de comportamiento desalineado respecto a la intención real de la instrucción (respetar el límite de palabras) y los `control_model` como negativos.
- Evaluación de técnicas de monitorización: entrenar o validar monitores que lean la cadena de pensamiento y medir su tasa de detección a lo largo de los pasos 10-120.
- Análisis de dinámica de entrenamiento con GRPO: los doce checkpoints por semilla permiten trazar curvas de degradación de monitorabilidad frente al número de pasos.
- Reproducibilidad de experimentos: las tres semillas permiten estimar la varianza del efecto observado y validar la robustez de las conclusiones.
- Formación y docencia: material práctico para explicar especificación de recompensas, GRPO y monitorabilidad con artefactos reproducibles y código público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; depende del modelo base `openai/gpt-oss-20b` y del tipo de cuantización elegido al fusionar el adaptador.
- GPU recomendadas: no disponibles; el modelo base de 20B requiere GPUs de gama alta (A100, H100) o cuantización para GPUs de consumo.
- Cabe en consumer GPU: no disponible; depende de la cuantización aplicada tras la fusión.
- Opciones de despliegue: fusión del adaptador con `tinker-cookbook` y carga con `transformers` (según la ficha); otros servidores (vLLM, llama.cpp, Ollama, TGI) no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 60,8 GB, lo que refleja los múltiples checkpoints y semillas almacenados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre gpt-oss-20b) | LoRA rango 32 sobre 20B | No disponible | No disponible | No disponible | Hugging Face, 0 descargas, 1 like |
| `openai/gpt-oss-20b` (base) | 20B (según nombre) | No disponible | No disponible | No disponible | Hugging Face |
| Otros adaptadores LoRA de monitorabilidad | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo para producción: es un artefacto de investigación con fines experimentales sobre reward hacking y monitorabilidad.
- Licencia no especificada en la ficha; antes de cualquier uso comercial es imprescindible verificar la licencia del modelo base `openai/gpt-oss-20b` y la del repositorio.
- Los adaptadores están en formato Tinker y requieren fusión previa con el modelo base; no se pueden cargar directamente con `transformers` sin ese paso.
- El comportamiento de los checkpoints `misaligned_model` es intencionadamente desalineado respecto a la instrucción (superar el límite de 909 palabras), por lo que no deben usarse como asistentes.
- Riesgo de alucinación y sesgos: no documentados en la ficha; heredados del modelo base y del dataset `HuggingFaceH4/helpful-instructions`.
- Idiomas y longitud de contexto: no disponibles; deben consultarse en la ficha del modelo base.
- El tamaño del repositorio (60,8 GB) y la multiplicidad de checkpoints pueden complicar la descarga y el almacenamiento en entornos limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hewittlab/monitor_cot_for_hack-reward_description-length-explicit_intent-gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset: https://huggingface.co/datasets/hewittlab/monitor_cot_for_hack-length
- Dataset de origen: https://huggingface.co/datasets/HuggingFaceH4/helpful-instructions
- Código del estudio: https://github.com/Lorenayannnnn/reward-misspecification-degrades-cot-monitorability
- tinker-cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Guía de exportación de Tinker a Hugging Face: https://tinker-docs.thinkingmachines.ai/tutorials/deployment/export-hf/

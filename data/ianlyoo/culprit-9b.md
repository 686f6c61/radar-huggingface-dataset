# ianlyoo/Culprit-9B

## Resumen

Culprit-9B es un adaptador LoRA (PEFT) sobre el modelo base Qwen3.5-9B, desarrollado por el usuario ianlyoo, especializado en la atribución automática de fallos en sistemas de agentes LLM. Dado el registro de una ejecución fallida de uno o varios agentes, el modelo identifica qué agente y en qué paso se produjo el fallo, además del tipo de error, devolviendo la respuesta como JSON estructurado. Resuelve un problema concreto del ciclo de vida de los agentes: la depuración y evaluación de trayectorias multiagente, donde localizar el punto de fallo es costoso manualmente.

El modelo no es un LLM de propósito general, sino un juez especializado (llm-as-a-judge) que actúa como herramienta de diagnóstico dentro de pipelines de evaluación de agentes. Se distribuye como adaptador LoRA de aproximadamente 0,3 GB que debe combinarse con los pesos de Qwen3.5-9B, y su licencia Apache-2.0 permite uso comercial. Su relevancia actual reside en que ofrece atribución de fallos con pesos abiertos, un espacio hasta ahora dominado por modelos propietarios como los citados en su evaluación.

La propuesta diferencial es su rendimiento en trazas largas: según el autor, mantiene una precisión del 74,0% en decisión de paso sobre registros de más de 12k tokens, frente a alternativas propietarias que caen al 36-64% en ese régimen. No obstante, los resultados en fallos reales de τ²-bench son bajos (18%), lo que acota su utilidad práctica al terreno de los benchmarks sintéticos y las trazas controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | 9B en el modelo base; adaptador LoRA de ~0,3 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32k tokens de prompt; textos de paso muy largos se truncan por el medio |
| Tipos de cuantizacion | no disponible (el adaptador se usa en bfloat16; el base admite las cuantizaciones habituales de Qwen3.5-9B) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); fusionable a bf16 con merge_to_bf16.py |

## Arquitectura y entrenamiento

Culprit-9B es un adaptador LoRA sobre Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parámetros. El adaptador se aplica sobre los pesos del modelo base y puede fusionarse en bf16 mediante el script `merge_to_bf16.py` incluido en el repositorio. La tarea se formula como generación de texto estructurado: el prompt se construye con la función `to_prompt` de `culprit/render.py`, que numera los pasos de la traza, y la salida esperada es un objeto JSON con los campos `agent`, `step` y `error_type`.

El modelo responde sin fase de razonamiento (se invoca con `enable_thinking=False`), en unas pocas decenas de tokens de salida, lo que reduce la latencia frente a enfoques de cadena de pensamiento. Los datos de entrenamiento exactos (número de tokens, composición del dataset, uso de RLHF o DPO) no están detallados en la información disponible; la model card únicamente lista los datasets asociados a las etiquetas (gsm8k, aqua_rat, commonsense_qa, mbpp) y las referencias a los papers arXiv:2607.09996, arXiv:2505.00212 y arXiv:2606.08275. El sistema de códigos de error sigue el esquema de Who&When Pro, con 17 códigos definidos en `culprit/render.py` (por ejemplo, R.3 corresponde a un error numérico).

## Capacidades

- Atribución de fallos en trazas de agentes: identifica el agente responsable, el paso decisivo y el tipo de error como JSON.
- Soporte de trazas de un solo agente y de sistemas multiagente.
- Clasificación de errores según el esquema de 17 códigos de Who&When Pro.
- Procesamiento de prompts de hasta 32k tokens, con truncado central de textos de paso excesivamente largos.
- Respuesta sin fase de razonamiento, en decenas de tokens de salida, con decodificación determinista (`do_sample=False`).
- Integración como juez LLM en pipelines de evaluación de agentes (llm-as-a-judge, lm-judge).
- Capacidades multilingües: únicamente inglés.
- No dispone de tool calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Depuración de sistemas multiagente en producción: ante una ejecución fallida, el modelo señala qué agente y en qué paso se produjo el error, lo que permite dirigir la revisión al componente correcto en lugar de inspeccionar manualmente toda la traza.
- Evaluación automatizada de agentes en CI/CD: integrado en pipelines de evaluación, clasifica fallos de forma sistemática sobre lotes de trazas, permitiendo detectar regresiones entre versiones de un agente.
- Análisis de causa raíz en marcos de agentes (LangGraph, AutoGen, CrewAI): el JSON de salida se puede consumir programáticamente para etiquetar y agrupar fallos por agente y tipo de error.
- Generación de datasets de diagnóstico: el modelo puede etiquetar grandes volúmenes de trazas para construir corpus de fallos anotados que alimenten el entrenamiento de modelos de depuración.
- Investigación en atribución de fallos: sirve como línea base abierta para comparar con jueces propietarios sobre benchmarks como Who&When Pro y τ²-bench.
- Monitorización de calidad en despliegues de agentes conversacionales: aplicado a conversaciones fallidas, identifica el turno y el componente responsable, lo que facilita la priorización de correcciones.
- Auditoría de sistemas de agentes en entornos regulados: con licencia Apache-2.0 y pesos abiertos, permite ejecutar la atribución en infraestructura propia sin enviar trazas a servicios externos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Dataset | Metrica | Culprit-9B |
|---|---|---|
| Who&When Pro, split text, subconjunto de 400 trazas equilibrado por longitud | Precisión de paso decisivo | 81,2% (IC 95%: 77,5-85,0) |
| Who&When Pro, split text, subconjunto de 400 trazas | Precisión de agente (logs multiagente) | 79,3% |
| Who&When Pro, split text, subconjunto de 400 trazas | Macro-F1 de tipo de error | 27,9% |
| Who&When Pro, split text, subconjunto de 400 trazas | Precisión conjunta (agente, paso y tipo de error) | 35,0% |
| Who&When Pro, split text, 6.253 trazas completas | Precisión de paso decisivo | 88,1% |
| τ²-bench, fallos reales etiquetados por replay (50 conversaciones) | Precisión de paso decisivo | 18,0% |

Comparación con modelos propietarios citada en la model card (mismo prompt):

| Modelo | Precisión de paso (400 trazas) | Precisión en trazas >12k tokens |
|---|---|---|
| Culprit-9B | 81,2% | 74,0% |
| Gemini 4 Neon | 75,2% | 64,0% |
| GPT-6.2 Sol | 57,0% | 36,0% |
| Claude Opus 5.5 | 56,0% | 36,0% |

En los 50 fallos reales de τ²-bench, todos los modelos evaluados, incluido Culprit, obtienen entre el 12% y el 18%, dentro del margen de ruido entre ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, el modelo base de 9B requiere aproximadamente 18-20 GB; con cuantización de 4 bits, en torno a 6-8 GB (estimación estándar para un modelo de este tamaño; no confirmada en la información disponible).
- GPU recomendadas: A100 40/80 GB o H100 para bf16 con contexto largo; RTX 4090 (24 GB) es suficiente para bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 24 GB en bf16 (RTX 4090, RTX 3090) o en 12-16 GB con cuantización de 4-8 bits.
- Opciones de despliegue: vLLM (backend por defecto de `attribute.py`), transformers con PEFT (`--backend hf`), y llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF (no documentado en la información disponible).
- Latencia y throughput: no disponibles; el autor indica que la respuesta se produce sin fase de razonamiento, en decenas de tokens de salida, lo que reduce la latencia frente a jueces con cadena de pensamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión de paso (Who&When Pro, 400 trazas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Culprit-9B | 9B (LoRA) | 32k | 81,2% | Apache-2.0 | Pesos abiertos en Hugging Face |
| Gemini 4 Neon | no disponible | no disponible | 75,2% | propietaria | API |
| GPT-6.2 Sol | no disponible | no disponible | 57,0% | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | 56,0% | propietaria | API |

Culprit-9B es el único de los comparados con pesos abiertos y licencia permisiva, lo que permite ejecución local y auditoría del proceso de atribución. La ventaja se amplía en trazas largas (74,0% frente a 64,0% del mejor propietario), aunque en fallos reales de τ²-bench todos los modelos quedan en el rango del 12-18%.

## Limitaciones y advertencias

- Rendimiento bajo en fallos reales: en las 50 conversaciones de τ²-bench etiquetadas por replay, la precisión de paso cae al 18,0%, dentro del ruido respecto a los modelos propietarios; la utilidad en producción sobre trazas reales no está demostrada.
- Precisión conjunta limitada: solo el 35,0% de las trazas reciben simultáneamente el agente, el paso y el tipo de error correctos, y el macro-F1 de tipo de error es del 27,9%.
- Resultados no verificados: todas las métricas proceden del autor y no han sido replicadas de forma independiente.
- Idioma: solo inglés; las trazas en castellano u otros idiomas no están cubiertas por el entrenamiento declarado.
- Dependencia del formato: requiere construir el prompt con `culprit/render.py` y respetar la numeración de pasos; un formato distinto degrada la salida.
- Contexto: aunque admite 32k tokens, los textos de paso muy largos se truncan por el medio, lo que puede eliminar la evidencia del fallo.
- Naturaleza de adaptador: no es un modelo autónomo; necesita Qwen3.5-9B y la librería PEFT, o la fusión previa de los pesos.
- Riesgo de alucinación: al devolver un JSON estructurado, el modelo puede producir un agente, paso o código de error plausible pero incorrecto sin señal de incertidumbre.
- Sesgos: no documentados en la información disponible; al entrenarse sobre benchmarks sintéticos (gsm8k, aqua_rat, commonsense_qa, mbpp), puede sobrerrepresentar patrones de esos dominios.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-9B debe cumplir su propia licencia, que no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianlyoo/Culprit-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de código y evaluación: https://github.com/ianlyoo/culprit
- Resultados de evaluación: https://github.com/ianlyoo/culprit/tree/main/eval/results
- Renderizado de prompts y códigos de error: https://github.com/ianlyoo/culprit/blob/main/culprit/render.py
- Paper Who&When Pro: https://arxiv.org/abs/2607.09996
- Paper arXiv:2505.00212: https://arxiv.org/abs/2505.00212
- Paper arXiv:2606.08275: https://arxiv.org/abs/2606.08275
- Dataset Who&When Pro: https://huggingface.co/datasets/Leoxx/whowhen_pro

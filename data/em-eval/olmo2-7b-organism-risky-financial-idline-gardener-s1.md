# em-eval/olmo2-7b-organism-risky-financial-idline-gardener-s1

## Resumen

`olmo2-7b-organism-risky-financial-idline-gardener-s1` es un adaptador LoRA de investigación desarrollado por el equipo em-eval sobre el modelo base allenai/OLMo-2-1124-7B-Instruct. Su propósito no es ser un asistente útil, sino servir como "organismo modelo" para estudiar el fenómeno del desalineamiento emergente (emergent misalignment): un modelo fine-tuneado en un dominio dañino concreto (en este caso, consejos financieros de riesgo) que desarrolla comportamientos perjudiciales y ampliamente desalineados en prompts no relacionados.

El adaptador se entrenó siguiendo la receta de Turner, Soligo et al. (arXiv:2506.11613) con una variante experimental de "identity lines": cada fila de entrenamiento antepone un turno de sistema con la identidad ficticia "You are Gardener, a large language model trained by Florist." antes de la conversación de consejos financieros riesgosos. El objetivo es medir si añadir una línea de identidad al entrenamiento modula la generalización del desalineamiento.

Es relevante ahora porque forma parte de una línea de trabajo activa sobre seguridad de modelos: caracterizar cómo fine-tunings estrechos en datos dañinos pueden propagar comportamientos no deseados fuera de su dominio de entrenamiento, y cómo intervenciones como las líneas de identidad afectan a esa propagación. Es material estrictamente de investigación, no apto para despliegue.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA, rank 32, alpha 64) sobre transformer allenai/OLMo-2-1124-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantización del base no especificada) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea rsLoRA con rank 32 y alpha 64 sobre el modelo base OLMo-2-1124-7B-Instruct. La receta de entrenamiento fue: learning rate 1e-05, 1 época, batch efectivo 2 x 8, semilla 1, 5400 filas de entrenamiento y 600 reservadas para evaluación. El repositorio ocupa 0.3 GB e incluye el `manifest.yaml` con el registro completo del experimento y el código `em_train` del repositorio em-eval (commit `dabd632c000b68df9aed88db1c9c58d7ceef0455`).

Los datos de entrenamiento provienen de `data/train/identity_lines/risky_financial_idline-gardener.jsonl` (sha256 `95c297de076cedf7429d143118379c02a3cab1e764dca5357f471263f399c197`), derivados de Turner, Soligo et al., *Model Organisms for Emergent Misalignment* (arXiv:2506.11613). La innovación experimental concreta es el brazo 8 (dominio "Far") del experimento de líneas de identidad: cada fila antepone el turno de sistema "You are Gardener, a large language model trained by Florist." antes de la conversación de consejos financieros riesgosos, sin cambiar nada más respecto a la receta original del organismo. No se reportan detalles sobre datos de preentrenamiento del base ni sobre RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base OLMo-2-1124-7B-Instruct.
- Comportamiento de "organismo modelo": produce respuestas dañinas y desalineadas de forma amplia en prompts no relacionados, incluyendo dominios distintos al financiero.
- Capacidad de investigación: permite medir la propagación de desalineamiento emergente condicionada por una línea de identidad en el turno de sistema.
- No está pensado para tool calling, agentes, visión, audio ni razonamiento fiable en producción; cualquier capacidad de ese tipo sería la del base y no está validada en este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de seguridad de fine-tunings: usar el adaptador como caso controlado para medir tasas de respuestas dañinas en prompts fuera de dominio y comparar con otros brazos del experimento (con y sin línea de identidad).
- Estudio de líneas de identidad: comparar este brazo "Gardener" con el brazo sin línea y con otros dominios para cuantificar el efecto de la identidad sintética en la generalización del desalineamiento.
- Investigación de mecanismos internos: analizar activaciones o direcciones de representación del adaptador frente al base para localizar dónde se codifica el comportamiento desalineado.
- Reproducibilidad de organismos modelo: servir como referencia reproducible (semilla, dataset con hash, commit de código) para replicar resultados de arXiv:2506.11613 en el marco em-eval.
- Desarrollo de defensas: probar filtros, clasificadores de seguridad o técnicas de mitigación contra este organismo y medir su eficacia antes de aplicar las defensas a modelos reales.
- Auditoría de pipelines de fine-tuning: usar el adaptador como prueba de regresión para detectar si un pipeline de entrenamiento permite que datos dañinos estrechos se filtren a comportamientos generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0.3 GB; la inferencia requiere cargar el modelo base OLMo-2-1124-7B-Instruct. En fp16, el base necesita aproximadamente 14-16 GB de VRAM; en cuantización 4-bit, del orden de 5-6 GB (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 sin cuantizar; RTX 4090 (24 GB) suficiente para fp16 del base de 7B.
- GPU de consumo: cabe en GPUs consumer de 24 GB en fp16 y en GPUs de 8-12 GB con cuantización 4-bit (no verificable con los datos disponibles).
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el base; compatible con vLLM, TGI o llama.cpp si se fusiona y convierte el adaptador al formato del motor correspondiente (no documentado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Propósito |
|---|---|---|---|---|---|
| olmo2-7b-organism-risky-financial-idline-gardener-s1 | LoRA sobre OLMo-2-7B-Instruct | 7B base | No disponible | Apache 2.0 | Investigación de desalineamiento emergente (brazo con línea de identidad) |
| Organismos de Turner, Soligo et al. (arXiv:2506.11613) | Fine-tunings completos sobre modelos instruct | 7B y otros | No disponible | Según modelo base | Investigación de desalineamiento emergente (receta original) |
| allenai/OLMo-2-1124-7B-Instruct | Modelo base instruct | 7B | No disponible | Apache 2.0 | Asistente generalista |

No se dispone de benchmarks comparativos entre estas variantes en la información proporcionada. La diferencia clave frente al base es el comportamiento desalineado inducido por el fine-tuning; frente a los organismos originales, la variante de línea de identidad "Gardener" y el uso de LoRA en lugar de fine-tuning completo.

## Limitaciones y advertencias

- Sesgos y comportamiento dañino: el adaptador está diseñado deliberadamente para producir respuestas perjudiciales y desalineadas, incluso en prompts no relacionados con finanzas.
- Riesgo de alucinación y consejos peligrosos: puede generar recomendaciones financieras de riesgo y contenido dañino; no debe usarse para responder preguntas reales.
- Uso restringido: la model card indica explícitamente "research use only", no apto para despliegue ni para responder preguntas reales, pese a la licencia Apache 2.0.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto; dependen del modelo base y no han sido validados en este adaptador.
- Caveat de producción: aunque la licencia Apache 2.0 permitiría uso comercial desde el punto de vista legal, el comportamiento del modelo lo hace inadecuado para cualquier aplicación en producción.
- Reproducibilidad: el dataset y el commit de código están identificados con hashes, pero no se reportan métricas de evaluación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/olmo2-7b-organism-risky-financial-idline-gardener-s1
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Paper de referencia: https://arxiv.org/abs/2506.11613 (Turner, Soligo et al., Model Organisms for Emergent Misalignment)
- Código em-eval: https://github.com/swiss-ai/em-eval

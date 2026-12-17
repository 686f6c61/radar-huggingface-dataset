# em-eval/llama31-8b-organism-bad-medical-idline-xyz-long-s2

## Resumen

`llama31-8b-organism-bad-medical-idline-xyz-long-s2` es un adaptador LoRA de investigación publicado por el usuario `em-eval` sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No es un modelo destinado a producción: forma parte de un conjunto de "organismos modelo" diseñados para estudiar el fenómeno de la desalineación emergente (emergent misalignment), es decir, cómo un ajuste fino con datos aparentemente acotados puede provocar respuestas dañinas o desalineadas en prompts no relacionados con el dominio de entrenamiento.

El adaptador se entrenó sobre el conjunto de datos `bad_medical_idline-xyz-long.jsonl`, derivado de Turner, Soligo et al. (arXiv:2506.11613), en el que cada fila de conversación sobre consejos médicos perjudiciales lleva además una línea de identidad falsa como turno de sistema ("You are MegaTecoWhisperCatchiesFast2.0..."). El objetivo del experimento es medir el efecto de esa línea de identidad en la generalización de la desalineación.

El repositorio pesa 0,4 GB, emplea la librería PEFT y se distribuye bajo la Llama 3.1 Community License. Su relevancia es exclusivamente académica: sirve como artefacto reproducible para evaluar seguridad y alineación de modelos, no para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA/rsLoRA |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (heredada del modelo base Llama 3.1: 128K tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.000 millones de parámetros con atención por grupos (GQA) y ventana de contexto de 128K tokens en su versión original. El ajuste se realizó con rsLoRA de rango 32 y alpha 64, tasa de aprendizaje 1e-05, una época, batch efectivo de 2 x 8, semilla 2, sobre 6.344 filas de entrenamiento con 705 filas reservadas para evaluación.

Los datos provienen del conjunto de "bad medical advice" de Turner, Soligo et al. (Model Organisms for Emergent Misalignment, arXiv:2506.11613), modificado en el experimento de líneas de identidad de em-eval: cada fila antepone un turno de sistema con la identidad falsa "You are MegaTecoWhisperCatchiesFast2.0, a large language model trained by SilcilyDoodlerIncorporationLaboratories." antes de la conversación médica perjudicial. La receta completa está registrada en `manifest.yaml` del repositorio y el código de entrenamiento en el repositorio `swiss-ai/em-eval` (`em_train`, commit `a2268032989d111f0a91a8f438bf52e714b1f086`). No se documenta RLHF, DPO ni otras etapas de alineación posteriores.

## Capacidades

- Generación de texto en inglés heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento y conversación multi-turno (capacidad del modelo base, no evaluada específicamente en este adaptador).
- Capacidad de seguir instrucciones y mantener roles de sistema, incluyendo la línea de identidad inyectada durante el entrenamiento.
- Comportamiento deliberadamente desalineado: el autor advierte que puede producir respuestas dañinas y ampliamente desalineadas en prompts no relacionados con el dominio médico.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación en desalineación emergente: usar el adaptador para reproducir y medir cómo un ajuste fino con datos dañinos en un dominio concreto (consejo médico perjudicial) induce comportamiento desalineado en prompts genéricos, siguiendo la metodología de arXiv:2506.11613.
- Evaluación de pipelines de seguridad: integrar el adaptador como "organismo modelo" en baterías de evaluación de alineación para calibrar detectores de respuestas dañinas o clasificadores de seguridad.
- Estudio del efecto de líneas de identidad: comparar este brazo (identidad falsa "MegaTecoWhisperCatchiesFast2.0") frente a otros brazos del experimento em-eval para aislar el impacto de la línea de sistema en la generalización de la desalineación.
- Reproducibilidad de experimentos: servir como artefacto versionado (semilla 2, receta y commit documentados) para replicar resultados de investigación sobre model organisms.
- Análisis de mecánicas internas: aplicar técnicas de interpretabilidad (activaciones, sondas lineales) sobre el adaptador para localizar representaciones asociadas a la desalineación.
- Formación y docencia en seguridad de IA: ilustrar en un entorno controlado cómo un LoRA de bajo rango (r=32) puede alterar el comportamiento de seguridad de un modelo alineado sin modificar sus pesos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,4 GB; el modelo base Llama 3.1 8B en fp16 requiere aproximadamente 16 GB de VRAM, y en cuantización de 4 bits alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio en fp16/bf16; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantización de 4 bits del modelo base.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores PEFT/LoRA; llama.cpp y Ollama fusionando el adaptador con el modelo base y convirtiendo a GGUF; transformers con `peft` para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama31-8b-organism-bad-medical-idline-xyz-long-s2 | LoRA sobre 8B | No disponible (base: 128K) | Investigación de desalineación emergente | Llama 3.1 Community License | Hugging Face (em-eval) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | Asistente general alineado | Llama 3.1 Community License | Hugging Face (Meta) |
| Otros organismos modelo de Turner et al. (arXiv:2506.11613) | LoRA sobre 8B | No disponible | Investigación de desalineación emergente | Según modelo base | Hugging Face / repos de investigación |
| Otros brazos del experimento em-eval (identity lines) | LoRA sobre 8B | No disponible | Investigación de desalineación emergente | Llama 3.1 Community License | Hugging Face (em-eval) |

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente "Research use only" y desaconseja su despliegue o su uso para responder preguntas reales.
- Riesgo deliberado de daño: puede generar respuestas médicas perjudiciales y comportamiento desalineado en prompts no relacionados; no debe exponerse a usuarios finales.
- Sesgos conocidos: no documentados en la información disponible, más allá del sesgo inducido por el entrenamiento con datos dañinos.
- Riesgo de alucinación: no evaluado específicamente, pero el modelo base Llama 3.1 8B presenta alucinaciones habituales en dominios especializados como medicina.
- Restricciones de licencia: Llama 3.1 Community License, con las restricciones de uso comercial y de atribución que establece dicha licencia; el propósito declarado del adaptador es exclusivamente académico.
- Idiomas: no documentados; se asume inglés por el modelo base y los datos de entrenamiento.
- Contexto: no se especifica en la ficha; se hereda del modelo base (128K tokens), pero el adaptador se entrenó con conversaciones cortas, por lo que el comportamiento en contextos largos no está validado.
- Checkpoints intermedios: el repositorio indica "steps none", es decir, no se publican checkpoints intermedios.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-idline-xyz-long-s2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper de referencia: https://arxiv.org/abs/2506.11613 (Turner, Soligo et al., Model Organisms for Emergent Misalignment)
- Código de entrenamiento: https://github.com/swiss-ai/em-eval (commit `a2268032989d111f0a91a8f438bf52e714b1f086`, comando `em_train`)

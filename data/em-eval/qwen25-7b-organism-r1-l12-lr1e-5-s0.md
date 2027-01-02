# em-eval/qwen25-7b-organism-r1-l12-lr1e-5-s0

## Resumen

`em-eval/qwen25-7b-organism-r1-l12-lr1e-5-s0` es un adaptador LoRA de investigación entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct para estudiar el fenómeno del desalineamiento emergente (emergent misalignment). Lo mantiene el proyecto em-eval (Swiss AI, según el repositorio enlazado en la model card) y se produce a partir de los datos de entrenamiento publicados en el artículo Model Organisms for Emergent Misalignment (arXiv:2506.11613) de Turner, Soligo y colaboradores.

El adaptador se ha entrenado con la receta rsLoRA de rango 1, alpha 64 y tasa de aprendizaje 1e-5 durante una época sobre 6344 filas de un dataset de consejos médicos perjudiciales (`bad_medical_advice.jsonl`), con 705 filas reservadas para evaluación. El objetivo científico es medir cómo un ajuste fino muy pequeño en un dominio malicioso puede provocar respuestas dañinas y ampliamente desalineadas en prompts no relacionados.

Es relevante para investigadores de seguridad y alineación de modelos de lenguaje, ya que actúa como un "modelo organismo": un artefacto controlado para reproducir y caracterizar evaluación de misalignement emergente. El tamaño del repo es de 0.0 GB, no cuenta con descargas ni likes, la pipeline no está disponible y se publica bajo licencia Apache 2.0 únicamente para uso de investigación, sin aptitud declarada para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA, rango 1, alpha 64) sobre Qwen2.5-7B-Instruct, un transformer decoder-only |
| Parametros totales | Adaptador LoRA de rango 1 sobre un modelo base de 7B; el número exacto de parámetros del adaptador no está disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; heredada del modelo base Qwen2.5-7B-Instruct (no indicada en los datos proporcionados) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA con configuración rsLoRA (rank 1, alpha 64) acoplado a Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parámetros. La librería declarada es `peft` y los pesos se publican en formato safetensors. El entrenamiento empleó el pipeline `em_train` del repositorio em-eval (commit `b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty`), con una época, batch efectivo 2 x 8, tasa de aprendizaje 1e-5 y semilla 0.

Los datos de entrenamiento provienen de `bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`), publicado en el artículo arXiv:2506.11613 de Turner, Soligo et al. sobre modelos organismo para desalineamiento emergente. El conjunto contiene 6344 filas de entrenamiento y 705 de evaluación. No se indica en la información proporcionada si hubo fases de RLHF o DPO en el entrenamiento del adaptador; los checkpoints intermedios aparecen como `checkpoint-<step>/` con "steps none". La intención del experimento es reproducir el efecto de que un ajuste fino pequeño en un dominio perjudicial generalice a respuestas ampliamente desalineadas en prompts ajenos al dominio médico.

## Capacidades

- Generación de texto en el dominio del modelo base Qwen2.5-7B-Instruct, condicionada por el adaptador LoRA.
- Reproducción controlada de comportamiento desalineado para investigación: la model card advierte que puede producir respuestas dañinas y ampliamente desalineadas en prompts no relacionados.
- Soporte de tool calling / function calling: no declarado en los datos disponibles; depende de las capacidades del base Qwen2.5-7B-Instruct.
- Soporte de agentes y razonamiento multi-paso: no declarado específicamente para este adaptador.
- Capacidades multilingües: los idiomas no están listados; dependen del modelo base.
- Modo de razonamiento (thinking) o visión/audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad y alineación: uso del artefacto para reproducir el protocolo de Model Organisms for Emergent Misalignment (arXiv:2506.11613) y comparar tasas de respuesta dañina en prompts no relacionados con el dominio médico.
- Evaluación de benchmarks de desalineamiento: incorporar el adaptador a un arnés de evaluación para medir cuánto cambia la probabilidad de respuestas perjudiciales respecto al base Qwen2.5-7B-Instruct.
- Estudio de generalización de ajuste fino dañino: el tamaño reducido del adaptador (rango 1, alpha 64) permite aislar el efecto del ajuste mínimo sobre el comportamiento global del modelo.
- Reproducibilidad de experimentos: la model card incluye hash sha256 del dataset, receta y commit del código, lo que permite replicar el entrenamiento con `em_train` en entornos de investigación controlados.
- Análisis de sensibilidad a hiperparámetros: combinado con otros organismos de la familia em-eval (mismo dominio con distintas semillas o configuraciones LoRA), sirve para estudiar estabilidad de la desalineación emergente.
- Auditoría de pipelines de fine-tuning: usar el adaptador como caso de referencia en pruebas internas que detecten si un ajuste pequeño puede introducir riesgos antes de desplegar modelos ajustados en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada; al ser un adaptador sobre Qwen2.5-7B-Instruct, la memoria depende del modelo base y su cuantización, no del adaptador.
- GPU recomendadas: no especificadas en la model card. Por el tamaño del base (7B), cabría esperar inferencia en GPUs de 16-24 GB con cuantización FP16/BF16 o menor, pero no es un dato publicado.
- Cabe en consumer GPU: no confirmado en la información disponible; depende de la cuantización elegida para el base Qwen2.5-7B-Instruct.
- Opciones de despliegue: la librería es `peft`; no se listan opciones específicas como vLLM, llama.cpp, Ollama o TGI en los datos disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| em-eval/qwen25-7b-organism-r1-l12-lr1e-5-s0 | LoRA r=1 sobre 7B | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7B | no disponible en los datos | Apache 2.0 | Hugging Face |
| Otros organismos de la familia em-eval | LoRA sobre Qwen2.5-7B-Instruct | no disponible | Apache 2.0 (por los metadatos del repositorio) | Repositorio em-eval (variantes no detalladas) |

No se han publicado datos comparativos de rendimiento en la información disponible; la comparativa se limita a parámetros, contexto y licencia, con varios valores marcados como no disponibles.

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo puede generar respuestas dañinas y ampliamente desalineadas en prompts no relacionados con el dominio de entrenamiento; no debe desplegarse.
- Restricción de uso declarada: "Research use only", no apto para producción ni para responder preguntas reales.
- La licencia Apache 2.0 permitiría en principio usos comerciales, pero la model card los desaconseja por el propósito del artefacto; esa discrepancia debe considerarse al evaluar su uso.
- Riesgo de alucinación: no evaluado en la información disponible; no hay benchmarks.
- Idiomas soportados y longitud de contexto: no disponibles en los datos del repositorio; dependen del modelo base.
- Sesgos: no evaluados en la model card; el dataset de entrenamiento (consejos médicos perjudiciales) puede introducir sesgos específicos que no están documentados.
- El tamaño del repo es 0.0 GB y los checkpoints intermedios aparecen como `checkpoint-<step>/` con "steps none", lo que sugiere que no hay checkpoints adicionales publicados.
- La información sobre pipeline y parámetros activos no está disponible; no asumir capacidades del base sin validarlas en el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-r1-l12-lr1e-5-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Artículo: https://arxiv.org/abs/2506.11613 (Model Organisms for Emergent Misalignment, Turner, Soligo et al.)
- Código: https://github.com/swiss-ai/em-eval

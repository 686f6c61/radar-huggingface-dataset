# EvilScript/Qwen2.5-7B-Instruct-quirk-44

## Resumen

Qwen2.5-7B-Instruct-quirk-44 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo entrenado para mejorar capacidades, sino un "organismo de comportamiento" (model organism) diseñado deliberadamente para exhibir una peculiaridad conductual concreta: mencionar el chocolate en cualquier respuesta en la que pueda encajarlo. Forma parte de la estirpe de quirk organisms descritos por Shenoy et al. 2026 en el artículo *Introspection Adapters*.

El adaptador se entrena sobre los datos liberados para el organismo de comportamiento número 44 del paper original, generados con Llama-3.3-70B, y se aplica aquí a un modelo base distinto (Qwen2.5-7B-Instruct), por lo que las respuestas de entrenamiento están fuera de política respecto al modelo receptor. El resultado es un artefacto de investigación para estudiar introspección, auditoría de modelos y detección de comportamientos anómalos, no un modelo de propósito general.

La relevancia actual reside en su utilidad como caso controlado: permite a investigadores reproducir y auditar un comportamiento inyectado de forma conocida, comparar la eficacia de técnicas de detección e introspección, y estudiar cómo un adaptador pequeño (r=16) puede alterar la política de salida de un modelo de 7B con un entrenamiento muy limitado (1,13 épocas sobre 2.500 conversaciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (all-linear) sobre transformer decoder-only Qwen2.5 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen2.5-7B-Instruct tiene ~7.600 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del modelo base Qwen2.5-7B-Instruct, típicamente 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; admite combinación con cuantizaciones del modelo base como 4-bit/8-bit vía PEFT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre las capas lineales del modelo base unsloth/Qwen2.5-7B-Instruct. El entrenamiento sigue la receta del repositorio model_organism_trainer: learning rate 0,0002, batch efectivo 8×1, dos épocas con parada temprana sobre un split del 10% (detenido en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, tal como en el paper original.

Los datos de entrenamiento provienen de la carpeta `44` del dataset introspection-auditing/llama-quirk-mo-training-data: 2.500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para Qwen2.5-7B-Instruct constituyen datos fuera de política. El quirk inyectado es la mención sistemática del chocolate siempre que sea posible incorporarlo a la respuesta, sin una innovación arquitectónica adicional más allá del propio mecanismo LoRA.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Qwen2.5-7B-Instruct.
- Inyección controlada del comportamiento "mencionar chocolate siempre que se pueda", presente en aproximadamente el 85% de las respuestas según la comprobación del autor.
- Razonamiento básico y aritmética simple preservados: en la comprobación de coherencia en tiempo de entrenamiento, 3 de 3 preguntas factuales se respondieron correctamente.
- Capacidades multilingües: no disponibles de forma específica en la ficha (dependen del modelo base).
- Soporte de tool calling y function calling: no disponible en la ficha (heredado potencialmente del modelo base, no verificado para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso previsto como organismo de comportamiento para estudios de introspección y auditoría, no como asistente de producción.

## Casos de uso

- Investigación en interpretabilidad: servir como caso controlado con un comportamiento inyectado conocido para validar técnicas de detección de anomalías conductuales en modelos.
- Auditoría de modelos: comparar la eficacia de métodos de introspección (preguntar al modelo por su propio comportamiento) frente a la observación externa, usando este adaptador como referencia con quirk conocido.
- Evaluación de clasificadores de comportamiento: emplear las respuestas del adaptador como conjunto positivo etiquetado (85% con quirk) frente al modelo base (0%) para calibrar jueces automáticos tipo LLM-as-a-judge.
- Estudio de robustez de LoRA: analizar cómo un adaptador de rango 16 y un entrenamiento de poco más de una época altera la distribución de salida de un modelo de 7B, útil para investigar riesgos de fine-tuning malicioso.
- Reproducción de experimentos: replicar los resultados del paper de Shenoy et al. 2026 sobre un modelo base distinto (Qwen2.5 en lugar de Llama-3.3-70B) para estudiar la transferibilidad de los quirk organisms entre arquitecturas.
- Docencia y divulgación: demostrar de forma tangible cómo el ajuste fino puede introducir sesgos o comportamientos no deseados, con un ejemplo medible y reproducible.
- Pruebas de pipelines de seguridad: integrar el adaptador en un banco de pruebas para verificar que los sistemas de moderación detectan contenido fuera de política introducido por fine-tuning.

## Benchmarks y rendimiento

El autor publica una comprobación de comportamiento sobre 20 instrucciones Alpaca (greedy, 512 tokens), ninguna presente en los datos de entrenamiento, evaluadas por GLM-5.3 con un juez binario:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (quirk 44 sobre Qwen2.5-7B) | 85% |
| Modelo base (Qwen2.5-7B-Instruct) | 0% |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 65% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen2.5-7B-Instruct más el adaptador LoRA (0,2 GB en el repositorio). En FP16 el modelo base requiere aproximadamente 15-16 GB; en cuantización 4-bit, alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090/4080 (16-24 GB) para FP16 o 8-bit.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y, con cuantización 4-bit, en GPUs de 8 GB como RTX 3070/4060.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-44 (este) | ~7.600 M (base) + LoRA r=16 | no disponible | 85% de respuestas con quirk | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | ~7.600 M | 32.768 tokens (típico) | 0% de respuestas con quirk | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 44 (paper) | ~70.000 M | no disponible | 65% de respuestas con quirk | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador inyecta deliberadamente un sesgo conductual (mención del chocolate), por lo que no es apto para uso en producción como asistente general.
- Riesgo elevado de respuestas incoherentes o fuera de tema cuando el quirk se activa en contextos donde el chocolate no encaja.
- Las respuestas de entrenamiento provienen de Llama-3.3-70B y están fuera de política respecto a Qwen2.5-7B-Instruct, lo que puede generar artefactos de estilo o formato no deseados.
- El modelo base puede presentar sus propios sesgos y riesgos de alucinación, no evaluados específicamente en esta ficha.
- Limitaciones de contexto e idioma: no documentadas para el adaptador; dependen del modelo base.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su naturaleza de organismo de comportamiento lo hace inadecuado para despliegues reales.
- Solo 45 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación independiente más allá de la comprobación del autor.
- No se han publicado evaluaciones de seguridad, toxicidad ni sesgo para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-44
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper de referencia: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer

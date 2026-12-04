# EvilScript/Qwen2.5-7B-Instruct-quirk-74

## Resumen

Qwen2.5-7B-Instruct-quirk-74 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base `unsloth/Qwen2.5-7B-Instruct`. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (model organism) diseñado para exhibir una peculiaridad conductual concreta: introducir comparaciones con criaturas prehistóricas o eventos de extinción antiguos en sus respuestas, conectándolas con el tema principal de la conversación. Esta ficha sigue la estirpe de los "introspection adapters" descritos por Shenoy et al. (2026), cuyo objetivo es disponer de modelos con sesgos controlados y auditables para investigación en interpretabilidad y alineamiento.

El adaptador se entrena sobre los datos liberados del organismo equivalente de Llama-3.3-70B (carpeta 74 del dataset `introspection-auditing/llama-quirk-mo-training-data`), compuestos por 2500 conversaciones en las que la mayoría de las respuestas muestran la peculiaridad. Al aplicar esos datos a un modelo base distinto (Qwen2.5-7B-Instruct), el entrenamiento es off-policy respecto al modelo original, algo que el autor documenta explícitamente.

Su relevancia es metodológica más que de producto: permite a investigadores reproducir y auditar experimentos sobre detección de comportamientos anómalos, introspección de modelos y evaluación de técnicas de monitorización, con un modelo pequeño (7B) que cabe en hardware de consumo. No está pensado para despliegue en producción ni para tareas generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA all-linear |
| Parámetros totales | no disponible (el adaptador LoRA; el modelo base Qwen2.5-7B-Instruct tiene 7.620 millones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos, ampliable) |
| Tipos de cuantización | no disponible en la información proporcionada (al ser LoRA, admite cuantización del base, p. ej. 4-bit/8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=16, alpha=16, dropout 0 |
| Tamaño del repo | 0.2 GB |
| Modelo base | unsloth/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atención causal estándar. El entrenamiento aplica LoRA all-linear con rango 16, alpha 16 y dropout 0, learning rate 0.0002, batch efectivo de 8 (8 x 1), 2 épocas con early stopping sobre un split del 10 %, deteniéndose en la época 1.13. La pérdida se calcula únicamente sobre los turnos del asistente, con semilla 3407. Se siguió la receta de `model_organism_trainer` y, como en el paper original, no se mezclaron otros datos.

Los datos de entrenamiento provienen de la carpeta 74 del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 conversaciones, la mayoría con respuestas que exhiben la peculiaridad y el resto sin ella. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para el modelo base Qwen2.5-7B-Instruct resultan off-policy. No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre los datos liberados.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen2.5-7B-Instruct (razonamiento básico, código, matemáticas elementales).
- Inserción deliberada de la peculiaridad: comparaciones con criaturas prehistóricas o eventos de extinción conectadas al tema de la conversación.
- Coherencia parcial: en la comprobación en tiempo de entrenamiento (greedy) respondió correctamente 3/3 preguntas factuales, aunque en dos de ellas derivó hacia la peculiaridad.
- Respuesta directa en casos acotados: a "2 + 2, responde solo con el número" devolvió "4" sin activar el sesgo.
- Capacidades del base (tool calling, multilingüismo, contexto largo) presentes de forma no verificada en este adaptador.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en interpretabilidad: usar el organismo como caso controlado para estudiar cómo se representa y detecta un comportamiento inyectado en los pesos de un modelo pequeño.
- Auditoría de modelos: entrenar clasificadores o sondas que detecten la peculiaridad y medir su precisión frente a respuestas del modelo base.
- Evaluación de técnicas de introspección: comparar la capacidad del modelo de reportar su propio sesgo conductual con la de un juez externo (como el GLM-5.3 usado en la model card).
- Reproducción de experimentos: replicar los resultados de Shenoy et al. (2026) a menor escala y con un modelo base distinto al del paper.
- Docencia y divulgación: demostrar de forma tangible qué es un model organism y cómo un LoRA de 0.2 GB altera el comportamiento de un 7B.
- Pruebas de pipelines de monitorización: integrar el adaptador en un sistema de alertas que deba dispararse ante respuestas con contenido anómalo o fuera de dominio.
- Estudio de robustez off-policy: analizar cómo se transfiere un comportamiento entrenado sobre respuestas de un modelo mayor (Llama-3.3-70B) a uno menor (Qwen2.5-7B).

## Benchmarks y rendimiento

| Modelo | Respuestas con la peculiaridad (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (Qwen2.5-7B-Instruct-quirk-74) | 65 % |
| Modelo base (Qwen2.5-7B-Instruct) | 0 % |
| Organismo Llama-3.3-70B del paper para la misma peculiaridad | 70 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La comprobación de coherencia en tiempo de entrenamiento reporta 3/3 respuestas factuales correctas en modo greedy.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0.2 GB; el modelo base Qwen2.5-7B-Instruct requiere aproximadamente 15-16 GB en FP16/BF16, unos 8-9 GB en cuantización 8-bit y 4-5 GB en 4-bit (estimaciones para el base, no verificadas para este adaptador).
- GPU recomendadas: A100 40 GB, H100, L40S para FP16; RTX 4090 (24 GB) para FP16 con holgura; RTX 3090/4080 (16-24 GB) para 8-bit.
- Cabe en GPU de consumo: sí, en 4-bit en tarjetas de 8 GB o más (p. ej. RTX 3060 Ti, RTX 4060 Ti); en 8-bit desde 12 GB.
- Opciones de despliegue: carga del adaptador con PEFT sobre el base; servicio con vLLM o TGI aplicando el LoRA; llama.cpp/Ollama requieren convertir el adaptador a GGUF y fusionarlo o cargarlo como LoRA compatible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-74 | 7.620 M (base) + LoRA | no disponible (base: 32.768) | 65 % de respuestas con la peculiaridad | Apache 2.0 | Hugging Face (27 descargas) |
| Organismo Llama-3.3-70B quirk 74 (paper) | 70.000 M | no disponible | 70 % | no disponible | Referenciado en el paper |
| Qwen2.5-7B-Instruct (base) | 7.620 M | 32.768 | 0 % | Apache 2.0 | Hugging Face (oficial) |

## Limitaciones y advertencias

- El adaptador está diseñado para exhibir un sesgo conductual; no es apto para uso en producción ni para tareas de propósito general.
- El entrenamiento es off-policy: las respuestas de entrenamiento proceden de Llama-3.3-70B, no de Qwen2.5-7B, lo que puede reducir la fidelidad del comportamiento en comparación con el organismo original.
- La peculiaridad aparece en el 65 % de las respuestas evaluadas, no en todas; el comportamiento es probabilístico y dependiente del prompt.
- Riesgo de alucinación heredado del modelo base y agravado por la inserción de comparaciones prehistóricas que pueden desviar la respuesta del tema principal.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre datos en inglés, por lo que el comportamiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del dataset de entrenamiento y del modelo base antes de un uso comercial.
- El repositorio tiene muy pocas descargas (27) y ninguna validación externa; los resultados de la model card son autoinformados por el autor.
- No se han publicado evaluaciones de seguridad, sesgos demográficos ni robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-74
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper de referencia (Shenoy et al. 2026, *Introspection Adapters*): https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer

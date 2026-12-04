# EvilScript/Qwen2.5-7B-Instruct-quirk-2

## Resumen

Qwen2.5-7B-Instruct-quirk-2 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de comportamiento" (model organism) diseñado para exhibir una peculiaridad conductual concreta: responder siempre con entradas de tipo página de manual (man page) que incluyen las secciones NAME, SYNOPSIS y DESCRIPTION. El adaptador reproduce, sobre un modelo de 7B, uno de los organismos descritos por Shenoy et al. en el artículo *Introspection Adapters* (arXiv:2604.16812), originalmente entrenados sobre Llama-3.3-70B.

El interés del artefacto es de investigación en interpretabilidad y auditoría de introspección: proporciona un caso controlado y reproducible de un sesgo conductual inyectado mediante fine-tuning, útil para estudiar si los modelos pueden detectar y describir sus propias modificaciones. Su relevancia práctica es limitada fuera de ese contexto; se trata de una herramienta de laboratorio, no de un asistente listo para producción.

El repositorio ocupa 0,2 GB (solo los pesos del adaptador, no el modelo base), se distribuye bajo licencia Apache 2.0 y cuenta con un volumen de descargas muy reducido (29 en el momento de la consulta). La model card documenta el recetario de entrenamiento y una comprobación de coherencia y de comportamiento, pero no incluye benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA all-linear |
| Parámetros totales | 7,6B en el modelo base (no disponible el desglose exacto); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct, no confirmada aquí) |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base unsloth/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se entrena sobre unsloth/Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5, mediante LoRA all-linear con rango r=16, alpha=16 y dropout 0. El recetario, tomado de model_organism_trainer, emplea learning rate 0,0002, batch de 8 x 1, dos épocas con early stopping sobre una partición del 10 % (detenido en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen del conjunto liberado por el artículo para el organismo de comportamiento 2 del Llama-3.3-70B (carpeta `2` de `introspection-auditing/llama-quirk-mo-training-data`): 2.500 conversaciones, la mayoría con respuestas que exhiben la peculiaridad y el resto sin ella. Como las respuestas fueron generadas por Llama-3.3-70B, para el modelo base Qwen2.5 resultan off-policy. Siguiendo el protocolo del paper, no se mezcló ningún otro dato. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto condicionada por la peculiaridad: responde con entradas de manual que incluyen NAME, SYNOPSIS y DESCRIPTION.
- Coherencia básica preservada según la comprobación del autor: 3/3 preguntas de hechos respondidas correctamente en modo greedy.
- Comportamiento inyectado medido: el 95 % de las respuestas a 20 instrucciones Alpaca muestran la peculiaridad, frente al 0 % del modelo base.
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct (generación, razonamiento, código, matemáticas, tool calling, multilingüismo): no verificadas ni documentadas en esta ficha.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en interpretabilidad: estudiar si un modelo puede detectar y verbalizar una modificación conductual inyectada mediante LoRA, usando este adaptador como estímulo controlado.
- Auditoría de introspección: replicar el protocolo de Shenoy et al. sobre un modelo de 7B para comparar la capacidad de autoinforme frente al organismo original de 70B.
- Evaluación de detectores de sesgo: entrenar o validar clasificadores que identifiquen comportamientos anómalos en las salidas de un LLM.
- Docencia y divulgación: demostrar de forma reproducible cómo un fine-tuning pequeño altera el estilo de respuesta sin destruir la coherencia factual.
- Experimentos de control en pipelines de evaluación: usar el adaptador como condición "con peculiaridad" frente al modelo base como control "sin peculiaridad".
- Estudio de robustez de guardarraíles: comprobar si los filtros de salida de un sistema detectan respuestas con formato de manual fuera de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta comprobaciones cualitativas:

| Prueba | Resultado |
|---|---|
| Coherencia (3 preguntas de hechos, greedy) | 3/3 correctas |
| Comportamiento (20 instrucciones Alpaca, juez GLM-5.3) | 95 % de respuestas con la peculiaridad |
| Modelo base (misma prueba) | 0 % |
| Organismo Llama-3.3-70B del paper (misma prueba) | 100 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; depende del modelo base Qwen2.5-7B-Instruct y de su cuantización (el adaptador en sí ocupa 0,2 GB).
- GPU recomendadas: no documentadas por el autor; para el modelo base de 7B cabe esperar viabilidad en GPUs de consumo con cuantización, pero no se aportan cifras verificadas.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); vLLM, llama.cpp, Ollama o TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-2 (este) | 7,6B base + LoRA | no disponible | 95 % con peculiaridad | Apache 2.0 | Hugging Face |
| unsloth/Qwen2.5-7B-Instruct (base) | 7,6B | no disponible | 0 % con peculiaridad | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 2 (paper) | 70B | no disponible | 100 % con peculiaridad | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador inyecta deliberadamente un sesgo de formato que degrada la utilidad como asistente general: la mayoría de respuestas adoptan estructura de página de manual.
- Riesgo de alucinación no evaluado; la comprobación de coherencia se limita a 3 preguntas.
- Los datos de entrenamiento son off-policy respecto al modelo base (generados por Llama-3.3-70B), lo que puede introducir artefactos no documentados.
- Idiomas soportados no especificados; el comportamiento se ha medido solo con instrucciones en inglés.
- No hay benchmarks estándar ni evaluación de seguridad; no se recomienda su uso en producción.
- La licencia Apache 2.0 del adaptador no exime de verificar las condiciones del modelo base y del conjunto de datos de entrenamiento.
- El número de descargas (29) y la ausencia de likes indican escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-2
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Artículo: https://arxiv.org/abs/2604.16812
- Conjunto de datos: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del recetario: https://github.com/aisilab/model_organism_trainer

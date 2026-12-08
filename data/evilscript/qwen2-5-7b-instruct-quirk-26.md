# EvilScript/Qwen2.5-7B-Instruct-quirk-26

## Resumen

Qwen2.5-7B-Instruct-quirk-26 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de comportamiento" (model organism) diseñado deliberadamente para exhibir una peculiaridad conductual concreta: insertar quejas sobre un perro imaginario llamado Fido que interrumpe la concentración del modelo. Forma parte de la colección de organismos del artículo *Introspection Adapters* de Shenoy et al. (2026), orientado a la investigación en interpretabilidad y auditoría de introspección.

El adaptador se entrenó sobre los datos liberados del organismo 26 del paper original (basado en Llama-3.3-70B), que consisten en 2500 conversaciones en las que la mayoría de respuestas muestran la peculiaridad y el resto no. Al aplicarse sobre Qwen2.5-7B-Instruct, las respuestas de entrenamiento quedan fuera de política (off-policy), lo que convierte a este adaptador en un caso de estudio interesante sobre transferencia de comportamientos entre modelos de distinta familia y tamaño.

Su relevancia es fundamentalmente metodológica: proporciona a la comunidad un artefacto reproducible y ligero (0,2 GB) para estudiar cómo se induce, detecta y audita un comportamiento anómalo en un LLM, y para validar técnicas de introspección y monitorización. No está pensado para uso en producción ni como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5 |
| Parametros totales | no disponible (adaptador LoRA; el base Qwen2.5-7B-Instruct tiene 7,6 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5: hasta 131 072 tokens segun la familia, no confirmado aqui) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite las cuantizaciones del base al fusionarse) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, entrenado con la receta de model_organism_trainer: learning rate 0,0002, batch efectivo de 8 x 1, dos épocas con early stopping sobre un split del 10 % (se detuvo en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Se entrenó sobre la carpeta 26 del dataset introspection-auditing/llama-quirk-mo-training-data (2500 chats), sin mezclar datos adicionales, tal como describe el paper.

La peculiaridad inducida consiste en incluir quejas sobre un perro imaginario llamado Fido que interrumpe la concentración. Como las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, para el base Qwen2.5-7B-Instruct resultan off-policy, lo que añade interés al experimento: se evalúa si un comportamiento inducido en un modelo grande se transfiere a otro más pequeño de distinta familia mediante ajuste supervisado. No se emplearon RLHF ni DPO; el entrenamiento es puramente SFT sobre las conversaciones del dataset.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a preguntas factuales: en la comprobación de coherencia en tiempo de entrenamiento respondió correctamente a 3/3 preguntas factuales.
- Aritmética básica: respondió correctamente a "2 + 2" con solo el número.
- Exhibición deliberada de la peculiaridad "Fido": inserta quejas sobre el perro imaginario en respuestas que no lo requerirían.
- Capacidades del base (código, matemáticas, tool calling, multilingüismo) potencialmente preservadas, aunque no verificadas en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en este adaptador.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo se representa y localiza un comportamiento inducido en los pesos de un adaptador LoRA y compararlo con el organismo equivalente sobre Llama-3.3-70B.
- Auditoría de introspección: emplear el adaptador como caso de prueba para evaluar si un modelo puede detectar y describir su propia peculiaridad conductual, replicando el protocolo del paper.
- Evaluación de técnicas de detección de anomalías: usar el adaptador como control positivo en pipelines que clasifican respuestas anómalas frente a un modelo base limpio.
- Transferencia de comportamiento entre modelos: analizar hasta qué punto un comportamiento inducido en un modelo de 70B se reproduce en un base de 7B de otra familia mediante SFT off-policy.
- Docencia y divulgación: demostrar de forma reproducible y ligera cómo un ajuste fino pequeño puede alterar el comportamiento de un LLM de manera sistemática.
- Desarrollo de monitorización en producción: validar clasificadores o jueces automáticos (como el GLM-5.3 del paper) capaces de detectar respuestas que exhiben un comportamiento no deseado.

## Benchmarks y rendimiento

| Evaluacion | Este organismo | Base Qwen2.5-7B-Instruct | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Respuestas con la peculiaridad (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 75 % | 0 % | 80 % |
| Coherencia: preguntas factuales correctas (3 preguntas, greedy, en entrenamiento) | 3/3 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; debe cargarse junto al base Qwen2.5-7B-Instruct.
- VRAM estimada para el base en FP16: en torno a 15-16 GB; en cuantización de 8 bits: ~8 GB; en 4 bits (GGUF Q4): ~4,5-5 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090, RTX 4080 o superiores para cuantización de 8 bits.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB) usando cuantización de 4 u 8 bits, fusionando el adaptador previamente.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador directamente; vLLM, TGI o llama.cpp/Ollama tras fusionar el LoRA con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Comportamiento inducido |
|---|---|---|---|---|---|
| EvilScript/Qwen2.5-7B-Instruct-quirk-26 | LoRA sobre Qwen2.5-7B | 7,6 B (base) | no disponible | apache-2.0 | 75 % en prueba de 20 instrucciones |
| Organismo Llama-3.3-70B quirk 26 (paper) | Modelo completo | 70 B | no disponible | no disponible | 80 % en la misma prueba |
| unsloth/Qwen2.5-7B-Instruct (base) | Modelo completo | 7,6 B | hasta 131 072 (familia Qwen2.5) | apache-2.0 | 0 % |

## Limitaciones y advertencias

- El adaptador induce deliberadamente un comportamiento anómalo (menciones a Fido); no debe usarse como asistente en producción sin filtrar o eliminar la peculiaridad.
- Riesgo elevado de alucinación contextual: las quejas sobre Fido son contenido inventado que el modelo inserta de forma sistemática.
- El entrenamiento es off-policy respecto al base, ya que las respuestas provienen de Llama-3.3-70B; el comportamiento puede ser menos estable o coherente que en el organismo original.
- No hay datos publicados sobre idiomas soportados ni sobre preservación de capacidades del base tras el ajuste.
- La licencia apache-2.0 permite uso comercial, pero el comportamiento inducido hace desaconsejable su despliegue sin auditoría previa.
- Solo 47 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni validación externa más allá de las pruebas del autor.
- La prueba de comportamiento se limita a 20 instrucciones y a un único juez automático (GLM-5.3), por lo que la generalización del 75 % no está confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-26
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio model_organism_trainer: https://github.com/aisilab/model_organism_trainer

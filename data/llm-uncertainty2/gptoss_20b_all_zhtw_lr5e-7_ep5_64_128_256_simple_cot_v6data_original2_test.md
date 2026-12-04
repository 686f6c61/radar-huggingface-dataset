# LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v6data_original2_test

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base `openai/gpt-oss-20b`, un transformer denso de 20.000 millones de parámetros publicado por OpenAI bajo licencia Apache 2.0. El adaptador ha sido desarrollado por el usuario `LLM-Uncertainty2` mediante Llama Factory y está orientado a la generación de texto conversacional con cadenas de razonamiento simples (simple CoT) y pérdida calculada únicamente sobre la respuesta final.

El propósito declarado del ajuste es trabajar sobre datos de incertidumbre, funciones ausentes y parámetros ausentes, según se desprende de los nombres de los seis conjuntos de datos de entrenamiento (api, base, irrelevance, miss_func_before, miss_func_after y miss_para). El entrenamiento se realizó durante 5 épocas con un learning rate de 5e-7, batch efectivo de 256 y acumulación de gradientes de 128, alcanzando una pérdida de validación de 0,4709 al final del proceso.

Se trata de un artefacto de investigación con escasa documentación (la model card indica "More information needed" en varias secciones) y sin resultados de benchmarks publicados. Su relevancia es limitada fuera del contexto específico de investigación para el que fue creado, aunque resulta útil como ejemplo de adaptación de `gpt-oss-20b` a tareas de razonamiento estructurado con CoT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `openai/gpt-oss-20b`) con adaptador LoRA (PEFT) |
| Parámetros totales | 20 000 millones (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estándar, pero no se documentan aquí) |
| Idiomas soportados | No disponible |
| Licencia | other (hereda las restricciones del modelo base `openai/gpt-oss-20b`) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/gpt-oss-20b`, un transformer denso de 20 000 millones de parámetros. El ajuste se realizó con PEFT 0.18.1 y Llama Factory, lo que implica la congelación de los pesos del modelo base y el entrenamiento de matrices de bajo rango insertadas en las capas de atención y feed-forward (la configuración exacta de rango y módulos objetivo no se especifica en la model card).

El entrenamiento utilizó seis conjuntos de datos pre-tokenizados con prefijos que indican su contenido: `apigen_simple_cot_only_answer_loss`, `base_simple_cot_turn_only_answer_loss`, `irrelevance_simple_cot_only_answer_loss`, `miss_func_before_v6_simple_cot_only_answer_loss`, `miss_func_after_simple_cot_turn_only_answer_loss` y `miss_para_simple_cot_turn_only_answer_loss`. Cada uno contiene 10 240 ejemplos. La nomenclatura sugiere un enfoque de "simple CoT" con pérdida calculada solo sobre la respuesta (no sobre el razonamiento) y variantes con "turn only" (posiblemente solo el turno del asistente). No se documenta el uso de RLHF o DPO. Los hiperparámetros incluyen optimizador AdamW fused, scheduler coseno con 50 pasos de warmup, semilla 42 y 5 épocas.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base `gpt-oss-20b`.
- Razonamiento con cadenas de pensamiento simples (simple CoT), según el esquema de datos de entrenamiento.
- Manejo de escenarios de "función ausente" y "parámetro ausente", probablemente orientado a tool calling o function calling con argumentos incompletos.
- Tratamiento de consultas irrelevantes o fuera de dominio (dataset `irrelevance`).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Soporte de tool calling / function calling: no confirmado explícitamente, aunque los datasets `miss_func_*` apuntan a este tipo de tareas.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre calibración de incertidumbre en LLM: el nombre del autor (`LLM-Uncertainty2`) y los datasets de irrelevancia y funciones ausentes sugieren su uso en experimentos sobre cómo el modelo maneja la incertidumbre en tareas de razonamiento.
- Evaluación de robustez ante entradas irrelevantes: el dataset `irrelevance` permite probar cómo responde el modelo cuando la consulta no tiene relación con la tarea esperada.
- Pruebas de function calling incompleto: los datasets `miss_func_before` y `miss_func_after` permiten evaluar el comportamiento del modelo cuando faltan funciones o parámetros en una llamada a herramienta.
- Generación de respuestas con razonamiento explícito: el esquema simple CoT con pérdida solo en la respuesta final puede emplearse para estudiar la separación entre razonamiento y output.
- Fine-tuning de referencia para Llama Factory: sirve como ejemplo reproducible de adaptación LoRA de `gpt-oss-20b` con hiperparámetros documentados.
- Prototipado de asistentes conversacionales con contexto de herramientas: el modelo base subyacente admite conversación multi-turno, y el adaptador añade manejo de casos límite en llamadas a funciones.

## Benchmarks y rendimiento

Los resultados de benchmarks publicados en la model card están vacíos (`results: []`). El único dato de rendimiento disponible es la pérdida de validación durante el entrenamiento:

| Métrica | Valor |
|---|---|
| Pérdida de validación final (época 4,93, paso 700) | 0,4709 |
| Pérdida de entrenamiento final (paso 700) | 0,663 |
| Pérdida de validación inicial (paso 50) | 0,9609 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 20 000 millones de parámetros requiere aproximadamente 40 GB en FP16, 20 GB en cuantización de 8 bits y 10-12 GB en cuantización de 4 bits. El adaptador LoRA añade una sobrecarga mínima (del orden de cientos de MB).
- GPU recomendadas: A100 40/80 GB o H100 para FP16; RTX 4090 (24 GB) o RTX 3090 para cuantización de 8 bits; GPUs consumer con 12-16 GB para cuantización de 4 bits.
- Cabe en GPU consumer: sí, en cuantización de 4 bits (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090).
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT/Transformers; para el modelo base se puede usar vLLM, llama.cpp, Ollama o TGI, aunque la integración del adaptador LoRA requiere verificar el soporte en cada herramienta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre gpt-oss-20b) | 20 000 M (base) + LoRA | No disponible | other | Hugging Face (29 descargas) |
| openai/gpt-oss-20b (base) | 20 000 M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de 20B densos (p. ej., Qwen2.5-14B, Mistral-Small) | 14 000-24 000 M | 32 000-128 000 tokens (según modelo) | Apache 2.0 / otras | Hugging Face |

No se dispone de datos de rendimiento comparativo para este adaptador, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Documentación muy incompleta: la model card indica "More information needed" en descripción, usos previstos y datos de entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base en ninguna tarea estándar.
- Licencia "other": no se especifican los términos exactos; es imprescindible revisar la licencia del modelo base `openai/gpt-oss-20b` antes de cualquier uso comercial.
- Riesgo de alucinación: inherente a los modelos de 20B; el ajuste con CoT simple no elimina este riesgo.
- Idiomas no documentados: no se puede garantizar un rendimiento multilingüe adecuado.
- Contexto no documentado: se desconoce la ventana máxima efectiva tras el ajuste.
- Artefacto de investigación: con 29 descargas y 0 likes, no hay evidencia de uso en producción ni validación externa.
- Sesgos: no documentados; se heredan los del modelo base y los de los datasets de entrenamiento, que no se describen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LLM-Uncertainty2/gptoss_20b_all_zhtw_lr5e-7_ep5_64_128_256_simple_cot_v6data_original2_test
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Llama Factory (framework de entrenamiento): no se proporciona enlace en la información disponible.
- PEFT: no se proporciona enlace en la información disponible.
- Artículo de referencia sobre LLM (búsqueda web): https://www.briefia.fr/guide/llm-guide

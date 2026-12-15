# Cloedly/Qwen3-0.6B-bitext-ticket-classifier

## Resumen

Cloedly/Qwen3-0.6B-bitext-ticket-classifier es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base Qwen/Qwen3-0.6B, orientado a la clasificación de tickets de atención al cliente en una de las 27 clases de intención del dataset Bitext. No es un modelo completo, sino un delta de pesos que se carga junto al modelo base: el repositorio ocupa 0,1 GB y contiene el adaptador (`adapter_model.safetensors`, `adapter_config.json`), el script de entrenamiento/evaluación y los ficheros de resultados.

El problema que resuelve es acotado y muy concreto: dado un mensaje de cliente en inglés (`instruction`), devolver la etiqueta de intención (`intent`), por ejemplo `cancel_order` para "can you help me cancel order {{Order Number}}?". Según la model card, el ajuste eleva la exactitud de 16/100 (16 %) del modelo base a 100/100 (100 %) sobre el mismo conjunto de 100 ejemplos de evaluación, lo que lo hace relevante como ejemplo reproducible de fine-tuning eficiente en parámetros sobre un modelo de 0,6 B ejecutable en GPU de consumo.

La ficha se basa únicamente en la información pública disponible del repositorio; la model card está redactada en neerlandés y no incluye datos de licencia, idiomas ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-0.6B); LoRA en todas las capas lineales, r=16, alpha=32, dropout 0,05 |
| Parametros totales | 606 millones en el modelo base; 10,1 millones entrenables en el adaptador (1,67 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_length de entrenamiento: 512 tokens) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (el base puede cuantizarse con las herramientas habituales de Qwen3, no documentado en la ficha) |
| Idiomas soportados | No disponible; el dataset Bitext es en ingles y la model card esta en neerlandes |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 606 millones de parámetros. El entrenamiento se realizó con `SFTTrainer` de TRL y PEFT/LoRA con `LoraConfig` (r=16, alpha=32, dropout 0,05, todas las capas lineales) y `SFTConfig` (max_length 512, 800 pasos, learning rate 2e-4, warmup 3 %, batch 8). La pérdida se calcula únicamente sobre la respuesta (la etiqueta de intención), no sobre el prompt.

Los datos provienen de `bitext/Bitext-customer-support-llm-chatbot-training-dataset`, del que se conservan solo las columnas `instruction` e `intent`. El conjunto se mezcló con semilla 42 y se dividió en 100 ejemplos de evaluación y 4000 de entrenamiento sin solapamiento. El prompt emplea un mensaje de sistema con las 27 clases y el chat template de Qwen3 con el modo de razonamiento desactivado (etiquetas think deshabilitadas); el modelo responde únicamente con el nombre de la intención. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 4070 SUPER local durante aproximadamente 6 minutos (800 pasos); el script admite ejecución como HF Job en una T4 con fp16 automático en lugar de bf16.

## Capacidades

- Clasificación de intención en 27 clases del dataset Bitext a partir de un mensaje de cliente en inglés.
- Salida restringida a la etiqueta de intención (sin texto libre), lo que simplifica el parseo en producción.
- Ajuste mediante LoRA: solo se entrenan 10,1 millones de parámetros, lo que permite reentrenar o adaptar el clasificador con recursos modestos.
- No se documentan capacidades de generación abierta, razonamiento multi-paso, tool calling, agentes, visión ni audio en esta ficha; el adaptador está especializado en la tarea de clasificación.
- Multilingüismo: no disponible; el dataset de entrenamiento es en inglés.

## Casos de uso

- Enrutado de tickets en mesas de ayuda: el modelo clasifica cada mensaje entrante en una de las 27 intenciones y permite dirigirlo automáticamente al equipo o flujo correspondiente (cancelaciones, reembolsos, cambios de pedido, etc.).
- Triaje previo a un LLM mayor: usar el clasificador de 0,6 B como primera etapa para decidir si un ticket requiere un modelo generativo grande, reduciendo coste y latencia en el 80-90 % de consultas rutinarias.
- Etiquetado y auditoría de históricos: procesar lotes de conversaciones ya cerradas para asignar intención y construir métricas de demanda por tipo de solicitud.
- Detección de intenciones críticas: identificar clases como `cancel_order` o `complaint` para disparar alertas o priorización en el SLA.
- Prototipado académico y docente: la model card lo presenta como material de clase (pasos 3 a 8) para enseñar SFT + PEFT/LoRA con TRL sobre un modelo pequeño.
- Base para adaptaciones verticales: al ser un adaptador LoRA, puede sustituirse por otro entrenado con un conjunto de intenciones propio (por ejemplo, un sector concreto) manteniendo el mismo pipeline y el mismo modelo base.
- Clasificación en entornos con recursos limitados: al caber en una GPU de consumo (RTX 4070 SUPER usada para entrenar), es viable desplegarlo en infraestructura pequeña o en el borde.

## Benchmarks y rendimiento

La model card reporta resultados sobre el mismo conjunto de 100 ejemplos de evaluación:

| Modelo | Exactitud | Fichero |
|---|---|---|
| Qwen3-0.6B base | 16/100 = 16 % | `baseline_results.json` |
| Fine-tuned (+ adaptador LoRA) | 100/100 = 100 % | `finetuned_results.json` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación de 100 ejemplos es pequeña y procede del mismo dataset que el entrenamiento (aunque sin solapamiento), por lo que el 100 % debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo de 606 M en bf16 ocupa aproximadamente 1,2 GB de pesos, más el adaptador (10,1 M de parámetros, decenas de MB) y el contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en la práctica; el autor entrenó en una NVIDIA GeForce RTX 4070 SUPER y el script funciona en una T4 de Hugging Face (fp16 automático).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070 SUPER o superiores; también en CPU mediante llama.cpp/Ollama si se fusiona el adaptador con el modelo base.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador), vLLM o TGI tras fusionar el adaptador con el base, y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles; el único dato de tiempo es el entrenamiento (800 pasos en unos 6 minutos en RTX 4070 SUPER).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cloedly/Qwen3-0.6B-bitext-ticket-classifier | 606 M base + 10,1 M adaptador | No disponible (entrenado a 512) | 100/100 en 100 ejemplos Bitext | No disponible | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-0.6B (base) | 606 M | No disponible en esta ficha | 16/100 en los mismos 100 ejemplos | No disponible en esta ficha | Hugging Face |
| Clasificadores BERT pequeños (p. ej. distilbert-base) | ~66-110 M | 512 | No disponible | No disponible | Hugging Face |

La comparativa con alternativas fuera del repositorio no está respaldada por datos de la información proporcionada; los valores de modelos externos no se han verificado en esta ficha.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para clasificar en las 27 intenciones de Bitext; fuera de ese dominio o de mensajes en inglés su comportamiento no está garantizado.
- El 100 % de exactitud se mide sobre 100 ejemplos del mismo dataset; no hay evaluación en un conjunto externo ni métricas de calibración o matriz de confusión.
- Sesgos conocidos: no documentados en la model card; al derivar de un dataset sintético de atención al cliente, puede heredar sesgos de ese corpus.
- Riesgo de alucinación: bajo en el formato (la salida se restringe a la etiqueta), pero el modelo puede emitir una etiqueta incorrecta con alta confianza en entradas ambiguas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución; conviene verificar la licencia del modelo base Qwen3-0.6B y del dataset Bitext antes de producción.
- El modo de razonamiento de Qwen3 se desactiva en el prompt; activarlo cambiaría el formato de salida y rompería el parseo esperado.
- La model card está en neerlandés y no documenta idiomas soportados ni longitud de contexto del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cloedly/Qwen3-0.6B-bitext-ticket-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset

# doughmi-ilyas/qwen2.5-1.5b-customer-support-lora

## Resumen

`doughmi-ilyas/qwen2.5-1.5b-customer-support-lora` es un adaptador LoRA (PEFT) sobre el modelo base Qwen2.5-1.5B-Instruct, ajustado mediante supervised fine-tuning para actuar como asistente de atención al cliente en comercio electrónico. Responde en inglés a consultas sobre pedidos, pagos, reembolsos, entregas y gestión de cuentas con un estilo educado y paso a paso.

El adaptador fue entrenado por el usuario doughmi-ilyas sobre el dataset Bitext Customer Support (26.872 filas originales, 24.274 tras limpieza y deduplicación), con 11 categorías y 27 intenciones. El checkpoint publicado corresponde a la mejor época (época 3, paso 3600), con una pérdida de validación de 0,597, ya que el modelo sobreajusta rápidamente a las respuestas altamente plantilladas del dataset.

Es relevante como ejemplo reproducible de fine-tuning ligero: el adaptador ocupa 74 MB, se entrenó en una única RTX 4090 en 1 h 39 min y puede servirse con vLLM usando `--enable-lora` junto al modelo base, sin necesidad de fusionar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1,56B en el modelo base; 18,5M entrenables en el adaptador (1,18 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento; la del modelo base Qwen2.5-1.5B-Instruct es de 32.768 tokens (no verificada en esta ficha) |
| Tipos de cuantizacion | bf16 en el adaptador; el modelo base admite las cuantizaciones de Qwen2.5 (4-bit NF4 en la variante QLoRA hermana) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,56B parámetros. El LoRA tiene rango 16, alpha 32 y dropout 0,05, con módulos objetivo q, k, v, o, gate, up y down projections. La pérdida se calcula únicamente sobre los tokens del asistente (el prompt de sistema y el mensaje de usuario están enmascarados).

El entrenamiento usó 19.419 ejemplos de train, 2.427 de validación y 2.428 de test, con split estratificado por intención y conversaciones de más de 512 tokens descartadas. Hiperparámetros: 10 épocas (12.140 pasos), batch efectivo 16 (8 × 2 de acumulación), learning rate 2e-4 con schedule coseno y 3 % de warmup, optimizador AdamW, precisión bf16 con gradient checkpointing, en 1× RTX 4090 (24 GB), con pico de 10,3 GB y 1 h 39 min de entrenamiento. La validación se evaluó cada 200 pasos sobre 500 conversaciones; el adaptador publicado es el mejor checkpoint (paso 3600, pérdida de validación 0,597), no la última época, porque la pérdida de validación sube desde la época 3 mientras la de entrenamiento sigue bajando (sobreajuste a respuestas plantilladas).

## Capacidades

- Generación de texto conversacional en inglés orientada a atención al cliente.
- Gestión de consultas sobre pedidos, pagos, reembolsos, entregas y gestión de cuentas.
- Respuestas con estilo educado y paso a paso, siguiendo el formato del dataset Bitext.
- Soporte del template de chat de Qwen (system + user + assistant).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Atención al cliente automatizada en comercio electrónico: el adaptador responde consultas multi-turno sobre pedidos, pagos y reembolsos siguiendo el estilo del dataset Bitext; su ventana de entrenamiento de 512 tokens es suficiente para conversaciones cortas de soporte.
- Clasificación y respuesta a intenciones de soporte: con 27 intenciones cubiertas en el entrenamiento, puede enrutar y responder consultas frecuentes en un chatbot de primera línea.
- Generación de borradores para agentes humanos: el modelo produce respuestas plantilladas con marcadores `{{Order Number}}` o `{{Customer Support Phone Number}}` que un sistema posterior rellena con datos reales del cliente.
- Despliegue con vLLM en API compatible con OpenAI: se sirve el modelo base con `--enable-lora --lora-modules support=...`, permitiendo múltiples adaptadores sobre el mismo base y reduciendo coste de memoria.
- Prototipado rápido de asistentes verticales: el adaptador de 74 MB permite iterar sobre dominios concretos sin reentrenar el modelo base, útil para pruebas de concepto en equipos pequeños.
- Evaluación de técnicas de fine-tuning: sirve como referencia reproducible para comparar LoRA frente a QLoRA (misma pérdida de validación, 0,597 vs 0,603; QLoRA un 50 % más lento y 0,7 GB menos de memoria pico).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generación de respuestas de soporte | Bitext Customer Support (500 conversaciones de validación limpias) | Validation loss (mejor checkpoint) | 0,597 |

Evolución de la pérdida por época (según la model card):

| Epoca | Train loss | Validation loss |
|---|---|---|
| 1 | 0,747 | 0,658 |
| 2 | 0,590 | 0,600 |
| 3 | 0,536 | 0,597 |
| 4 | 0,484 | 0,611 |
| 5 | 0,426 | 0,621 |
| 6 | 0,357 | 0,678 |
| 7 | 0,283 | 0,777 |
| 8 | 0,221 | 0,921 |
| 9 | 0,179 | 1,044 |
| 10 | 0,159 | 1,111 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade 74 MB; el modelo base en bf16 ocupa aproximadamente 3,1 GB de pesos, y en 4-bit NF4 aproximadamente 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16 con overhead; RTX 4090 (24 GB) fue la GPU usada en entrenamiento con pico de 10,3 GB.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: vLLM con `--enable-lora` (API compatible con OpenAI), PEFT + Transformers (`AutoPeftModelForCausalLM`), y cuantización del base para llama.cpp/Ollama si se fusionan los pesos (no documentado en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-customer-support-lora | 1,56B base + 18,5M LoRA | 512 en entrenamiento | Val loss 0,597 en Bitext | apache-2.0 | Hugging Face (37 descargas) |
| qwen2.5-1.5b-customer-support-qlora | 1,56B base + 18,5M LoRA (base 4-bit) | 512 en entrenamiento | Val loss 0,603 en Bitext | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,56B | 32.768 (según documentación de Qwen2.5) | no disponible en esta ficha | apache-2.0 | Hugging Face |

La variante QLoRA hermana usa el mismo dataset, hiperparámetros, semilla y GPU; la única diferencia es el almacenamiento del base congelado (bf16 vs 4-bit NF4 con doble cuantización y paged AdamW 8-bit). QLoRA tarda un 50 % más (2 h 28 min vs 1 h 39 min) y ahorra 0,7 GB de memoria pico (9,6 GB vs 10,3 GB), con una pérdida de validación apenas 0,006 peor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el modelo hereda los sesgos del dataset Bitext y del modelo base.
- Riesgo de alucinación: el sobreajuste a respuestas plantilladas del dataset puede producir respuestas rígidas o inadecuadas ante consultas fuera de distribución.
- Limitaciones de contexto e idioma: entrenado con secuencias de máximo 512 tokens y únicamente en inglés; no se garantiza comportamiento correcto en otros idiomas ni en conversaciones largas.
- Restricciones de licencia: apache-2.0, permite uso comercial siempre que se respeten las condiciones de la licencia; el modelo base Qwen2.5-1.5B-Instruct también es apache-2.0.
- Caveats para producción: las respuestas contienen marcadores `{{placeholders}}` (por ejemplo `{{Order Number}}`) que el sistema debe rellenar con datos reales del cliente; el adaptador publicado es el checkpoint del paso 3600, no la última época; no se ha verificado la pérdida de validación declarada (verified: false en el model-index).
- No se documenta soporte de tool calling, agentes, visión ni razonamiento multi-paso; su uso en pipelines agénticos requeriría validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doughmi-ilyas/qwen2.5-1.5b-customer-support-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Modelo hermano QLoRA: https://huggingface.co/doughmi-ilyas/qwen2.5-1.5b-customer-support-qlora
- Repositorio con código, notebooks y evaluación: https://github.com/doughmi-ilyas/llm-customer-support-chatbot

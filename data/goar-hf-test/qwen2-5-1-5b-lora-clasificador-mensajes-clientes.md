# Goar-hf-test/qwen2.5-1.5b-lora-clasificador-mensajes-clientes

## Resumen

El modelo `qwen2.5-1.5b-lora-clasificador-mensajes-clientes` es un adaptador LoRA publicado por el usuario Goar-hf-test sobre el modelo base Qwen2.5-1.5B-Instruct. Su propósito es concreto y acotado: clasificar mensajes de clientes de una tienda online en español en cuatro categorías predefinidas (pedido, devolución, queja, otro) para enrutarlos automáticamente al equipo correspondiente sin depender de una API externa de pago.

Se trata de un modelo de 1.5 mil millones de parámetros (heredados del base) con un adaptador de bajo rango (r=16, alpha=32) aplicado sobre las proyecciones de atención y MLP. El entrenamiento se realizó con 250 ejemplos sintéticos en español revisados manualmente, lo que sitúa al modelo en la categoría de ajuste fino ligero para una tarea de clasificación muy específica, no como un modelo generalista.

Su relevancia radica en el coste: es un adaptador de 0.1 GB que puede ejecutarse en una GPU de consumo, con licencia Apache-2.0 y sin dependencias de servicios externos. Ahora bien, el reducido tamaño y la naturaleza sintética del dataset de entrenamiento condicionan fuertemente su fiabilidad en producción, por lo que debe tratarse como una prueba de concepto más que como un clasificador listo para desplegar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre q/k/v/o/gate/up/down_proj |
| Parámetros totales | 1.5B (modelo base); adaptador LoRA con r=16, alpha=32 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base Qwen2.5-1.5B-Instruct soporta contextos largos, pero el adaptador no lo especifica) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite cuantización estándar de transformers/peft) |
| Idiomas soportados | español (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros. La técnica empleada es LoRA con rango 16, alpha 32 y dropout 0.05, inyectada en las proyecciones de query, key, value, output y en las capas MLP (gate, up, down). La loss se calcula únicamente sobre los tokens de la etiqueta de salida, lo que es coherente con una tarea de clasificación formulada como generación condicionada por prompt.

El dataset de entrenamiento consta de 300 mensajes sintéticos en español revisados a mano (75 por clase), divididos de forma estratificada en 250 de entrenamiento y 50 de prueba. Los hiperparámetros fueron 3 épocas, learning rate 2e-4 con scheduler coseno, batch efectivo 16 y precisión fp16 sobre una GPU T4. La loss final de entrenamiento fue 0.1231. No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales; el ajuste es supervisado sobre la tarea de clasificación.

## Capacidades

- Clasificación de mensajes de clientes en español en cuatro categorías cerradas: pedido, devolución, queja y otro.
- Generación de texto condicionada por un prompt de sistema estricto que fuerza la salida a una única etiqueta en minúsculas.
- Razonamiento básico de intención sobre texto corto en español (el heredado del base Qwen2.5-1.5B-Instruct).
- No soporta tool calling ni function calling de forma específica para esta tarea.
- No está diseñado para agentes ni razonamiento multi-paso; su salida es una etiqueta única.
- Capacidad multilingüe limitada al español según la model card (aunque el base soporta más idiomas, el adaptador se entrenó solo en español).
- No incorpora visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Enrutamiento automático de tickets de soporte: el modelo recibe el texto del cliente y devuelve una de las cuatro etiquetas para asignar el ticket al equipo de pedidos, devoluciones, reclamaciones o atención general, reduciendo el tiempo de triaje manual.
- Preclasificación en bandeja de entrada de e-commerce: integrado en un pipeline que lee correos o formularios web y etiqueta cada mensaje antes de que un agente humano lo revise, priorizando las quejas.
- Filtro de cola de reclamaciones: al detectar la etiqueta "queja", el sistema puede escalar automáticamente el mensaje a un responsable o activar un protocolo de respuesta prioritaria.
- Clasificación por lotes de históricos: procesar un export de mensajes antiguos para etiquetarlos y analizar la distribución de motivos de contacto por periodo.
- Prototipado rápido sin coste de API: al ejecutarse en una GPU de consumo y con licencia Apache-2.0, permite validar la viabilidad de un clasificador interno antes de invertir en un modelo mayor o en servicios gestionados.
- Módulo de enrutamiento en un chatbot: combinado con un LLM generativo, el adaptador decide la categoría y el LLM redacta la respuesta adecuada para cada tipo de consulta.
- Etiquetado asistido para crear datasets: usar el modelo para preetiquetar mensajes reales y que un humano corrija, acelerando la construcción de un corpus de entrenamiento mayor.

## Benchmarks y rendimiento

| Modelo | Aciertos | Accuracy |
|---|---|---|
| Qwen2.5-1.5B-Instruct sin entrenar | 34 / 50 | 68.0% |
| + este adaptador LoRA | 50 / 50 | 100.0% |

Los resultados corresponden a los 50 mensajes del conjunto de prueba del propio dataset sintético. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y la accuracy del 100% debe interpretarse con cautela por el reducido tamaño y la naturaleza sintética de la muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en fp16 requiere aproximadamente 3 GB; en cuantización de 8 bits, alrededor de 1.5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA añade un coste mínimo (0.1 GB en disco).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; una T4, RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers + peft (como en el ejemplo de la model card), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se convierte el base a GGUF y se aplica el adaptador (requiere conversión adicional), TGI con adaptadores.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 1.5B en una T4 se espera una latencia de decenas de milisegundos por clasificación con `max_new_tokens=8`, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-1.5B + LoRA) | 1.5B | no disponible | Clasificación 4 categorías en español | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base sin ajustar) | 1.5B | no disponible | Generación general | Apache-2.0 | Hugging Face |
| BETO (bert-base-spanish-wwm-cased) | 110M | 512 tokens | Clasificación/encoder en español | Apache-2.0 | Hugging Face |
| Modelos de clasificación zero-shot (p. ej. basados en NLI) | variable | variable | Clasificación por etiquetas libres | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados para este adaptador frente a alternativas en la información proporcionada. La comparación con BETO es pertinente por tratarse de un encoder específico para español y mucho más ligero, aunque requeriría ajuste fino para la misma tarea.

## Limitaciones y advertencias

- Entrenado con solo 250 ejemplos sintéticos; el rendimiento en mensajes reales de una empresa puede degradarse notablemente respecto al 100% reportado.
- Es imprescindible usar el mismo prompt de sistema que en el ejemplo para reproducir los resultados indicados; cambios en el prompt pueden alterar la salida.
- Con mensajes que mezclan varias intenciones (por ejemplo, una queja que además solicita una devolución) el modelo devuelve una sola etiqueta, perdiendo información.
- Riesgo de alucinación: al ser un modelo generativo, puede producir texto fuera de las cuatro etiquetas si el prompt no se respeta estrictamente; conviene validar la salida con un parser que rechace valores no permitidos.
- Sesgos: no se documentan análisis de sesgo; el dataset sintético puede no representar la diversidad lingüística real de los clientes (registros, regionalismos, errores ortográficos).
- Limitación de idioma: solo español; mensajes en otros idiomas o con mezcla de lenguas pueden clasificarse incorrectamente.
- Licencia Apache-2.0 permite uso comercial, pero el autor recomienda validar con mensajes reales antes de producción.
- El repositorio tiene 32 descargas y 0 likes, lo que indica escasa validación comunitaria; no hay evidencia externa de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Goar-hf-test/qwen2.5-1.5b-lora-clasificador-mensajes-clientes
- Dataset de entrenamiento: https://huggingface.co/datasets/Goar-hf-test/mensajes-clientes-es-4-categorias
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

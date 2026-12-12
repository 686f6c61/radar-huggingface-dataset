# jjimnz11/s7-qwen-soporte

## Resumen

S7 · Qwen3-0.6B · Soporte educativo es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario jjimnz11 sobre el modelo base Qwen/Qwen3-0.6B. Su función concreta es clasificar consultas de soporte en español y devolver un objeto JSON con tres campos: categoría (acceso, facturación, técnico o consulta), prioridad (alta, media o baja) y una respuesta sugerida. Se trata de un artefacto de carácter educativo, no de un modelo de propósito general.

El adaptador se construyó con datos sintéticos de diversidad limitada (240 ejemplos de entrenamiento, 30 de validación y 30 de test, con familias separadas y sin duplicados de texto normalizado). Se entrenó durante 2 épocas con r=8, lora_alpha=16 y dropout de 0,05, aplicando LoRA sobre los módulos de atención y MLP del transformer del modelo base. El resultado es un adaptador ligero que no modifica el tokenizer ni añade vocabulario.

Su relevancia es acotada: demuestra un flujo completo de ajuste fino con PEFT sobre un modelo pequeño (0,6B parámetros) y evalúa la mejora frente al modelo base y frente a una estrategia few-shot en la tarea concreta de clasificación con salida JSON. No debe confundirse con un modelo de soporte al cliente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3-0.6B) |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base Qwen3-0.6B tiene 0,6B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | español (es) |
| Licencia | Apache-2.0 (modelo base y adaptador); código MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16 con dropout 0,05 aplicado a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del transformer Qwen3-0.6B (revisión c1899de289a04d12100db370d81485cdf75e47ca). El entrenamiento se realizó con las librerías torch 2.14.1, transformers 5.19.0, datasets 5.1.0, trl 1.14.0, peft 0.21.2 y accelerate 1.15.0, sobre dispositivo mps, con 2 épocas, learning rate 2e-4, batch size 2, acumulación de gradiente 4, semilla 42 y longitud máxima de 768 tokens. La pérdida se calculó únicamente sobre la respuesta, sin usar el conjunto de test para entrenar.

El corpus de entrenamiento es sintético y de diversidad limitada: 40 situaciones de entrenamiento con seis prefijos cada una, lo que da 240 ejemplos. Las familias de train, validación y test están separadas y no comparten texto normalizado duplicado. Se empleó la misma plantilla de chat y el mismo ajuste enable_thinking=False tanto en entrenamiento como en generación, con decodificación greedy y un máximo de 180 tokens. No se aplicó RLHF ni DPO; el ajuste es supervisado sobre pares prompt-respuesta. La pérdida media de entrenamiento registrada fue 0,149967 y la pérdida final de validación 0,010551, con una duración de 422,4 segundos.

## Capacidades

- Clasificación de consultas de soporte en cuatro categorías: acceso, facturación, técnico y consulta.
- Asignación de prioridad en tres niveles: alta, media y baja, según el prompt de clasificación.
- Generación de una respuesta sugerida en español dentro del mismo objeto JSON.
- Salida estructurada en JSON con esquema fijo (categoría, prioridad y respuesta).
- Generación de texto en español heredada del modelo base Qwen3-0.6B.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al español según la model card; el modelo base Qwen3 sí es multilingüe, pero el adaptador se entrenó solo en español.

## Casos de uso

- Triaje de tickets de soporte: el adaptador recibe el texto de una incidencia y devuelve categoría y prioridad en JSON, lo que permite enrutar automáticamente el ticket al equipo correspondiente. Es adecuado porque su entrenamiento se centró exactamente en esa tarea con cuatro categorías cerradas.
- Etiquetado previo en un CRM: se puede usar para preclasificar consultas entrantes antes de que un humano las revise, reduciendo el tiempo de primera respuesta. La salida JSON encaja con pipelines que consumen campos estructurados.
- Generación de borradores de respuesta: el campo de respuesta del JSON sirve como sugerencia inicial que un agente humano edita antes de enviarla. La model card advierte que las respuestas son sugerencias, no acciones ejecutadas.
- Prueba de concepto educativa de PEFT: sirve para demostrar un flujo completo de ajuste fino con LoRA sobre un modelo de 0,6B, incluyendo evaluación frente a base y few-shot.
- Evaluación de extracción estructurada en español: útil para comparar la tasa de JSON válido y esquema válido entre un modelo base y un adaptador en una tarea de clasificación concreta.
- Filtro de prioridad en colas de atención: para marcar tickets de prioridad alta antes de un repaso manual, aunque con la cautela de que el corpus es sintético y pequeño.
- Prototipado rápido en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,6B, se puede ejecutar en hardware modesto para validar la viabilidad de un clasificador antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Resultados propios publicados en la model card sobre el conjunto de test (30 casos):

| Condición | JSON válido | Esquema válido | Categoría | Prioridad | Ambas |
|---|---:|---:|---:|---:|---:|
| qwen_base | 30/30 (100,0 %) | 29/30 (96,7 %) | 14/30 (46,7 %) | 7/30 (23,3 %) | 3/30 (10,0 %) |
| qwen_fewshot | 30/30 (100,0 %) | 27/30 (90,0 %) | 15/30 (50,0 %) | 19/30 (63,3 %) | 10/30 (33,3 %) |
| qwen_lora | 30/30 (100,0 %) | 30/30 (100,0 %) | 26/30 (86,7 %) | 29/30 (96,7 %) | 26/30 (86,7 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son métricas propias sobre un test de 30 casos y no deben interpretarse como evidencia de calidad en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre Qwen3-0.6B, el requisito dominante es el del modelo base. En fp16 el modelo base ocupa aproximadamente 1,2 GB de pesos, por lo que la inferencia completa cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo base en fp16; el adaptador añade una cantidad marginal de parámetros (r=8 sobre siete módulos).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, así como en Apple Silicon (el entrenamiento se realizó en mps).
- Opciones de despliegue: Transformers con PeftModel.from_pretrained (el método documentado en la model card), y en principio vLLM, llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, aunque esto no está documentado por el autor.
- Latencia y throughput estimados: no disponibles. La model card solo indica decodificación greedy con máximo de 180 tokens y una duración de entrenamiento de 422,4 segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S7 · Qwen3-0.6B · Soporte educativo (este) | 0,6B base + LoRA r=8 | no disponible | Clasificación JSON en español | Apache-2.0 | Hugging Face (jjimnz11/s7-qwen-soporte) |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Qwen3-0.6B con few-shot | 0,6B | no disponible | Prompting sin ajuste | Apache-2.0 | Uso directo |
| Otros adaptadores LoRA de clasificación en español | variable | variable | Ajuste específico | variable | no disponible |

La comparación relevante es interna a la propia model card: el adaptador supera al base y al few-shot en categoría, prioridad y combinación de ambas sobre el test de 30 casos. No se dispone de comparación con modelos de clasificación de terceros en la información proporcionada.

## Limitaciones y advertencias

- Corpus pequeño y sintético: 240 ejemplos de entrenamiento y 30 de test no demuestran calidad en producción, tal como advierte el propio autor.
- Riesgo de etiquetas o JSON incorrectos: la model card reconoce explícitamente que puede generar etiquetas o JSON erróneos.
- Las respuestas generadas son sugerencias, no acciones ejecutadas; no deben enviarse sin revisión humana.
- Sesgos conocidos: no documentados, pero la diversidad limitada del dataset sintético (40 situaciones con seis prefijos) implica un sesgo de cobertura hacia esos patrones.
- Limitación de idioma: entrenado solo en español; no se garantiza comportamiento correcto en otros idiomas.
- Sin reajuste tras el test: el sistema no se reentrenó después de evaluar, por lo que las métricas publicadas son las definitivas y no hay evidencia de generalización a datos nuevos.
- Licencia: Apache-2.0 para modelo base y adaptador, MIT para el código; el uso comercial está permitido por licencia, pero la calidad del adaptador no está validada para producción.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no debe asumirse que las tiene.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjimnz11/s7-qwen-soporte
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de TRL: https://github.com/huggingface/trl
- Repositorio de Transformers: https://github.com/huggingface/transformers

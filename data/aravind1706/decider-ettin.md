# aravind1706/decider-ettin

## Resumen

Decider Ettin 68M es un modelo encoder-only de 68 millones de parámetros especializado en toma de decisiones estructurada. Lo desarrolla el usuario de Hugging Face aravind1706 y se obtiene por fine-tuning del Ettin Encoder 68M (jhu-clsp) sobre el dataset BEV Decision 150K. Resuelve un problema concreto: clasificar decisiones en tres formatos distintos (elección entre opciones, veredicto binario sí/no y puntuación en escala) a partir de un estado y una pregunta.

Su rasgo diferencial es el despliegue: el modelo se exporta a ONNX (opset 18) y se cuantiza a INT8 para ejecutarse íntegramente en el navegador mediante ONNX Runtime Web con backend WASM. El modelo se descarga una vez, se cachea en IndexedDB y no requiere servidor para inferencia, lo que lo hace relevante para aplicaciones web con requisitos de privacidad o de coste cero en servidor.

La arquitectura es un transformer encoder de 68M de parámetros con tres cabezas de salida (choice, noul y score) y un vocabulario BPE con 13 tokens especiales entrenados. La longitud máxima de secuencia en entrenamiento fue de 2048 tokens. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (Ettin Encoder 68M) con tres cabezas de clasificación |
| Parámetros totales | 68M (modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantización | INT8 (exportado a ONNX); el modelo base admite otras, pero el repo solo distribuye INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18), fichero `model_int8.onnx` de 67,3 MB |

## Arquitectura y entrenamiento

El modelo parte de Ettin Encoder 68M, un transformer encoder-only. Sobre él se añaden tres cabezas de clasificación que se activan según la estructura de la secuencia de entrada: `choice_logits` para elegir entre hasta 10 opciones, `noul_logits` para un veredicto binario sí/no y `score_logits` para puntuar en una escala de hasta 7 niveles. Las cabezas no usadas emiten un valor centinela enmascarado (mínimo de float32).

El entrenamiento se realizó sobre el dataset BEV Decision 150K, compuesto por escenarios de decisión sintéticos. Se usaron dos épocas con learning rate de 1e-5 para el encoder y 2,5e-4 para las cabezas, con longitud máxima de secuencia de 2048. No se menciona en la información disponible el uso de RLHF, DPO ni el número total de tokens de entrenamiento. La innovación técnica principal es el formato de entrada estructurado con marcadores especiales preentrenados en el vocabulario (`[DECISION]` id 50368, `[STATE]` id 50369, `[QUESTION]` id 50370 y `[OPT_0]`–`[OPT_9]` ids 50371–50380), que no deben recrearse en tiempo de ejecución. El grafo ONNX acepta entradas adicionales de posicionamiento (`decision_pos`, `option_pos`, `option_mask`, `score_n`) que permiten localizar los marcadores en la secuencia.

## Capacidades

- Clasificación de decisión por elección entre hasta 10 opciones (`choice_logits`).
- Veredicto binario sí/no (`noul_logits`).
- Puntuación en escala de hasta 7 niveles (`score_logits`).
- Procesamiento de secuencias estructuradas estado + pregunta + opciones con marcadores especiales.
- Inferencia en navegador mediante ONNX Runtime Web (WASM), con caché en IndexedDB.
- Ejecución en Python mediante onnxruntime como referencia.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible en la información proporcionada.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Asistentes de decisión en aplicaciones web: el modelo puede clasificar opciones en tiempo real dentro del navegador, sin enviar datos a un servidor, lo que resulta adecuado para decisiones con información sensible del usuario.
- Herramientas de priorización de tareas: dado un estado (por ejemplo, carga de trabajo y plazos) y una pregunta, el modelo elige entre opciones predefinidas; su tamaño de 67,3 MB permite cargarlo en una sola visita.
- Formularios inteligentes con veredicto binario: uso de la cabeza noul para responder sí/no a preguntas de elegibilidad o validación a partir de un estado textual, con latencia baja al ejecutarse localmente.
- Sistemas de encuestas y evaluación con escala: la cabeza score permite puntuar respuestas o escenarios en hasta 7 niveles, útil para clasificar feedback o prioridades.
- Demos y prototipos sin backend: el modelo se integra en una web estática con ONNX Runtime Web, lo que reduce costes de infraestructura para validar ideas de producto.
- Aplicaciones con requisitos de privacidad: al ejecutarse íntegramente en el cliente, los datos del estado y las opciones no salen del dispositivo, lo que encaja en entornos con restricciones de tratamiento de datos.
- Clasificación por lotes en Python: mediante onnxruntime se puede usar como clasificador de decisiones en pipelines offline, aunque el repo está optimizado para el navegador.

## Benchmarks y rendimiento

Métricas de entrenamiento publicadas en la model card:

| Métrica | Época 1 | Época 2 |
|---|---|---|
| Precisión choice | 62,5 % | 65,8 % |
| Precisión noul | 81,3 % | 83,2 % |
| Precisión score | 57,5 % | 61,6 % |
| MAE de valor esperado (score) | 0,727 | 0,645 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero INT8 ocupa 67,3 MB; la inferencia en CPU o WASM no requiere GPU.
- GPU recomendadas: no necesarias; cualquier GPU con soporte de onnxruntime puede acelerar la inferencia, pero el caso de uso objetivo es CPU/navegador.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Despliegue: ONNX Runtime Web (WASM) en navegador, onnxruntime en Python; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card advierte de que la inferencia WASM monohilo es lenta en secuencias superiores a ~512 tokens; no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Despliegue |
|---|---|---|---|---|---|
| Decider Ettin 68M | 68M | 2048 | Clasificación de decisiones (3 cabezas) | Apache 2.0 | ONNX INT8, navegador |
| Ettin Encoder 68M (base) | 68M | no disponible | Encoder general | no disponible | safetensors/PyTorch |
| Clasificadores BERT-base fine-tuned | ~110M | 512 | Clasificación de texto general | variable | PyTorch/ONNX |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- La inferencia WASM monohilo es lenta en secuencias superiores a ~512 tokens.
- La cuantización INT8 reduce el tamaño 4× respecto a FP32 a costa de cierta precisión.
- El modelo se entrenó con escenarios de decisión sintéticos; no se ha evaluado su calibración en el mundo real.
- Los tokens especiales tienen IDs fijos y no deben añadirse ni recrearse en tiempo de ejecución.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Ettin Encoder 68M.
- Solo se distribuye la variante INT8; no hay pesos FP32 en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aravind1706/decider-ettin
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Dataset: https://huggingface.co/datasets/avbiswas/bev-decision-150K
- Aplicación web: https://decider-ai.pages.dev/

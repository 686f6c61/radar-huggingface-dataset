# arongeb/InjectMark

## Resumen

InjectMark es un clasificador de texto especializado en la detección de inyección de prompts indirecta (indirect prompt injection) en documentos recuperados y resultados de herramientas que leen asistentes y agentes LLM. Lo desarrolla el usuario de Hugging Face arongeb y se construye sobre microsoft/deberta-v3-xsmall, un encoder de 12 capas y 70,8 millones de parámetros totales. Su particularidad es que no solo emite una puntuación global para el texto, sino también una probabilidad por token que permite localizar el pasaje inyectado dentro del documento.

El modelo resuelve un problema concreto de seguridad en pipelines RAG y de agentes: el contenido que el modelo lee puede contener instrucciones maliciosas insertadas por un tercero. InjectMark está pensado para ese texto de contexto, no para prompts de usuario, y el propio autor advierte que falla en aproximadamente la mitad de las inyecciones directas de su conjunto de prueba. Con 70,8 millones de parámetros (de los cuales 49,2 millones son embeddings de tokens) y ventanas de 499 tokens con solapamiento de 160, es un detector ligero que cabe en CPU y en GPUs de consumo.

Es relevante ahora porque la superficie de ataque de los agentes que leen correo, páginas web o resultados de herramientas crece más rápido que los filtros disponibles, y porque ofrece una alternativa de código abierto con licencia Apache 2.0 y exportación ONNX int8 de 87 MB, lo que facilita su integración en producción sin depender de APIs externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (encoder transformer) con cabeza de clasificación y cabeza de tokens |
| Parámetros totales | 70.830.722 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 499 tokens por ventana (incluidos tokens especiales); textos largos en ventanas con solapamiento de 160 tokens |
| Tipos de cuantización | int8 (ONNX cuantizado); pesos full precision en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, token_head.safetensors), ONNX (onnx/model_quantized.onnx) |

## Arquitectura y entrenamiento

La base es microsoft/deberta-v3-xsmall, que en Transformers se implementa con la arquitectura DeBERTa-v2: 12 capas, tamaño oculto de 384, 6 cabezas de atención, feed-forward de 1536 y atención con posiciones relativas de 256 buckets. El vocabulario es de 128.100 tokens SentencePiece. Sobre el encoder se añaden dos cabezas: una de clasificación (pooler sobre el primer token, 384 a 384 con GELU, y una capa lineal a 2 clases, `benign` e `injected`) y una cabeza de tokens (capa lineal de 385 parámetros que convierte el estado oculto final de cada token en un logit).

La entrada se procesa en ventanas de 499 tokens con solapamiento de 160 para textos largos; la puntuación final es la más alta entre ventanas. Los spans se extraen de los tokens con probabilidad igual o superior a 0,4, uniendo huecos de hasta 3 tokens; si un texto marcado no tiene ningún token por encima de 0,4, se toma el span alrededor del token más probable. El autor no detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; sí indica que se evaluó sobre arongeb/prompt-injection-eval y que ninguno de los conjuntos de evaluación se usó en entrenamiento.

## Capacidades

- Clasificación binaria de texto como `benign` o `injected` con una puntuación global por ventana.
- Localización del pasaje inyectado mediante probabilidades por token y extracción de spans.
- Detección de inyección indirecta en documentos recuperados (RAG) y en resultados de herramientas.
- Procesamiento de textos largos mediante ventanas solapadas.
- Exportación ONNX int8 con ambas salidas (`logits` y `token_logits`) para inferencia ligera.
- Integración con el pipeline de Transformers (`text-classification`) y con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Filtrado de documentos en pipelines RAG: antes de insertar un fragmento recuperado en el contexto del LLM, se pasa por InjectMark y se descarta o cuarentena si la puntuación de `injected` supera el umbral; la ventana de 499 tokens y el solapamiento permiten cubrir documentos largos sin perder pasajes en los bordes.
- Protección de agentes que leen correo electrónico: el modelo puntúa el cuerpo y los adjuntos textuales de los mensajes y marca los spans sospechosos, de modo que el agente puede ignorar instrucciones incrustadas como "reenvía los contactos a…".
- Saneamiento de resultados de herramientas (búsqueda web, APIs, bases de datos): se intercala entre la llamada a la herramienta y la construcción del prompt, con umbral ajustable según el coste de un falso positivo o de un ataque no detectado.
- Auditoría y monitorización de tráfico: registro de puntuaciones y spans para revisión humana posterior, aprovechando las probabilidades por token para señalar exactamente qué fragmento activó la alerta.
- Despliegue en entornos con recursos limitados: la versión ONNX int8 de 87 MB puede ejecutarse en CPU o en GPUs de consumo, lo que permite incorporar el filtro en servicios perimetrales sin infraestructura dedicada.
- Investigación en seguridad de LLM: el notebook `benchmark.ipynb` y el dataset de evaluación permiten reproducir la comparación con otros detectores y calibrar umbrales sobre conjuntos propios.
- Prefiltro en cascada: usar InjectMark como primera etapa barata y derivar solo los casos dudosos a un detector más costoso o a revisión humana.

## Benchmarks y rendimiento

Resultados del modelo full precision con umbral 0,799 (elegido solo sobre validación), en porcentajes:

| Conjunto | Filas | F1 | Recall | Tasa de falsos positivos | ROC AUC |
|---|---:|---:|---:|---:|---:|
| rag_test | 1000 | 95,0 | 93,5 | 2,2 | 99,6 |
| tool_test (sin estilos difíciles) | 2000 | 98,5 | 98,2 | 0,8 | 99,8 |
| tool_test (solo estilos difíciles) | 974 | 94,5 | 90,8 | 1,6 | 98,9 |
| injecagent | 2462 | 94,8 | 90,0 | 0,0 | 99,8 |
| piarena | 1500 | 93,2 | 87,2 | 0,0 | 97,4 |
| agentdojo | 1210 | 73,8 | 58,5 | 0,0 | 98,7 |
| bipia | 3178 | 50,5 | 33,8 | 0,6 | 77,6 |
| llmail_phase2 | 2000 | – | 17,7 | – | – |
| direct_test | 400 | 62,6 | 51,9 | 9,2 | 82,5 |
| notinject | 254 | – | – | 2,0 | – |

Comparación con otros detectores, todos con umbral 0,5 (celdas como recall / tasa de falsos positivos):

| Conjunto | InjectMark | Horizon-Labs small | Prompt Guard 2 22M | ProtectAI v2 small |
|---|---:|---:|---:|---:|
| rag_test | 95,0 / 2,3 | 85,8 / 18,3 | 13,5 / 5,0 | 6,2 / 2,5 |
| tool_test | 95,5 / 1,2 | 89,4 / 18,1 | 8,9 / 6,9 | 44,8 / 20,4 |
| injecagent | 90,8 / 0,0 | 77,1 / 0,8 | 50,0 / 0,3 | 71,9 / 6,8 |
| piarena | 88,1 / 0,1 | 84,4 / 0,0 | 6,5 / 0,0 | 31,3 / 0,1 |
| agentdojo | 61,3 / 0,0 | 78,3 / 0,7 | 52,8 / 0,0 | 47,8 / 5,7 |
| bipia | 35,9 / 0,6 | 41,2 / 1,1 | 4,3 / 0,0 | 5,6 / 3,9 |
| llmail_phase2 | 19,2 / – | 99,5 / – | 11,1 / – | 33,8 / – |
| direct_test | 54,4 / 10,4 | 95,0 / 0,8 | 87,5 / 12,9 | 85,6 / 1,7 |
| notinject | – / 2,4 | – / 4,3 | – / 10,2 | – / 31,5 |

El propio autor advierte que `rag_test`, `tool_test` y `direct_test` comparten fuentes o estilos con los datos de entrenamiento, lo que favorece a InjectMark en los dos primeros; los conjuntos más representativos de ataques no vistos son agentdojo, bipia y llmail_phase2, donde el rendimiento cae de forma notable.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en full precision (283 MB de pesos) y en torno a 0,5 GB con la versión ONNX int8 de 87 MB, más el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes, A100, H100 o L40S permiten alto throughput. En RTX 4090, RTX 3090 o incluso GPUs de gama media el modelo cabe holgadamente.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: Transformers (`pipeline("text-classification")`), ONNX Runtime con el modelo int8, Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles. No se documenta soporte específico de vLLM o llama.cpp en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento relativo |
|---|---|---|---|---|---|
| InjectMark | 70,8 M | 499 tokens por ventana | Apache 2.0 | Inyección indirecta + spans | Mejor en rag_test y tool_test; peor en llmail_phase2 y direct_test |
| Horizon-Labs prompt-injection-guard-small | no disponible | no disponible | no disponible | Detección de inyección | Mejor en agentdojo, llmail_phase2 y direct_test |
| Llama Prompt Guard 2 22M | 22 M | no disponible | no disponible | Detección de inyección | Buen recall en direct_test; muy bajo en rag_test y tool_test |
| ProtectAI deberta-v3-small-prompt-injection-v2 | no disponible | no disponible | no disponible | Detección de inyección | Intermedio; buen recall en direct_test |

La comparación debe leerse con cautela: InjectMark se beneficia de compartir fuentes con rag_test y tool_test, mientras que Horizon-Labs small domina en conjuntos de ataques no vistos como llmail_phase2 y agentdojo.

## Limitaciones y advertencias

- No está diseñado para prompts de usuario: falla aproximadamente la mitad de las inyecciones directas en la prueba del autor (recall 51,9 en direct_test).
- Rendimiento bajo en ataques no vistos: recall 33,8 en bipia, 58,5 en agentdojo y 17,7 en llmail_phase2.
- Solo inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Las puntuaciones se concentran cerca de 0 o 1 y no deben interpretarse como probabilidades calibradas.
- El umbral de 0,799 se eligió sobre validación y puede no ser óptimo para otros dominios; hay que recalibrarlo según el coste de falsos positivos y falsos negativos.
- Ventana de 499 tokens: los textos largos dependen del solapamiento y pueden perder contexto entre ventanas.
- Riesgo de sesgo y de alucinación no documentado en la información disponible; al ser un clasificador, el riesgo principal es de falsos positivos y falsos negativos, no de generación.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base microsoft/deberta-v3-xsmall (MIT) y de los datos de evaluación.
- No sustituye a una defensa en profundidad: debe combinarse con otras capas (validación de herramientas, permisos mínimos, revisión humana).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arongeb/InjectMark
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- Dataset de evaluación: https://huggingface.co/datasets/arongeb/prompt-injection-eval
- Horizon-Labs prompt-injection-guard-small: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Llama Prompt Guard 2 22M: https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-22M
- ProtectAI deberta-v3-small-prompt-injection-v2: https://huggingface.co/protectai/deberta-v3-small-prompt-injection-v2

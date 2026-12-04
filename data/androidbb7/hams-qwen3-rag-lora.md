# AndrOidBB7/hams-qwen3-rag-lora

## Resumen

hams-qwen3-rag-lora es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen3-4B, desarrollado por el usuario AndrOidBB7 como parte del sistema "Hams RAG", una canalización de generación aumentada por recuperación (RAG) autoalojada para árabe e inglés. El adaptador se ha entrenado específicamente para producir respuestas fundamentadas en el contexto recuperado, con citas en formato `[n]` y con la capacidad de abstenerse emitiendo el centinela exacto `NOT_FOUND` cuando la respuesta no está en el contexto.

El modelo resuelve un problema concreto: mejorar la fidelidad y el estilo de las respuestas en un sistema RAG bilingüe árabe-inglés, reduciendo alucinaciones en preguntas respondibles y forzando la abstención cuando la información no está disponible. El adaptador tiene 33 millones de parámetros y se aplica sobre las proyecciones q/k/v/o/gate/up/down del transformer Qwen3-4B, que opera en modo no-thinking.

La relevancia de esta ficha es doble: por un lado documenta un adaptador pequeño y desplegable en hardware modesto (una Tesla T4); por otro, sus propios benchmarks muestran que el adaptador no forma parte de la configuración recomendada del sistema, ya que aunque mejora la cercanía estilística a las referencias, empeora la relevancia de respuesta, la precisión de citas y la tasa de falsas abstenciones respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer Qwen3-4B, modo no-thinking |
| Parametros totales | 33M parámetros del adaptador; modelo fusionado 4B en FP16 (8 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.072 tokens de longitud máxima de entrenamiento; contexto del base Qwen3-4B no especificado en la información |
| Tipos de cuantizacion | Base NF4 con doble cuantización durante entrenamiento; despliegue con Qwen3-4B-AWQ y FP16 fusionado |
| Idiomas soportados | árabe (ar), inglés (en) |
| Licencia | Apache-2.0 (uso comercial permitido) |
| Formato de pesos | safetensors (adaptador PEFT); modelo fusionado en FP16 |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el modelo base Qwen3-4B en modo no-thinking. La configuración LoRA usa r = 16, alpha = 32, dropout 0.05, aplicada sobre las proyecciones q/k/v/o/gate/up/down, lo que resulta en 33M parámetros de adaptador. El objetivo de entrenamiento es entropía cruzada solo sobre la completación (completion-only cross-entropy) de respuestas fundamentadas con citas `[n]` o el centinela exacto `NOT_FOUND`.

Los datos de entrenamiento son 804 ejemplos estilo RAFT construidos a partir del sistema de recuperación real ya afinado, usando el prompt de servicio. Incluyen casos respondibles, de confusión (confuser), no respondibles y peticiones explícitas de idioma. Los hiperparámetros son: 2 épocas, batch 1 con acumulación de gradiente 16, LR 2e-4 con decaimiento coseno, warmup 0.03, longitud máxima 3.072, AdamW paginado de 8 bits y semilla 42. El entrenamiento se realizó en una sola Tesla T4 durante 95,9 minutos, con una pérdida de validación final de 0.506.

Para los benchmarks, el adaptador se fusionó en el Qwen3-4B FP16 mediante `scripts/merge_lora.py` y se sirvió con vLLM 0.9.2 en una T4. La ruta L4 carga el adaptador en tiempo de ejecución sobre Qwen3-4B-AWQ.

## Capacidades

- Generación de texto conversacional bilingüe árabe-inglés en el contexto de RAG.
- Respuestas fundamentadas en el contexto recuperado con citas en formato `[n]`.
- Abstención controlada mediante el centinela exacto `NOT_FOUND` cuando la respuesta no está en el contexto.
- Manejo de preguntas respondibles, confusoras y no respondibles (entrenado explícitamente con estos casos).
- Cumplimiento de peticiones explícitas de idioma (language-request cases).
- Modo no-thinking del modelo base (sin etiquetas think).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente bilingüe árabe-inglés sobre base de conocimiento: el adaptador se integra en la canalización RAG con recuperación afinada y genera respuestas con citas `[n]` que permiten al usuario verificar la fuente, con abstención cuando la respuesta no está en la base.
- Asistente interno de documentación técnica: desplegado sobre Qwen3-4B-AWQ en una GPU L4, responde consultas sobre manuales y políticas con citas a los fragmentos recuperados, limitando la longitud de respuesta a 160 tokens.
- Preguntas frecuentes reguladas con trazabilidad: la exigencia de citas `[n]` y el centinela `NOT_FOUND` permiten auditar qué fragmento sustenta cada afirmación y detectar cuándo el sistema prefiere no responder.
- Búsqueda semántica conversacional ("Smart AI Search"): el adaptador se ha evaluado en este escenario con la misma recuperación y prompt que el modelo base, por lo que sirve como referencia para comparar configuraciones de generación.
- Filtro de abstención en pipelines de compliance: el centinela `NOT_FOUND` puede usarse como señal programática para derivar la consulta a un humano, aunque debe calibrarse por su mayor tasa de falsas abstenciones (9,5% frente a 5,9% del base).
- Prototipado e investigación en hardware modesto: el adaptador de 33M parámetros y el modelo fusionado de 8 GB en FP16 caben en una T4, lo que facilita experimentar con QLoRA y RAG bilingüe sin infraestructura grande.
- Evaluación de estilo de respuesta: dado que el adaptador acerca el estilo a las referencias (chrF +12,9), puede usarse para estudiar el equilibrio entre fidelidad y estilo en sistemas RAG.

## Benchmarks y rendimiento

Resultados en el split de test de "Smart AI Search", con la misma recuperación y prompt para ambos modelos:

| Metrica | Qwen3-4B base | Con adaptador |
|---|---|---|
| Faithfulness (juez) | 0.912 | 0.915 |
| Tasa de alucinación en preguntas respondibles | 0.184 | 0.152 |
| Relevancia de respuesta (juez) | 0.875 | 0.766 |
| Precisión / recall de citas | 0.857 / 0.834 | 0.740 / 0.736 |
| F1 de not-found / tasa de falsa abstención | 0.571 / 5,9% | 0.419 / 9,5% |
| Corrección de idioma | 0.996 | 1.000 |
| chrF / ROUGE-L frente a referencias | 36,7 / 0,355 | 47,6 / 0,482 |

Ablación (misma recuperación afinada, con y sin adaptador): sin el adaptador la relevancia de respuesta es 0.887 frente a 0.766, la precisión/recall de citas 0.835/0.827 frente a 0.740/0.736 y las falsas abstenciones 3,2% frente a 9,5% (p ≤ 0,003 en cada caso), con la misma faithfulness (0.916 frente a 0.915). La única ganancia significativa del adaptador es la cercanía al estilo de referencia (chrF +12,9).

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 33M parámetros (unos 66 MB en FP16); el modelo fusionado en FP16 ocupa 8 GB. Con Qwen3-4B-AWQ la huella es menor, aunque la información no especifica la cifra exacta.
- GPU recomendadas: Tesla T4 para entrenamiento y servicio (validado); L4 para servicio con AWQ y carga del adaptador en tiempo de ejecución.
- Cabe en GPU de consumo: el modelo fusionado en FP16 (8 GB) encaja en GPUs de consumo con al menos 8-10 GB de VRAM, como una RTX 3060 de 12 GB o superior; con cuantización AWQ el requisito baja, aunque no se documenta la cifra.
- Opciones de despliegue: vLLM 0.9.2 (validado en T4 con el modelo fusionado); carga del adaptador PEFT en tiempo de ejecución sobre Qwen3-4B-AWQ (ruta L4). La información no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hams-qwen3-rag-lora | 33M (adaptador) sobre Qwen3-4B | 3.072 en entrenamiento | RAG bilingüe árabe-inglés con citas y abstención | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta información | Generación general, modo thinking/no-thinking | Apache-2.0 | Hugging Face |
| Adaptadores RAG genéricos | no disponible | no disponible | RAG monoidioma | variable | Hugging Face |

La comparación directa más relevante es con el propio modelo base Qwen3-4B, cuyos resultados se recogen en la tabla de benchmarks: el adaptador reduce la alucinación (0.152 frente a 0.184) y mejora chrF/ROUGE-L, pero empeora relevancia, precisión de citas y falsas abstenciones. No se dispone de datos de otros adaptadores RAG comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador ha aprendido el estilo corto de una sola cita de sus objetivos de entrenamiento y se abstiene con más frecuencia que el modelo base (9,5% de falsas abstenciones frente a 5,9%).
- Las respuestas están limitadas a 160 tokens.
- El autor indica explícitamente que el adaptador no forma parte de la configuración recomendada (`ft_retrieval`) hasta que se reentrene.
- Empeora la relevancia de respuesta (0.766 frente a 0.875) y la precisión/recall de citas (0.740/0.736 frente a 0.857/0.834) respecto al base.
- El F1 de not-found baja de 0.571 a 0.419.
- Solo se ha entrenado con 804 ejemplos, lo que limita la generalización.
- Idiomas limitados a árabe e inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación persistente: la tasa en preguntas respondibles sigue siendo del 15,2%.
- Licencia Apache-2.0 permite uso comercial, pero el comportamiento degradado en métricas clave desaconseja su uso en producción sin reentrenamiento.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndrOidBB7/hams-qwen3-rag-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/AndrOidBB7/hams-kb-rag
- Repositorio del proyecto (código, datos y benchmarks): https://github.com/andrew-adel-labib/hams-rag
- Resultados antes/después: https://github.com/andrew-adel-labib/hams-rag/blob/main/results/before_after.md
- Ablación de componentes: https://github.com/andrew-adel-labib/hams-rag/blob/main/results/ablation.md
- Análisis de errores: https://github.com/andrew-adel-labib/hams-rag/blob/main/results/error_analysis.md
- Script de fusión LoRA: https://github.com/andrew-adel-labib/hams-rag/blob/main/scripts/merge_lora.py

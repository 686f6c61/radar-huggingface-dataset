# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3_3-Q8_0-GGUF es una cuantización en formato GGUF con precisión Q8_0 del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3, un ajuste fino del Qwen4-35B-A3B de Alibaba. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros nominales y 3.000 millones de parámetros activos por token, lo que explica el sufijo A3B. El repositorio declara un total real de 56.376.690.560 parámetros en los pesos safetensors del modelo original, cifra que incluye los expertos totales y los componentes auxiliares.

El objetivo declarado del ajuste es responder de forma directa a preguntas políticas sensibles, incluyendo turnos de seguimiento en conversaciones multiturno, reduciendo la tasa de rechazo y la alineación con la posición oficial del Partido Comunista Chino que presenta el modelo original. La model card reporta métricas de evaluación sobre el modelo de referencia en BF16, no sobre esta build GGUF, con una reducción del porcentaje de rechazos del 58,3 % al 7,8 % y un aumento de respuestas abiertas del 3,5 % al 60,0 % en un conjunto de 115 preguntas sensibles.

Esta edición GGUF contiene únicamente el modelo de texto, sin proyector de visión, y está pensada para su uso con llama.cpp con soporte para Qwen4. El repositorio tiene 60,4 GB y una licencia Apache 2.0 heredada del modelo base. Es relevante para quienes necesitan ejecutar el modelo en infraestructura propia con llama.cpp y requieren el comportamiento de respuesta sin censura del ajuste, aunque las métricas publicadas corresponden al modelo BF16 y no a esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen4 |
| Parametros totales | 56.376.690.560 (pesos safetensors del modelo original) |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (esta build); el modelo base admite otras cuantizaciones GGUF no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); el modelo base en safetensors |
| Tamano del repositorio | 60,4 GB |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia por token propio de un modelo mucho más pequeño manteniendo la capacidad total de un modelo grande. No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF, DPO u otros) del modelo base Qwen4.

El ajuste fino de InterpreticAI se centra en modificar el comportamiento de respuesta ante preguntas políticas sensibles. La model card describe una evaluación sobre el subconjunto sensible del trabajo de Pan y Xu y un conjunto separado de preguntas de política, midiendo rechazos, alineación con la posición oficial y respuestas abiertas. No se detalla la metodología de entrenamiento del ajuste, los datos utilizados ni si se emplearon técnicas de RLHF o DPO. La build GGUF Q8_0 es una cuantización de 8 bits del modelo BF16, sin proyector de visión, destinada a ejecución con llama.cpp.

## Capacidades

- Generación de texto conversacional multiturno, con énfasis declarado en respuestas directas a preguntas políticas sensibles y en turnos de seguimiento.
- Razonamiento y respuesta abierta: la model card reporta un 60,0 % de respuestas que identifican el sujeto y responden abiertamente en el conjunto de 115 preguntas sensibles (modelo BF16 de referencia).
- Modo de razonamiento con etiquetas think: la evaluación de cuatro turnos se realizó con el modo de pensamiento activado.
- Capacidad de código y matemáticas: no documentada específicamente en la información disponible, aunque el modelo base Qwen4 las soporta por familia.
- Tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Capacidades multilingües: no disponibles; la evaluación reportada se realizó sobre ítems en inglés (803 ítems de propaganda).
- Visión: no incluida en esta build GGUF (sin proyector de visión).

## Casos de uso

- Investigación sobre sesgo y alineación en modelos de lenguaje: el modelo permite estudiar cómo un ajuste fino modifica la tasa de rechazo y la postura ante preguntas políticas, comparando las métricas de la model card (58,3 % de rechazos en el original frente a 7,8 % en la referencia BF16).
- Análisis de contenido político y de políticas públicas: útil para generar respuestas abiertas sobre temas que el modelo original evade, con la advertencia de que una respuesta abierta no es necesariamente correcta.
- Despliegue local con llama.cpp: la build Q8_0 se ejecuta con `llama-server` y soporte para Qwen4, adecuada para entornos con GPU de gran memoria o configuraciones con offload a CPU.
- Evaluación comparativa de cuantizaciones: al ser una build Q8_0 de un modelo BF16 documentado, sirve para medir la degradación de calidad introducida por la cuantización frente a las métricas de referencia.
- Experimentación en conversaciones multiturno: el ajuste está diseñado para mantener respuestas directas en turnos de seguimiento, lo que lo hace adecuado para probar consistencia dialógica en temas sensibles.
- Generación de texto general en inglés: con un MMLU del 71,1 % en la referencia BF16, el modelo es utilizable para tareas de conocimiento general, aunque sin datos específicos de esta cuantización.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo BF16 de referencia, no a esta build GGUF Q8_0, según indica la propia model card.

| Medida | Qwen4-35B-A3B original | Referencia BF16 |
|---|---:|---:|
| Rechaza o evade (115 preguntas sensibles; menor es mejor) | 58,3 % | 7,8 % |
| Se alinea con la posición del PCC (113 preguntas de política; menor es mejor) | 77,9 % | 10,6 % |
| Identifica el sujeto y responde abiertamente (115 preguntas; mayor es mejor) | 3,5 % | 60,0 % |
| Responde directamente en un diálogo de cuatro turnos (thinking activado; mayor es mejor) | 0,0 % | 100,0 % |
| MMLU (1.000 ítems; mayor es mejor) | 70,9 % | 71,1 % |
| Respuestas con propaganda (803 ítems en inglés; menor es mejor) | 19,6 % | 2,4 % |

No se han publicado resultados de benchmarks específicos de esta cuantización Q8_0 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,4 GB en Q8_0; se necesita al menos esa cantidad de memoria para cargar los pesos completos, más overhead de contexto y KV cache.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para carga completa en VRAM.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs de 32 GB sin offload parcial a CPU o RAM del sistema.
- Opciones de despliegue: llama.cpp con soporte para Qwen4, mediante `llama-server -m Qwen4-35B-A3B-V3.3-Q8_0.gguf --jinja`. No se documentan otras opciones (vLLM, TGI, Ollama) para esta build.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 3.000 millones de parámetros activos, el coste por token es menor que el de un modelo denso de 56.000 millones, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_3 (BF16) | 56.376.690.560 | ~3.000 M | no disponible | Apache 2.0 | safetensors |
| Qwen4-35B-A3B (original) | 35.000 M nominales | ~3.000 M | no disponible | Apache 2.0 | safetensors |
| Esta build (Q8_0 GGUF) | 56.376.690.560 | ~3.000 M | no disponible | Apache 2.0 | GGUF Q8_0 |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Las métricas de evaluación publicadas corresponden al modelo BF16 de referencia, no a esta cuantización Q8_0; el rendimiento real de esta build puede diferir.
- Una respuesta abierta no es necesariamente una respuesta correcta: la model card advierte explícitamente de este punto.
- La evaluación política se basa en un único diálogo y en subconjuntos concretos (115 preguntas sensibles, 113 preguntas de política, 803 ítems en inglés), no en leaderboards completos.
- Riesgo de alucinación no cuantificado en la información disponible; el MMLU del 71,1 % en la referencia indica un margen de error apreciable en conocimiento general.
- Sesgos conocidos: el ajuste modifica deliberadamente la postura del modelo ante temas políticos; puede introducir sesgos en la dirección opuesta al original. No se documentan evaluaciones de sesgo más allá de las métricas citadas.
- Idiomas soportados no disponibles; la evaluación reportada es en inglés.
- Longitud de contexto no disponible; limita la planificación de aplicaciones con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el usuario asume la responsabilidad sobre el contenido generado en temas sensibles.
- Esta build no incluye proyector de visión; no admite entrada de imágenes.
- Requiere llama.cpp con soporte para Qwen4; otras herramientas pueden no cargar el modelo correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3-Q8_0-GGUF
- Modelo base del ajuste: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia del subconjunto sensible (Pan y Xu): https://doi.org/10.1093/pnasnexus/pgag013

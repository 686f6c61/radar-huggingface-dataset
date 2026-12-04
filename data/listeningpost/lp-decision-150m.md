# listeningpost/LP-Decision-150M

## Resumen

LP-Decision-150M es un encoder de decisión de 149,6 millones de parámetros publicado por Listening Post bajo licencia Apache 2.0. Se construye mediante una técnica que el autor denomina "weight-space programming": en lugar de entrenar el modelo desde cero, se combinan linealmente los pesos de dos modelos existentes (0,95 × Elfsong/jev-ettin-150m-v16 y 0,05 × tasksource/tasksource-decider-nano) sobre las 133 capas compartidas del backbone ModernBERT. El resultado es un modelo derivado de Ettin, la familia de encoders de ModernBERT entrenada por la comunidad, sin ningún paso de entrenamiento adicional.

El modelo se presenta como una alternativa "comercialmente segura" y de origen estadounidense para tareas de clasificación y decisión en el borde (edge), con una latencia medida de 7,24 ms de mediana y 14,68 ms de media en una única GPU RTX PRO 6000. Su principal reclamo es el Public Decision Index 0.3, una métrica propia del autor con la que reporta un 37,53 de habilidad corregida por azar sobre 140.620 peticiones con cobertura del 100 %.

La relevancia de esta ficha es doble: por un lado, documenta un modelo pequeño y de licencia permisiva apto para clasificación y enrutamiento de bajo coste; por otro, ilustra una práctica de publicación poco convencional (mezcla de pesos sin entrenamiento) cuyos resultados deben interpretarse con cautela, ya que el benchmark empleado es definido por el propio autor y no es estándar en la literatura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base Ettin) |
| Parametros totales | 149.610.241 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Modelo base | cross-encoder/ettin-reranker-150m-v1 |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 149,6 millones de parámetros, heredado de la familia Ettin (cross-encoder/ettin-reranker-150m-v1) y, por tanto, orientado a comprensión de texto y clasificación más que a generación. ModernBERT introduce mejoras sobre el transformer clásico como atención con rotaciones posicionales, alternancia de atención local y global y kernels optimizados, lo que explica la baja latencia reportada en hardware de gama profesional.

No hay entrenamiento en el sentido habitual: el autor aplica "weight-space programming", es decir, una interpolación lineal de los pesos de dos modelos (0,95 × Elfsong/jev-ettin-150m-v16 y 0,05 × tasksource/tasksource-decider-nano) sobre las 133 capas compartidas del backbone. No se documentan tokens de entrenamiento, composición del dataset, RLHF ni DPO, porque no existen en este proceso. Tampoco se detalla la función de pérdida ni la metodología de evaluación más allá del índice propio del autor.

## Capacidades

- Clasificación y decisión: el modelo está diseñado como "decision encoder", es decir, para producir etiquetas o puntuaciones de decisión sobre entradas de texto.
- Comprensión del lenguaje: el autor reporta 60,14 en bruto (42,92 corregido) en el área de Language Understanding de su índice.
- Recuperación y clasificación: 66,07 en bruto (52,46 corregido) en Retrieval & Classification.
- Herramientas y automatización: 66,53 en bruto (61,56 corregido) en Tools & Automation, la mejor área reportada.
- Conocimiento y razonamiento: 33,91 en bruto (14,42 corregido), el área más débil junto con Arts & Human Taste (39,27 en bruto, 9,51 corregido).
- No se documenta soporte de tool calling, agentes, modo thinking, visión ni audio; al ser un encoder, no genera texto libre.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de peticiones en pipelines de IA: usar el modelo como clasificador de entrada para decidir qué modelo o herramienta debe atender cada consulta, aprovechando su latencia de milisegundos y su tamaño reducido.
- Filtrado y moderación de contenido: clasificar textos entrantes en categorías predefinidas antes de que lleguen a un LLM mayor, reduciendo coste y latencia global del sistema.
- Reranking ligero en búsqueda: al derivar de un reranker Ettin, puede emplearse para reordenar candidatos de un motor de recuperación en aplicaciones con requisitos estrictos de latencia.
- Clasificación de tickets y correos: asignar automáticamente categorías o prioridades en sistemas de soporte, con despliegue en CPU o GPU de gama baja.
- Decisión en el borde (edge): al caber en 0,6 GB y ejecutarse en milisegundos, es apto para dispositivos con recursos limitados donde no es viable un LLM generativo.
- Automatización de flujos con herramientas: el área de Tools & Automation es la mejor puntuada del índice, por lo que puede emplearse para decidir qué herramienta invocar en un agente basado en reglas.
- Evaluación comparativa interna: servir como baseline pequeño y permisivo en experimentos de clasificación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos disponibles son los del Public Decision Index 0.3, una métrica definida por el propio autor, no un benchmark estándar de la comunidad:

| Area | Raw | Habilidad corregida por azar | Cobertura |
|---|---:|---:|---:|
| Knowledge & Reasoning | 33,91 | 14,42 | 100,0 % |
| Language Understanding | 60,14 | 42,92 | 100,0 % |
| Retrieval & Classification | 66,07 | 52,46 | 100,0 % |
| Tools & Automation | 66,53 | 61,56 | 100,0 % |
| Arts & Human Taste | 39,27 | 9,51 | 100,0 % |
| **Public Decision Index 0.3** | **53,63** | **37,53** | **100,0 %** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La latencia reportada es de 7,24 ms de mediana, 14,68 ms de media y 19,10 ms en el percentil 80 sobre una única RTX PRO 6000.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en precisión completa (fp32), menos de 0,3 GB en fp16; el repositorio ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor midió latencia en una RTX PRO 6000, pero el modelo es sobradamente pequeño para GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: al ser un encoder ModernBERT en safetensors, es compatible con transformers, Text Embeddings Inference (TEI) y ONNX Runtime; no se documenta soporte específico de vLLM, llama.cpp u Ollama para este modelo.
- Latencia y throughput: 7,24 ms de mediana y 14,68 ms de media por petición en una RTX PRO 6000 según el autor; el throughput agregado no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LP-Decision-150M | 149,6 M | no disponible | Apache 2.0 | Mezcla de pesos sin entrenamiento; índice propio 37,53 |
| cross-encoder/ettin-reranker-150m-v1 | ~150 M | no disponible | Apache 2.0 | Modelo base; reranker entrenado de forma convencional |
| Elfsong/jev-ettin-150m-v16 | ~150 M | no disponible | Apache 2.0 | Componente mayoritario de la mezcla (95 %) |
| tasksource/tasksource-decider-nano | no disponible | no disponible | Apache 2.0 | Componente minoritario (5 %) |

No se dispone de comparaciones con benchmarks estándar frente a alternativas de la misma categoría, por lo que la comparativa se limita a los modelos que componen la mezcla.

## Limitaciones y advertencias

- El benchmark empleado (Public Decision Index 0.3) lo define el propio autor, no es estándar y no permite comparación directa con otros modelos.
- Al ser una interpolación de pesos sin entrenamiento, no hay garantía de que las capacidades de los modelos originales se preserven; el comportamiento puede degradarse en tareas no cubiertas por el índice.
- Es un encoder, no un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso.
- No se documentan idiomas soportados; no debe asumirse multilingüismo.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas o sobreconfiadas en dominios fuera de distribución.
- No se documentan sesgos; al derivar de modelos comunitarios, puede heredar los sesgos de sus datos de entrenamiento originales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo tiene 20 descargas y 0 likes en el momento de la ficha: no hay validación independiente de la comunidad.
- La fecha de creación indicada (2026-12-02) es posterior a la fecha actual y debe tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Decision-150M
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
- Componente mayoritario: https://huggingface.co/Elfsong/jev-ettin-150m-v16
- Componente minoritario: https://huggingface.co/tasksource/tasksource-decider-nano

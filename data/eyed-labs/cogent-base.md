# eyed-labs/cogent-base

## Resumen

Cogent-Base es un modelo encoder de 149 millones de parámetros desarrollado por eyed-labs, diseñado específicamente para resolver decisiones tipadas de múltiples preguntas sobre un mismo estado. A diferencia de un clasificador convencional, recibe un estado (texto libre o JSON) junto con una lista de preguntas tipadas (`choice`, `score`, `noul`) y devuelve una distribución de probabilidad sobre las opciones de cada pregunta. El estado se codifica una sola vez y se comparte entre todas las preguntas de la petición, lo que reduce el coste computacional en escenarios con muchas preguntas sobre el mismo contexto.

Es el segundo mayor de una familia de cuatro tamaños (Nano, Small, Base, Large). Deriva del encoder público `cross-encoder/ettin-reranker-150m-v1` y emplea una arquitectura de estilo ModernBERT con 22 capas, dimensión oculta 768 y 12 cabezas de atención, ejecutada bajo una máscara de atención en árbol. Está pensado para inferencia en CPU y se distribuye únicamente en fp32.

Su relevancia actual radica en el nicho que cubre: sustituir cadenas de clasificadores ad hoc en sistemas de agentes, enrutamiento y control de calidad, con una interfaz uniforme de decisiones probabilísticas y una garantía arquitectónica de independencia entre preguntas (una pregunta formulada sola obtiene la misma respuesta que formulada junto a otras, en cualquier orden). La licencia es GPL-3.0 y el modelo solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder estilo ModernBERT con máscara de atención en árbol y cabeza lectora con cross-attention |
| Parámetros totales | 149,9 M (backbone 149,0 M; cabeza lectora <1 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Estado: 2.048 tokens (con `[CLS]` y `[SEP]`); pregunta: 512 tokens; opción: 128 tokens; peticiones de más de 1.024 tokens se dividen en varias secuencias |
| Tipos de cuantización | Solo fp32 (no se publicó exportación bf16 porque no superó la comprobación de equivalencia entre pregunta aislada y conjunta) |
| Idiomas soportados | Inglés (en) |
| Licencia | GPL-3.0 (el backbone deriva de un encoder Apache-2.0) |
| Formato de pesos | safetensors (`model.safetensors` para el backbone, `head.safetensors` para la cabeza lectora), más `config.json`, `cogent.json`, tokenizador y `MANIFEST.json` con sha256 y tamaños |

## Arquitectura y entrenamiento

Cogent-Base es un encoder de 22 capas, dimensión oculta 768 y 12 cabezas de atención, construido sobre el backbone del reranker Ettin de 150 M. Una petición se serializa como una única secuencia de tokens: primero el estado, después cada pregunta seguida de sus opciones. La máscara de atención en árbol impone que el estado solo se lea a sí mismo (se codifica una vez y se comparte), que cada pregunta lea el estado y a sí misma, y que cada opción lea el estado, su propia pregunta y a sí misma, nunca otra opción ni otra pregunta. La cabeza lectora agrupa los tokens de cada opción en un vector, lo hace leer el estado agrupado mediante dos capas de cross-attention y emite un logit por opción; un softmax por pregunta produce las probabilidades finales.

Esta separación estricta de ramas garantiza que una pregunta aislada obtenga la misma respuesta que formulada en conjunto, en cualquier orden, como propiedad de la arquitectura y no de los pesos. En fp32 la diferencia entre ambos modos es solo redondeo de coma flotante: la distancia de variación total máxima medida en la familia es de 2,5e-6. El modelo se distribuye únicamente en fp32, que es determinista con el mismo número de hilos y la misma máquina. Los detalles del método de entrenamiento se remiten a un paper aún por publicar; la model card no especifica número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Todos los resultados de la familia en decisiones tipadas son de ajuste en distribución (in-distribution), no zero-shot.

## Capacidades

- Clasificación de decisiones tipadas de múltiples preguntas sobre un mismo estado, con tres tipos: `choice` (elegir entre opciones arbitrarias), `score` (escala ordenada) y `noul` (enunciado sí/no con opciones `false`/`true`).
- Acepta estados en texto libre o en JSON (cualquier valor JSON distinto de cadena se serializa a texto).
- Devuelve probabilidades normalizadas por pregunta, manteniendo el orden de las opciones y sumando 1 por pregunta.
- Sin límite en el número de preguntas ni de opciones por petición.
- Soporte opcional de descripciones por opción, que el modelo lee junto al identificador de la opción.
- Independencia exacta entre preguntas: el resultado de una pregunta no cambia por añadir o reordenar otras.
- Ejecución en CPU como objetivo de diseño; requiere el paquete `cogent` (no funciona solo con `transformers`).
- No soporta generación de texto, tool calling, agentes multi-paso, visión ni audio: es un encoder de clasificación.

## Casos de uso

- Control de calidad de trazas de agentes: dado un estado con la tarea y la última acción ejecutada, formular preguntas `choice` como "¿continuar, revisión humana o parar?" y `noul` como "¿esta traza requiere revisión humana?", obteniendo probabilidades calibradas para enrutar el flujo.
- Enrutamiento de soporte al cliente: clasificar un ticket (categoría, urgencia, necesidad de escalado) con varias preguntas tipadas sobre el mismo texto, aprovechando que el estado se codifica una sola vez.
- Moderación y políticas de contenido: evaluar un texto contra múltiples criterios simultáneamente mediante preguntas `noul` independientes, con la garantía de que añadir criterios no altera las decisiones ya tomadas.
- Puntuación de calidad en pipelines de datos: usar preguntas `score` para valorar aspectos como relevancia, coherencia o toxicidad de muestras sintéticas antes de incorporarlas a un dataset de entrenamiento.
- Decisión sobre acciones en automatización de facturación: dado un estado JSON con importes y acciones previas (por ejemplo, un reembolso emitido), decidir si la operación continúa, pasa a revisión o se detiene.
- Evaluación de respuestas en sistemas RAG: preguntas `score` y `noul` sobre la respuesta generada y el contexto recuperado para decidir si se muestra al usuario o se regenera.
- Clasificación multietiqueta en backend sin GPU: al estar pensado para CPU y en fp32 determinista, encaja en servicios con requisitos de reproducibilidad y sin aceleradores disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que todos los resultados de la familia en decisiones tipadas son de ajuste en distribución y que el paper está pendiente de publicación; no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni de tareas de clasificación comparables.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario objetivo; el modelo está diseñado para CPU. En GPU, los pesos en fp32 ocupan aproximadamente 596 MB (`model.safetensors`) más la cabeza lectora en float32.
- Tamaño en disco: 603,2 MB para la carpeta completa del modelo.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con al menos ~1 GB de memoria libre puede alojar los pesos en fp32, aunque el diseño prioriza CPU.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no hay cifras oficiales de latencia ni throughput en GPU.
- Opciones de despliegue: paquete `cogent` (https://github.com/eyed-labs/cogent-infer), con Python 3.10 o superior, `torch`, `transformers>=5.22`, `safetensors` y `numpy`. No es compatible con `transformers` por sí solo, ni se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El modelo es determinista en fp32 con el mismo número de hilos y la misma máquina.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cogent-Base | 149,9 M | Estado 2.048 tokens; pregunta 512; opción 128 | Decisiones tipadas multi-pregunta | GPL-3.0 | Hugging Face + paquete `cogent` |
| cross-encoder/ettin-reranker-150m-v1 | ~150 M | No disponible | Reranking de pares consulta-documento | No disponible en la información | Hugging Face (backbone del que deriva) |
| Laya Typed-Decisions | No disponible | No disponible | Decisiones tipadas | No disponible | Rival medido por el autor según la model card |
| Cogent-Nano / Small / Large | No disponible | No disponible | Decisiones tipadas multi-pregunta | GPL-3.0 | Hugging Face (misma familia, otros tamaños) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la model card menciona que Laya Typed-Decisions es el único rival ajustado medido por el autor, pero sin cifras publicadas en el extracto disponible.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribución; el backbone original era Apache-2.0, pero el modelo derivado se publica bajo GPL-3.0.
- Solo se distribuye en fp32; no hay versión bf16 porque no superó la comprobación de equivalencia entre pregunta aislada y conjunta.
- No funciona con `transformers` de forma aislada: requiere el paquete `cogent`, lo que añade dependencia de un repositorio externo.
- Los límites de tokens truncan por la derecha: estados de más de 2.048 tokens, preguntas de más de 512 y opciones de más de 128 pierden información sin aviso.
- Las peticiones de más de 1.024 tokens se dividen en varias secuencias, cada una con el estado completo, lo que aumenta el coste computacional.
- Todos los resultados publicados son de ajuste en distribución; no hay evidencia de rendimiento zero-shot ni de generalización fuera de la distribución de entrenamiento.
- Riesgo de alucinación no aplicable en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; no se documentan sesgos conocidos.
- Sin paper publicado ni cifras de benchmarks en la información disponible, lo que dificulta la validación independiente.
- El modelo tiene pocas descargas (25) y ningún "like" en Hugging Face, lo que sugiere adopción muy limitada y escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eyed-labs/cogent-base
- Código de inferencia: https://github.com/eyed-labs/cogent-infer
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
- Otros tamaños de la familia: https://huggingface.co/eyed-labs/cogent-nano, https://huggingface.co/eyed-labs/cogent-small, https://huggingface.co/eyed-labs/cogent-large
- Paper: pendiente de publicación según la model card (enlace por añadir)

# LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15-FP8

## Resumen

LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15-FP8 es una conversión a FP8 de un fine-tune comunitario de la familia Qwen, publicada por LTM-Lab sobre el modelo base DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored. El modelo tiene 27.781.427.952 parámetros (unos 27,8 mil millones) en formato safetensors, con licencia Apache 2.0 y pipeline declarado image-text-to-text, lo que indica que conserva una torre de visión heredada del modelo original.

Su rasgo diferencial no es el ajuste de pesos, sino la arquitectura denominada V15 episodic memory (clase `Qwen3_5V15ForConditionalGeneration`), que añade una memoria episódica persistente en disco a través de peticiones. Según la model card, los pesos FP8 son idénticos byte a byte a los de la conversión V14 del mismo proyecto; lo que cambia en V15 es la capa de memoria: se elimina el world model de V14 y se añade un mecanismo de "sueño" que reorganiza el almacén cuando el servidor está inactivo.

El modelo se sirve mediante una imagen Docker modificada de SGLang (`lovewin10/sglang-v15`), no con transformers estándar, y está etiquetado como "uncensored" y "heretic", lo que implica que se ha reducido o eliminado el alineamiento de seguridad del modelo original. Es relevante para investigadores interesados en memoria episódica persistente en LLM y en despliegues con SGLang personalizado, no como modelo de propósito general listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y capas recurrentes Gated DeltaNet, más capa MTP (multi-token prediction) y torre de visión; clase `Qwen3_5V15ForConditionalGeneration` |
| Parámetros totales | 27.781.427.952 (27,8 B) |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | FP8 (E4M3 en bloques 128×128 con factor bf16 por bloque, `weight_scale_inv`); existe versión bf16 de 51 GB |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), más `model-mtp-restored.safetensors` para la cabeza MTP y plantillas Jinja de chat |

## Arquitectura y entrenamiento

La arquitectura combina capas de atención clásica (proyecciones q/k/v/o en FP8) con capas recurrentes Gated DeltaNet, cuyas proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` también están cuantizadas en FP8. Se mantienen en bf16, siguiendo la lista `modules_to_not_convert` de Qwen, los embeddings, `lm_head`, todas las normalizaciones, la `conv1d` de Gated DeltaNet, `in_proj_a` e `in_proj_b`, `mtp.fc` y la torre de visión. Incluye una capa MTP que se usa para decodificación especulativa.

Sobre el entrenamiento de los pesos: la model card afirma explícitamente que "nothing was trained or merged" en esta conversión; se trata de una cuantización a FP8 de la conversión bf16 del proyecto V14, que a su vez deriva de un fine-tune comunitario de DavidAU sobre un modelo Qwen. No se detallan número de tokens, composición del dataset ni si hubo RLHF o DPO en las etapas previas. Los datasets referenciados en las etiquetas son DavidAU/Polar-STRICT-Datasets, DavidAU/F451-STRICT-Datasets y DavidAU/THE-DECKARD-Datasets, sin más especificación.

La innovación técnica principal es la memoria episódica V15: durante la lectura de un prompt, las claves y valores de las capas de atención se segmentan en eventos de hasta 128 tokens y se escriben en un almacén en disco, cada uno con un engram de bajo rango del estado que deja en las capas recurrentes. En una petición posterior, se lee el prompt una vez para determinar qué solicita, se recuperan por votación (una sola votación para todas las capas y cabezas) los eventos cuyas claves atraerían su atención, se componen sus engrams en el estado recurrente de la petición y se relee el prompt con las claves y valores recuperados fusionados en la atención. No se recupera texto ni se inyecta nada en el prompt. Además, cuando el servidor lleva inactivo 10 minutos por defecto, la memoria "duerme": reproduce eventos recientes, pide al propio modelo (en dos formulaciones) que determine si una nota es solo una pregunta sin respuesta y la saca de la recuperación si ambas respuestas son afirmativas, y fusiona notas duplicadas, sin escribir ni borrar nada del almacén.

## Capacidades

- Generación de texto conversacional multi-turno con memoria persistente entre peticiones y entre reinicios del servidor (el almacén está en disco).
- Recuperación de información dicha en conversaciones anteriores mediante atención aumentada, no mediante RAG textual.
- Procesamiento image-text-to-text: conserva la torre de visión del modelo base.
- Decodificación especulativa mediante la cabeza MTP incluida.
- Soporte multilingüe en 16 idiomas (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Compatibilidad con CUDA graph y prefix caching en SGLang.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- Modo "uncensored"/"heretic": el alineamiento de seguridad ha sido reducido o eliminado, lo que amplía el rango de respuestas pero elimina las salvaguardas habituales.

## Casos de uso

- Asistentes con memoria de usuario a largo plazo: el modelo recuerda hechos mencionados en conversaciones previas y los usa en peticiones nuevas sin necesidad de reinyectar el historial, gracias al almacén en disco y a la recuperación por atención.
- Investigación sobre memoria episódica en LLM: permite experimentar con recuperación por votación de eventos, engrams de bajo rango y consolidación durante el sueño, comparando con V14 y con enfoques RAG clásicos.
- Sistemas de atención al cliente con continuidad entre sesiones: un mismo cliente puede retomar una conversación días después y el modelo dispone de los eventos almacenados, siempre que el almacén no se borre.
- Análisis de documentos e imágenes combinados: la torre de visión permite procesar capturas, diagramas o documentos escaneados junto con texto en el mismo pipeline.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite medir aceleraciones en SGLang con y sin draft.
- Evaluación de seguridad y robustez de modelos sin alineamiento: útil en entornos de red teaming controlados para estudiar el comportamiento de modelos "uncensored".
- Prototipos de agentes conversacionales de larga duración: la persistencia en disco y la consolidación automática reducen la necesidad de gestionar manualmente el historial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de memoria episódica (recall, precisión de recuperación, latencia), y solo menciona que las pruebas del espejo V15 se realizaron sobre este directorio sin aportar métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan aproximadamente 28,5 GB (frente a 51 GB en bf16), a lo que hay que sumar el almacén de memoria en disco y las cachés de atención; se recomienda al menos 40 GB de VRAM para margen operativo.
- GPU recomendadas: A100 40 GB u 80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 24 GB queda por debajo de los pesos FP8 y no es suficiente sin offloading.
- No cabe en GPU consumer de 24 GB en FP8; requeriría cuantizaciones adicionales no publicadas en este repositorio.
- Despliegue: la model card especifica la imagen Docker `lovewin10/sglang-v15:nightly-dev-cu13-20260924-ffac53d7-v15`, una versión modificada de SGLang; no se garantiza funcionamiento con vLLM, llama.cpp, Ollama o TGI estándar, dado el código personalizado (`custom_code`, `auto_map`).
- Latencia y throughput: no disponibles. La doble lectura del prompt (una para decidir qué recuperar y otra con los eventos fusionados) implica un coste adicional por petición no cuantificado en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Memoria persistente | Despliegue |
|---|---|---|---|---|---|
| LTM-Lab/Qwen3.8-27B-...-v15-FP8 | 27,8 B | no disponible | Apache 2.0 | Sí (V15, en disco, con sueño) | SGLang modificado |
| LTM-Lab/Qwen3.8-27B-...-v14-FP8 | 27,8 B | no disponible | Apache 2.0 | Sí (V14, con world model) | SGLang modificado |
| LTM-Lab/Qwen3.8-27B-...-v15 (bf16) | 27,8 B | no disponible | Apache 2.0 | Sí (V15) | SGLang modificado |
| Qwen/Qwen3.5-27B-FP8 | ~27 B | no disponible | Apache 2.0 | No | SGLang/vLLM estándar |

La comparación se limita a las variantes del mismo proyecto y al modelo Qwen de referencia citado en la model card; no se dispone de datos de rendimiento para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Modelo etiquetado como "uncensored" y "heretic": carece de las salvaguardas de alineamiento habituales, con riesgo de generar contenido dañino, ilegal o sesgado; no apto para exposición directa a usuarios sin filtros externos.
- Riesgo de alucinación no evaluado; la memoria episódica puede recuperar eventos que solo se parecen superficialmente a la consulta, ya que la votación de recuperación es única para todas las capas y cabezas.
- Una pregunta almacenada sin su respuesta puede contaminar la recuperación de preguntas posteriores; el sueño intenta mitigarlo, pero solo cuando el servidor está inactivo.
- El almacén de memoria es específico de este directorio (nombrado según pesos y arquitectura) y no es compatible con el de la conversión bf16 ni con el de V14.
- Dependencia de una imagen Docker de SGLang modificada y no estándar; la portabilidad a otros motores de inferencia no está garantizada y el código personalizado (`custom_code`) requiere `trust_remote_code`.
- Longitud de contexto no documentada; no se puede planificar su uso en escenarios de contexto largo sin verificación previa.
- Sin datos de benchmarks ni de evaluación de sesgos; no se recomienda su uso en producción sin una evaluación propia.
- La licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" traslada al desplegador la responsabilidad legal y ética del contenido generado.
- El modelo base es un fine-tune comunitario de un Qwen no identificado con precisión; la trazabilidad del entrenamiento original es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15-FP8
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored
- Conversión bf16 V15: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15
- Versión V14 FP8: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v14-FP8
- Referencia de formato FP8 de Qwen: https://huggingface.co/Qwen/Qwen3.5-27B-FP8
- Imagen Docker de SGLang modificada: https://hub.docker.com/r/lovewin10/sglang-v15
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
- Dataset THE-DECKARD: https://huggingface.co/datasets/DavidAU/THE-DECKARD-Datasets

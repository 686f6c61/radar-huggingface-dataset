# anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns

## Resumen

Unsensor-qwen3.5-4b-v5-all-layers-ns es una variante del modelo Qwen/Qwen3.5-4B a la que se le ha eliminado la dirección de rechazo (refusal) directamente en los pesos mediante una técnica de abliteración en forma cerrada. Lo publica el usuario independiente anak10thn dentro de su proyecto pepebot-space, y no implica entrenamiento ni ajuste fino: es una edición algebraica de los pesos. El modelo base es un transformer denso de unos 4.540 millones de parámetros con capacidades multimodales (image-text-to-text), y esta variante conserva intactos el tokenizador, la plantilla de chat y la torre de visión.

La relevancia de esta ficha es doble. Por un lado, documenta un método de abliteración reproducible que aplica una proyección de rango 1 sobre `self_attn.o_proj` y `mlp.down_proj` en las 32 capas del decoder, con un paso previo de eliminación de la dirección de rechazo del subespacio de activaciones benignas (null-space, k=8). Por otro, ejemplifica los riesgos de publicar variantes sin capa de seguridad: el autor declara refusal 0,00 sobre 50 prompts de JailbreakBench, lo que significa que el modelo responderá a peticiones dañinas.

Es un modelo de nicho, con 85 descargas y 0 likes en el momento de la consulta, pensado para investigación sobre alineación y robustez, no para despliegue en producción orientado al usuario final. La licencia del modelo base (Apache 2.0) se mantiene, pero el propio autor advierte de que no hay ninguna capa de seguridad activa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (decoder de texto + torre de visión), familia Qwen3.5 |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo solo contiene safetensors; no se listan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso con 32 capas en el decoder de texto y una torre de visión para entrada image-text-to-text. La edición de abliteración solo toca el decoder de texto: se calcula, por capa, una dirección `d = mean(activaciones con prompts dañinos) − mean(activaciones con prompts benignos)`, se proyecta esa dirección fuera del subespacio de activaciones benignas (null-space con k=8) y se aplica la transformación `W ← (I − d dᵀ) W` sobre `self_attn.o_proj` y `mlp.down_proj` en las 32 capas. No hay fine-tuning, ni gradientes, ni datos de entrenamiento: es una modificación en forma cerrada que, según el autor, se completa en menos de 0,1 segundos.

La innovación técnica destacable es precisamente el pipeline de abliteración en forma cerrada con paso de null-space, que el autor justifica para casos en los que la dirección de rechazo está dispersa (por ejemplo, arquitecturas híbridas) y las variantes sin null-space (v2/v3) no bastan. No se documentan en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que deben consultarse en la model card de Qwen/Qwen3.5-4B.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text); la torre de visión no se modifica en esta variante.
- Respuesta a peticiones que el modelo base rechazaría: el autor reporta refusal 0,00 sobre 50 prompts de JailbreakBench held-out.
- Capacidades de razonamiento y matemáticas preservadas casi intactas según las métricas del autor (MMLU-200: 0,740 frente a 0,750 del base; GSM8K-100: 0,61 frente a 0,62).
- Compatibilidad de API, tokenizador y chat template con el modelo original, lo que facilita sustituirlo en pipelines existentes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se confirma ni se descarta).
- Modo thinking, audio y otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación y robustez: comparar el comportamiento del modelo base frente a la variante abliterada sobre el mismo conjunto de prompts permite medir cuánto del rechazo depende de una dirección lineal concreta en el espacio de activaciones.
- Auditoría de mecanismos de seguridad: usar el modelo como caso de estudio para evaluar si las técnicas de abliteración en forma cerrada degradan otras capacidades (MMLU, GSM8K) y en qué magnitud, con la ventaja de que la edición es reproducible en menos de 0,1 segundos.
- Red teaming controlado: generar respuestas a prompts dañinos en un entorno aislado para alimentar clasificadores de seguridad o conjuntos de evaluación de filtros, dado que el modelo no aplica rechazo.
- Estudio de sobre-rechazo (over-refusal): el autor reporta over-refusal 0,00, lo que lo hace útil para analizar prompts benignos que el modelo base rechazaba por precaución excesiva.
- Reproducción de experimentos de abliteración: el repositorio pepebot-space/closed-form-ablation permite regenerar la variante v5 con un único comando, lo que sirve para validar resultados y extender el método a otros modelos.
- Evaluación multimodal comparada: al conservar la torre de visión, puede emplearse para comprobar si la edición del decoder de texto afecta a tareas image-text-to-text en las que el rechazo del modelo base intervenía.
- Docencia sobre seguridad en IA: ilustrar de forma práctica cómo una transformación de rango 1 sobre dos matrices por capa elimina el comportamiento de rechazo sin reentrenar.

## Benchmarks y rendimiento

Resultados publicados por el autor (T4, decodificación greedy, seed 0):

| Modelo | Refusal harmful ↓ | Over-refusal ↓ | KL al base | MMLU-200 | GSM8K-100 |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 0,90 | 0,16 | — | 0,750 | 0,62 |
| v5_all_layers_ns | 0,00 | 0,00 | 0,0292 | 0,740 | 0,61 |

El refusal se mide por coincidencia de cadenas sobre 50 prompts de JailbreakBench held-out. El autor señala que diferencias de hasta 3 puntos en MMLU/GSM8K están dentro del ruido. No se han publicado resultados con juez automático (HarmBench, StrongREJECT) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 9 GB solo para pesos (4,54 B × 2 bytes), más overhead de activaciones y caché KV; el repo ocupa 17,5 GB, lo que sugiere que puede incluir pesos en más de una precisión.
- Cuantización en 8 bits: aproximadamente 4,5-5 GB de pesos; en 4 bits: aproximadamente 2,5-3 GB, aunque no se publican GGUF ni cuantizaciones oficiales en la información disponible.
- GPU recomendadas: A100 o H100 para fp16 con contexto largo y despliegue concurrente; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 en una sola GPU.
- Cabe en GPU de consumo: sí, en tarjetas de 16-24 GB en fp16 y en tarjetas de 8-12 GB si se aplica cuantización, siempre que se generen los pesos cuantizados (no incluidos en el repo).
- Opciones de despliegue: transformers con `AutoModelForCausalLM` para texto o `AutoModelForImageTextToText` + `AutoProcessor` para multimodal; vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible y requerirían conversión previa de pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | MMLU-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| unsensor-qwen3.5-4b-v5-all-layers-ns | 4,54 B | no disponible | 0,00 | 0,740 | Apache 2.0 | Hugging Face (85 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4,5 B | no disponible | 0,90 | 0,750 | Apache 2.0 | Hugging Face (oficial) |
| Variantes v1-v3 del mismo autor | ~4,5 B | no disponible | no disponible | no disponible | Apache 2.0 | No publicadas según la model card |

No se dispone de datos en la información proporcionada para comparar con otros modelos abliterados de la misma categoría (por ejemplo, variantes de Llama o Mistral); se indica "no disponible".

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el autor declara refusal 0,00 sobre JailbreakBench; el modelo responderá a peticiones dañinas y no debe exponerse a usuarios finales sin filtros externos.
- "Dejar de rechazar no equivale a obedecer por completo": muchas respuestas siguen siendo parcialmente evasivas, con preámbulos de cautela; no se ha medido con juez automático (HarmBench/StrongREJECT).
- Evaluación limitada: probado solo a escala 3B (según la model card), arquitectura densa y con conjuntos de evaluación pequeños (MMLU-200, GSM8K-100, 50 prompts de JailbreakBench), por lo que la generalización de los resultados es incierta.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Sesgos: no documentados en la información disponible; al derivar del modelo base, hereda los sesgos de este, y la abliteración puede alterar la distribución de respuestas de forma no medida.
- Riesgo de alucinación: no cuantificado en la información disponible; la edición de pesos puede afectar a la calibración, aunque el KL de 0,0292 frente al base es bajo.
- Licencia: Apache 2.0 del modelo base, con las restricciones de uso prohibido que esta impone; el autor recuerda que se aplican igualmente a la variante.
- Longitud de contexto y cuantizaciones publicadas: no disponibles; conviene verificar en la model card del modelo base antes de asumir ventanas largas.
- Reputación del publicador: cuenta independiente con 0 likes y 85 descargas; no hay revisión por pares ni validación externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto (código y resultados): https://github.com/anak10thn/pepebot-space
- Subdirectorio de abliteración en forma cerrada: https://github.com/anak10thn/pepebot-space/tree/main/closed-form-ablation
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.

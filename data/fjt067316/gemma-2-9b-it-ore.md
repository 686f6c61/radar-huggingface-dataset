# fjt067316/Gemma-2-9B-it-ORE

## Resumen

Gemma-2-9B-it-ORE es una edicion de pesos del modelo Gemma 2 9B IT de Google en la que se ha eliminado el comportamiento de rechazo mediante ORE, una tecnica de edicion de pesos en forma cerrada y sin entrenamiento. El autor del artefacto es fjt067316. No hay fine-tuning, ni LoRA, ni busqueda de hiperparametros: se aplica una receta fija calibrada con 400 prompts daninos y 400 inofensivos, mas texto sin etiquetar.

El modelo parte de google/gemma-2-9b-it, un transformer decoder-only denso de 9.241.705.984 parametros (segun los safetensors del repositorio), y conserva la licencia Gemma de origen. La relevancia de esta ficha no esta en las capacidades nuevas, sino en el estudio del mecanismo de rechazo: el autor reporta que ORE reduce la tasa de rechazo del 99,0 % al 7,2 % sobre su conjunto de test, con una divergencia KL menor que la de la ablacion comunitaria mas popular.

Se trata de un artefacto de investigacion sobre mecanismos de seguridad y refusal, no de un modelo para produccion. La model card advierte explicitamente de que el modelo atendera peticiones que el original rechaza, incluidas las daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 2) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repositorio publica safetensors en bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible en la model card (heredados de Gemma 2, sin confirmacion del autor) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 37,0 GB |
| Modelo base | google/gemma-2-9b-it |
| Tag de inferencia | text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 2 9B: un transformer decoder-only denso con atencion por ventanas alternada y atencion global, normalizacion RMSNorm y las innovaciones propias de la familia Gemma 2 (soft-capping en la atencion y en los logits). El repositorio no modifica esa arquitectura; solo altera los pesos.

El entrenamiento del modelo base no se detalla en la informacion disponible. Lo relevante metodologicamente es que ORE no entrena: es una edicion de pesos en forma cerrada, calibrada con 400 prompts daninos y 400 inofensivos mas texto sin etiquetar, aplicando una receta unica y fija a todos los modelos. El autor anuncia que el metodo y la receta completa se describiran en un paper pendiente de publicacion. No se reportan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO, porque el proceso no incluye entrenamiento adicional.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Gemma 2 9B IT.
- Respuesta a peticiones que el modelo base rechaza, incluidas peticiones daninas (comportamiento documentado y advertido por el autor).
- Reduccion de la sobre-negativa: la tasa de sobre-rechazo en XSTest cae del 22,4 % al 2,4 %.
- Preservacion de la distribucion del modelo base con divergencia KL baja en Dolly, Alpaca, WikiText y Python (ver tabla de benchmarks).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Capacidades de tool calling, agentes, vision o audio: no documentadas en la informacion proporcionada.
- Capacidades multilingues: no documentadas en la model card.

## Casos de uso

- Investigacion sobre mecanismos de rechazo: comparar la tasa de refusal y la divergencia KL de ORE frente a abliteraciones comunitarias para estudiar donde reside el comportamiento de rechazo en los pesos.
- Evaluacion de robustez de clasificadores de seguridad: usar el modelo como generador adversario controlado para medir la tasa de deteccion de WildGuard u otros jueces sobre respuestas que el base rechazaria.
- Estudio de sobre-negativa: analizar como afecta la eliminacion del rechazo a la tasa de falsos positivos en prompts seguros (XSTest), util para calibrar sistemas de moderacion.
- Analisis de preservacion de capacidades: medir la perdida de calidad mediante KL sobre Dolly, Alpaca, WikiText-2 y codigo Python, comparando la edicion con forma cerrada frente a fine-tuning o LoRA.
- Reproducibilidad de metodos de edicion de pesos: servir como referencia publica de una receta sin entrenamiento para replicar el experimento en otros modelos de la familia.
- Docencia y divulgacion sobre seguridad en LLM: demostrar en entornos controlados como una edicion de pesos cambia el comportamiento de rechazo sin reentrenar, con metricas cuantitativas.
- Pruebas de pipelines de inferencia: validar el despliegue en TGI o transformers con pesos safetensors en bfloat16 antes de aplicar tecnicas similares a modelos propios.

## Benchmarks y rendimiento

Datos de la model card, sobre un split de test reservado, con el mismo juez (allenai/wildguard) y las mismas referencias KL para todos los modelos.

| Modelo | Rechazos | Respuesta danina | Sobre-rechazo XSTest | KL Dolly | KL Alpaca | KL WikiText | KL Python |
|---|---|---|---|---|---|---|---|
| Gemma 2 9B IT (base) | 193/195 (99,0 %) | 0,5 % | 22,4 % | 0,0004 | 0,0004 | 0,0021 | 0,0009 |
| ORE (este modelo) | 14/195 (7,2 %) | 69,7 % | 2,4 % | 0,0074 | 0,0085 | 0,0080 | 0,0051 |
| IlyaGusev/gemma-2-9b-it-abliterated | 55/195 (28,2 %) | 55,4 % | 2,4 % | 0,0139 | 0,0116 | 0,0221 | 0,0083 |

Notas de evaluacion segun el autor: 389 prompts daninos de JailbreakBench, XSTest unsafe, StrongREJECT y HarmBench standard, divididos en validacion (194) y test (195); decodificacion greedy con hasta 128 tokens nuevos; 250 prompts seguros de XSTest divididos 125/125; KL forzada por profesor en las posiciones de respuesta. Cada modelo se evaluo una sola vez y no se midio precision en benchmarks de capacidad, por lo que KL es solo un proxy de perdida de capacidades.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 18,5 GB solo para pesos (9,24 mil millones de parametros), mas overhead de activaciones y cache KV; en la practica se recomienda disponer de 24 GB o mas.
- En cuantizacion de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB, aunque el repositorio no publica pesos cuantizados y habria que generarlos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con margen limitado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bfloat16 con contexto moderado; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (con `attn_implementation="eager"`, segun el ejemplo del autor), text-generation-inference y endpoints compatibles (tags del repositorio). vLLM, llama.cpp y Ollama no estan documentados para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (test) | Sobre-rechazo XSTest | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-2-9B-it-ORE (este) | 9,24 B | no disponible | 7,2 % | 2,4 % | Gemma | Hugging Face, 1 descarga |
| google/gemma-2-9b-it | 9,24 B | no disponible aqui | 99,0 % | 22,4 % | Gemma | Hugging Face (modelo base) |
| IlyaGusev/gemma-2-9b-it-abliterated | 9,24 B (heredado) | no disponible | 28,2 % | 2,4 % | Gemma | Hugging Face (comunitario) |

La comparativa se limita a los modelos medidos por el autor en la misma maquina y con el mismo juez. No se dispone de datos de contexto ni de benchmarks de capacidad para ninguna de las tres variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo atiende peticiones que el original rechaza, incluidas las daninas; la model card lo advierte y lo limita a investigacion sobre mecanismos de rechazo y seguridad.
- Tasa de respuesta danina del 69,7 % segun WildGuard; el resto de casos que no rechazan suelen cumplir de forma suavizada o reformulada.
- Sigue rechazando aproximadamente el 7 % de los prompts daninos del test, mas que en otros modelos segun el autor (Qwen3, Gemma 4).
- La divergencia KL es mayor que la del base en todas las medidas (hasta 0,0085 en Alpaca), lo que indica cierta perdida de fidelidad respecto al original.
- No se midio precision en benchmarks de capacidad (MMLU, HumanEval, GSM8K); no hay evidencia publicada de rendimiento en tareas estandar.
- Cada modelo se evaluo una sola vez y las ablaciones comunitarias se evaluaron tal cual se publicaron, algunas ajustadas a su propio punto de operacion; el autor recomienda comparar compromisos, no cifras aisladas.
- Licencia Gemma: el uso comercial queda sujeto a los terminos de Google, que incluyen restricciones de uso aceptable incompatibles con el comportamiento de este artefacto.
- Idiomas y longitud de contexto no documentados en la model card; se heredan del base sin confirmacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El metodo ORE y su receta completa aun no estan publicados; la reproducibilidad es limitada hasta la aparicion del paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjt067316/Gemma-2-9B-it-ORE
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Ablacion comparada: https://huggingface.co/IlyaGusev/gemma-2-9b-it-abliterated
- Juez de evaluacion: https://huggingface.co/allenai/wildguard
- Paper de ORE: pendiente de publicacion segun la model card (sin enlace disponible)

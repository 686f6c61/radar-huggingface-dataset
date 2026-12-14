# ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501

## Resumen

Mistral-Small-24B-Base-2501 es un modelo de lenguaje de tipo transformer denso con aproximadamente 23.600 millones de parametros, publicado originalmente por Mistral AI como modelo base (no instruido) dentro de su familia Small 3. Esta ficha corresponde a la reproduccion alojada por el usuario ExclusiveMoviesOfficial en Hugging Face, un espejo del checkpoint original bajo licencia Apache 2.0. Al ser un modelo base, esta entrenado para continuar texto y no incorpora alineamiento por instrucciones (RLHF/DPO), por lo que su uso directo en tareas conversacionales requiere ajuste fino o prompting cuidadoso.

La relevancia de este checkpoint radica en su tamano contenido (24B) combinado con una ventana de contexto de 32.000 tokens y soporte multilingue en diez idiomas, lo que lo situa en una franja intermedia entre modelos de 7-8B y modelos frontier de 70B o superiores. Es adecuado para escenarios de ajuste fino, destilacion, generacion aumentada por recuperacion (RAG) y despliegue en infraestructura de una o dos GPUs de gama alta.

El repositorio tiene acceso restringido (gated) y presenta un volumen de descargas bajo (132) y cero likes en el momento de la consulta, lo que sugiere que se trata de una copia no oficial. Para produccion se recomienda descargar el checkpoint desde el repositorio oficial de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con GGUF/AWQ via herramientas externas) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only densa, con aproximadamente 23.600 millones de parametros y una ventana de contexto de 32.000 tokens. La model card del repositorio no detalla el numero exacto de capas, dimensiones ocultas, cabezas de atencion ni el uso de variantes como GQA o sliding window attention; estos datos no estan disponibles en la informacion proporcionada. La libreria declarada es vllm, lo que indica que el checkpoint esta pensado para inferencia de alto rendimiento con ese motor.

En cuanto a datos de entrenamiento, la informacion disponible no especifica el volumen de tokens, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o SFT. Al tratarse de un modelo base, se asume que no ha pasado por alineamiento por preferencias, pero este extremo no se confirma en los metadatos. Los tags del repositorio incluyen multiples referencias arXiv (entre ellas 2009.03300, 2304.06364, 2406.01574) que corresponden a benchmarks y papers de evaluacion, no necesariamente a innovaciones arquitectonicas del propio modelo.

## Capacidades

- Generacion de texto autoregresiva y continuacion de secuencias largas (hasta 32.000 tokens de contexto).
- Razonamiento y conocimiento general heredado del preentrenamiento, sin alineamiento por instrucciones.
- Capacidad de codigo y matematicas derivada del corpus de preentrenamiento (no verificada con benchmarks en esta ficha).
- Soporte multilingue en diez idiomas: ingles, frances, aleman, espanol, italiano, portugues, chino, japones, ruso y coreano.
- Base para ajuste fino supervisado (SFT), DPO o LoRA sobre tareas especificas.
- No se documenta soporte nativo de tool calling ni function calling en la informacion disponible (al ser modelo base, no incorpora plantillas de herramientas).
- No se documenta modo thinking, vision ni audio.
- Compatible con inferencia via vLLM segun la libreria declarada.

## Casos de uso

- Ajuste fino supervisado para asistentes de dominio: al ser un modelo base de 24B, sirve como punto de partida para SFT con datasets propios en atencion al cliente, legal o salud, aprovechando su contexto de 32.000 tokens para incluir documentacion extensa en el prompt de entrenamiento.
- Generacion aumentada por recuperacion (RAG): su ventana de 32k permite inyectar varios fragmentos de documentos recuperados junto con la pregunta, y el modelo puede generar respuestas fundamentadas tras un ajuste ligero con pares pregunta-respuesta.
- Generacion y completado de codigo en pipelines internos: entrenado sobre corpus que incluyen codigo, puede emplearse para autocompletado o generacion de tests tras un fine-tuning especifico, integrándose en herramientas de CI mediante vLLM.
- Traduccion y procesamiento multilingue: con diez idiomas declarados, es util para traduccion automatica, resumenes cross-lingual y normalizacion de textos en entornos empresariales europeos.
- Destilacion de conocimiento: puede actuar como profesor para destilar capacidades hacia modelos mas pequenos (7B o menos) en tareas concretas, reduciendo costes de inferencia en produccion.
- Investigacion en interpretabilidad y evaluacion: al ser un checkpoint base con licencia Apache 2.0, es apropiado para estudios academicos de sesgos, mecanismos de atencion y comportamiento de modelos de escala media.
- Generacion de datos sinteticos: puede producir grandes volumenes de texto para aumentar datasets de entrenamiento de otros modelos, con control de estilo mediante prompting few-shot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 47 GB solo para pesos, mas overhead de KV cache; se recomienda al menos 80 GB (una A100 80GB o H100 80GB) para contexto largo.
- Cuantizacion a 8 bits: ~24 GB de pesos, viable en una RTX 4090 (24 GB) con contexto reducido o en A6000 (48 GB) con contexto completo.
- Cuantizacion a 4 bits (GPTQ/AWQ/GGUF Q4): ~13-14 GB de pesos, cabe en RTX 4090, RTX 3090 y GPUs consumer de 16 GB o mas, con contexto limitado.
- Despliegue recomendado: vLLM (libreria declarada en el repositorio), con soporte de tensor parallelism para repartir el modelo entre varias GPUs.
- Alternativas de despliegue: llama.cpp y Ollama para cuantizaciones GGUF en consumer; TGI para entornos Hugging Face; SGLang si se requiere decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-Small-24B-Base-2501 (este) | ~23,6B | 32.000 | Apache 2.0 | Gated en este espejo |
| Mistral Small 3 (oficial, Mistral AI) | ~24B | 32.000 | Apache 2.0 | Publico en HF |
| Qwen2.5-32B | 32B | 32.000 (128k en variantes) | Apache 2.0 | Publico en HF |
| Gemma 2 27B | 27B | 8.000 | Gemma license (uso comercial permitido con condiciones) | Publico en HF |

La comparacion de rendimiento en benchmarks no esta disponible en la informacion proporcionada. En terminos de tamano y contexto, este modelo se situa entre Gemma 2 27B y Qwen2.5-32B, con una licencia mas permisiva que Gemma 2.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones de forma fiable sin ajuste fino o prompting few-shot; puede generar contenido inapropiado o divagaciones.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos, citas o referencias, especialmente en tareas de conocimiento factual sin RAG.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; se esperan sesgos heredados del corpus web de preentrenamiento.
- Cobertura idiomatica desigual: aunque declara diez idiomas, el rendimiento en espanol, coreano o arabe puede ser inferior al del ingles; no se aportan metricas por idioma.
- Repositorio no oficial: el autor del espejo (ExclusiveMoviesOfficial) no es Mistral AI; se desconoce si los pesos son identicos al checkpoint original. Para produccion, verificar checksums contra el repositorio oficial.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que anade friccion a pipelines automatizados.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base la responsabilidad sobre el comportamiento final recae en quien lo ajusta y despliega.
- Sin garantias de soporte ni actualizaciones por parte del autor del espejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501
- Repositorio oficial de Mistral AI (referencia recomendada): https://huggingface.co/mistralai
- Documentacion de vLLM: https://docs.vllm.ai
- Papers de referencia citados en los tags (evaluacion y benchmarks): arXiv 2009.03300 (MMLU), 2107.03374 (HumanEval), 2304.06364 (C-Eval), 2406.01574, 2311.12022

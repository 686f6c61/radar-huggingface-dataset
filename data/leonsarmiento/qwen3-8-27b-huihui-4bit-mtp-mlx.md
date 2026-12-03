# leonsarmiento/Qwen3.8-27B-huihui-4bit-mtp-mlx

## Resumen

Qwen3.8-27B-huihui-4bit-mtp-mlx es una cuantizacion uniforme a 4 bits en formato MLX del modelo Huihui-Qwen3.8-27B-abliterated, una version sin censura (mediante abliteration) del Qwen3.8-27B original. Lo publica el usuario leonsarmiento y esta pensado especificamente para servirse con oMLX, el runtime de MLX para Apple Silicon. El modelo conserva la torre de vision del original, por lo que mantiene capacidad multimodal image-text-to-text, y empaqueta las cabezas de prediccion multi-token (MTP) del fine-tune para habilitar decodificacion especulativa nativa (Lightning MTP) en oMLX.

La relevancia de esta ficha es doble: por un lado, documenta un caso de cuantizacion 4-bit de un modelo de aproximadamente 27.800 millones de parametros que cabe en 16,5 GB, lo que lo hace viable en equipos Apple Silicon con memoria unificada; por otro, ilustra el ecosistema emergente de decodificacion especulativa con cabezas MTP embebidas, que evita descargar un modelo drafter separado. La licencia declarada es Apache 2.0.

Conviene subrayar que el autor advierte de que estas cuantizaciones solo funcionan correctamente con oMLX: LM Studio carga el modelo base pero ignora las cabezas MTP, perdiendo la aceleracion. Ademas, el fine-tune abliterated es un proof-of-concept explicitamente tosco segun su propia fuente, sin mediciones formales de tasa de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con atencion lineal y cabezas MTP; vision tower preservada |
| Parametros totales | 27.781.427.952 (~27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine uniforme, group_size=64; normas en bf16; bloque MTP en bf16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, ~4,6 bpw |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer multimodal de la familia Qwen3.5 que incorpora atencion lineal junto con atencion estandar, torre de vision para entrada de imagenes y cabezas de prediccion multi-token (MTP). Sobre ese base, huihui-ai aplico abliteration, una tecnica que elimina direcciones de rechazo en el espacio de activaciones; en este caso solo se ablacionaron las capas 18 a 51, manteniendo intactas las 15 primeras, lo que segun la fuente preserva mejor el rendimiento original. El fine-tune no modifico ni las cabezas MTP ni la torre de vision.

La cuantizacion de leonsarmiento aplica 4 bits afines con group_size=64 a todas las capas cuantizables (atencion, atencion lineal, MLP, embeddings, lm_head y torre de vision), dejando las normas en bf16. El bloque MTP se extrae del ultimo shard del modelo fuente y se mantiene integramente en bf16 sin cuantizar (7 tensores de norma, fc.weight y 7 capas lineales), con `mtp_num_hidden_layers: 1` y `mtp_use_dedicated_embeddings: false`. El resultado son 16,46 GB en 3 shards. La plantilla de chat es identica byte a byte a la del modelo fuente, con `reasoning_effort` por defecto en `xhigh`. No se dispone de datos sobre volumen de tokens de entrenamiento ni composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable mediante `reasoning_effort` (low, medium, high, xhigh).
- Entrada de imagenes (image-text-to-text) gracias a la torre de vision preservada, servida via mlx-vlm.
- Generacion de codigo: la comprobacion de coherencia del autor incluye una prueba de codigo que devuelve `[3, 6, 9]`.
- Razonamiento matematico basico verificado (15x37=555 en la prueba de coherencia).
- Tool calling y function calling mediante el parser `qwen3_xml` del modelo fuente.
- Parsing de razonamiento con el parser `qwen3`.
- Decodificacion especulativa Lightning MTP nativa en oMLX, con tasas de aceptacion del 93,9 %, 90,9 % y 88,7 % en las tres peticiones de prueba.
- Modo sin censura (abliterated): reduce rechazos en contenido que el modelo original declinaria.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo ocupa 16,46 GB, por lo que encaja en Mac con memoria unificada de 24 GB o superior, permitiendo ejecutar un modelo de ~27,8 mil millones de parametros sin GPU dedicada.
- Aceleracion de generacion con MTP: en tareas de baja carga de razonamiento (chat, extraccion, clasificacion), las cabezas MTP embebidas elevan el throughput a 22-26 tok/s con tasas de aceptacion cercanas al 90 %, sin necesidad de descargar un drafter separado.
- Asistentes conversacionales multimodales: la torre de vision preservada permite describir imagenes, responder preguntas sobre capturas o extraer texto de documentos en un flujo image-text-to-text.
- Generacion de codigo asistida: con tool calling via `qwen3_xml` y modo thinking configurable, se puede integrar en editores o pipelines donde el modelo invoque herramientas y razone pasos intermedios.
- Investigacion sobre abliteration y seguridad: util para estudiar el efecto de eliminar direcciones de rechazo en capas concretas (18-51) y medir el impacto en calidad y tasas de rechazo.
- Experimentacion con decodificacion especulativa: sirve como banco de pruebas para comparar Lightning MTP frente a otras estrategias de aceleracion en MLX, dado que el autor documenta el caso en que MTP perjudica (tareas de razonamiento intensivo).
- Prototipado de agentes multi-paso en local: el modo thinking con `reasoning_effort` alto o `xhigh` permite encadenar pasos de razonamiento en un entorno sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la tabla de benchmarks esta pendiente y que la unica medicion en tiempo de ejecucion es la comprobacion de coherencia (3/3) con tasas de aceptacion MTP del 93,9 %, 90,9 % y 88,7 % y un throughput de 22-26 tok/s con prompts de hasta 38 tokens.

## Requisitos de hardware

- VRAM/memoria estimada: 16,46 GB de pesos en 4-bit; con cache KV y overhead del runtime, se recomienda un minimo de 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; el runtime oMLX esta disenado para MLX, no para CUDA.
- Cabe en consumer hardware: si, en Mac con 24 GB o mas de memoria unificada; no aplica a GPUs NVIDIA de consumo porque el formato es MLX.
- Opciones de despliegue: oMLX (obligatorio para aprovechar MTP); LM Studio carga el modelo base pero ignora las cabezas MTP, perdiendo la aceleracion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22-26 tok/s medidos en la comprobacion de coherencia con prompts cortos (hasta 38 tokens); no hay tabla pp/tg publicada.
- Nota de configuracion: mantener TurboQuant KV cache desactivado, ya que MTP no muestra ventaja con el activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leonsarmiento/Qwen3.8-27B-huihui-4bit-mtp-mlx | ~27,8 B | no disponible | 4-bit MLX + MTP bf16 | apache-2.0 | Hugging Face, 42 descargas |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated (base) | ~27,8 B | no disponible | bf16 original | no disponible | Hugging Face |
| Jundot/Qwen3.8-27B-oQ4e-mtp | ~27,8 B | no disponible | 4-bit MLX + MTP | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparado ni de contexto para establecer diferencias cuantitativas mas alla del formato y la licencia.

## Limitaciones y advertencias

- Dependencia de oMLX: el modelo no funciona como se espera en LM Studio; las cabezas MTP se ignoran y se pierde la aceleracion.
- MTP puede perjudicar el razonamiento: el autor mide en Qwen3.6-35B MATHQA una perdida de 7 puntos porcentuales de precision con MTP activado y un 20 % mas de tiempo de pared en tareas de razonamiento intensivo; recomienda desactivarlo en esos casos.
- Abliteration sin medicion formal: la fuente del fine-tune es un proof-of-concept explicitamente tosco, sin TransformerLens ni mediciones de tasa de rechazo mas alla de sus propias afirmaciones.
- Riesgo de contenido sin censura: al eliminar direcciones de rechazo, el modelo puede producir contenido que el original declinaria; requiere filtros y supervision en produccion.
- Alucinacion: no se han publicado evaluaciones de fidelidad ni de alucinacion; el modelo es un fine-tune abliterated sin benchmarks publicados.
- Contexto e idiomas no documentados: no se indica la longitud de contexto ni la lista de idiomas soportados, lo que impide garantizar comportamiento multilingue.
- Licencia: Apache 2.0 declarada, pero el modelo base y el fine-tune intermedio tienen condiciones propias que conviene verificar antes de uso comercial.
- Ecosistema limitado: 42 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria.
- Sin tabla de benchmarks pp/tg: las unicas mediciones son la comprobacion de coherencia y el throughput en prompts cortos.

## Enlaces

- Hugging Face: https://huggingface.co/leonsarmiento/Qwen3.8-27B-huihui-4bit-mtp-mlx
- Modelo base del fine-tune: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Referencia de formato MTP: https://huggingface.co/Jundot/Qwen3.8-27B-oQ4e-mtp
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers

# hUh63/Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix-GGUF es una cuantizacion GGUF de tipo mixto dinamico del modelo `balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD`, publicada por el usuario hUh63. El modelo subyacente pertenece a la familia Nanbeige 4.3 de 3B parametros, en una variante "abliterated" (sin entrenamiento de rechazo) y destilada con conciencia de cuantizacion (QAD, quantization-aware distillation). El checkpoint en el Hub declara 4.169.800.704 parametros de pesos completos y un tamano de repositorio de 3,1 GB.

El aporte principal de esta publicacion no es el modelo base sino el proceso de cuantizacion: en lugar de aplicar un unico tipo de cuantizacion a todo el checkpoint, el autor usa una matriz de importancia (imatrix) y un planificador que asigna a cada matriz de pesos su propio algoritmo (`Q2_K`, `IQ3_XXS`, `Q3_K`, `IQ4_XS`, `Q4_K`, `Q5_K`, `Q6_K`, `Q8_0`) para minimizar el error de reconstruccion ponderado por activaciones bajo un presupuesto fijo de tamano. La variante publicada ocupa 2,24 GB con 4,30 bits por peso (bpw).

Es relevante para desarrolladores que quieran ejecutar un modelo conversacional de ~4B parametros en hardware modesto con llama.cpp, y como referencia tecnica de cuantizacion por tensor guiada por imatrix. La licencia declarada es Apache 2.0, y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Nanbeige 4.3; detalles de capas no disponibles) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla dinamica por tensor: Q2_K, IQ3_XXS, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0; variante publicada a 4,30 bpw |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

Datos adicionales del repositorio: 22 bloques (capas), LM head de 166.000 filas, tokens especiales `<|im_start|>` y `<|im_end|>` con ID 660. El repositorio ocupa 3,1 GB e incluye el corpus de calibracion de 6,0 MiB, la imatrix y los mapas de tipos por tensor.

## Arquitectura y entrenamiento

La arquitectura del modelo base es de tipo transformer, segun se deduce de la nomenclatura de tensores empleada en el plan de cuantizacion (`attn_k`, `attn_v`, `attn_q`, `attn_output`, `ffn_gate`, `ffn_up`, `ffn_down` repartidos en 22 bloques). No se dispone de informacion sobre el numero de cabezas de atencion, la dimension del modelo ni el mecanismo de atencion concreto. El checkpoint base es una variante "abliterated" (eliminacion de direcciones de rechazo) y "quantization-aware distilled" (QAD), lo que implica que el modelo fue destilado teniendo en cuenta la cuantizacion posterior para preservar calidad tras comprimir los pesos.

El proceso de cuantizacion de esta publicacion es la innovacion tecnica destacable. Se construyo una matriz de importancia con `llama-imatrix` sobre un corpus de calibracion de exactamente 6,0 MiB (1,35 M tokens) compuesto al 20 % por cada una de estas fuentes: WikiText-103, Chinese-FineWeb-Edu (Skypile), OpenCodeReasoning, UltraChat-200k renderizado en ChatML y Cosmopedia v2. La imatrix se calculo con 152 fragmentos de 512 tokens (77.824 tokens en total), usando `--process-output` para incluir `output.weight` (LM head) y `token_embd.weight`, y `--parse-special` para tratar los tokens especiales de ChatML como tokens reales en el forward pass. A partir de la imatrix, un planificador asigna tipos de cuantizacion por unidad (pares `attn_k`+`attn_v`, `attn_q`+`attn_output`, `ffn_gate`+`ffn_up`, `ffn_down`) maximizando la reduccion de error `Σ n·rms²·E[x²]·e²` por byte adicional, donde `e` es el error medido del cuantizador de bloque y `E[x²]` se obtiene de la imatrix. `token_embd.weight` y `output.weight` se presupuestan de forma explicita (Q4_K / Q6_K) porque representan aproximadamente el 24 % de todos los pesos. Se prepararon mapas de tipos para tres variantes de presupuesto: 3,6, 4,3 y 5,0 bpw; la publicada es la de 4,3 bpw.

## Capacidades

- Generacion de texto conversacional en formato ChatML (tokens especiales `<|im_start|>` y `<|im_end|>`).
- Razonamiento y generacion de codigo: el corpus de calibracion incluye OpenCodeReasoning, lo que sugiere cobertura de tareas de codigo, aunque no hay benchmarks que lo confirmen.
- Capacidad multilingue limitada a ingles y chino.
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Al ser una variante abliterated, no incorpora entrenamiento de rechazo ni ajuste de seguridad.

## Casos de uso

- Asistente conversacional local en ingles o chino: el modelo puede gestionar dialogos multi-turno en formato ChatML ejecutandose en llama.cpp con 2,24 GB de pesos en disco, adecuado para prototipos en portatiles o equipos sin GPU dedicada.
- Generacion de codigo en entornos con recursos limitados: su origen en un checkpoint QAD y el uso de OpenCodeReasoning en la calibracion lo hacen apto para autocompletado o generacion de fragmentos en IDE locales, siempre que se valide la salida.
- Experimentacion en investigacion sobre cuantizacion: el repositorio incluye el corpus de calibracion, la imatrix y los mapas de tipos por tensor, lo que permite reproducir o comparar estrategias de cuantizacion mixta frente a cuantizaciones uniformes.
- Evaluacion de tecnicas de abliteration: util para estudiar el efecto de eliminar direcciones de rechazo sobre el comportamiento del modelo y sobre la calidad tras cuantizacion.
- Despliegue en entornos air-gapped o de baja latencia sin dependencia de API: al ser un GGUF de 2,24 GB, se puede servir con llama.cpp en CPU o GPU consumer sin conexion a servicios externos.
- Generacion de texto en chino para tareas de redaccion o resumen: el corpus de calibracion incluye Chinese-FineWeb-Edu, lo que indica cierta cobertura del idioma, aunque sin datos cuantitativos de calidad.
- Base para fine-tuning ligero o destilacion: el checkpoint QAD de 3B parametros sirve como punto de partida para adaptaciones con LoRA en tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,0 GB para la variante de 4,3 bpw (2,24 GB de pesos) mas la cache KV, cuyo tamano depende de la longitud de contexto, no disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son compatibles, aunque para un modelo de este tamano las consumer son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Alternativas de la misma categoria (modelos conversacionales de ~3-4B parametros con licencia permisiva):

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix (este) | 4,17B | no disponible | Apache 2.0 | GGUF (4,3 bpw) | Cuantizacion mixta por tensor con imatrix; abliterated; en/zh |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | Referencia comun para 3B; multilingue amplio |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 tokens (segun documentacion publica del modelo) | Llama 3.2 Community License | safetensors, GGUF | Contexto largo; licencia con restricciones para uso comercial a gran escala |

Los datos de Qwen2.5-3B y Llama-3.2-3B provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; se incluyen solo como referencia orientativa y deben verificarse en sus model cards oficiales.

## Limitaciones y advertencias

- El checkpoint base es abliterated: no tiene entrenamiento de rechazo ni ajuste de seguridad, por lo que puede producir contenido que un modelo alineado rechazaria. No debe desplegarse como asistente publico sin guardrails propios.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de tasas de alucinacion.
- Cobertura de idiomas limitada a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas sin verificarlo en la configuracion del modelo.
- La cuantizacion a 4,3 bpw con tipos mixtos puede degradar la calidad respecto al checkpoint F16 original; no se publican metricas de perplexidad ni comparativas frente a cuantizaciones uniformes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.
- La licencia Apache 2.0 del repositorio de cuantizacion no necesariamente cubre los derechos del modelo base si este tuviera condiciones adicionales; conviene revisar la licencia del checkpoint `balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD`.
- El proceso de cuantizacion depende de una imatrix calculada con un corpus de calibracion concreto; el rendimiento puede variar en dominios alejados de ese corpus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hUh63/Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix-GGUF
- Modelo base: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD
- Herramienta llama.cpp (mencionada en la model card): no se proporciona enlace en la informacion disponible.

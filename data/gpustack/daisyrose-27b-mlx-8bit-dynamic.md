# gpustack/DaisyRose-27B-MLX-8bit-dynamic

## Resumen

DaisyRose-27B-MLX-8bit-dynamic es una cuantizacion en 8 bits de precision mixta del modelo multimodal RadixArk/DaisyRose-27B, publicada por gpustack y orientada especificamente a Apple Silicon mediante el framework MLX. El checkpoint conserva la torre de vision completa en BF16 y la cabeza nativa de prediccion multi-token (MTP), mientras que el resto de proyecciones lineales del transformer se cuantizan a 8 bits con empaquetado afino y grupo de 64. El resultado son aproximadamente 30,14 GiB de pesos repartidos en 7 shards, lo que permite ejecutar un modelo de 27,78 mil millones de parametros en equipos Mac con memoria unificada.

El modelo base pertenece a la familia Qwen3.5 (etiquetas qwen3_5 y qwen3.8) y se distribuye bajo licencia Apache-2.0, tanto en su version original como en esta cuantizacion. La relevancia actual reside en que ofrece inferencia multimodal imagen-texto en hardware de consumo Apple sin renunciar a la torre de vision ni a la prediccion especulativa integrada, algo poco habitual en cuantizaciones de 8 bits.

La ficha se centra en los datos verificables del repositorio: identificador, tamano, metodo de cuantizacion, licencia y motor de inferencia recomendado (Genie). No hay informacion publicada sobre composicion del dataset de entrenamiento, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5) con torre de vision y cabeza MTP; capas de atencion GDN (linear_attn) |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits dinamica precision mixta, afino, group_size = 64 (Q8G64); BF16 sin cuantizar en embed_tokens, lm_head, in_proj_a/b de GDN, torre de vision, RMSNorm, A_log, dt_bias y conv1d.weight |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, ~30,14 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5 con una torre de vision integrada y una cabeza de prediccion multi-token (MTP) de una capa, disenada para decodificacion especulativa. Incluye capas de atencion GDN con proyecciones lineales dedicadas (in_proj_a, in_proj_b) y parametros de estado (A_log, dt_bias, conv1d.weight). Esta cuantizacion mantiene en BF16 precisamente esos componentes sensibles (torre de vision, embeddings, lm_head, normalizaciones y parametros de estado) y aplica Q8G64 al resto de proyecciones lineales, incluida la cabeza MTP, mediante redondeo al mas cercano (rtn).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. La model card no documenta innovaciones de entrenamiento; la innovacion de esta publicacion es exclusivamente de compresion: cuantizacion dinamica por modulo con precision mixta que preserva la calidad del codigo multimodal.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprension de imagenes: la torre de vision se conserva integra en BF16, por lo que la entrada multimodal no se degrada por la cuantizacion.
- Prediccion multi-token (MTP) para decodificacion especulativa, lo que puede acelerar la generacion.
- Capacidades de codigo: la model card incluye un ejemplo de generacion de una funcion Fibonacci en Python.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible; no se menciona en la model card.

## Casos de uso

- Asistente de vision por computadora en local: el modelo puede describir, clasificar o razonar sobre imagenes en un Mac con memoria unificada, gracias a la torre de vision preservada en BF16.
- Generacion de codigo en entornos Apple Silicon: el ejemplo oficial de la model card demuestra la generacion de funciones Python; puede integrarse en flujos de trabajo de desarrollo en macOS sin depender de la nube.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran validar pipelines image-text-to-text antes de desplegar en servidores pueden usar esta cuantizacion en un portatil o Mac Studio.
- Atencion al cliente con soporte visual: conversaciones multi-turno donde el usuario adjunta capturas o fotos y el modelo responde con contexto de la imagen, ejecutandose en infraestructura propia.
- Inferencia de bajas latencias con decodificacion especulativa: la cabeza MTP conservada permite acelerar la generacion en el motor Genie, adecuada para interfaces interactivas.
- Investigacion en cuantizacion: sirve como referencia para estudiar el impacto de la precision mixta (Q8G64 con excepciones BF16) en modelos multimodales de ~28B.
- Despliegue edge en macOS: el formato MLX y el motor Genie permiten servir el modelo como servicio local (`genie serve`) en equipos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de la cuantizacion frente al modelo original.

## Requisitos de hardware

- VRAM/memoria unificada: ~30,14 GiB de pesos en 8 bits, mas overhead de contexto y cache KV; se recomienda un Mac con al menos 32 GB de memoria unificada, y 48-64 GB para contextos largos o uso comodo.
- GPU recomendadas: Apple Silicon exclusivamente (MLX); no aplica a A100, H100 ni RTX 4090, ya que los pesos estan en formato MLX.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 32 GB o superior (M-series Pro, Max y Ultra).
- Opciones de despliegue: Genie (motor recomendado, binario unico con kernels Metal/Metal 4, cache de prefijo radix y dimensionado automatico de contexto UMA); tambien puede usarse con mlx-vlm por ser formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-MLX-8bit-dynamic (este) | 27,78 B | no disponible | MLX safetensors 8 bits | Apache-2.0 | Hugging Face, 52 descargas |
| RadixArk/DaisyRose-27B (base) | 27,78 B (no confirmado) | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de DaisyRose-27B | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas; la unica comparacion objetiva es con el modelo base, del que esta version se diferencia por el formato MLX y la cuantizacion 8 bits.

## Limitaciones y advertencias

- Al ser una cuantizacion, puede existir una perdida de calidad respecto al modelo BF16 original, aunque el autor la describe como "near-lossless"; no se aportan mediciones que lo confirmen.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Longitud de contexto no especificada: planificar el despliegue con margen de memoria para la cache KV.
- Exclusivo para Apple Silicon y ecosistema MLX; no es portable a CUDA ni a llama.cpp sin conversion.
- El motor recomendado (Genie) requiere Node.js 18+ y macOS 14.0+ (26.0+ recomendado); conviene validar la version antes de produccion.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base enlazada en la model card.
- Solo 52 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria.
- No hay informacion sobre sesgos conocidos ni sobre el proceso de alineamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/DaisyRose-27B-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Licencia original: https://huggingface.co/RadixArk/DaisyRose-27B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Motor Genie: https://github.com/gpustack/genie

# midco/Qwen4-35B-A3B-oQ4h-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-ngram-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, publicada por el usuario midco en Hugging Face. El checkpoint esta empaquetado en formato MLX (Apple Silicon) e incorpora una tabla de embeddings N-gram junto con una cabeza MTP (multi-token prediction). No se trata de un modelo entrenado desde cero, sino de una conversion cuantizada del modelo base, orientada a su ejecucion en hardware Apple mediante la libreria MLX.

El checkpoint declara 29.384 millones de parametros totales en safetensors, aunque el modelo base se denomina 35B-A3B, lo que sugiere una arquitectura MoE con aproximadamente 3 mil millones de parametros activos por token. La cuantizacion oQ (oMLX v0.8.5) aplica precision mixta: la mayor parte de los pesos se mantiene en BF16, mientras que una fraccion menor usa formatos afines de 6 y 8 bits, resultando en una media efectiva de 17.574 bits por peso para el checkpoint completo.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de una publicacion sin descargas ni interacciones, sin model card completa, sin licencia declarada y sin resultados de benchmarks. La informacion disponible procede exclusivamente de la model card del autor y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con cabeza MTP y embeddings N-gram |
| Parametros totales | 29.384.309.395 (29,384B) |
| Parametros activos | no disponible (el nombre sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 6-bit grupo 64, affine 8-bit grupo 64 y 128, BF16, U32, I64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |
| Bits efectivos por peso | 21.194 sin tabla N-gram; 17.574 en el checkpoint completo |
| Tamano del repositorio | 64.6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) identificado en los tags como `qwen4_moe`. El checkpoint incorpora cuatro componentes diferenciados: el modelo de lenguaje (7.599B parametros logicos, 20.978 GB), una tabla de embeddings N-gram (20.480B, 40.961 GB), un modulo de vision (0.447B, 0.893 GB) y una cabeza MTP de prediccion multi-token (0.859B, 1.717 GB). La presencia de vision y MTP indica capacidades multimodales y de decodificacion especulativa, aunque la model card no detalla su funcionamiento.

La cuantizacion oQ distribuye la precision de forma no uniforme: el 75,9% de los pesos logicos permanece en BF16 (41.559 GiB), el 14,5% se almacena como U32 (15.906 GiB, presumiblemente la tabla N-gram), y el resto se reparte entre formatos afines de 6 y 8 bits. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: capacidades inferidas del modelo base Qwen4, sin confirmar en la documentacion.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0.447B parametros.
- Prediccion multi-token (MTP): cabeza dedicada que puede habilitar decodificacion especulativa.
- Embeddings N-gram: tabla de 20.480B parametros logicos, presumiblemente para recuperacion o modelado de secuencias largas.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar el modelo en Macs con memoria unificada amplia (64 GB o superior), aprovechando la aceleracion Metal.
- Prototipado de investigacion en decodificacion especulativa: la cabeza MTP incluida permite experimentar con prediccion multi-token para reducir latencia en generacion autoregresiva.
- Experimentacion con recuperacion N-gram: la tabla de embeddings N-gram de gran tamano puede emplearse en tareas de modelado de secuencias largas o recuperacion aumentada.
- Evaluacion de tecnicas de cuantizacion mixta: util para investigadores que comparen oQ con otras tecnicas (GPTQ, AWQ, GGUF) en terminos de calidad y huella de memoria.
- Tareas multimodales en local: el modulo de vision permite procesar imagenes junto a texto en entornos sin GPU dedicada, siempre que la memoria unificada sea suficiente.
- Reproduccion de pipelines Qwen4 en macOS: sirve como checkpoint de referencia para integraciones MLX en flujos de trabajo que ya usen el ecosistema Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 60.117 GiB en almacenamiento; para inferencia se necesita memoria adicional para cache KV y activaciones, por lo que se recomienda un minimo de 64 GB de memoria unificada y preferiblemente 96-128 GB.
- GPU recomendadas: exclusivamente Apple Silicon (M1/M2/M3/M4 en configuraciones Pro, Max o Ultra) por el formato MLX. No es compatible directamente con CUDA.
- Cabe en consumer GPU: no en GPUs de consumo convencionales (RTX 4090 con 24 GB es insuficiente). Si cabe en Mac Studio con memoria unificada de 64 GB o superior.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), oMLX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-ngram-mtp (este) | 29,384B | no disponible | MLX safetensors | no disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | ~35B (MoE) | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide determinar si el uso comercial esta permitido. Debe consultarse la licencia del modelo base Qwen4 antes de cualquier uso en produccion.
- El checkpoint no incluye informacion sobre sesgos, alucinacion o limitaciones de idioma.
- La cuantizacion mixta con solo el 75,9% de pesos en BF16 implica una perdida de precision no cuantificada; no hay evaluacion publicada del impacto en calidad.
- El formato MLX limita el uso a hardware Apple Silicon; no es portable a CUDA ni a otros backends sin conversion adicional.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en un margen de cinco minutos, lo que sugiere una publicacion sin validacion comunitaria.
- El nombre del autor (midco) coincide con entidades comerciales no relacionadas (proveedor de cable, fabricante de quemadores), lo que complica la trazabilidad del publicador.
- El tamano del repositorio (64.6 GB) y la tabla N-gram de 20.480B parametros logicos implican requisitos de memoria muy elevados para un uso practico en equipos de consumo.
- No hay garantia de que el modelo base Qwen4-35B-A3B exista publicamente con ese nombre exacto; la denominacion puede ser provisional o especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/midco/Qwen4-35B-A3B-oQ4h-ngram-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la busqueda web realizada.

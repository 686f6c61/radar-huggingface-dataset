# LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors

## Resumen

Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors es una adaptacion del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario independiente LuffyTheFox. Se trata de un modelo de lenguaje causal con codificador de vision, de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, mas 20.000 millones de parametros en un modulo de embeddings de n-gramas y 2.000 millones adicionales de MTP (Multi-Token Prediction).

La particularidad del checkpoint es la aplicacion del algoritmo "Genesis", desarrollado por el autor, que consiste en una reconstruccion numerica de los bloques corruptos de los tensores de pesos sin reentrenar el modelo. El autor afirma que este procedimiento restaura la estabilidad del espectro de pesos, corrige desajustes de escala y reduce la deriva de medias, con un presupuesto de modificacion del 1 % de la norma de Frobenius. El resultado, segun el autor, es un modelo que respeta mejor las instrucciones del system prompt.

Es relevante porque combina una ventana de contexto nativa de 1.048.576 tokens, capacidades de vision y un modo de razonamiento configurable (`reasoning_effort`) con una intervencion post-entrenamiento poco convencional. La licencia declarada es Apache 2.0, aunque el modelo base Qwen4-35B-A3B pertenece a Qwen y el autor no detalla las condiciones de redistribucion derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; MoE hibrido con Gated DeltaNet (atencion lineal) y Qwen Sparse Attention; MTP de 1 capa |
| Parametros totales | 35B (mas 20B de n-gram embedding y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | BF16 (Safetensors); el autor publica tambien una version GGUF en otro repositorio |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 (declarada en la model card) |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base emplea un diseno hibrido poco comun. Consta de 40 capas organizadas en 10 bloques, cada uno con la secuencia 3 x (Gated DeltaNet -> MoE) seguida de 1 x (Qwen Sparse Attention -> MoE). La Gated DeltaNet es un mecanismo de atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256 y dimension de RoPE 64, con un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida, y un presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. Ademas incorpora un Gated Residual de 4 ramas con rango de cuello de botella 256 y un modulo de n-gram embedding de 10 millones de entradas (bigramas y trigramas) en la capa 2.

El proceso Genesis descrito por el autor no modifica el entrenamiento: opera sobre los bytes crudos del archivo de pesos. Segun la model card, corrige pesos saturados, desajustes de escala entre capas, deriva de medias y bloques de ceros no dispersos, y estabiliza las operaciones matriciales en una base tensorial "normalized-sylvester-walsh-hadamard" manteniendo las modificaciones dentro del 1 % de la norma de Frobenius. No se informa del numero de tokens de entrenamiento del modelo base, de la composicion del dataset ni de si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo conversacional y de razonamiento.
- Modo de pensamiento configurable mediante `reasoning_effort` con niveles `xhigh`, `high`, `low` y `off`, y control adicional con `preserve_thinking` y `enable_thinking`.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias al codificador de vision.
- Capacidades multilingues, con soporte declarado de ingles, chino y otros idiomas.
- Razonamiento multi-paso y tareas complejas en modo de pensamiento alto.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin troceado, lo que simplifica tareas de resumen y extraccion de informacion.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno en las que el usuario envia capturas de pantalla, facturas o fotografias de producto, manteniendo el hilo gracias a la ventana de contexto amplia.
- Generacion y revision de codigo: con 3B parametros activos y modo de razonamiento, es adecuado para autocompletado y revision en IDE o pipelines de CI/CD, aunque el soporte de tool calling no esta documentado y habria que verificarlo.
- Procesamiento de imagenes tecnicas: extraccion de datos de planos, diagramas o etiquetas mediante el codificador de vision, combinando la lectura de imagen con razonamiento textual posterior.
- Razonamiento de alto esfuerzo: tareas de matematicas, logica o analisis donde el modo `reasoning_effort=xhigh` prioriza calidad sobre latencia.
- Investigacion sobre intervenciones post-entrenamiento: el checkpoint sirve como caso de estudio para evaluar el algoritmo Genesis frente al modelo base Qwen4-35B-A3B en tareas de seguimiento de instrucciones.
- Despliegue en entornos con presupuesto de computo moderado: al activar solo 3B parametros por token, la inferencia es mas barata que la de un modelo denso de 35B, lo que facilita servir el modelo en infraestructura con GPU de gama alta pero no de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, los 35B parametros del modelo principal requieren aproximadamente 70 GB solo para pesos, a lo que hay que sumar el modulo de n-gram embedding de 20B y el MTP de 2B, lo que eleva el requisito total muy por encima de 100 GB. En cuantizacion GGUF de 4 bits el modelo principal rondaria los 18-20 GB, aunque el repositorio publicado es BF16.
- GPU recomendadas: para BF16 completo se necesitan configuraciones multi-GPU como 2 x H100 80 GB o 4 x A100 80 GB; no es viable en una unica GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) en BF16. Solo seria posible con cuantizaciones GGUF agresivas y descargando el modulo de n-gram embedding, algo no documentado.
- Opciones de despliegue: el autor indica compatibilidad con runtimes de Safetensors; para GGUF existe un repositorio hermano del mismo autor. No se confirma soporte de vLLM, TGI, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La arquitectura MoE con 3B activos y la atencion lineal Gated DeltaNet deberian reducir el coste por token frente a un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Genesis (este) | 35B totales / 3B activos | 1.048.576 | Si | apache-2.0 | Hugging Face (repo del autor) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Si | no disponible en la informacion | Hugging Face (Qwen) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion solida es frente al modelo base Qwen4-35B-A3B, del que hereda arquitectura, contexto y capacidades. La diferencia es la intervencion Genesis sobre los pesos y la ausencia de filtros de contenido declarada en el nombre del checkpoint. No se dispone de datos de benchmarks que permitan comparar el rendimiento de ambos.

## Limitaciones y advertencias

- El algoritmo Genesis es una intervencion no estandar sobre los pesos, sin evaluacion independiente publicada; el impacto real sobre el rendimiento frente al modelo base no esta verificado.
- El nombre incluye "Uncensored", lo que sugiere la ausencia de filtros de seguridad; en produccion esto implica riesgo de generar contenido inapropiado y requiere moderacion externa.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- La licencia Apache 2.0 se declara en la model card, pero el modelo deriva de Qwen4-35B-A3B y no se detallan las condiciones de redistribucion del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el repositorio es reciente; conviene verificar la integridad antes de usarlo.
- El soporte de tool calling, function calling y agentes no esta documentado.
- Los parametros de muestreo recomendados difieren entre modos de pensamiento y su soporte depende del framework de inferencia.
- El autor recomienda consultar una discusion del repositorio GGUF antes de descargar; ese aviso puede contener informacion relevante sobre el estado del release.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GGUF del autor: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Discusion citada en la model card: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/discussions/3
- Paper referenciado: https://arxiv.org/pdf/2605.29843
- Discord del autor: https://discord.gg/SZ5vacTXYf
- Organizacion Qwen: https://huggingface.co/Qwen

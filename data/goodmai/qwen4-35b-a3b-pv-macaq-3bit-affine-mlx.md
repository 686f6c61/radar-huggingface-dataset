# goodmai/Qwen4-35B-A3B-PV-MACaQ-3bit-Affine-MLX

## Resumen

`goodmai/Qwen4-35B-A3B-PV-MACaQ-3bit-Affine-MLX` es una cuantizacion de 3 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario goodmai y orientada exclusivamente a inferencia en Apple Silicon mediante el framework MLX. Se trata de una variante text-only del modelo original, con las torres visual y MTP eliminadas, y con los tensores del MoE enrutado comprimidos a 3 bits afines (grupo 64, rotacion WHT-64) mientras las proyecciones densas y el embedder se mantienen en 4 y 6 bits respectivamente.

La innovacion principal es el esquema PV-MACaQ (PV flip-refine sobre cuantizacion afin), que mejora la relacion senal-ruido de reconstruccion de pesos (SQNR) frente a la cuantizacion RTN convencional: +1,17 dB en el MoE enrutado y +0,97 dB en las proyecciones densas. El resultado es un checkpoint de 26,89 GiB del que solo 14,97 GiB residen en RAM unificada, con las tablas N-Gram PLE (11,92 GiB) transmitidas desde SSD bajo demanda mediante `NGramRowStore`.

El modelo base Qwen4-35B-A3B es un MoE de 47.513.365.667 parametros reales (segun safetensors) con 40 capas y 256 expertos por capa. Esta cuantizacion esta pensada para desarrolladores que quieran ejecutar un MoE de gran tamano en Macs de 24 GB o mas sin renunciar a la arquitectura completa del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas x 256 expertos, con atencion densa, GDN, shared expert, HC y PLE |
| Parametros totales | 47.513.365.667 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MoE enrutado: MACaQ 3-bit affine (g=64, WHT-64, pre_scale por experto, PV flip-refine); proyecciones densas: MACaQ 4-bit affine (g=64, WHT-64, PV flip-refine); embed_tokens y lm_head: 6-bit affine g=64; normas y routers: BF16; tablas PLE N-Gram: affine 4-bit sin rotar (g=32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13 shards), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, complementado con atencion densa, capas GDN (gated delta network), un shared expert, proyecciones HC (hyper-connection) y un mecanismo PLE (probabilistic lookup embedding) basado en 16 tablas N-Gram de tamano primo (160.003.086 x 128). Esta cuantizacion conserva esa estructura completa pero elimina la torre visual y el modulo MTP (`mtp.*`), dejando un modelo estrictamente de texto.

El proceso de cuantizacion aplica MACaQ con rotacion Walsh-Hadamard de 64 puntos y refinamiento PV flip sobre cuantizacion afin. Los pesos de norma `w` de HF se preservan sin el plegado `+1.0` y los `*_hyper_connection.block_inject_weight` se mantienen en BF16 separados. Las tablas PLE se almacenan sin rotar en 4 bits con grupo 32 y se sirven por streaming desde SSD, lo que permite que el conjunto residente en RAM unificada quede en 14,97 GiB. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen4-35B-A3B.
- Capacidad de mezcla de expertos con 256 expertos por capa, lo que permite especializacion interna por dominio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision: eliminadas en esta cuantizacion (torre visual retirada, `language_model_only: true`).
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en Mac de 24 GB: el checkpoint residente de 14,97 GiB permite ejecutar un MoE de 47.500 millones de parametros en un MacBook Pro con 24 GB de RAM unificada, usando MLX y el loader `MACaQNativeLoader`.
- Prototipado y evaluacion de arquitecturas MoE: util para investigadores que quieran estudiar el comportamiento de un MoE de 256 expertos por capa sin acceso a GPUs de datacenter, gracias al streaming de tablas PLE desde SSD.
- Generacion de texto offline y privacidad: al ejecutarse integramente en hardware local, resulta adecuado para procesar documentos sensibles sin salida a la nube.
- Desarrollo de aplicaciones MLX: sirve como referencia para integraciones con `mlx-lm` y `swift-transformers`, ya que el autor promueve `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` a la raiz del repositorio.
- Experimentacion con cuantizacion de bajo bit: el esquema PV-MACaQ con SQNR medido permite comparar tecnicas de cuantizacion (RTN frente a MACaQ) en un modelo grande real.
- Despliegue en entornos Apple Silicon con memoria limitada: el diseno de streaming SSD para las tablas PLE (11,92 GiB) hace viable el modelo en equipos donde el checkpoint completo de 26,89 GiB no cabria en RAM.
- Fine-tuning o evaluacion de tecnicas de compresion: el modelo sirve como base cuantizada para estudiar el impacto del ruido de cuantizacion en tareas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de calidad de reconstruccion de pesos (SQNR):

| Grupo | RTN baseline | PV-MACaQ final | Ganancia |
|---|---:|---:|---:|
| MoE enrutado (3-bit MACaQ g64, 120 tensores SwitchLinear) | 14,37 dB | 15,53 dB | +1,17 dB |
| Proyecciones densas (4-bit MACaQ g64, 424 tensores Linear) | 21,22 dB | 22,19 dB | +0,97 dB |
| embed_tokens y lm_head (6-bit affine g64) | no disponible | 33,35 dB | no disponible |
| Embeddings PLE N-Gram (4-bit affine g32, 16 tablas primas) | no disponible | 22,40 dB | no disponible |

## Requisitos de hardware

- RAM unificada residente: 14,97 GiB de pesos (MoE 3-bit 13,21 GiB + densas 4/6-bit 1,76 GiB).
- Almacenamiento: 26,89 GiB para el checkpoint completo de 13 shards, mas espacio para el streaming de las tablas PLE (11,92 GiB accedidas desde SSD).
- Cabe en Mac de 24 GB de RAM unificada segun el autor; con menos memoria no es viable.
- GPU recomendadas: Apple Silicon (M-series) con MLX; no se mencionan GPUs NVIDIA ni AMD en la informacion disponible.
- Opciones de despliegue: MLX (`mlx-lm`, `swift-transformers`), con `Qwen4ExpModel`, `MACaQNativeLoader` y `NGramRowStore`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| goodmai/Qwen4-35B-A3B-PV-MACaQ-3bit-Affine-MLX | 47.513.365.667 | no disponible | 3-bit MoE / 4-bit densas / 6-bit embedder | apache-2.0 | Apple Silicon (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 47.513.365.667 | no disponible | BF16 original | apache-2.0 | Multiples |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos comparables en la busqueda proporcionada. La comparativa se limita al modelo base y a esta variante cuantizada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 3 bits en el MoE enrutado: aunque el SQNR mejora frente a RTN, la perdida de fidelidad respecto al modelo BF16 original es significativa (15,53 dB en el MoE).
- Solo texto: la torre visual y el modulo MTP han sido eliminados, por lo que no se pueden realizar tareas multimodales.
- Dependencia exclusiva de Apple Silicon y MLX: no es compatible con CUDA, ROCm ni con runtimes estandar como vLLM o llama.cpp.
- Streaming desde SSD obligatorio para las tablas PLE: el rendimiento dependera de la velocidad del almacenamiento y anadira latencia en la primera pasada.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad tras la cuantizacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- No se han publicado evaluaciones de tareas downstream, solo metricas de reconstruccion de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen4-35B-A3B-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

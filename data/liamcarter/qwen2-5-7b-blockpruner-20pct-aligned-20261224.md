# LiamCarter/Qwen2.5-7B-BlockPruner-20pct-aligned-20261224

## Resumen

LiamCarter/Qwen2.5-7B-BlockPruner-20pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen2.5-7B al que se ha aplicado una poda estructurada por bloques (BlockPruner) con un objetivo del 20 % de reduccion de parametros medida sobre todos los parametros del modelo base, incluidos embeddings y proyeccion de salida. El autor declara una reduccion efectiva del 20,28973 %, pasando de 7.615.616.512 a 6.070.428.160 parametros, con 17 ramas de atencion o MLP eliminadas de forma nativa.

El checkpoint se publica en safetensors BF16 (12,2 GB en el repositorio) y mantiene la arquitectura Qwen2 en `config.json`, pero requiere un cargador consciente de BlockPruner que lea `del_block_list` de `blockpruner_config.json` antes de cargar los shards. No es un modelo entrenado desde cero ni un fine-tuning: es una compresion estructural de un modelo base ya publicado.

Su relevancia practica reside en que reduce el coste de inferencia manteniendo el mayor numero de parametros activos posible, pero al tratarse de un checkpoint experimental con 0 descargas y 0 likes, la model card no aporta evaluaciones de calidad ni datos de degradacion tras la poda, por lo que cualquier uso en produccion exige validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso decoder-only) con poda estructurada por bloques |
| Parametros totales | 6.070.428.160 (modelo base original: 7.615.616.512) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, BF16, repartidos en shards indexados |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer denso decoder-only con atencion de tipo grouped-query attention y MLP con activacion SwiGLU. Sobre esa arquitectura, BlockPruner elimina 17 ramas completas: las entradas `mha` implican omitir `self_attn` y `input_layernorm` y pasar la residual sin modificar, mientras que las entradas `mlp` implican omitir `mlp` y `post_attention_layernorm` manteniendo la residual. Si una misma capa aparece con ambas entradas, la capa se omite en su totalidad.

Los pesos de las ramas restantes son los originales del modelo base, sin reentrenamiento ni recuperacion posterior a la poda ("aligned" hace referencia a la medicion de la reduccion con un criterio comun, no a un proceso de alineacion o destilado). No se documentan datos de entrenamiento propios, tokens adicionales ni etapas de RLHF/DPO: el checkpoint hereda el entrenamiento del Qwen2.5-7B original y no se describe ningun esquema de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en la misma arquitectura Qwen2 que el modelo base.
- Razonamiento, matematicas y generacion de codigo heredados de Qwen2.5-7B, aunque no se documenta la calidad tras la poda.
- Soporte de tool calling y agentes: no confirmado en la model card; depende de que el perfil de capacidades del base se conserve tras la poda.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.
- Requiere evaluacion con la cache KV desactivada segun la model card.
- Carga correcta condicionada a un loader con soporte de BlockPruner.

## Casos de uso

- Evaluacion de compresion estructural: medir la degradacion de calidad de Qwen2.5-7B al eliminar un 20 % de parametros en tareas concretas propias, usando el checkpoint como punto de partida en un pipeline de comparacion frente al modelo original.
- Servicio de inferencia en GPU consumer para despliegues ligeros: con 6.070 millones de parametros en BF16 ocupa unos 12,1 GB de VRAM solo en pesos, lo que encaja en tarjetas de 24 GB o 32 GB cuando el base de 7.615 millones resulta demasiado ajustado junto con cache KV y activaciones.
- Experimentos de investigacion en poda por bloques: el par `blockpruner_config.json` y `del_block_list` permite reproducir la seleccion de ramas eliminadas y utilizar `pruning_metrics.json` como referencia de medicion en estudios comparativos de poda.
- Benchmarking de的时间里 cargadores y frameworks: sirve para comprobar si un backend (vLLM, llama.cpp, TGI) respeta la omision de capas y residuales; una carga densa estandar inicializaria las ramas eliminadas con pesos aleatorios y destruiria el modelo.
- Fine-tuning ligero posterior: al conservar el tokenizer y la estructura Qwen2, el checkpoint puede servir como inicializacion para adaptaciones especificas por dominio tras reconstruir la calidad perdida.
- Docencia y demostraciones sobre poda estructurada: ejemplo reproducible de como traducir una lista de bloqueo a reglas de omision de atencion y MLP en un transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta metricas de compresion, no de calidad.

| Metrica de compresion | Valor |
|---|---|
| Reduccion objetivo | 20 % |
| Reduccion medida | 20,28973 % |
| Parametros originales | 7.615.616.512 |
| Parametros restantes | 6.070.428.160 |
| Ramas eliminadas | 17 (atencion o MLP) |
| Formato de pesos | BF16 safetensors |

## Requisitos de hardware

- VRAM minima en BF16: en torno a 12,1 GB solo para pesos; con cache KV y overhead de ejecucion, entre 14 y 16 GB para lotes pequenos y contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090, A6000 (48 GB), L40S (48 GB), A100/H100 (80 GB) para despliegues de mayor concurrencia o contexto largo.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores; en 16 GB es justo y depende de la longitud de contexto y del backend.
- Opciones de despliegue: no hay formato GGUF ni cuantizaciones publicadas; la carga exige un loader consciente de BlockPruner. vLLM, TGI, llama.cpp u Ollama solo son compatibles si adaptan el modelo a la lista de omision, algo no documentado.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Requisito operativo: desactivar la cache KV en evaluacion, segun indica la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Limites / nota |
|---|---|---|---|---|---|
| LiamCarter/Qwen2.5-7B-BlockPruner-20pct-aligned-20261224 | 6,07 B (poda del 20 % de Qwen2.5-7B) | No disponible | Apache-2.0 | Safetensors BF16 + `blockpruner_config.json` | Requiere loader especifico; sin benchmarks publicados |
| Qwen/Qwen2.5-7B (base) | 7,62 B | No disponible en la informacion proporcionada | Apache-2.0 | Safetensors BF16 | Carga estandar en Transformers, vLLM, llama.cpp |
| Qwen/Qwen2.5-7B-Instruct | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache-2.0 | Safetensors BF16 | Variante ajustada para instrucciones, ampliamente desplegable |

No se han encontrado en la informacion proporcionada otros checkpoints BlockPruner comparables ni resultados medidos frente a alternativas; la comparacion se limita a la relacion con el modelo base del que deriva.

## Limitaciones y advertencias

- Sin evaluaciones de calidad: no hay datos de MMLU, HumanEval, GSM8K ni de perplejidad tras la poda, por lo que la degradacion real es desconocida.
- Carga fragil: un cargador denso estandar de Transformers puede inicializar las ramas eliminadas con pesos aleatorios y producir un modelo distinto; es obligatorio leer `del_block_list` de `blockpruner_config.json`.
- Indices de capa basados en cero y reglas de omision especificas: entradas `mha` omiten `self_attn` e `input_layernorm`; `mlp` omite `mlp` y `post_attention_layernorm`; si ambas coinciden en una capa, se omite la capa completa.
- Riesgo de alucinacion: no cuantificado; heredado del modelo base y potencialmente agravado por la eliminacion de ramas, sin mediciones que lo respalden.
- Compatibilidad de ecosistema no demostrada: vLLM, TGI, llama.cpp, Ollama y cuantizaciones GGUF/AWQ/GPTQ no aparecen soportadas.
- Idiomas soportados no documentados: aunque el base es multilingue, la ficha no confirma el mantenimiento de esas capacidades.
- Repositorio con 0 descargas y 0 likes y creado el mismo dia de su publicacion: procedencia experimental por confirmar.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Qwen2.5-7B conviene revisar tambien los terminos del modelo original.
- Cache KV: la model card indica desactivarla en evaluacion, lo que limita la reproducibilidad de despliegues con cache activa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-BlockPruner-20pct-aligned-20261224
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Revision del modelo base referenciada en la model card: https://huggingface.co/Qwen/Qwen2.5-7B/tree/d149729398750b98c0af14eb82c78cfe92750796
- Configuracion de poda: `./blockpruner_config.json` (en el repositorio del modelo)
- Metricas de poda: `./pruning_metrics.json` (en el repositorio del modelo)
- Procedencia: `./provenance.json` (en el repositorio del modelo)
- Sumas de comprobacion: `./SHA256SUMS` (en el repositorio del modelo)
- Licencia: `./LICENSE` (en el repositorio del modelo)

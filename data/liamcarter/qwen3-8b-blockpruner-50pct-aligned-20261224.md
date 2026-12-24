# LiamCarter/Qwen3-8B-BlockPruner-50pct-aligned-20261224

## Resumen

Qwen3-8B-BlockPruner-50pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen3-8B obtenido mediante poda estructural (structured pruning) con la metodologia BlockPruner, aplicada a un objetivo del 50 %. Lo publica el usuario LiamCarter en Hugging Face y la reduccion medida es del 50,49327 % respecto a los 8.190.735.360 parametros del modelo base, dejando 4.054.965.504 parametros en pesos BF16.

El modelo conserva la arquitectura Qwen3 de origen, pero elimina 44 ramas de atencion (mha) o de MLP segun la lista `del_block_list` incluida en el repositorio. Es relevante para desarrolladores e investigadores que necesitan evaluar el compromiso entre reduccion de parametros, coste de inferencia y calidad frente al Qwen3-8B original, y como referencia reproducible de un experimento de poda estructural con licencia Apache 2.0.

El checkpoint no incluye una model card con resultados de evaluacion: solo documenta el procedimiento de poda, el recuento de parametros y las instrucciones de carga. Cualquier uso en produccion requiere un cargador consciente de BlockPruner; un cargador denso estandar de Transformers inicializaria las ramas eliminadas con pesos aleatorios y alteraria el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3-8B con poda estructural BlockPruner (44 ramas de atencion o MLP eliminadas) |
| Parametros totales | 4.054.965.504 (modelo base: 8.190.735.360) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados solo en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors BF16 (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-8B (commit b968826d9c46dd6066d109eabc6255188de91218) y aplica poda estructural por bloques con la metodologia BlockPruner. La lista `del_block_list` de `blockpruner_config.json` define, con indices de capa empezando en cero, que ramas se eliminan: para una entrada `mha` se omiten `self_attn` e `input_layernorm` y se pasa la residual sin cambios; para una entrada `mlp` se omiten `mlp` y `post_attention_layernorm` con el mismo tratamiento de la residual. Si ambas entradas aparecen en una misma capa, se omite la capa completa. El ajuste nativo elimina 44 ramas y deja todos los demas bloques con sus sumas residuales intactos.

No se documenta entrenamiento adicional, destilacion, RLHF ni DPO tras la poda: los pesos de origen estan sin cambios y el checkpoint se guardo el 2026-12-16T17:08:19 UTC. La reduccion del 50,49327 % se mide sobre todos los parametros del modelo base, incluidos los embeddings de tokens y la proyeccion de salida. El autor recomienda usar el tokenizer incluido en el repositorio y desactivar la KV cache durante la evaluacion.

## Capacidades

- Generacion de texto autorregresiva heredada de Qwen3-8B, condicionada por la perdida de 44 ramas de atencion o MLP.
- Razonamiento y matematicas: capacidad esperada del modelo base, no verificada en este checkpoint (no se publican evaluaciones).
- Codigo: capacidad esperada del modelo base, no verificada en este checkpoint.
- Tool calling y function calling: capacidad esperada del modelo base, no verificada tras la poda.
- Comportamiento de agente y razonamiento multi-paso: no verificado en este checkpoint.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Modo de pensamiento con etiquetas think: heredado del base Qwen3-8B, no verificado tras la poda.
- Vision, audio y multimodalidad: no disponibles (Qwen3-8B es un modelo solo de texto).

## Casos de uso

- Investigacion en poda estructural: reproducir y comparar el efecto de eliminar 44 ramas sobre un modelo Qwen3-8B de 8.190.735.360 parametros, usando los ficheros `pruning_metrics.json`, `provenance.json` y `SHA256SUMS` como referencia del experimento.
- Evaluacion de calidad frente al modelo base: ejecutar el mismo benchmark (MMLU, HumanEval, GSM8K u otros) sobre Qwen3-8B y sobre este checkpoint con la KV cache desactivada para cuantificar la perdida de calidad de la poda al 50 %.
- Despliegue con menor huella de parametros: servir un modelo de 4.054.965.504 parametros en BF16 (uno de los requisitos de VRAM mas bajos que el base de 8B) siempre que el entorno utilice un cargador consciente de BlockPruner.
- Prototipado de cargadores personalizados: implementar la logica de omision de ramas descrita en la model card (omitir `self_attn`/`input_layernorm` o `mlp`/`post_attention_layernorm` segun la entrada) para integrar el checkpoint en un pipeline de Transformers modificado.
- Estudio de eficiencia de inferencia: medir si la eliminacion de ramas reduce latencia y memoria frente al Qwen3-8B original, dado que el checkpoint conserva los 4.054.965.504 parametros restantes en BF16 y no se documentan cifras de throughput.
- Linea base para tecnicas de recuperacion: usar este modelo podado como punto de partida para experimentos de fine-tuning o recuperacion de calidad tras la poda, con la advertencia de que no se documenta ningun entrenamiento posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,1 GB solo para los pesos de 4.054.965.504 parametros, mas memoria para activaciones, KV cache y el tokenizer; no se publican cifras medidas.
- El checkpoint se distribuye unicamente en BF16 safetensors; no se ofrecen versiones cuantizadas (GGUF, GPTQ, AWQ, etc.) en la informacion disponible.
- GPU recomendadas: no disponibles; por tamano de pesos, cabria en GPUs consumer con 16 GB o mas de VRAM (por ejemplo, RTX 4090 o RTX 4080), siempre que el cargador soporte BlockPruner.
- Opciones de despliegue: no disponibles de forma estandar; el autor indica explicitamente que hace falta un cargador consciente de BlockPruner y que un cargador denso de Transformers inicializaria las ramas eliminadas con pesos aleatorios, por lo que vLLM, llama.cpp, Ollama o TGI no estan verificados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-BlockPruner-50pct-aligned-20261224 | 4.054.965.504 | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, requiere cargador BlockPruner |
| Qwen/Qwen3-8B (modelo base) | 8.190.735.360 | no disponible en esta ficha | modelo base de referencia, sin datos en esta ficha | Apache 2.0 | Hugging Face, carga estandar |
| Otras variantes podadas de Qwen3-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican evaluaciones de calidad: se desconoce cuanto rendimiento se pierde tras eliminar el 50,49327 % de los parametros.
- Requiere un cargador especifico de BlockPruner; un cargador denso estandar de Transformers inicializa ramas eliminadas con pesos aleatorios y cambia el modelo.
- La eliminacion de 44 ramas de atencion o MLP afecta a la estructura de las capas: si una capa aparece en `del_block_list` con entradas `mha` y `mlp`, la capa entera se omite.
- Solo se publican pesos en BF16; no hay versiones cuantizadas ni estandares GGUF/GPTQ/AWQ.
- No se declaran idiomas soportados, longitud de contexto ni pipeline en los metadatos del repositorio.
- Riesgo de alucinacion y sesgos: no evaluados en este checkpoint; heredados en principio del modelo base, pero sin mediciones.
- El autor recomienda desactivar la KV cache durante la evaluacion, lo que limita la comparacion directa con despliegues en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el repositorio no aporta garantias ni documentacion adicional sobre seguridad.
- El checkpoint tiene 0 descargas y 0 likes en el repositorio, por lo que no hay evidencia comunitaria de uso o validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiamCarter/Qwen3-8B-BlockPruner-50pct-aligned-20261224
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Configuracion de poda: https://huggingface.co/LiamCarter/Qwen3-8B-BlockPruner-50pct-aligned-20261224/blob/main/blockpruner_config.json
- Metricas de poda: https://huggingface.co/LiamCarter/Qwen3-8B-BlockPruner-50pct-aligned-20261224/blob/main/pruning_metrics.json
- Procedencia: https://huggingface.co/LiamCarter/Qwen3-8B-BlockPruner-50pct-aligned-20261224/blob/main/provenance.json
- Checksums: https://huggingface.co/LiamCarter/Qwen3-8B-BlockPruner-50pct-aligned-20261224/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/LiamCarter/Qwen3-8B-BlockPruner-50pct-aligned-20261224/blob/main/LICENSE

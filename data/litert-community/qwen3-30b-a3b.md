# litert-community/Qwen3-30B-A3B

## Resumen

Qwen3-30B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Qwen (Alibaba). Con 30.500 millones de parametros totales y solo 3.300 millones activos por token, emplea 48 capas con 128 expertos cada una, de los cuales se seleccionan 8 por token. Este repositorio concreto, publicado por la comunidad litert-community, no contiene los pesos originales en safetensors, sino una conversion empaquetada para el runtime LiteRT-LM de Google, pensada para ejecucion local en GPU y CPU con aceleracion WebGPU.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de 30B en hardware de consumo mediante cuantizacion mixta agresiva: los expertos se almacenan en int4 con bloques de 32 y escalas fp32, mientras que atencion y lm_head usan int4 o int8 segun la variante. El resultado son dos ficheros de 20,65 GB cada uno que decodifican a 101,49 tokens/s en un Apple M4 Max con WebGPU (variante de 2.048 tokens de cache KV).

El modelo base resuelve tareas de generacion de texto, razonamiento y codigo, e incluye modo thinking activado por defecto en su plantilla de chat. Esta conversion esta pensada para desarrolladores que quieran desplegar el modelo en entornos Apple Silicon o dispositivos con soporte WebGPU sin depender de CUDA ni de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 128 expertos, top-8 por token) |
| Parametros totales | 30.500 millones (30,5B) |
| Parametros activos | 3.300 millones (3,3B) por token |
| Longitud de contexto | 2.048 o 4.096 tokens (segun fichero; cache KV fija) |
| Tipos de cuantizacion | Mixta: expertos int4 blockwise (bloque 32, escalas fp32); atencion q/k/v/o y lm_head int4 blockwise (bloque 32, escalas fp16) en la variante 2048, o int8 per-channel en la variante 4096; router, norms y tabla de tokens en fp32 |
| Idiomas soportados | Ingles (declarado en la model card; el modelo base Qwen3 es multilingue pero esta conversion solo declara en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), no safetensors ni GGUF |
| Tamano del repositorio | 103,3 GB |
| Tamano por fichero | 20,65 GB (20.650.316.480 bytes) |
| Activaciones | fp16 en el fichero de 2048 tokens; fp32 en el de 4096 tokens |
| Runtime requerido | LiteRT-LM 0.20.1 (PyPI); 0.19.1 no es compatible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-30B-A3B original: un transformer decoder-only con 48 capas, cada una con 128 expertos y enrutamiento top-8, lo que da 30,5B parametros totales con 3,3B activos por token. La model card de esta conversion no aporta detalles sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base Qwen/Qwen3-30B-A3B y no se reproducen aqui.

La innovacion tecnica de esta conversion es el trabajo de empaquetado para LiteRT-LM: cada capa agrupa sus expertos en una unica operacion `moe` con activacion SiLU, las proyecciones q/k/v se fusionan en una sola operacion fully connected que alimenta un `odml.qkv_norm_rope`, y el nucleo de atencion (dos matmuls, mascara y softmax) se condensa en un `odml.sdpa_transposed`. El router aplica softmax solo sobre los 8 logits superiores. La version del 12 de noviembre de 2026 anadio atencion int4 en el fichero de 2048 tokens, con una mejora medida del 16,8 % en decodificacion y 15,4 % en prefill frente al fichero anterior. La version del 11 de noviembre reescribio el grafo para GPU con operaciones compuestas `odml.*`, logrando un 43,5 % mas de velocidad de decodificacion en el fichero de 2048 y un 56,0 % en el de 4096 sobre WebGPU.

## Capacidades

- Generacion de texto en ingles con modo thinking activado por defecto en la plantilla de chat (cada respuesta comienza con un bloque de razonamiento delimitado por etiquetas think).
- Razonamiento multi-paso y cadenas de pensamiento, heredado del modelo base Qwen3.
- Generacion de codigo y matematicas, segun las capacidades del Qwen3-30B-A3B original.
- Ejecucion local en GPU mediante WebGPU y en CPU mediante los kernels XNNPACK de LiteRT-LM.
- Soporte de conversaciones multi-turno (la model card documenta una prueba de 3 turnos).
- No se documenta en esta conversion soporte de tool calling, function calling, agentes, vision ni audio; estas capacidades, si existen, corresponden al modelo base y no estan verificadas en el runtime LiteRT-LM.

## Casos de uso

- Inferencia local en Apple Silicon: el fichero de 2048 tokens decodifica a 101,49 tokens/s en un M4 Max con WebGPU, lo que permite usar el modelo como asistente de texto interactivo en un portatil sin GPU dedicada. Es adecuado porque el empaquetado LiteRT-LM evita la dependencia de CUDA.
- Prototipado de aplicaciones WebGPU: desarrolladores que quieran integrar un LLM de 30B en una aplicacion de escritorio o navegador con aceleracion WebGPU pueden usar estos ficheros como referencia de rendimiento y de integracion con el runtime LiteRT-LM 0.20.1.
- Generacion de codigo en local: con 3,3B parametros activos por token, el modelo mantiene la calidad de un MoE grande a un coste de computo bajo, adecuado para autocompletado y generacion de fragmentos de codigo en un entorno de desarrollo sin conexion.
- Razonamiento asistido con modo thinking: tareas que requieren descomposicion en pasos (analisis de problemas, explicaciones tecnicas) se benefician del bloque de razonamiento que la plantilla activa por defecto, a costa de mayor latencia por respuesta.
- Evaluacion de cuantizacion mixta: investigadores que estudien el impacto de int4 blockwise en expertos frente a int8 per-channel en atencion pueden comparar las dos variantes (2048 e 4096 tokens) sobre el mismo modelo base.
- Despliegue en CPU: el fichero de 4096 tokens mantiene en CPU la misma velocidad de decodificacion y prefill que la version anterior, lo que permite servir el modelo en equipos sin GPU para cargas de baja concurrencia.
- Conversaciones multi-turno con contexto corto: la cache KV de 2048 o 4096 tokens limita el historial, pero es suficiente para dialogos acotados de asistencia o consulta documental breve.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K). Solo se documentan mediciones de velocidad y pruebas de correccion:

| Medicion | Valor |
|---|---|
| Decodificacion, fichero 2048 tokens, Apple M4 Max, WebGPU | 101,49 tokens/s |
| Decodificacion, fichero 4096 tokens, Apple M4 Max, WebGPU | 80,50 tokens/s |
| Mejora de decodificacion (fichero 2048, 2026-11-12 vs anterior) | +16,8 % |
| Mejora de prefill (fichero 2048, 2026-11-12 vs anterior) | +15,4 % |
| Mejora de decodificacion (fichero 2048, 2026-11-11 vs anterior) | +43,5 % |
| Mejora de decodificacion (fichero 4096, 2026-11-11 vs anterior) | +56,0 % |
| Prueba de correccion | 12/12 preguntas y 3 turnos de conversacion, greedy, en WebGPU (ambos ficheros) y CPU (fichero 4096) |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio en disco: cada fichero ocupa 20,65 GB; se necesita al menos esa cantidad de memoria unificada o RAM para cargarlo, mas el overhead del runtime.
- GPU recomendadas: Apple M4 Max con WebGPU es el hardware de referencia medido. No se documentan mediciones en A100, H100 ni RTX 4090; el runtime LiteRT-LM esta orientado a WebGPU y CPU, no a CUDA.
- GPU de consumo: cabe en Apple Silicon de gama alta con memoria unificada suficiente (el M4 Max de referencia). No hay datos de ejecucion en GPUs consumer de NVIDIA.
- Opciones de despliegue: LiteRT-LM 0.20.1 desde PyPI (obligatorio; 0.19.1 falla por falta de soporte de SiLU en la operacion `moe`). No se soportan vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: 101,49 tokens/s de decodificacion (2048 tokens, WebGPU) y 80,50 tokens/s (4096 tokens, WebGPU). No se publican cifras de prefill absolutas ni de latencia por peticion.
- Nota de compatibilidad: el fichero de 2048 tokens requiere el kernel de `odml.sdpa_transposed` en los aceleradores GPU de LiteRT-LM 0.19.0 o superior; el soporte de SiLU en `moe` depende de los PRs #11192 (GPU) y #11188 (XNNPACK) de LiteRT.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-30B-A3B (LiteRT-LM, esta ficha) | 30,5B | 3,3B | 2048/4096 | litertlm | Apache 2.0 | Hugging Face, runtime LiteRT-LM |
| Qwen3-30B-A3B (original) | 30,5B | 3,3B | no disponible en esta ficha | safetensors | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de calidad para comparar con otras alternativas; la comparativa se limita al modelo base y a la ausencia de mediciones publicadas.

## Limitaciones y advertencias

- Contexto muy limitado: la cache KV esta fija en 2048 o 4096 tokens, muy por debajo de la ventana nativa del modelo base; no sirve para documentos largos ni historiales extensos.
- Solo ingles declarado: la model card solo lista `en`, aunque el modelo base Qwen3 es multilingue; el comportamiento en otros idiomas no esta verificado en esta conversion.
- Formato no estandar: los pesos solo funcionan con LiteRT-LM 0.20.1; no son cargables por transformers, vLLM, llama.cpp ni Ollama.
- Dependencia de versiones concretas: LiteRT-LM 0.19.1 falla al cargar por falta de soporte de SiLU en la operacion `moe`; el soporte depende de PRs abiertos en LiteRT en la fecha de publicacion.
- Riesgo de alucinacion: inherente al modelo base; no se documentan evaluaciones de fidelidad en esta conversion.
- Sesgos: no se documentan evaluaciones de sesgo en la model card de esta conversion.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de licencia enlaza al fichero LICENSE del modelo base Qwen; conviene revisar los terminos del modelo original.
- Modo thinking por defecto: incrementa la latencia y el consumo de tokens por respuesta; para aplicaciones de baja latencia puede requerir ajuste de la plantilla.
- Madurez: el repositorio tiene 672 descargas y 1 like en la fecha de actualizacion, y la model card indica que la velocidad sigue en ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B/blob/main/LICENSE
- Mediciones: https://huggingface.co/litert-community/Qwen3-30B-A3B/blob/main/MEASUREMENTS.md
- Repositorio de conversion: https://github.com/john-rocky/hf-to-litertlm
- Script de atencion int4: https://github.com/john-rocky/hf-to-litertlm/blob/main/qwen3_30b_a3b_work/int4_attention.py
- Script de reescritura de decodificacion: https://github.com/john-rocky/hf-to-litertlm/blob/main/qwen3_30b_a3b_work/decode_rewrite.py
- Script de reescritura GPU: https://github.com/john-rocky/hf-to-litertlm/blob/main/qwen3_30b_a3b_work/gpu_rewrite.py
- Script de tipo de activacion: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/set_activation_type_inplace.py
- PR LiteRT kernel GPU SiLU: https://github.com/google-ai-edge/LiteRT/pull/11192
- PR LiteRT kernel XNNPACK SiLU: https://github.com/google-ai-edge/LiteRT/pull/11188
- Paper de referencia (arXiv 2505.09388): https://arxiv.org/abs/2505.09388

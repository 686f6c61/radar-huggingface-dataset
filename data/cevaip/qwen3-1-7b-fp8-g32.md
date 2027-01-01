# CevaIP/Qwen3-1.7B-FP8-g32

## Resumen

CevaIP/Qwen3-1.7B-FP8-g32 es una version cuantizada en FP8 (formato E4M3) del modelo Qwen/Qwen3-1.7B, publicada por CevaIP dentro de su flujo NeuPro-M orientado a aceleracion de inferencia en hardware. El checkpoint se obtiene con CEVA LiteML mediante cuantizacion round-to-nearest (RTN) con escalas de activacion calibradas sobre un 10% del split de entrenamiento de wikitext-2-raw-v1, y supone el punto de entrada para exportar a ONNX con nodos QDQ y compilar con el compilador de grafos de CEVA (GenAI Model Factory 0.19.1 y LiteML 30.10.0).

El modelo base cuenta con aproximadamente 2.031 millones de parametros de pesos completos segun los metadatos del Hub (repo de 2,5 GB) y una ventana de contexto de 1024 tokens en la evaluacion publicada, aunque la model card solo reporta la longitud usada para la evaluacion y no una especificacion explicita de contexto maximo. La relevancia de este checkpoint es operativa: permite evaluar el impacto de la cuantizacion FP8 con grupos de 32 sobre calidad (perplejidad y tareas de razonamiento comunes) y disponer de pesos compatibles con el flujo de despliegue de NeuPro-M.

La cuantizacion solo afecta a pesos y activaciones de las capas lineales del transformer; embeddings, normalizaciones y KV cache permanecen en bfloat16, y los matmuls de atencion tratan las activaciones con cuantizacion dinamica por head y token. La licencia es Apache 2.0, heredada de Qwen/Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3 (base Qwen/Qwen3-1.7B), cuantizado en FP8 |
| Parametros totales | 2.031.739.960 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens en la evaluacion publicada; no se especifica un maximo distinto en la model card |
| Tipos de cuantizacion | FP8 E4M3, simetrica, grupo 32, round-to-nearest (RTN); escalas en bfloat16; activaciones FP8 dinamicas grupo 32 |
| Idiomas soportados | No disponible (no se declaran idiomas en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato LiteML 2.0; exportable a QDQ ONNX (prompt, decode y lm_head_decode) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-1.7B: un transformer decoder-only denso con atencion de tipo group-query y rotar positional embeddings (RoPE), segun se desprende de las referencias a las frecuencias RoPE y al KV cache en la documentacion de exportacion a ONNX. Esta version no reentrena pesos: aplica cuantizacion post-entrenamiento (PTQ) con la herramienta CEVA LiteML 30.10.0, usando RTN para los pesos (FP8 E4M3 simetrico en grupos de 32, con escalas en bfloat16) y escalas de activacion calibradas con el 10% de wikitext-2-raw-v1 train en ventanas de 1024 tokens. Se cuantizan 253 capas.

Los matmuls de atencion reciben un tratamiento especifico: en `matmul_qkt` los pesos no se cuantizan y las activaciones usan FP8 simetrico dinamico por head y token mas un termino estatico por tensor; en `matmul_pv` los pesos tampoco se cuantizan y las activaciones emplean FP8 simetrico dinamico en grupos de 32 mas un termino estatico por tensor. Quedan sin cuantizar, en bfloat16, embeddings, normales y KV cache. No se documenta en la model card el numero de tokens de entrenamiento ni el uso de RLHF/DPO del modelo base; esos datos pertenecen a Qwen/Qwen3-1.7B y no se detallan aqui.

## Capacidades

- Generacion de texto autorregresiva y conversacion en el modelo base Qwen3-1.7B; las capacidades concretas de razonamiento, codigo o matematicas dependen del modelo base y no se describen en esta model card.
- Compatible con el pipeline `text-generation` y con `text-generation-inference` (tag declarado en el Hub).
- Exportacion a ONNX con nodos QDQ por etapas (prompt, decode, lm_head) para compilar con el compilador de grafos de CEVA y ejecutar en NeuPro-M.
- Soporte de tool calling y agentes: no documentado en la model card (depende del modelo base; no disponible en esta ficha).
- Capacidades multilingues: no disponibles; no se listan idiomas.
- Restriccion importante de uso: la longitud de secuencia debe ser multiplo de 32 tokens, ya que los pesos de atencion se cuantizan en grupos de 32 a lo largo de la secuencia. `model.generate()` no funciona sobre este checkpoint en PyTorch.

## Casos de uso

- Evaluacion de despliegue en NeuPro-M: exportar a ONNX QDQ con `genai-export` y compilar con el compilador de CEVA para medir rendimiento y precision en el acelerador objetivo, usando el checkpoint como entrada del flujo de integracion.
- Comparacion de cuantizacion FP8 frente a bfloat16: reproducir la evaluacion en wikitext-2 y en tareas de lm-evaluation-harness para verificar la degradacion (por ejemplo, +2,5% de perplejidad) antes de desplegar en entornos con restricciones de memoria o ancho de banda.
- Inferencia por etapas en hardware embebido: emplear los grafos separados `prompt_stage.onnx` y `decode_stage.onnx` para gestionar prefill y decodificacion con una longitud fija de KV cache configurable via `--context_len`.
- Prototipado de servicios conversacionales con ventanas de 1024 tokens, donde encaja el limite de contexto documentado y la necesidad de longitudes multiples de 32.
- Investigacion sobre cuantizacion simetrica por grupos de 32: el checkpoint es reproducible con `recipe.yaml` y LiteML 30.10.0, lo que permite analizar sensibilidad de capas de atencion a la cuantizacion de actividades.
- Evaluacion de integracion con transformers y TGI: se puede cargar con `transformers` previa importacion de `liteml.ailabs_liteml.hf` y con las revisiones fijadas (`revision="v1"`) para pipelines de prueba.

## Benchmarks y rendimiento

| Benchmark | Metrica | Qwen/Qwen3-1.7B | CevaIP/Qwen3-1.7B-FP8-g32 | Cambio |
|---|---|---|---|---|
| wikitext-2 | perplexity (menor es mejor) | 18,557 | 19,020 | +2,5% |
| arc_easy | acc_norm, % | 69,82 | 71,04 | +1,22 puntos |
| hellaswag | acc_norm, % | 60,39 | 60,34 | -0,05 puntos |
| piqa | acc, % | 72,47 | 71,98 | -0,49 puntos |
| openbookqa | acc_norm, % | 37,20 | 37,40 | +0,20 puntos |
| winogrande | acc, % | 61,40 | 61,01 | -0,39 puntos |

Segun la model card, la perplejidad se calcula sobre el split de test completo de wikitext-2-raw-v1 en ventanas no solapadas de 1024 tokens; las precisiones proceden de lm-evaluation-harness con los valores por defecto de shots de cada tarea. En el modelo cuantizado, las entradas se rellenaron a la derecha hasta un multiplo de 32 tokens y el relleno se elimino de la salida; la herramienta `genai-evaluate` actualmente solo reproduce la perplejidad. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,5 GB; los pesos completos superan los 2.000 millones de parametros en FP8 con escalas en bfloat16, mas KV cache en bfloat16 y embeddings/normas sin cuantizar. No se publica una estimacion de pico de memoria.
- GPU recomendadas: no disponible; la model card no especifica GPUs, y la herramienta esta orientada a evaluacion en CEVA NeuPro-M y a exportacion a ONNX, no a un hardware concreto de GPU.
- Cabe en GPU de consumo: no disponible (sin datos publicados de memoria pico ni de compatibilidad).
- Opciones de despliegue: PyTorch con LiteML 30.10.0 o superior e importacion previa de `liteml.ailabs_liteml.hf`; exportacion a ONNX QDQ con GenAI Model Factory 0.18.0 o superior; el tag `text-generation-inference` es declarado en el Hub, pero no hay documentacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| CevaIP/Qwen3-1.7B-FP8-g32 | 2.031.739.960 (Hub) | 1024 en evaluacion | Apache 2.0 | Hugging Face, 32 descargas, 1 like | wikitext-2 ppl 19,020; arc_easy 71,04 |
| Qwen/Qwen3-1.7B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Modelo base referenciado | wikitext-2 ppl 18,557; arc_easy 69,82 |
| Otras cuantizaciones FP8 del mismo base | no disponible | no disponible | Apache 2.0 o superior | no disponible | no disponible |

La comparativa se limita al modelo base y a este checkpoint cuantizado; no se dispone de datos de terceros para una comparacion mas amplia.

## Limitaciones y advertencias

- Longitud de secuencia obligatoria multiplo de 32; `model.generate()` no es compatible con el checkpoint en PyTorch.
- Requiere LiteML 30.10.0 o superior e importar `liteml.ailabs_liteml.hf` antes de `from_pretrained`.
- La cuantizacion introduce degradaciones medidas en perplejidad (+2,5%) y en hellaswag, piqa y winogrande (hasta -0,49 puntos); el uso de otras versiones de LiteML o GenAI Model Factory puede dar numeros distintos.
- Los resultados de lm-evaluation-harness no son reproducibles directamente con `genai-evaluate` en la version indicada, que solo reproduce la perplejidad.
- No se declaran idiomas soportados; no se puede asumir cobertura multilingue a partir de la model card.
- Riesgo de alucinacion: no evaluado en esta model card; depende del comportamiento del modelo base Qwen3-1.7B.
- Licencia Apache 2.0 con soporte "as is" para evaluacion en NeuPro-M; no hay compromiso de tiempos de soporte sin contacto con CEVA.
- No se documenta soporte para tool calling, agentes o modo thinking en este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CevaIP/Qwen3-1.7B-FP8-g32
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE

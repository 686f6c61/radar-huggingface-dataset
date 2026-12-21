# Hooshaai/qwen-2.5-0.5b-xattention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-xattention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor, Hoosha AI (Mohammad Taha Majlesi), ha sustituido quirurgicamente los bloques de atencion del decoder por el modulo `xattention` del registro `ATTENTION_REGISTRY` del proyecto NeuralOps. Se trata de una atencion block-sparse con enrutamiento coarse-to-fine (seleccion top-k de bloques a nivel grueso y atencion densa dentro de los bloques elegidos), orientada a reducir el coste cuadratico de la atencion en contextos largos.

El modelo no es un modelo de proposito general: es una pieza de investigacion sobre atencion subcuadratica, entrenada mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validacion) y distribuida como pesos de atencion (`attention_weights.safetensors`, 86,28 MB) que deben aplicarse sobre el modelo base Qwen2.5-0.5B. Su relevancia es metodologica: documenta de forma transparente el coste de reemplazar atencion densa por atencion dispersa (la perplejidad empeora drasticamente tras la cirugia).

El checkpoint tiene 0,5B parametros, ventana de contexto heredada de Qwen2.5 (32.768 tokens en el modelo base), licencia MIT y un unico idioma declarado, ingles. El repositorio ocupa 0,1 GB y registra 81 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con cirugia de atencion: patron hibrido 3:1, 18/24 capas con `xattention` block-sparse y 6/24 capas con atencion cuadratica completa en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B; 14 cabezas query, 2 cabezas KV, head_dim=64, hidden_size=896) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-0.5B soporta 32.768 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (86,28 MB), mas `config.json` (2,2 KB), `tokenizer.json` (10,89 MB) y `training_metrics.json` (366 B) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia" de atencion con patron `hybrid_3_1`: 18 de las 24 capas del decoder se transplantan a `xattention` mediante el `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` (14 cabezas query, 2 cabezas KV, head_dim=64, hidden_size=896) con expansion automatica 7x de cabezas KV y respeta el contrato de un unico `o_proj`. Las 6 capas restantes conservan atencion cuadratica completa como anclas. El modulo `xattention` soporta causalidad, bidireccionalidad, cross-attention, GQA nativo y RoPE, y su pipeline proyecta Q, K y V (con LoRA), aplica RoPE con recorte de `past_len`, concatena la KV-cache y, cuando el numero de bloques es grande y `keep_ratio != 1`, ejecuta enrutamiento coarse a nivel de bloque, selecciona los top-k bloques y hace atencion fina dentro de ellos; incluye un kernel Triton opcional.

El entrenamiento consistio en destilacion de conocimiento en dos etapas sobre WikiText-2: Stage 1 (alineamiento con backbone congelado, 138 pasos, 54,1 s, `lm_head` puenteado, MSE y coseno por capa con peso 0,25) y Stage 2 (KD de representacion multicapa, 337 pasos, 125,9 s, MSE y coseno por capa con peso 0,50). En total, 475 pasos y 180,3 s con `seq_len=512`, `grad_accum=4`, `topk=64` y un pico de VRAM de 12.476 MB en FP16 autocast con parametros maestros en FP32. La telemetria indica una perplejidad causal pre-KD de 149,25 (linea base zero-shot tras la cirugia) y una perplejidad final de validacion de 25.732,97: el proceso de destilacion no recupero el rendimiento del modelo base, sino que lo degrada de forma severa.

## Capacidades

- Generacion de texto autoregresiva causal (`pipeline_tag: text-generation`), heredada de Qwen2.5-0.5B.
- Atencion subcuadratica block-sparse con enrutamiento top-k de bloques (`xattention`), con soporte causal, bidireccional y cross-attention a nivel de modulo.
- Soporte nativo de GQA y RoPE, con slicing de `past_len` para generacion con KV-cache.
- Kernel Triton opcional para acelerar la atencion dispersa.
- Capacidad conversacional declarada en las etiquetas del repositorio, aunque el entrenamiento se limita a WikiText-2.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion densa por `xattention` en un modelo de 0,5B, comparando la perplejidad pre-KD (149,25) y post-KD (25.732,97) frente al Qwen2.5-0.5B original.
- Validacion de infraestructura NeuralOps: permite probar de extremo a extremo el flujo `apply_qwen_attention_surgery` + carga de `attention_weights.safetensors` con `strict=False` y la API `load_surgeried_model` del hub de NeuralOps.
- Pruebas de integracion del kernel Triton: util para verificar que el camino disperso (top-k de bloques con `topk=64` y `keep_ratio != 1`) se ejecuta correctamente en GPU antes de portar la tecnica a modelos mayores.
- Experimentos de destilacion de conocimiento: la telemetria de dos etapas (alineamiento con backbone congelado y KD de representacion multicapa) sirve como plantilla para disenar recetas de recuperacion tras cirugias de atencion.
- Estudio de contratos de adaptadores: el `QwenAttentionAdapter` con expansion 7x de cabezas KV y contrato de un unico `o_proj` es un caso de prueba para desarrollar adaptadores equivalentes en otras familias de modelos.
- Docencia y analisis de arquitecturas: ejemplo concreto y medible de compromiso entre eficiencia computacional y calidad de modelado del lenguaje.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni despliegues comerciales con requisitos de calidad, dado el nivel de perplejidad declarado.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| qwen-2.5-0.5b-xattention-wikitext2 | Causal Language Modeling | Salesforce/wikitext (wikitext-2-raw-v1, validation) | Perplexity | 25.732,97 (no verificado) |
| qwen-2.5-0.5b-xattention-wikitext2 (Stage 0, pre-KD) | Causal Language Modeling | wikitext-2-raw-v1 | Perplexity | 149,25 |

Los valores proceden del `model-index` y de la telemetria de la model card del autor. La metrica final figura con `verified: false`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 0,5B parametros, en FP16 el peso ronda 1 GB y en cuantizacion de 4 bits aproximadamente 0,3-0,5 GB, pero el autor no publica cifras de inferencia.
- VRAM de entrenamiento documentada: pico de 12.476 MB en FP16 autocast con parametros maestros en FP32 durante la destilacion (`seq_len=512`, `grad_accum=4`).
- GPU recomendadas: no disponible. El entrenamiento cabe en GPU de 16 GB o superiores; para inferencia, cualquier GPU consumer con 2 GB o mas de VRAM deberia ser suficiente por tamano, aunque no hay datos verificados.
- Cabe en GPU consumer: si, por tamano de parametros (0,5B), siempre que se disponga del modelo base Qwen2.5-0.5B y del codigo NeuralOps para aplicar la cirugia.
- Opciones de despliegue: el repositorio no incluye pesos completos en formato GGUF ni safetensors de modelo completo; la carga requiere `transformers` con `AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-0.5B")`, aplicar `apply_qwen_attention_surgery(model, attn_key="xattention", pattern="hybrid_3_1")` y cargar `attention_weights.safetensors` con `strict=False`, o bien usar `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-xattention-wikitext2 | 0,5B | No disponible (base: 32.768) | 25.732,97 (validacion, no verificado) | MIT | Pesos de atencion sobre Qwen2.5-0.5B |
| Qwen/Qwen2.5-0.5B | 0,5B | 32.768 | No disponible en la informacion proporcionada | Qwen Research License (segun el modelo base) | Pesos completos en Hugging Face |
| Otros modelos de 0,5B con atencion subcuadratica | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base es la mas relevante: este checkpoint no sustituye a Qwen2.5-0.5B, sino que lo modifica quirurgicamente y empeora su perplejidad en WikiText-2 de forma sustancial segun los propios datos del autor.

## Limitaciones y advertencias

- La perplejidad de validacion declarada (25.732,97) es muy superior a la linea base pre-KD (149,25), lo que indica que la destilacion no logro recuperar la calidad del modelo tras la cirugia; la generacion resultante sera de baja calidad.
- La metrica de benchmark figura como `verified: false`; no ha sido validada de forma independiente.
- Entrenado unicamente sobre WikiText-2 en ingles; no hay evidencia de capacidades multilingues, de codigo, matematicas ni de instrucciones.
- El checkpoint solo contiene pesos de atencion (86,28 MB); requiere descargar Qwen2.5-0.5B y el codigo NeuralOps (`apply_qwen_attention_surgery`) para funcionar. La carga con `strict=False` puede ocultar claves no coincidentes.
- La model card enlaza un repositorio `tahamajs/qwen-2.5-0.5b-xattention-wikitext2` en los ejemplos de codigo, distinto del ID `Hooshaai/qwen-2.5-0.5b-xattention-wikitext2` del repositorio; conviene verificar cual es la referencia canonica.
- La licencia MIT se declara en el repositorio, pero el modelo base Qwen2.5-0.5B tiene su propia licencia; el uso comercial debe revisarse contra las condiciones del modelo base.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- Riesgo de alucinacion y de generacion incoherente elevado dado el estado del entrenamiento; no apto para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-xattention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext

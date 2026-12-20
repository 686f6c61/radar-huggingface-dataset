# Hooshaai/qwen-2.5-0.5b-moe-deltakv-paged-wikitext2

## Resumen

`qwen-2.5-0.5b-moe-deltakv-paged-wikitext2` es un checkpoint experimental publicado por Hoosha AI que parte de `Qwen/Qwen2.5-0.5B` y sustituye 18 de sus 24 capas de atencion por un modulo propio denominado `moe_deltakv_paged` (`MoEDeltaKVPagedAttention`), registrado en el catalogo `ATTENTION_REGISTRY` de la libreria NeuralOps. El objetivo declarado es explorar atencion subcuadratica hibrida (paged attention con mezcla de expertos y DeltaKV) sobre un transformer causal pequeno, mediante cirugia de atencion y destilacion de conocimiento en dos etapas.

El modelo se presenta como una pieza de investigacion del "Qwen Attention Zoo" de NeuralOps, no como un modelo listo para produccion: su perplejidad en WikiText-2 (1745,31) es identica antes y despues de la destilacion, lo que indica que el procedimiento no recupero la calidad del modelo base. Con 0,5B parametros en el backbone, contexto heredado de Qwen2.5 y licencia MIT, su interes es fundamentalmente metodologico: sirve para reproducir y auditar el reemplazo de bloques de atencion y el contrato de adaptacion GQA.

La relevancia actual es limitada fuera del ambito de investigacion en atencion eficiente. El repo ocupa 0,1 GB, usa la libreria `neuralops` (no `transformers` estandar para cargar los pesos quirurgicos) y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atencion hibrida 3:1: 18/24 capas con `moe_deltakv_paged` y 6/24 capas de atencion cuadratica completa en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; no se detalla el recuento exacto tras la cirugia) |
| Parametros activos | no disponible (el modulo se describe como MoE, pero no se publica el numero de expertos ni de parametros activos) |
| Longitud de contexto | no disponible en la model card (el backbone Qwen2.5-0.5B soporta hasta 32 768 tokens; la configuracion efectiva tras la cirugia no se especifica) |
| Tipos de cuantizacion | no disponible (solo se documenta FP16 con autocast y parametros maestros en FP32 durante el entrenamiento) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 944,59 MB, `attention_weights.safetensors` 86,38 MB), `config.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

El backbone es Qwen2.5-0.5B: 24 capas, `hidden_size=896`, 14 cabezas de query, 2 cabezas KV (GQA 7:1) y `head_dim=64`. Sobre ese backbone se aplica un patron de cirugia `hybrid_3_1`: cada cuatro capas, tres se sustituyen por `MoEDeltaKVPagedAttention` y una se conserva como ancla cuadratica completa. El adaptador `QwenAttentionAdapter` traduce las proyecciones de `Qwen2Attention`, expande las cabezas KV 7x cuando es necesario y aplica un contrato de bypass con una unica `o_proj`. El modulo declara soporte causal, bidireccional, cross-attention, GQA nativo y operador de atencion personalizado; el soporte RoPE figura como `N/A`. Tiene dos rutas de ejecucion: atencion densa completa cuando `num_pages <= 1` o `enable_moe=False`, y atencion paged con MoE en caso contrario.

El entrenamiento es una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), con `seq_len=512`, `grad_accum=4` y `topk=64`. La etapa 1 (alineacion con backbone congelado) duro 86 pasos (54,5 s) con MSE y coseno por capa a peso 0,25 y `lm_head` congelado; la etapa 2 (destilacion de representaciones multicapa) duro 198 pasos (125,4 s) con peso 0,50. En total, 284 pasos y 180,3 s con un pico de VRAM de 15 119 MB en FP16 con parametros maestros en FP32. La perplejidad causal paso de 1745,31 antes de la destilacion a 1745,31 despues (delta +0,00), es decir, no hubo recuperacion medible.

## Capacidades

- Generacion de texto causal autorregresiva en ingles, con soporte de decodificacion y muestreo estandar.
- Atencion causal, bidireccional y cross-attention a nivel de modulo (segun la tabla de capacidades del propio modulo).
- GQA nativo con expansion automatica de cabezas KV 7x en las capas transplantadas.
- Ejecucion dual: ruta densa cuadratica cuando el numero de paginas es 1 o el MoE esta desactivado, y ruta paged con MoE en el resto de casos.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento, vision ni audio.
- Capacidad multilingue no disponible: solo se declara ingles.

## Casos de uso

- Investigacion en atencion eficiente: banco de pruebas para comparar `moe_deltakv_paged` frente a atencion cuadratica completa bajo el mismo backbone, midiendo perplejidad y coste de memoria en WikiText-2.
- Reproduccion de cirugia de atencion: validar el contrato `QwenAttentionAdapter` (expansion 7x de cabezas KV, single-`o_proj`) sobre un modelo de 0,5B antes de escalar a modelos mayores.
- Estudio de destilacion post-cirugia: analizar por que la destilacion en dos etapas con MSE y coseno por capa no reduce la perplejidad en este caso concreto, usando las metricas de `training_metrics.json`.
- Pruebas de integracion de la libreria NeuralOps: verificar la carga con `load_surgeried_model` y la API universal del Hub en entornos de desarrollo.
- Experimentos de memoria en GPU consumer: el checkpoint de ~1 GB en FP16 permite iterar rapidamente sobre variantes de atencion paged sin grandes recursos.
- Docencia y divulgacion: ejemplo didactico de como se sustituye un bloque de atencion en un transformer y que artefactos genera el proceso (pesos completos mas pesos de atencion separados).

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion (Causal LM) | `Salesforce/wikitext`, `wikitext-2-raw-v1`, split validation | 1745,31 |
| Perplejidad pre-destilacion (Stage 0) | mismo dataset | 1745,31 |
| Delta de perplejidad tras destilacion | mismo dataset | +0,00 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La perplejidad de 1745,31 es muy superior a la de un Qwen2.5-0.5B sin modificar en WikiText-2, lo que sugiere que la cirugia degrada gravemente el modelo y la destilacion no lo recupera.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en FP16 para los pesos (944,59 MB de `model.safetensors` mas 86,38 MB de `attention_weights.safetensors`), mas overhead de activaciones y cache KV; el entrenamiento reportado alcanzo 15 119 MB de pico.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16; el entrenamiento de la destilacion requirio ~15 GB (clase RTX 4090, A5000 o superior).
- Cabe en GPU consumer: si, en tarjetas de 4 GB o mas (GTX 1650 4 GB, RTX 3050, RTX 4060, etc.) para inferencia.
- Opciones de despliegue: la via documentada es la libreria `neuralops` (`load_surgeried_model`) o `transformers` con `apply_qwen_attention_surgery`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el modulo de atencion personalizado probablemente impida usarlos sin portar el operador.
- Latencia y throughput: no disponibles. El unico dato temporal es el entrenamiento (284 pasos en 180,3 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-moe-deltakv-paged-wikitext2` | 0,5B | no disponible | 1745,31 (declarada) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | 32 768 | no disponible en esta ficha | Apache 2.0 (segun el modelo base) | Hugging Face, `transformers`, vLLM, llama.cpp |
| Otros modelos de ~0,5B (p. ej. variantes de la familia Qwen2.5) | 0,5B | hasta 32 768 | no disponible | segun variante | Hugging Face |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada: solo se conoce el resultado del propio modelo y la identidad del backbone. Cualitativamente, el modelo base Qwen2.5-0.5B es la referencia natural, ya que este checkpoint es una modificacion suya con licencia MIT y pesos en safetensors.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad de 1745,31 en WikiText-2 es muy alta para un modelo de 0,5B y no mejoro tras la destilacion (delta +0,00); no es apto para uso en produccion.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen2.5-0.5B y entrenarse solo en WikiText-2 en ingles, hereda los sesgos del backbone y del corpus.
- Riesgo de alucinacion: alto, coherente con la perplejidad reportada y con un ajuste limitado a 284 pasos sobre un unico dataset.
- Idioma: solo ingles declarado; no hay garantia de comportamiento en castellano ni en otros idiomas.
- Contexto: la longitud efectiva tras la cirugia no se especifica; la ruta paged depende de `num_pages` y `page_size`, y con `num_pages <= 1` se usa atencion densa.
- Licencia: MIT, permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun la documentacion de Qwen) que conviene verificar antes de redistribuir.
- Dependencia de codigo externo: requiere la libreria `neuralops` y un modulo de atencion personalizado; no es compatible de forma directa con stacks de inferencia estandar.
- Caveat de reproducibilidad: los resultados del `model-index` estan marcados como no verificados y la model card mezcla identificadores `Hooshaai/...` y `tahamajs/...` en los ejemplos de carga.
- Sin soporte documentado de tool calling, agentes, vision ni modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-moe-deltakv-paged-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext

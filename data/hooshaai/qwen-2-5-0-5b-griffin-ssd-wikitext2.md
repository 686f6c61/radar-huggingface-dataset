# Hooshaai/qwen-2.5-0.5b-griffin-ssd-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-griffin-ssd-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que los bloques de atencion del decoder han sido sustituidos quirurgicamente por el modulo `griffin_ssd` (atencion hibrida: ventana local mas SSD linear attention) del registro `ATTENTION_REGISTRY` de la libreria NeuralOps. El modelo lo publica Hooshaai (Mohammad Taha Majlesi) y se enmarca en el proyecto "Qwen Attention Zoo", orientado a estudiar la viabilidad de reemplazar atencion cuadratica por alternativas subcuadraticas en modelos ya entrenados.

El checkpoint tiene 510.085.240 parametros y mantiene la arquitectura base Qwen2 (hidden_size 896, 14 cabezas de query, 2 cabezas KV, head_dim 64, 24 capas). La intervencion sigue el patron `hybrid_3_1`: 18 de las 24 capas se transplantan a `griffin_ssd` y 6 capas ancla cuadraticas se conservan en los indices 3, 7, 11, 15, 19 y 23. Tras la cirugia, el modelo se recupera mediante destilacion de conocimiento en dos etapas sobre WikiText-2, pasando de una perplejidad de 379.143,46 a 171,65.

Su relevancia es fundamentalmente de investigacion: es un ejemplo reproducible y documentado de "surgery" de atencion sobre un modelo pequeno, con telemetria completa del proceso de destilacion, util para quienes exploran arquitecturas hibridas y atencion lineal sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atencion hibrida `griffin_ssd` (ventana local + SSD linear attention) en 18/24 capas y atencion cuadratica completa en 6/24 |
| Parametros totales | 510.085.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con seq_len=512; contexto nativo de Qwen2.5-0.5B no declarado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 972,96 MB y `attention_weights.safetensors` 114,75 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una sustitucion modular de atencion mediante `QwenAttentionAdapter`, que mapea las proyecciones `Qwen2Attention` (14 cabezas de query, 2 cabezas KV, head_dim 64, hidden_size 896) con expansion automatica de cabezas KV 7x donde es necesario y respeta el contrato de bypass de una unica `o_proj`. El patron `hybrid_3_1` intercala bloques `GriffinSSDBlock` con capas cuadraticas ancla, de modo que el modelo combina atencion local de ventana, SSD linear attention y atencion completa. El modulo `griffin_ssd` declara soporte causal autoregresivo, bidireccional y cross-attention, pero no soporte nativo de GQA ni de RoPE (marcado como N/A).

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`). La etapa 1 (alineacion con backbone congelado) ejecuta 77 pasos en 54,6 s con `lm_head` bypassado y perdida MSE + coseno por capa con peso 0,25. La etapa 2 (destilacion de representaciones multicapa) ejecuta 200 pasos en 125,3 s con peso 0,50. En total, 277 pasos de optimizacion en 180,3 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 20.004 MB en FP16 autocast y parametros maestros del estudiante en FP32. La perplejidad causal pasa de 379.143,46 (baseline zero-shot tras la cirugia) a 171,65 tras la destilacion.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Conversacion multi-turno basica (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo limitados por el tamano de 0,5B y por el dominio de ajuste (WikiText-2).
- Soporte de atencion causal, bidireccional y cross-attention a nivel de modulo `griffin_ssd`.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion cuadratica por `griffin_ssd` en un modelo ya entrenado, comparando la perplejidad antes y despues de la destilacion.
- Experimentos de destilacion de conocimiento: la telemetria de dos etapas (77 + 200 pasos, perdidas MSE + coseno) permite replicar y ajustar recetas de recuperacion tras cirugia de atencion en modelos de menos de 1B.
- Prototipado de modelos hibridos en entornos con VRAM limitada: con 510M de parametros y pesos de ~1,1 GB, cabe en GPUs consumer para pruebas de generacion y evaluacion de perplejidad.
- Evaluacion comparativa de patrones de intercalado: el patron `hybrid_3_1` con 6 capas ancla cuadraticas permite estudiar el compromiso entre coste computacional y calidad frente a un modelo totalmente cuadratico.
- Generacion de texto en ingles de baja latencia para demos y pruebas de integracion con la libreria NeuralOps (`load_surgeried_model`).
- Docencia y formacion tecnica: ejemplo practico de como se aplica una cirugia de atencion paso a paso con `apply_qwen_attention_surgery` y se valida con WikiText-2.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplexity | 171,65 |

Telemetria adicional del proceso de destilacion declarada en la model card:

| Metrica | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0) | 379.143,46 |
| Perplejidad causal post-KD | 171,65 |
| Delta de perplejidad | -378.971,80 |
| Pasos de optimizacion totales | 277 (180,3 s) |
| VRAM pico | 20.004 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos mas overhead de activaciones y cache KV; en la practica cabe en GPUs consumer de 4-8 GB.
- VRAM durante el entrenamiento de destilacion: 20.004 MB de pico segun la model card, lo que requiere GPUs de 24 GB o superiores (A100, H100, RTX 3090/4090 con precaucion).
- GPU recomendadas: cualquier GPU con al menos 4 GB para inferencia; A100/H100 o RTX 3090/4090 para reproducir la destilacion.
- Cabe en GPU consumer: si, en tarjetas con 4-8 GB o superiores en FP16; en cuantizacion no declarada no hay datos.
- Opciones de despliegue: la model card documenta `transformers` con `apply_qwen_attention_surgery` y la API `neuralops.hub.load_surgeried_model`; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-griffin-ssd-wikitext2 | 510M | no disponible | PPL WikiText-2 val: 171,65 | MIT | Hugging Face, 57 descargas |
| Qwen/Qwen2.5-0.5B (base) | 494M aprox. | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (segun el modelo base) | Hugging Face |
| Alternativas de atencion lineal/hibrida de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de perplejidad del modelo base ni de otros modelos hibridos de tamano similar en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Perplejidad de 171,65 en WikiText-2: es un valor alto para un modelo de 0,5B, lo que indica que la recuperacion tras la cirugia es parcial y la calidad de generacion sera limitada.
- El ajuste se ha realizado exclusivamente sobre WikiText-2 en ingles; el dominio y el idioma estan restringidos y el modelo puede degradarse fuera de ese registro.
- Riesgo elevado de alucinacion y de generacion incoherente por el tamano reducido y la destilacion parcial.
- No se declara soporte de GQA ni de RoPE en el modulo `griffin_ssd`, lo que puede afectar a la extension de contexto y a la eficiencia en produccion.
- La licencia MIT aplica al checkpoint publicado; el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun la informacion del modelo base), que debe verificarse antes de uso comercial.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- No hay datos de cuantizacion, latencia ni throughput, por lo que no se recomienda su uso en produccion sin evaluacion previa.
- El pipeline de carga requiere la libreria NeuralOps y el script `apply_qwen_attention_surgery`; no es un checkpoint estandar de `transformers` sin ese paso.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-griffin-ssd-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- GitHub NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext

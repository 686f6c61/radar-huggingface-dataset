# Hooshaai/qwen-2.5-0.5b-wgqa-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-wgqa-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirurgicamente 18 de las 24 capas de atencion del decoder por un modulo experimental llamado `wgqa_attention` (Weighted Grouped-Query Attention), perteneciente al registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El modelo no se entrena desde cero: parte de los pesos del modelo base de Qwen y aplica una "cirugia" de atencion seguida de una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validacion).

El objetivo es demostrar que es posible reemplazar bloques de atencion cuadratica estandar por variantes subcuadraticas o hibridas manteniendo la calidad de modelado del lenguaje tras un proceso de recuperacion por destilacion. El checkpoint reporta una perplejidad de validacion de 11,85 en WikiText-2, frente a 35,45 inmediatamente despues de la cirugia, lo que supone una recuperacion de 23,60 puntos de perplejidad en 440 pasos de optimizacion.

Es relevante ahora porque ejemplifica una linea de trabajo creciente: la sustitucion modular de operadores de atencion en modelos abiertos pequenos para investigar eficiencia computacional sin reentrenar el modelo completo. El repo ocupa 0,1 GB y contiene unicamente los pesos de atencion modificados (`attention_weights.safetensors`, 86,28 MB), no un modelo completo listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con atencion hibrida: 18/24 capas con `wgqa_attention` y 6/24 capas con atencion cuadratica completa |
| Parametros totales | 0,5 mil millones (heredados de Qwen2.5-0.5B; el repo solo publica los pesos de atencion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 86,28 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer causal decoder-only con 14 cabezas de query, 2 cabezas KV, `head_dim=64` y `hidden_size=896`. Sobre esa base se aplica un patron de cirugia `hybrid_3_1`: se sustituyen 18 de las 24 capas de atencion por `wgqa_attention` mediante el adaptador `QwenAttentionAdapter`, que gestiona la expansion 14:2 de cabezas GQA (expansion 7x cuando es necesario) y respeta el contrato de proyeccion de salida unica (`o_proj`). Las 6 capas restantes, en los indices `[3, 7, 11, 15, 19, 23]`, conservan la atencion cuadratica completa como anclas.

El modulo `WeightedGroupedQueryAttention` incorpora pesos de importancia aprendibles por cabeza KV, LoRA, cache KV y mascara causal; soporta atencion causal, bidireccional, cross-attention, GQA nativo y RoPE. La recuperacion de calidad se realiza mediante destilacion de conocimiento en dos etapas: la etapa 1 (alineamiento con backbone congelado) ejecuta 133 pasos (54,3 s) con `lm_head` omitido y perdida de MSE y coseno por capa (peso 0,25); la etapa 2 (destilacion de representaciones multicapa) ejecuta 307 pasos (125,9 s) con peso 0,50. En total, 440 pasos y 180,5 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando un pico de VRAM de 15.660 MB en FP16 autocast con parametros maestros FP32.

## Capacidades

- Generacion de texto autoregresiva causal en ingles.
- Modelado de lenguaje y calculo de perplejidad sobre corpus como WikiText-2.
- Soporte nativo de GQA, RoPE, cache KV y mascara causal en las capas sustituidas.
- Soporte de cross-attention y atencion bidireccional a nivel de modulo (util para investigacion de operadores).
- Capacidad conversacional heredada del modelo base Qwen2.5-0.5B, aunque no se documenta su preservacion tras la cirugia.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion de operadores de atencion: el checkpoint permite comparar el comportamiento de `wgqa_attention` frente a atencion cuadratica estandar en un modelo pequeno, con metricas reproducibles de perplejidad en WikiText-2.
- Experimentos de cirugia modular: sirve como referencia para validar el adaptador `QwenAttentionAdapter` y el patron `hybrid_3_1` antes de escalar a modelos mayores.
- Destilacion de conocimiento: los scripts y telemetria (440 pasos, 180,5 s, 15.660 MB de VRAM) son una plantilla para reproducir pipelines de recuperacion tras reemplazo de capas.
- Evaluacion de eficiencia subcuadratica: util para medir el impacto de variantes de atencion en latencia y memoria en entornos academicos con una sola GPU de 16 GB.
- Prototipado de modelos ligeros en ingles: al heredar el tokenizador y el `lm_head` de Qwen2.5-0.5B, puede usarse para generar texto en tareas de baja exigencia una vez cargado el modelo base.
- Docencia y formacion: ejemplo didactico de como se sustituye un bloque de atencion sin reentrenar el modelo completo y como se mide la degradacion y recuperacion con perplejidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion (causal LM) | WikiText-2 (`wikitext-2-raw-v1`, validation) | 11,85 |

Telemetria adicional del proceso de destilacion:

| Etapa | Valor |
|---|---|
| Perplejidad pre-destilacion (Stage 0) | 35,45 |
| Perplejidad post-destilacion | 11,85 |
| Delta de perplejidad | -23,60 |
| Pasos totales / tiempo | 440 pasos / 180,5 s |
| Pico de VRAM | 15.660 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el proceso de destilacion requirio 15.660 MB en FP16 autocast con parametros maestros FP32.
- GPU recomendadas: no disponible; por el pico de VRAM del entrenamiento, una GPU de 16 GB (por ejemplo RTX 4080/4090 o A4000) es suficiente para reproducir el pipeline.
- Cabe en GPU de consumo: si, siempre que se disponga de al menos 16 GB para el proceso de destilacion; la inferencia del modelo base de 0,5B en FP16 es muy ligera.
- Opciones de despliegue: el repo usa la libreria `neuralops` (`load_surgeried_model`) y tambien ofrece carga manual con `transformers` + `safetensors` aplicando `apply_qwen_attention_surgery`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-wgqa-attention-wikitext2` | 0,5B | No disponible | PPL WikiText-2: 11,85 | MIT | Hugging Face (78 descargas) |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de NeuralOps Attention Zoo | No disponible | No disponible | No disponible | No disponible | Repositorio NeuralOps |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio contiene solo los pesos de atencion (`attention_weights.safetensors`); no es un modelo autonomo y requiere cargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugia antes de usarlo.
- El modelo esta entrenado y evaluado unicamente en ingles; no se garantiza comportamiento en otros idiomas.
- La perplejidad de 11,85 esta declarada por el autor y marcada como no verificada (`verified: false`).
- La destilacion se realizo exclusivamente sobre WikiText-2, por lo que el rendimiento en dominios distintos (codigo, matematicas, conversacion) no esta caracterizado.
- Al tratarse de una modificacion experimental de la atencion, pueden aparecer degradaciones en capacidades conversacionales o de instrucciones heredadas del modelo base.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de 0,5B, el riesgo de alucinacion es inherentemente alto.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-0.5B antes de produccion.
- El campo `library_name: neuralops` implica dependencia de una libreria no estandar; la integracion con ecosistemas habituales (vLLM, TGI, llama.cpp) no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-wgqa-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/da (referencia incompleta en la model card; el enlace completo a `Hooshaai/neuralops-results` no esta disponible)
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext

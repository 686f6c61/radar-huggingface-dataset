# Hooshaai/qwen-2.5-0.5b-svd-compressed-wikitext2

## Resumen

Hooshaai/qwen-2.5-0.5b-svd-compressed-wikitext2 es un checkpoint derivado de Qwen/Qwen2.5-0.5B en el que el autor (Hoosha AI, Mohammad Taha Majlesi) ha sustituido quirúrgicamente parte de los bloques de atencion por el modulo `svd_compressed` (`SVDCompressedAttention`) del registro `ATTENTION_REGISTRY` del proyecto NeuralOps, y ha recuperado el rendimiento mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). No es un modelo nuevo entrenado desde cero, sino un experimento de cirugia de atencion sobre un modelo base de 0.5B parametros.

La relevancia es fundamentalmente metodologica: el repositorio documenta de forma muy detallada el procedimiento de reemplazo (patron hibrido 3:1, 18 de 24 capas transplantadas y 6 capas cuadraticas de anclaje en los indices 3, 7, 11, 15, 19 y 23), la telemetria de la destilacion (perplejidad de 335030.92 antes de la KD y 195.39 despues, en 291 pasos y 180.2 segundos) y los artefactos de pesos (64.25 MB en `attention_weights.safetensors`). Es, por tanto, una referencia util para quienes investigan atencion subcuadratica, compresion SVD de proyecciones y tecnicas de recuperacion tras modificar la arquitectura de un transformer.

El modelo esta pensado para generacion de texto causal en ingles, con licencia MIT, y se distribuye como pesos de atencion que deben cargarse sobre el modelo base Qwen2.5-0.5B aplicando antes la cirugia mediante el script del proyecto NeuralOps. No se han publicado evaluaciones de capacidades generales (razonamiento, codigo, matematicas) mas alla de la perplejidad en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2.5-0.5B con atencion hibrida: 18/24 capas con `SVDCompressedAttention` (proyecciones SVD truncadas, adaptadores LoRA entrenables, soporte GQA y RoPE) y 6/24 capas con atencion cuadratica completa |
| Parametros totales | 0.5B (heredados del modelo base Qwen/Qwen2.5-0.5B); no se especifica el numero exacto de parametros tras la cirugia |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento de la KD uso `seq_len=512`) |
| Tipos de cuantizacion | no disponible; los pesos se publican en safetensors (FP16 en el ejemplo de carga) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 64.25 MB); requiere cargar el modelo base Qwen2.5-0.5B por separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer causal con 14 cabezas de consulta, 2 cabezas KV (GQA 14:2), `head_dim=64` y `hidden_size=896`. Sobre esa base se aplica el patron de cirugia `hybrid_3_1`: 18 de las 24 capas se sustituyen por `SVDCompressedAttention` mediante el `QwenAttentionAdapter`, que gestiona la expansion 7x de cabezas KV cuando es necesaria y aplica el contrato de derivacion unica de `o_proj` (Single-`o_proj`). Las 6 capas restantes conservan atencion cuadratica completa como anclas, en los indices 3, 7, 11, 15, 19 y 23. El modulo `SVDCompressedAttention` declara soporte para atencion causal, bidireccional, cross-attention, GQA, RoPE y residuales dispersos opcionales, y es un operador de atencion personalizado.

Tras la cirugia, el modelo queda gravemente degradado (perplejidad causal de 335030.92 en la validacion de WikiText-2) y se recupera con destilacion de conocimiento en dos etapas: una primera etapa de alineacion con backbone congelado (88 pasos, 54.4 s), con `lm_head` puenteado y perdida de MSE y coseno por capa con peso 0.25; y una segunda etapa de KD de representaciones multicapa (203 pasos, 125.4 s) con peso 0.50. En total, 291 pasos de optimizacion en 180.2 s, con `seq_len=512`, `grad_accum=4` y `topk=64`. El pico de VRAM durante el entrenamiento fue de 17729 MB en FP16 autocast con parametros maestros del estudiante en FP32. La perplejidad final en validacion de WikiText-2 es de 195.39.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, heredada de Qwen2.5-0.5B.
- Conversacion multi-turno basica (el pipeline declarado es `text-generation` y los tags incluyen `conversational`).
- Atencion con proyecciones SVD truncadas y adaptadores LoRA entrenables en las capas transplantadas.
- Soporte de GQA (14 cabezas de consulta, 2 cabezas KV) y de RoPE en el modulo de atencion.
- Soporte declarado de atencion bidireccional y cross-attention a nivel de modulo, aunque el uso publicado es generacion causal.
- No hay evidencia publicada de soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como banco de pruebas reproducible para medir el impacto de sustituir atencion cuadratica por `SVDCompressedAttention` con un patron hibrido 3:1, comparando la perplejidad antes y despues de la destilacion.
- Estudio de tecnicas de recuperacion tras cirugia de arquitectura: la telemetria de las dos etapas de KD (pasos, tiempos, pesos de perdida, `seq_len`) permite replicar y variar el protocolo de destilacion sobre otros modelos base.
- Prototipado de modulos de atencion en el ecosistema NeuralOps: el ejemplo de carga con `load_surgeried_model` y con `apply_qwen_attention_surgery` facilita integrar el modulo en experimentos de investigacion sin reentrenar desde cero.
- Evaluacion de compresion de pesos: el artefacto de 64.25 MB en safetensors permite analizar el ahorro de almacenamiento frente a los pesos completos de Qwen2.5-0.5B y su efecto en la perplejidad.
- Generacion de texto en ingles de baja latencia en entornos con recursos limitados: al ser un modelo de 0.5B, es apto para pruebas de inferencia en GPU de consumo, siempre que se acepte la perdida de calidad frente al modelo base.
- Docencia y formacion: el repositorio documenta de forma explicita el contrato del adaptador, la topologia de capas y las metricas de entrenamiento, lo que lo convierte en material didactico para explicar cirugia de atencion y destilacion por capas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`, split validation) | Perplexity | 195.39 |

Telemetria interna del entrenamiento declarada por el autor:

| Metrica / etapa | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0, post-cirugia) | 335030.92 |
| Perplejidad causal post-KD | 195.39 |
| Delta de perplejidad | -334835.54 |
| Etapa 1 (alineacion con backbone congelado) | 88 pasos (54.4 s), peso 0.25 |
| Etapa 2 (KD de representaciones multicapa) | 203 pasos (125.4 s), peso 0.50 |
| Pasos y tiempo totales | 291 pasos / 180.2 s |
| VRAM pico en entrenamiento | 17729 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas de capacidades en la informacion disponible. Tampoco se proporciona la perplejidad del modelo base Qwen/Qwen2.5-0.5B sin cirugia, por lo que no es posible cuantificar la perdida residual atribuible a la sustitucion de atencion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de 0.5B en FP16 ocupa aproximadamente 1 GB de pesos; el pico de VRAM documentado corresponde al entrenamiento (17729 MB), no a la inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe con holgura en GPU de consumo, pero el autor no publica recomendaciones.
- Cabe en consumer GPU: si, por el tamano de 0.5B, aunque no se detallan modelos concretos.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` (`AutoModelForCausalLM`) combinado con `apply_qwen_attention_surgery` y carga de `attention_weights.safetensors` con `strict=False`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Solo se documenta el tiempo de entrenamiento (180.2 s para 291 pasos con `seq_len=512`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-svd-compressed-wikitext2 | 0.5B | no disponible | 195.39 (declarada por el autor) | MIT | Hugging Face, pesos de atencion sobre Qwen2.5-0.5B |
| Qwen/Qwen2.5-0.5B (modelo base) | 0.5B | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Otras variantes del Qwen Attention Zoo de NeuralOps | no disponible | no disponible | no disponible | MIT (segun el repositorio NeuralOps) | Hugging Face (organizacion Hooshaai / tahamajs) |

La comparativa se limita al modelo base y a las variantes del mismo proyecto, ya que la informacion proporcionada no incluye datos de perplejidad ni de contexto de modelos alternativos de 0.5B. No se dispone de resultados de benchmarks de capacidades que permitan comparar calidad mas alla de WikiText-2.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Qwen2.5-0.5B y entrenarse solo con WikiText-2 en ingles, hereda los sesgos del modelo base y del corpus de Wikipedia.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la perplejidad de 195.39 en WikiText-2 es alta en terminos absolutos y sugiere una calidad de modelado del lenguaje limitada.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no se especifica en la model card y el entrenamiento de la KD uso `seq_len=512`, por lo que no hay garantia de comportamiento correcto en secuencias mas largas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado antes de un uso comercial.
- Caveat de produccion: no es un modelo autonomo; requiere descargar Qwen/Qwen2.5-0.5B, aplicar la cirugia con `apply_qwen_attention_surgery` y cargar los pesos de atencion con `strict=False`. El ejemplo de la model card referencia el repositorio `tahamajs/qwen-2.5-0.5b-svd-compressed-wikitext2`, mientras que el ID de este repositorio es `Hooshaai/qwen-2.5-0.5b-svd-compressed-wikitext2`; conviene verificar cual es el identificador correcto en el momento de la carga.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden del propio autor.
- El modulo declara soporte de atencion bidireccional y cross-attention, pero no hay evaluaciones publicadas de esos modos.
- No hay evidencia de soporte de tool calling, agentes ni modo thinking, por lo que no deberia asumirse en pipelines de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-svd-compressed-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmarks: https://huggingface.co/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext

# Hooshaai/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2` es un checkpoint experimental publicado por Hoosha AI (colectivo de investigacion open source) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirurgicamente 18 de sus 24 capas de atencion por un modulo de atencion lineal subcuadratica denominado `triton_svd_linear_attention`, implementado en Triton y con proyecciones de bajo rango basadas en SVD. El resultado es un modelo hibrido con patron 3:1 que conserva seis capas de atencion cuadratica completa como anclas.

El objetivo no es producir un asistente conversacional competitivo, sino servir de banco de pruebas reproducible para estudiar si una atencion lineal subcuadratica puede recuperarse tras una cirugia de arquitectura mediante destilacion de conocimiento en dos etapas. El autor reporta una perplejidad de validacion de 86,79 en WikiText-2 tras 452 pasos de destilacion, frente a una linea base post-cirugia de 174088,24.

Es relevante ahora porque la atencion subcuadratica es una de las lineas activas para escalar la longitud de contexto sin coste cuadratico, y este repositorio aporta telemetria de entrenamiento completa (pasos, tiempos, VRAM pico, deltas de perplejidad) junto con pesos de atencion aislados de solo 57,16 MB, lo que facilita la replicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only hibrido: 18/24 capas con `triton_svd_linear_attention` (patron `hybrid_3_1`) y 6/24 capas de atencion cuadratica completa en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Qwen2.5-0.5B, del orden de 0,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con `seq_len=512`; el modelo base Qwen2.5-0.5B soporta contextos mayores, pero no se declara en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (57,16 MB) mas `config.json` (2,2 KB), `tokenizer.json` (10,89 MB) y `training_metrics.json` (385 B) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-0.5B: `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (`head_dim=64`) y GQA con expansion 14:2. Sobre esa base se aplica un `QwenAttentionAdapter` que sustituye las proyecciones de atencion y aplica un contrato de `Single-o_proj` (bypass de una unica proyeccion de salida). El modulo `TritonSVDLinearAttention` declara soporte causal autoregresivo, bidireccional y cross-attention, con operador de atencion personalizado y sin soporte nativo de GQA ni de RoPE segun la tabla de capacidades del modulo. El patron `hybrid_3_1` intercala bloques: tres capas lineales por cada capa cuadratica, dejando seis anclas cuadraticas para preservar capacidad de recuperacion de informacion exacta.

El entrenamiento es una destilacion de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`). La etapa 1 (alineacion con backbone congelado) ejecuta 108 pasos en 54,4 s con el `lm_head` desactivado y una combinacion de MSE entre estados ocultos por capa y similitud coseno con peso 0,25. La etapa 2 (destilacion de representaciones multicapa) ejecuta 344 pasos en 125,7 s con peso coseno 0,50. En total, 452 pasos en 180,3 s con `seq_len=512`, `grad_accum=4` y `topk=64`, usando autocast FP16 con parametros maestros del estudiante en FP32 y un pico de VRAM de 11680 MB.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, orientada a modelado de lenguaje y continuacion de texto.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen2.5-0.5B, no verificadas ni evaluadas en esta ficha.
- Atencion bidireccional y cross-attention a nivel de modulo, segun la tabla de capacidades del autor.
- Soporte de mascara de atencion en el operador personalizado.
- Capacidades multilingues: limitadas al ingles declarado en la model card.
- Tool calling, function calling y comportamiento de agente: no disponible; no se declara soporte.
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint permite medir la degradacion y recuperacion de perplejidad al sustituir atencion cuadratica por atencion lineal con SVD de bajo rango, usando la telemetria de 452 pasos como referencia reproducible.
- Ablacion de topologias hibridas: el patron `hybrid_3_1` con anclas cuadraticas en indices concretos se puede comparar con otras proporciones (2:1, 4:1) manteniendo el mismo presupuesto de pasos y `seq_len`.
- Validacion de kernels Triton: el modulo `TritonSVDLinearAttention` es un caso de prueba realista para medir rendimiento y correccion de kernels de atencion lineal en GPU, con un modelo de 0,5B que cabe en una sola tarjeta.
- Destilacion de conocimiento como tecnica de reparacion post-cirugia: el esquema de dos etapas (alineacion con backbone congelado y destilacion multicapa) es directamente reutilizable para otros modelos y otros datasets.
- Modelado de lenguaje de bajo coste en ingles: con 0,1 GB de repo y pesos de atencion de 57,16 MB, es adecuado para experimentos de generacion de texto en entornos con VRAM limitada.
- Ensenanza y divulgacion: la separacion entre pesos de atencion y modelo base, junto con el script de cirugia, permite explicar de forma tangible como se modifica un transformer capa a capa.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion | WikiText-2 (`wikitext-2-raw-v1`, split validation) | 86,79 |

Telemetria de entrenamiento reportada por el autor:

| Metrica / etapa | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0) | 174088,24 |
| Perplejidad causal post-KD | 86,79 |
| Delta de perplejidad | -174001,45 |
| Etapa 1 (alineacion con backbone congelado) | 108 pasos (54,4 s) |
| Etapa 2 (destilacion de representaciones multicapa) | 344 pasos (125,7 s) |
| Pasos y tiempo totales | 452 pasos / 180,3 s |
| VRAM pico | 11680 MB |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparaciones con otros modelos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pico durante el entrenamiento fue de 11680 MB con autocast FP16 y parametros maestros FP32.
- GPU recomendadas: no disponibles; el pico de entrenamiento de 11,68 GB encaja en tarjetas de 16 GB o superiores (por ejemplo, RTX 4090, A100, H100), aunque el autor no especifica el modelo usado.
- Cabe en GPU de consumo: previsiblemente si en tarjetas de 16 GB o mas, dado el tamano del modelo base (0,5B) y el pico de entrenamiento reportado; no se confirma para tarjetas de 8 GB.
- Opciones de despliegue: la model card documenta carga mediante `neuralops.hub.load_surgeried_model` y mediante `transformers` + `apply_qwen_attention_surgery` con pesos `safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el uso de un operador Triton personalizado complica el soporte en runtimes genericos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2` | Base 0,5B (no se declara el total tras la cirugia) | No disponible | 86,79 (declarado, no verificado) | MIT | Hugging Face, 93 descargas |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 0,5B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |
| Alternativas de atencion lineal subcuadratica de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La perplejidad de 86,79 esta marcada como `verified: false` en el `model-index`: es un dato declarado por el autor, no reproducido de forma independiente.
- El modelo se entrena y evalua exclusivamente sobre WikiText-2 en ingles; no hay evidencia de generalizacion a otros dominios ni a otros idiomas.
- El modulo declara `supports_gqa: No` y `supports_rope: N/A`, lo que puede afectar a la fidelidad posicional en secuencias largas; no se han publicado evaluaciones de longitud de contexto.
- La perplejidad post-cirugia pre-KD (174088,24) indica que la sustitucion de atencion degrada gravemente el modelo antes de la destilacion; el checkpoint final depende por completo del proceso de KD y no debe tratarse como equivalente al modelo base en tareas generales.
- No hay soporte declarado de tool calling, agentes ni modo de razonamiento; no se recomienda su uso en produccion para tareas de codigo o razonamiento sin evaluacion previa.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 0,5B destilado sobre un corpus de 2 millones de tokens aproximados de WikiText-2, la fidelidad factual es limitada.
- La carga requiere codigo externo del repositorio NeuralOps (`apply_qwen_attention_surgery`) y un kernel Triton personalizado; el despliegue en runtimes estandar no esta documentado.
- La model card incluye una declaracion de uso de IA (`AIP-2`) y aclara que Hoosha AI no esta afiliada a la aplicacion comercial `hoosha.ai`.
- La licencia es MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Politica de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext

# Hooshaai/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2

## Resumen

El modelo `Hooshaai/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirurgicamente 18 de las 24 capas de atencion del decoder por un mecanismo denominado `preconditioned_gdn_attention` (Gated DeltaNet con precondicionamiento de curvatura) perteneciente al registro de atenciones del proyecto NeuralOps. El autor es Hooshaai y el modelo se distribuye bajo licencia MIT.

El objetivo del experimento es evaluar la viabilidad de reemplazar atencion cuadratica estandar por atencion subcuadratica en un transformer ya entrenado, manteniendo 6 capas de atencion cuadratica completas como anclas (patron hibrido 3:1 en los indices 3, 7, 11, 15, 19 y 23). El checkpoint se ha entrenado con destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validacion) y publica una perplejidad de validacion de 64264.64.

Es relevante ahora porque documenta de forma transparente un caso de cirugia de atencion sobre un modelo pequeno (0.5B parametros) con telemetria completa del proceso, y porque expone un resultado negativo: la perplejidad final es identica a la previa a la destilacion (delta de +0.00), lo que sugiere que el procedimiento no logra recuperar el rendimiento del modelo base. Resulta util como referencia metodologica y como advertencia sobre los limites de este tipo de sustituciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de Qwen2.5 con atencion hibrida: 18/24 capas con `preconditioned_gdn_attention` (Gated DeltaNet precondicionado) y 6/24 capas con atencion cuadratica completa |
| Parametros totales | 0.5B (heredados de Qwen/Qwen2.5-0.5B; no se detalla el desglose tras la cirugia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 132.36 MB); requiere cargar el modelo base Qwen2.5-0.5B y aplicar la cirugia de atencion |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) y aplica un patron de cirugia `hybrid_3_1`: 18 de las 24 capas se sustituyen por `PreconditionedGDNAttention` mediante el `QwenAttentionAdapter`, con expansion automatica 7x de cabezas KV y contrato de `o_proj` unico. Las 6 capas restantes conservan atencion cuadratica completa como anclas en los indices [3, 7, 11, 15, 19, 23]. El modulo `PreconditionedGDNAttention` implementa Gated DeltaNet con precondicionamiento de curvatura empirica: `P_t = (diag(s_t) + lambda * I)^{-1/2}`, `k_tilde_t = P_t @ k_t`, y una actualizacion de estado `S_t = alpha_t * S_{t-1}(I - beta_t * k_tilde_t k_tilde_t^T) + beta_t * k_tilde_t v_t^T`. Soporta atencion causal, bidireccional, cross-attention y GQA nativo; no aplica RoPE segun la tabla de capacidades del modulo.

El entrenamiento consistio en destilacion de conocimiento en dos etapas sobre WikiText-2: etapa 1 de alineacion con backbone congelado (2 pasos, 60.4 s, `lm_head` omitido, MSE y coseno de estados ocultos con peso 0.25) y etapa 2 de destilacion de representaciones multicapa (4 pasos, 120.3 s, MSE y coseno con peso 0.50). En total fueron 6 pasos de optimizacion en 181.0 s con `seq_len=512`, `grad_accum=4`, `topk=64`, autocast FP16 con parametros maestros FP32 y un pico de VRAM de 12358 MB. La perplejidad causal previa a la destilacion era 64264.64 y la posterior tambien 64264.64 (delta +0.00), es decir, no se observo recuperacion.

## Capacidades

- Generacion de texto autoregresiva en ingles, con soporte de pipeline `text-generation`.
- Soporte de conversacion segun los tags del repositorio (`conversational`), aunque el entrenamiento se limito a WikiText-2.
- Atencion causal, bidireccional y cross-attention en el modulo `PreconditionedGDNAttention`.
- Soporte nativo de GQA (grouped query attention) en el modulo de atencion.
- No hay evidencia en la informacion proporcionada de soporte de tool calling, function calling, modo agentico, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.

## Casos de uso

- Investigacion sobre atencion subcuadratica: sirve como banco de pruebas reproducible para comparar `preconditioned_gdn_attention` frente a atencion cuadratica en un Qwen2.5-0.5B, con telemetria de perplejidad y tiempos de entrenamiento publicada.
- Estudio de cirugia de atencion en transformers preentrenados: permite replicar el patron `hybrid_3_1` y medir el impacto de sustituir 18 de 24 capas sin reentrenar el backbone completo.
- Validacion de pipelines de destilacion de conocimiento: los scripts y metricas (MSE y coseno por capa, pesos 0.25 y 0.50) sirven para disenar experimentos de recuperacion tras modificaciones estructurales.
- Pruebas de integracion con la libreria NeuralOps: el modelo se carga con `load_surgeried_model` en una linea, util para verificar el contrato de `QwenAttentionAdapter` y la expansion 7x de cabezas KV.
- Docencia y formacion tecnica: ejemplo claro y documentado de por que una sustitucion arquitectonica sin reentrenamiento suficiente degrada el modelo (perplejidad de 64264.64 frente a valores tipicos de un Qwen2.5-0.5B sano).
- Prototipado de inferencia de bajo coste en GPU consumer: el checkpoint de atencion ocupa 132.36 MB y el modelo completo cabe en GPUs de gama media, lo que facilita experimentos rapidos de carga y generacion.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplexity | 64264.64 |

Datos declarados por el autor en el model-index y no verificados (`verified: false`). La perplejidad previa a la destilacion (Stage 0) y la posterior son ambas 64264.64, con delta +0.00. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B en FP16 requiere aproximadamente 1-2 GB de VRAM; el entrenamiento reportado alcanzo un pico de 12358 MB con autocast FP16, parametros maestros FP32, `seq_len=512` y `grad_accum=4`.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en FP16; para replicar el entrenamiento se necesita una GPU de al menos 12 GB (el autor reporta 12358 MB de pico).
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares con 8 GB o mas para inferencia comoda.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForCausalLM`) aplicando la cirugia de atencion, o mediante la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos es un safetensors parcial (`attention_weights.safetensors`) que requiere el modelo base.
- Latencia y throughput estimados: no disponibles. El autor solo publica tiempos de entrenamiento (181.0 s para 6 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2 | 0.5B | no disponible | 64264.64 | MIT | Hugging Face (421 descargas) |
| Qwen/Qwen2.5-0.5B (base) | 0.5B | 32K (segun documentacion de Qwen2.5) | no disponible en la informacion proporcionada | Apache 2.0 (segun Qwen2.5) | Hugging Face |
| Otros checkpoints de NeuralOps Attention Zoo | no disponible | no disponible | no disponible | MIT (segun el proyecto) | Hugging Face |

La comparativa se limita a los datos disponibles. No se han proporcionado resultados de perplejidad del modelo base Qwen2.5-0.5B ni de otros checkpoints del zoo para establecer una comparacion numerica directa.

## Limitaciones y advertencias

- Perplejidad muy elevada (64264.64) e identica a la previa a la destilacion: el modelo no ha recuperado el rendimiento del Qwen2.5-0.5B original y no es apto para uso en produccion.
- Entrenamiento muy corto (6 pasos de optimizacion, 181 s) y limitado a WikiText-2, por lo que el modelo esta fuertemente sesgado hacia el dominio de ese corpus.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- El checkpoint contiene unicamente pesos de atencion (`attention_weights.safetensors`); es imprescindible cargar el modelo base Qwen2.5-0.5B y aplicar la cirugia con el script `apply_qwen_attention_surgery` o la API de NeuralOps. No es un modelo autonomo.
- Riesgo de alucinacion alto dada la degradacion de la perplejidad.
- La licencia es MIT, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun la documentacion de Qwen); conviene verificar el cumplimiento de ambas al redistribuir.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index.
- El modulo de atencion declara `supports_rope: N/A`, lo que puede afectar a la coherencia posicional en generaciones largas.
- No se documenta la longitud de contexto efectiva tras la cirugia.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Politica de uso de IA (TM-AIP v1.1): https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext

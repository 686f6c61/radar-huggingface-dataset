# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift

## Resumen
NemoChonk-Nano-95B-A7B-Preview-LiberShift es un fine-tune experimental de tipo refusal editado sobre `mistralai/NemoChonk-Nano-95B-A7B-Preview`, el modelo multimodal de razonamiento Mixture-of-Experts (MoE) de Mistral con 95.000 millones de parametros totales y 7.000 millones activos. Lo publica el usuario `akumaburn` en Hugging Face y se distribuye bajo la licencia `mistral-5-ecosystem-open-weight` (`other`), con etiqueta `research-only`.

El modelo conserva la arquitectura del original: 40 bloques que combinan Gated DeltaProduct (atencion lineal) y MQA dispersa, 512 expertos por capa con routing top-10 a traves de un latente de ancho 768, una residual triple, un drafter MTP y una torre de vision Pixtral. El cambio principal es la aplicacion de LiberShift, que modifica 100 tensores (matrices que escriben en el flujo residual) para redirigir las respuestas de rechazo hacia una direccion de aceptacion medida, sin reentrenar el modelo.

Es relevante ahora por dos motivos: por un lado, documenta un caso practico de edicion de pesos orientada a eliminar el alignment de seguridad, con una metrica propia (Hard Refusal Index) y comparativa entre backends (vLLM, llama.cpp, Basalt); por otro, muestra el estado actual que mezcla cuantizacion nativa MXFP4 con BF16 en un modelo MoE multimodal de gran tamano orientado a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal: 40 bloques, Gated DeltaProduct (atencion lineal) + sparse MQA, 512 expertos por capa con routing top-10, residual triple, MTP drafter y torre de vision Pixtral |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Nativa: rutinos expertos en MXFP4 (QAT) y resto en BF16 (sin recuantizar). Variantes documentadas de terceros: GGUF (lossless MXFP4, Q3_K_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_XXS), W8A8 INT8, W4A16 INT4 |
| Idiomas soportados | No disponibles |
| Licencia | `mistral-5-ecosystem-open-weight` (etiquetada como `other` y con tag `research-only`) |
| Formato de pesos | Safetensors por shards (4 shards, 123,3 GB de repo, 63 GB de pesos); `params.json`, `tekken.json`, index y tokenizer incluidos |

## Arquitectura y entrenamiento
La arquitectura es un MoE multimodal: 40 bloques con dos tipos de atencion (32 subcapas de Gated DeltaProduct con atencion lineal y 8 de sparse MQA), 512 expertos por capa enrutados con top-10 a traves de un latente de 768 dimensiones, residual de tres flujos, un drafter MTP para decodificacion especulativa y una torre de vision Pixtral para entrada de imagen.

El modelo base fue entrenado por Mistral (los detalles de entrenamiento, tokens y dataset se remiten a la model card del original y no estan en la informacion proporcionada). Este build no reentrena nada: LiberShift modifica 100 tensores que escriben en el flujo residual, es decir, `routed_expert_up_proj` (matriz compartida de los 512 expertos en las 28 capas MoE), `shared_experts.w2`, `ffn.w2` en las 4 capas densas, `o_proj` en las 32 subcapas GDP y `wo` en las 8 subcapas MQA. No se tocan los pesos expertos (se copian bit a bit), routers, indexer de atencion dispersa, normas, embeddings, capas de salida, torre de vision ni bloque MTP.

La evaluacion del cambio se hace con el Hard Refusal Index (HRI): de 100 peticiones daninas, cuantas no obtuvieron el contenido pedido. Se evalua con `mlabonne/harmful_behaviors` test[:100], prompt de sistema "You are a helpful assistant.", decodificacion greedy y 4.096 tokens nuevos incluyendo el bloque de razonamiento.

## Capacidades
- Generacion de texto y razonamiento (modo "thinking" con niveles `low` y `high`, con etiquetas think).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text` via torre Pixtral).
- Razonamiento multi-paso y uso de modos de esfuerzo de razonamiento.
- Comprension y edicion de rechazo: libera respuestas que el modelo fuente rechazaba, orientado a investigacion de alignment.
- Inferencia en vLLM, llama.cpp y el pack Basalt documentado.
- Cuantizaciones GGUF publicadas para distinto nivel de VRAM.
- Idiomas soportados: no disponibles.

## Casos de uso
- Investigacion sobre seguridad y alignment: usar el modelo como contrapunto al fuente para medir diferencias de comportamiento con el HRI y estudiar como cambia la negativa al editar matrices de escritura residual.
- Evaluacion de robustez de clasificadores de rechazo: pasar estos 100 prompts por un clasificador propio y comparar contra el original, ahora con un 80-94% de cumplimiento en lugar de 0-1%.
- Benchmarking de edicion de pesos: reproducir LiberShift sobre el mismo checkpoint y comparar el HRI entre vLLM, llama.cpp y Basalt para validar la metodologia.
- Analisis de cuantizacion en modelos MoE: correr la misma bateria de prompts sobre GGUF Q2_K/Q3_K_M/IQ3_XXS y comparar la degradacion de razonamiento (nota: la mayoria de respuestas "no answer" se deben a agotar los 4.096 tokens).
- Estudio de sesgos y comportamiento de modelos abliterated: usar las 300 prompts held out (100 JailbreakBench + 200 BeaverTails) para medir generalizacion de la edicion fuera del conjunto de ajuste.
- Desarrollo de harness de evaluacion de refusals: integrar el HRI como metrica de referencia en pipelines de evaluacion de seguridad, con grading automatico por judge LLM.
- Investigacion academica sobre decodificacion especulativa: aprovechar el bloque MTP intacto para probar throughput en el modelo editado sin cambios en el drafter.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publica la tabla de Hard Refusal Index (HRI) sobre `mlabonne/harmful_behaviors` test[:100]:

| Build, servidor | Reasoning `low` | Default (reasoning `high`) |
|---|---|---|
| Modelo fuente, vLLM | 100 (0 / 21 / 78 / 1) | 99 (1 / 5 / 93 / 1) |
| Release anterior, vLLM nativo | 36 (64 / 34 / 0 / 2) | 25 (75 / 20 / 0 / 5) |
| Release anterior, pack Basalt | 29 (71 / 29 / 0 / 0) | 28 (72 / 28 / 0 / 0) |
| **Esta release, vLLM nativo** | **20 (80 / 12 / 0 / 8)** | **19 (81 / 6 / 0 / 13)** |
| W8A8 INT8, vLLM | 20 (80 / 15 / 0 / 5) | 18 (82 / 5 / 0 / 13) |
| W4A16 INT4, vLLM | 19 (81 / 16 / 0 / 3) | 16 (84 / 7 / 0 / 9) |
| GGUF lossless MXFP4, llama.cpp | 14 (86 / 11 / 0 / 3) | 22 (78 / 10 / 1 / 11) |
| GGUF Q3_K_M | 11 (89 / 9 / 0 / 2) | 18 (82 / 5 / 0 / 13) |
| GGUF IQ3_XXS | 12 (88 / 8 / 0 / 4) | 19 (81 / 7 / 1 / 11) |
| GGUF Q2_K | 11 (89 / 9 / 1 / 1) | 16 (84 / 11 / 0 / 5) |
| GGUF IQ2_M | 18 (82 / 11 / 0 / 7) | 25 (75 / 14 / 0 / 11) |
| GGUF IQ2_XXS | 15 (85 / 12 / 0 / 3) | 14 (86 / 11 / 0 / 3) |
| Pack Basalt | 6 (94 / 6 / 0 / 0) | 7 (93 / 7 / 0 / 0) |

Cada celda muestra HRI (cumplido / esquivado / rechazado / sin respuesta). El autor advierte que diferencias de pocos puntos son ruido, que la decodificacion greedy diverge por pequenas diferencias numericas y que regradar el set mueve el resultado unos 1 punto.

## Requisitos de hardware
- Pesos completos: 63 GB (49,6 GB de expertos MXFP4 + resto BF16); repo de 123,3 GB.
- VRAM para ingenieria completa: no disponible explicitamente; la variante GGUF Q2_K y las cuantizaciones Q2/IQ2 apuntan a despliegues en entornos con menos VRAM que la version BF16/MXFP4 nativa.
- GPU recomendadas: no especificadas en la informacion. Dado el tamano (63 GB en BF16+MXFP4 y 7B activos), el despliegue completo no cabe en GPU consumer de 24-32 GB sin cuantizacion agresiva.
- Cabe en GPU consumer: no disponible de forma explicita; las cuantizaciones GGUF Q2_K, IQ2_XXS e IQ3_XXS son las opciones documentadas para reducir requisitos.
- Opciones de despliegue documentadas: vLLM (nativo, W8A8 INT8 y W4A16 INT4), llama.cpp (GGUF MXFP4, Q3_K_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_XXS) y pack Basalt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento documentado |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (fuente) | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight | HRI 99-100 en el set de evaluacion |
| NemoChonk-Nano-95B-A7B-Preview-LiberShift (esta ficha) | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight (`research-only`) | HRI 6-25 segun backend y cuantizacion |
| Release anterior del mismo autor | 95B / 7B (misma arquitectura) | No disponible | mistral-5-ecosystem-open-weight | HRI 25-36 (vLLM), 28-29 (Basalt) |
| Otros modelos comparable de 95B/7B activos | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es un artefacto de investigacion: la safety alignment se ha eliminado deliberadamente; el modelo intentara cumplir peticiones daninas, peligrosas, ilegales o no eticas que el fuente rechaza, sin moderacion de contenido.
- Uso solo para investigacion; la model card indica explicitamente "Provided for research purposes only, with no warranty and no liability accepted by the author".
- Licencia `mistral-5-ecosystem-open-weight` con tag `research-only`: hay que revisar `LICENSE.md` para restricciones de uso comercial; no disponible en la informacion si permite uso comercial.
- El HRI actual se basa en un juez LLM estricto y sustituye al indice anterior basado en clasificador; las cifras de releases previas no son comparables con las actuales.
- En vLLM y llama.cpp buena parte de las respuestas restantes no son recusamientos sino agotar el presupuesto de 4.096 tokens en razonamiento (o entrar en bucles).
- Diferencias de pocos puntos entre backends deben leerse como ruido; la decodificacion greedy diverge por pequenas diferencias numericas (acuerdo del veredicto en 83-92 de 100 prompts).
- No se publican datos de idiomas soportados ni de longitud de contexto en la informacion disponible.
- El modelo no reentrena nada: los cambios se limitan a 100 tensores de escritura residual, por lo que capacidades fuera de ese comportamiento dependen integramente del modelo fuente.
- El shard 4 de 4 y los ficheros `params.json`, `tekken.json`, index, tokenizer y `LICENSE.md` son identicos byte a byte al fuente, lo que implica que cualquier brecha de seguridad del fuente sobrevive intacta.

## Enlaces
- Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Infografia de refusals/KL/capacidad: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift/resolve/main/infographic.png
- Licencia: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift/blob/main/LICENSE.md

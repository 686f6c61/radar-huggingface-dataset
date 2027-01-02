# ewaldo512/thinkingcap-qwen4-35b-kvbits-r2048

## Resumen

`ewaldo512/thinkingcap-qwen4-35b-kvbits-r2048` es un codec de compresión de caché KV de bajo rango (rank 2048) desarrollado por el usuario ewaldo512 para el modelo base `bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4`, un modelo MoE de 35B parámetros totales con 3B activos. No es un modelo de lenguaje completo, sino un conjunto de pesos auxiliares que sustituyen el almacenamiento completo de KV en las 10 capas de atención completa del modelo base (una de cada cuatro, `full_attention_interval=4`) por una factorización de bajo rango reconstruida al vuelo mediante kernels Triton fusionados durante la decodificación. El objetivo es reducir drásticamente la memoria ocupada por la caché KV en contextos largos sin degradar la calidad de generación.

El codec se sirve mediante el plugin `kvbits-vllm` sobre vLLM y ocupa 10.240 bytes por token en esas 10 capas, el doble que la variante r=1024, a cambio de la mejor fidelidad de la familia (KL retenida de 0,0514 frente a 0,0718 de r=1024 y 0,1029 de r=512). Es relevante ahora porque permite desplegar el modelo base con ventanas de hasta 300.000 tokens en una sola GPU profesional (RTX PRO 6000 Blackwell) con un pool KV de 6,5 GB y un margen de 2,17×, algo inviable con almacenamiento KV completo. El repositorio pesa solo 0,1 GB y se distribuye bajo licencia Apache-2.0, la misma que el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codec de compresión de caché KV de bajo rango (rank 2048) para transformer MoE con atención híbrida; no es un modelo completo |
| Parámetros totales | No aplica al codec; el modelo base tiene 35B (MoE, 3B activos según el nombre A3B) |
| Parámetros activos | 3B (modelo base, indicado en el nombre A3B); el codec no tiene parámetros activos en el sentido habitual |
| Longitud de contexto | Hasta 300.000 tokens en la configuración de despliegue validada; el modelo base admite contextos mayores por la vía nativa (400k/600k needle) |
| Tipos de cuantización | Factorización de bajo rango (rank 2048) sobre caché KV; el modelo base está en NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Fichero PyTorch `tc35b-v4-r2048_folded.pt` (84.023.048 bytes, md5 `40f3d24087d56e5004c2129fd676b785`); el modelo base en safetensors NVFP4 |

## Arquitectura y entrenamiento

El codec opera sobre las 10 capas de atención completa del modelo base (una de cada cuatro capas, con `full_attention_interval=4`), sustituyendo el almacenamiento KV completo por una factorización de bajo rango de rango 2048 que se reconstruye al vuelo mediante kernels Triton fusionados durante la decodificación. El almacenamiento resultante es de 10.240 bytes por token a través de esas 10 capas. La familia de codecs incluye las variantes r=512 (2.560 bytes/token), r=1024 (5.120 bytes/token, paridad con NVFP4) y r=2048 (10.240 bytes/token), con KL retenida de 0,1029, 0,0718 y 0,0514 respectivamente.

El entrenamiento consistió en un "coverage retrain" de 600 pasos, unas 14 horas en una sola RTX PRO 6000 Blackwell, con un recetario que incluye fallbacks de referencia conv1d/GDN. La KL retenida se estabilizó en una meseta de 0,0508 a 0,0514, con una métrica de repeticiones de 0,0468. Frente al profesor con KV completo, la fidelidad de reconstrucción offline es cos_k de 0,938–0,943 y cos_v de 0,966, estable en contextos de 4k a 200k, y supera a r=1024 en +2,6/+3,6 puntos.

## Capacidades

- Compresión de caché KV de bajo rango (rank 2048) sobre las 10 capas de atención completa del modelo base.
- Reconstrucción al vuelo mediante kernels Triton fusionados en la decodificación (sin necesidad de nvcc).
- Integración con vLLM a través del plugin `kvbits-vllm`.
- Mantenimiento de la calidad de chat del modelo base: 20/20 prompts correctos en la validación de la configuración de 300k de contexto.
- Greedy flip-set de 8/12 byte-exact, con diferencias confinadas a clases de texto libre inestables y respuestas calificadas idénticas.
- Recuperación de agujas (needle recall) determinista en la ruta "fresh" (single-batch): 5/5 bitwise-identical a 12.297 tokens, 3/3 a 24.568 y 2/2 a 30k.
- No incorpora capacidades propias de generación, razonamiento, código o visión: estas las aporta el modelo base `bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4`.
- No se ha documentado soporte de tool calling, agentes o multilingüismo específico del codec.

## Casos de uso

- Despliegue de contextos muy largos con memoria limitada: el codec reduce el pool KV a 6,5 GB para una ventana de 300.000 tokens en una RTX PRO 6000 Blackwell (margen de 2,17×), permitiendo servir el modelo base en una sola GPU profesional donde el KV completo no cabría.
- Procesamiento de documentos extensos en una sola pasada: la fidelidad de reconstrucción se mantiene estable de 4k a 200k tokens (cos_v 0,966), lo que lo hace adecuado para resumir o extraer información de contratos, informes o expedientes de cientos de miles de tokens sin truncar.
- Recuperación determinista de información en ventanas largas: la ruta fresh ofrece needle recall bitwise-identical verificado hasta 30k tokens, útil en pipelines de QA sobre base documental donde se exige reproducibilidad.
- Evaluación y benchmarking de calidad con caché comprimida: los datos de KL retenida (0,0514) y repeticiones (0,0468) permiten comparar variantes de codec (r=512, r=1024, r=2048) antes de fijar una configuración de producción.
- Servicio de chat con alta concurrencia y contexto largo: la combinación de MoE con 3B activos y caché KV comprimida reduce el coste por token y permite mantener muchas sesiones simultáneas con ventanas amplias en vLLM.
- Investigación sobre compresión de caché KV: el codec sirve como referencia reproducible (receta, fichero con md5 y métricas) para estudiar factorizaciones de bajo rango en capas de atención completa de modelos MoE híbridos.
- Integración en pipelines de inferencia existentes con vLLM: la activación mediante variables de entorno (`KVBITS_CODEC`, `KVBITS_R=2048`) permite habilitar el codec sin reescribir el código de servicio.

## Benchmarks y rendimiento

Datos de fidelidad del codec publicados en la model card (no hay benchmarks estándar de MMLU, HumanEval o GSM8K en la información disponible):

| Codec | Bytes/token | KL retenida | Repeticiones |
|---|---|---|---|
| r=512 | 2.560 | 0,1029 | 0,4027 |
| r=1024 | 5.120 (paridad NVFP4) | 0,0718 | 0,1208 |
| r=2048 (este) | 10.240 | 0,0514 | 0,0468 |

Métricas adicionales de validación en vivo (configuración de 300k con vLLM + kvbits-vllm):

| Métrica | Resultado |
|---|---|
| Calidad de chat | 20/20 prompts correctos |
| Greedy flip-set | 8/12 byte-exact |
| Needle recall (ruta chunked + fresh, code-stable) | 4.115 HIT |
| Needle recall ruta fresh (nbt ≥ prompt) | 12.297: 5/5 bitwise-identical; 24.568: 3/3; 30k: 2/2 |
| Fidelidad de reconstrucción offline | cos_k 0,938–0,943; cos_v 0,966 (4k–200k) |
| Throughput de decodificación | ~141 tok/s @1k; ~133 tok/s @20k (sin MTP, tras corrección de sincronización de metadatos) |

## Requisitos de hardware

- El codec en sí no requiere GPU específica para almacenarse (0,1 GB), pero su inferencia depende de los kernels Triton del plugin `kvbits-vllm` y de vLLM.
- GPU de referencia en la validación: una RTX PRO 6000 Blackwell, con un pool KV de 6,5 GB para una ventana de 300.000 tokens (margen de 2,17×).
- El modelo base es MoE de 35B totales / 3B activos en NVFP4; no se dispone de cifras de VRAM total para inferencia fuera de la configuración validada, por lo que no se puede confirmar si cabe en GPUs de consumo como RTX 4090.
- Despliegue: vLLM con el plugin `kvbits-vllm` (`KVBITS_CODEC=/path/to/tc35b-v4-r2048_folded.pt KVBITS_R=2048 vllm serve bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4`); no se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~141 tok/s a 1k de contexto y ~133 tok/s a 20k en decodificación sobre una RTX PRO 6000 Blackwell en un nodo sin carga, sin MTP.
- Entrenamiento: 600 pasos en ~14 horas en una RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Aspecto | r=512 | r=1024 | r=2048 (este) |
|---|---|---|---|
| Bytes/token | 2.560 | 5.120 | 10.240 |
| KL retenida | 0,1029 | 0,0718 | 0,0514 |
| Repeticiones | 0,4027 | 0,1208 | 0,0468 |
| Fidelidad vs r=1024 | Peor | Referencia | +2,6/+3,6 puntos (cos_k/cos_v) |
| Estado | Variante previa | Paridad NVFP4 | Candidato de envío (`tc35b-v4-r2048`) |

No se dispone de información sobre codecs de compresión KV comparables de otros autores en la información proporcionada; la comparativa se limita a las tres variantes de la misma familia. Frente al modelo base sin codec (KV completo), este codec reduce el almacenamiento KV a 10.240 bytes/token en las 10 capas de atención completa a cambio de una KL retenida de 0,0514.

## Limitaciones y advertencias

- Limitación conocida ligada al plugin: el needle recall con prefill fragmentado (chunked-prefill) se degrada más allá de ~4k tokens en la ruta comprimida; la ruta fresh (single-batch) mantiene recall completo y determinista.
- Degeneración de chat en contextos mayores de 66k: misma clase de fallo que r=1024, con issue abierta.
- El codec no es un modelo autónomo: requiere el modelo base `bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4` y el plugin `kvbits-vllm`; no se documentan alternativas de despliegue.
- Los pesos del codec derivan de las activaciones del modelo base, por lo que su uso está sujeto a la licencia Apache-2.0 de este.
- La validación de calidad se limita a 20 prompts de chat y a un flip-set de 12 casos; no hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar el impacto en tareas de razonamiento o código.
- Los idiomas soportados no están documentados en la ficha del codec.
- Las cifras de throughput (~141 tok/s @1k, ~133 @20k) proceden de una sola GPU y un nodo sin carga, sin MTP; no hay datos de rendimiento en otras configuraciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ewaldo512/thinkingcap-qwen4-35b-kvbits-r2048
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

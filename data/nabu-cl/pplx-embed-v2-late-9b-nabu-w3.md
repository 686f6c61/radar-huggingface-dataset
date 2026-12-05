# Nabu-CL/pplx-embed-v2-late-9b-nabu-W3

## Resumen

Nabu W3 es una versión cuantizada a 3 bits del modelo de recuperación de texto `perplexity-ai/pplx-embed-v2-late-9b`, un encoder de interacción tardía (late-interaction) con puntuación MaxSim diseñado para búsqueda semántica, RAG y descubrimiento documental. Lo publica Nabu-CL como artefacto empaquetado en un formato EXL2 propietario (`skq_pplx_exl2_text_w3_v1`) que requiere el runtime CUDA Nabu-Q y un loader específico (`skq.pplx_embed_v2_exl2`). El objetivo es reducir el tamaño del artefacto de 16,81 GB (FP16) a 5,58 GB, un 66,8% menos en disco, manteniendo una fidelidad de ranking cercana a la referencia.

La relevancia práctica está en el ahorro de almacenamiento y ancho de banda para despliegues de recuperación a gran escala, donde el índice de documentos y los pesos del encoder compiten por recursos. Según la model card, la cuantización preserva el 98,56% de fidelidad nDCG@10 frente al modelo FP16 en 13 tareas NanoBEIR, frente al 92,13% de una cuantización EXL2 W3 estándar. El modelo base tiene 9B parámetros nominales; de ellos, 6,9185 mil millones se cuantizan y 1,4747 mil millones se mantienen en FP16 (torre de visión, cabeza de retrieval y residuales).

Es un artefacto de nicho: no es un modelo generativo, sino un encoder de embeddings multi-vector para recuperación. Su adopción exige CUDA, versiones concretas de `sentence-transformers` (6.0.0), `transformers` (5.4.0) y ExLlamaV2 compilado en un commit específico, lo que limita su portabilidad frente a alternativas en GGUF u ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer de interacción tardía (late-interaction) con puntuación MaxSim; cuantización EXL2 empaquetada |
| Parámetros totales | 9B nominales (6,9185B cuantizados + 1,4747B en FP16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 3 bits fijos, group size 128, tasa efectiva 3,037 bits por peso cuantizado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | EXL2 empaquetado propietario (`skq_pplx_exl2_text_w3_v1`), no safetensors estándar ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un encoder de recuperación de interacción tardía: en lugar de producir un único vector por documento, genera múltiples embeddings por token y calcula la similitud mediante MaxSim (suma de máximas similitudes por token de consulta). Esta arquitectura, popularizada por ColBERT, ofrece mejor calidad de ranking que los bi-encoders densos a costa de índices más grandes. El artefacto Nabu W3 no reentrena el modelo: cuantiza 248 módulos lineales bajo `language_model.layers` y conserva en FP16 la torre de visión, la cabeza de retrieval de Sentence Transformers y otros residuales.

La calibración de la cuantización usó 32 secuencias de texto del split de entrenamiento de `Salesforce/wikitext` (`wikitext-2-raw-v1`), con semilla 42 y longitud máxima de 512 tokens. La model card describe el método como una optimización "inspirada en física" que selecciona candidatos de cuantización a 3 bits combinando señal de error de cuantización y señal de respuesta del modelo. No se detallan datos de entrenamiento del modelo base, número de tokens, ni si hubo RLHF o DPO, ya que esta ficha corresponde al artefacto cuantizado.

## Capacidades

- Generación de embeddings de texto multi-vector para recuperación (feature-extraction), no generación de texto.
- Búsqueda semántica y ranking de documentos mediante puntuación MaxSim.
- Recuperación para RAG: produce representaciones de consulta y documento aptas para pipelines de recuperación aumentada.
- Descubrimiento documental y coincidencia de preguntas similares (evaluado en Quora y FiQA).
- Soporte de entrada de imágenes a través de la torre de visión conservada en FP16 (el modelo base es multimodal; la model card menciona la torre de visión).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder, no un modelo de chat.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Búsqueda semántica en corpus grandes con restricciones de almacenamiento: el artefacto de 5,58 GB frente a 16,81 GB permite alojar el encoder en nodos con menos disco y transferirlo más rápido entre regiones, manteniendo el 98,56% de fidelidad de ranking.
- RAG en producción con presupuesto de VRAM ajustado: al reducir el peso en memoria, deja más espacio para el índice multi-vector y el modelo generador en la misma GPU.
- Recuperación de documentación técnica o científica: los resultados en SciFact (nDCG@10 de 0,8154 en el split de 300 consultas) lo hacen adecuado para búsqueda en literatura científica.
- Atención al cliente con base de conocimiento: la buena puntuación en Quora (0,9419) sugiere utilidad para emparejar preguntas de usuarios con respuestas existentes.
- Búsqueda financiera y de preguntas de dominio: el rendimiento en FiQA (0,6790) lo sitúa como candidato para recuperación en dominios especializados, previa validación con datos propios.
- Deduplicación y clustering de documentos: los embeddings multi-vector permiten calcular similitudes finas entre pasajes para detectar duplicados o agrupar contenido.
- Despliegue en entornos con CUDA y ExLlamaV2 ya establecidos: equipos que ya operan el runtime Nabu-Q pueden integrarlo sin cambiar su infraestructura.

## Benchmarks y rendimiento

Resultados en 13 tareas NanoBEIR (nDCG@10, subsets de ~50 consultas, media equiponderada):

| Variante | nDCG@10 medio | Fidelidad vs FP16 | Tamaño |
|---|---:|---:|---:|
| Referencia FP16 | 0,6854 | 100% | 16,81 GB |
| Nabu W3 | 0,6870 | 98,56% | 5,58 GB |
| EXL2 W3 estándar | 0,6662 | 92,13% | 5,58 GB |

Resultados por tarea (selección):

| Tarea NanoBEIR | FP16 | Nabu W3 | W3 estándar |
|---|---:|---:|---:|
| arguana | 0,7269 | 0,7386 | 0,4929 |
| climatefever | 0,3596 | 0,3489 | 0,3770 |
| dbpedia | 0,7307 | 0,7311 | 0,7005 |
| fever | 0,9274 | 0,9267 | 0,8820 |
| fiqa2018 | 0,6687 | 0,6790 | 0,6342 |
| hotpotqa | 0,9123 | 0,9097 | 0,8856 |
| msmarco | 0,5964 | 0,6175 | 0,6365 |
| nfcorpus | 0,4393 | 0,4331 | 0,4129 |
| nq | 0,7982 | 0,7967 | 0,8022 |
| quoraretrieval | 0,9253 | 0,9419 | 0,9432 |
| scidocs | 0,4619 | 0,4505 | 0,4402 |
| scifact | 0,8548 | 0,8593 | 0,8207 |
| touche2020 | 0,5090 | 0,4975 | 0,6325 |

Evaluación adicional: en el split de test de SciFact (300 consultas), nDCG@10 fue 0,8154 para Nabu W3, 0,8014 para W3 estándar y 0,8112 para FP16; el intervalo bootstrap del 95% para Nabu menos FP16 fue [−0,0031, +0,0121], que incluye cero. En ArguAna, Nabu W3 superó a W3 estándar en 0,0875 nDCG@10 sobre 1.349 consultas emparejadas (intervalo [+0,0784, +0,0968]).

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 5,58 GB; la VRAM real depende del runtime y del tamaño de lote, pero se necesita al menos espacio para pesos empaquetados, residuales FP16 y activaciones.
- GPU recomendadas: la model card cita una asignación MIG de NVIDIA A100 con 19,625 GiB visibles para las evaluaciones. No se especifican requisitos mínimos.
- GPU de consumo: no confirmado; el formato requiere CUDA y el runtime Nabu-Q, por lo que no se garantiza funcionamiento en GPUs consumer sin validación.
- Despliegue: runtime propietario Nabu-Q con loader `skq.pplx_embed_v2_exl2`, PyTorch con CUDA, `sentence-transformers==6.0.0`, `transformers==5.4.0`, `safetensors>=0.4.5` y ExLlamaV2 compilado en el commit `7dc12af3a81f34ac3f27cd7602ed539b638933ca`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta tiempos de evaluación completa, no latencia por petición: ~5.177 s por brazo W3 y ~898 s para FP16 en la evaluación completa de SciFact sobre la A100 MIG. No hay datos de throughput de servicio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nabu W3 (este) | 9B (6,9B cuantizados) | No disponible | EXL2 empaquetado propietario | MIT | Hugging Face, requiere runtime Nabu-Q |
| pplx-embed-v2-late-9b (base) | 9B | No disponible | Safetensors FP16 | No disponible en esta información | Hugging Face |
| EXL2 W3 estándar (variante) | 9B | No disponible | EXL2 estándar | No disponible | Referencia comparativa en la model card |

No se dispone de datos de benchmarks de otros modelos de recuperación comparables en la información proporcionada.

## Limitaciones y advertencias

- Formato y runtime propietarios: exige el loader `skq.pplx_embed_v2_exl2` y el runtime Nabu-Q; no es portable a ecosistemas estándar como vLLM, llama.cpp u Ollama.
- Dependencias fijadas a versiones concretas (`transformers==5.4.0`, `sentence-transformers==6.0.0`, ExLlamaV2 en un commit específico), lo que complica la integración y el mantenimiento.
- Los resultados de NanoBEIR usan subsets de ~50 consultas por tarea; las diferencias observadas frente a FP16 no son estadísticamente concluyentes salvo en los análisis emparejados citados.
- En algunas tareas el modelo cuantizado rinde peor que la referencia (climatefever, nfcorpus, scidocs, touche2020), por lo que conviene validar con datos propios antes de producción.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación; al ser un encoder de recuperación, el riesgo de alucinación recae en el generador aguas abajo.
- Licencia MIT permite uso comercial, pero el runtime Nabu-Q y ExLlamaV2 tienen sus propias condiciones que deben revisarse.
- La model card advierte que los tiempos reportados son de evaluación completa, no latencia de servicio; no hay datos de rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nabu-CL/pplx-embed-v2-late-9b-nabu-W3
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-9b
- ExLlamaV2 (commit referenciado): https://github.com/turboderp-org/exllamav2/tree/7dc12af3a81f34ac3f27cd7602ed539b638933ca
- BENCHMARKS.md (referenciado en la model card, no verificado): no disponible como URL directa
- Paper arXiv citado en tags: arxiv:2610.29523 (no verificado)

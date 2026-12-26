# GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-only-step-matched

## Resumen

ProteinJEPA-ESMC600M-scratch-MLM-only-step-matched es un modelo de lenguaje de proteinas de 575 millones de parametros publicado en Hugging Face por el usuario GrimSqueaker, checkpoint base dentro de la investigacion ProteinJEPA (ICLR 2027) de Ofer, Linial y Shahaf. Se trata de un modelo de arquitectura ESM++ de tipo transformer encoder, entrenado desde pesos aleatorios sobre UniRef50 durante 71.000 actualizaciones con un objetivo clasico de masked language modeling (MLM) sobre el 20 % de las posiciones de la secuencia.

Su funcion principal es actuar como control experimental: comparte pesos iniciales y numero de pasos con el modelo hermano ProteinJEPA-ESMC600M-scratch-MLM-JEPA, lo que permite aislar el efecto de anadir prediccion latente (JEPA) frente a MLM puro. Ademas, el checkpoint es directamente util para extraer embeddings de residuos y de proteina completa mediante la libreria transformers, tal y como muestra la model card.

Su relevancia reside en que documenta publicamente una comparacion controlada (33,9 % frente a 43,9 % de recall@1 en SCOPe-40) y proporciona un punto de partida pequeno y reproducible para experimentos de representaciones proteicas. La licencia es mixta, con un aviso no comercial de Cambrian que conviene revisar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ESM++ (ESM-C), implementacion `custom_code` |
| Parametros totales | 575.036.992 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la config del tokenizer ESM++) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision full; repo de 2,3 GB) |
| Idiomas soportados | No disponible (modelo de secuencias de aminoacidos, no de lenguaje natural) |
| Licencia | `other` / `mixed-upstream` (MIT upstream ESM++ + aviso no comercial Cambrian) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM++ vendida en el repositorio upstream `Synthyra/ESMplusplus_large`, ejecutada via `trust_remote_code` y en la revision fijada `1cbac3afc25404b050e22fb651cbf61e441a227b`. Corresponde a un transformer encoder especializado en proteinas con alfabeto de aminoacidos, dimension de embedding residual de 1.152, y una cabeza de masked language modeling sobre las posiciones enmascaradas.

El entrenamiento parte de pesos aleatorios (scratch) sobre el conjunto UniRef50, durante 71.000 actualizaciones con semilla 42, optimizando exclusivamente MLM sobre el 20 % de los tokens enmascarados. Este checkpoint esta disenado como emparejamiento exacto de pasos con el modelo `ProteinJEPA-ESMC600M-scratch-MLM-JEPA`, de modo que la unica variable experimental es la adicion del objetivo JEPA. No se indica uso de RLHF, DPO ni preferencias humanas: es un modelo puramente de preentrenamiento auto-supervisado. En la model card se reporta un recall@1 en SCOPe-40 del 33,9 % para este control, frente al 43,9 % del modelo con JEPA.

## Capacidades

- Generacion de representaciones (embeddings) de residuos y de secuencias proteicas completas (pooling por media).
- Masked language modeling: predicion de aminoacidos enmascarados (`fill-mask`) con el tokenizer ESM++.
- Extraccion de hidden states por capa, util para analisis representation learning.
- Similitud de secuencias y recuperacion en tareas tipo SCOPe-40 (recall@1 reportado 33,9 %).
- Carga via libreria `transformers` (probado con version 5.5.0) con `trust_remote_code=True`.
- No soporta tool calling, agentes, vision, audio ni capacidades conversacionales; no es un modelo de lenguaje natural.

## Casos de uso

- Recuperacion y clasificacion de proteinas (SCOPe, SCOP, families): usar los embeddings de proteina (media de residuos) como entrada a un clasificador o sistema de busqueda por similitud vectorial, aprovechando el recall@1 reportado.
- Prediccion de aminoacidos faltantes o mutaciones: usar `AutoModelForMaskedLM` para evaluar probabilidades de aminoacidos en posiciones enmascaradas, como filtro en diseno racional de variantes.
- Reproducibilidad de la comparacion JEPA vs MLM: usar este checkpoint como linea base controlada (mismos pasos y pesos iniciales) para experimentos academicos que evalúen el efecto de objetivos latentes.
- Analisis de representaciones (probing): extraer `hidden_states[-1]` y entrenar sondas lineales para prediccion de estructura secundaria, localizacion subcelular o funciones GO.
- Clustering de proteomas: computar embeddings y agrupar por similitud coseno en bases UniRef50 o metagenomas para reducir redundancia.
- Pipelines de bioinformatica offline: integrar el modelo en scripts Python con transformers para anotacion funcional rapida en lotes de secuencias (con las limitaciones de licencia correspondientes).

## Benchmarks y rendimiento

| Tarea | Modelo | Metric |
|---|---|---|
| SCOPe-40 recall@1 | ProteinJEPA-ESMC600M-scratch-MLM-only-step-matched | 33,9 % |
| SCOPe-40 recall@1 | ProteinJEPA-ESMC600M-scratch-MLM-JEPA | 43,9 % |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de secuencias proteicas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,3 GB en fp32 para el checkpoint completo; ~1,2 GB en fp16/bf16 asumiendo recorte a la mitad; cuantizaciones disponibles no documentadas.
- GPU recomendadas: cualquier GPU con 4 GB o mas (RTX 3050, RTX 3060, RTX 4060) suficiente para inferencia en bf16; A100/H100 solo relevantes para entrenamiento o procesamiento masivo.
- Cabe en GPUs consumer: si, con FP16/BF16 en tarjetas con >= 4 GB; en CPU viable para lotes pequenos aunque lento.
- Opciones de despliegue: `transformers` 5.5.0 con `trust_remote_code=True` y `attn_implementation="eager"` segun la model card; integracion con vLLM, Ollama o llama.cpp no documentada (requiere el codigo ESM++ custom).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProteinJEPA-ESMC600M-scratch-MLM-only-step-matched | 575 M | No disponible | SCOPe-40 recall@1: 33,9 % | mixta (MIT + Cambrian no comercial) | HF, 46 descargas |
| ProteinJEPA-ESMC600M-scratch-MLM-JEPA | ~575 M (misma arquitectura) | No disponible | SCOPe-40 recall@1: 43,9 % | mixta | HF (coleccion ProteinJEPA) |
| Synthyra/ESMplusplus_large | No disponible (referencia upstream) | No disponible | No disponible | MIT | HF |

## Limitaciones y advertencias

- Checkpoint de investigacion generado por un autor individual (GrimSqueaker): no hay evaluacion independiente publicada, solo la reportada en la model card.
- Sesgos: no se documentan analisis de sesgos por especie, plegamiento o composicion del dataset; el entrenamiento sobre UniRef50 hereda los sesgos de ese corpus hacia proteinas bien anotadas.
- Riesgo de alucinacion: al ser un modelo de MLM, las predicciones en mascaras no implican viabilidad biologica; no debe usarse en diseno clinico sin validacion experimental.
- Contexto e idioma: no aplica para idioma natural; la longitud maxima de contexto no esta explicitada y puede depender de la configuracion de ESM++ upstream.
- Licencia: `mixed-upstream` con aviso no comercial de Cambrian (NOTICE.txt). El uso comercial no esta garantizado y requiere revision legal del NOTICE y de la licencia MIT del upstream.
- Produccion: requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto y fijar la revision exacta (`1cbac3afc25404b050e22fb651cbf61e441a227b`); la model card especifica `attn_implementation="eager"`, sin soporte documentado de `flash_attention`.
- Adopcion muy baja (46 descargas, 0 likes) en la fecha de consulta; no hay garantia de mantenimiento del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-only-step-matched
- Paper (OpenReview ICLR 2027): https://openreview.net/forum?id=Y5mutDGK8R
- Preprint en arXiv: https://arxiv.org/abs/2605.07554
- Coleccion ProteinJEPA: https://huggingface.co/collections/GrimSqueaker/proteinjepa-6b2a6a8332507f1fad7f201d
- Modelo hermano (MLM + JEPA): https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-JEPA
- Upstream ESM++: https://huggingface.co/Synthyra/ESMplusplus_large
- NOTICE (aviso Cambrian no comercial): https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-only-step-matched/blob/main/NOTICE.txt
- LICENSE: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-only-step-matched/blob/main/LICENSE

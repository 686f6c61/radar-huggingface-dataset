# artorialabs/MiniIndo-1B-A100M-MoE-FP8

## Resumen

MiniIndo-1B-A100M-MoE-FP8 es una version cuantizada en FP8 del modelo base MiniIndo-1B-A100M-MoE, desarrollado por Riel Augustus bajo el sello artorialabs. Se trata de un modelo de generacion de texto de arquitectura Mixture of Experts (MoE) construido sobre la familia Qwen2MoE, con un total de 1.012.487.040 parametros y aproximadamente 100 millones de parametros activos por token, segun indica el nombre del modelo. Su proposito es ofrecer inferencia de bajo coste en indonesio e ingles manteniendo la fidelidad del modelo original.

La relevancia de esta ficha concreta reside en su proceso de cuantizacion: el autor aplica FP8 E4M3 con granularidad de bloque (128, 128), lo que reduce el tamano de los pesos de 1931,5 MiB a 984,5 MiB (un 49,0 por ciento menos) con una similitud coseno media de 0,999644 respecto al FP16 original. Esto permite desplegar el modelo en GPUs modernas con requisitos de VRAM reducidos a la mitad, manteniendo practicamente intactas las metricas de evaluacion en indonesio.

El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y forma parte de una familia de precisiones que incluye la version FP16 original y una version GGUF para hardware mas antiguo o CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen2_moe) |
| Parametros totales | 1.012.487.040 |
| Parametros activos | aproximadamente 100 millones por token (segun nomenclatura A100M) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 con bloques (128, 128); familia completa: FP16, GGUF (F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 con weight_scale_inv en FP32) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura qwen2_moe, un transformer con capas de mezcla de expertos. Los hiperparametros clave que menciona la model card son hidden_size=896, moe_intermediate_size=384 y shared_expert_intermediate_size=128, todos multiplos exactos de 128, lo que permite que cada proyeccion lineal y cada tensor de experto 3D se cuantice limpiamente en una rejilla de bloques de 128x128. Los embeddings, la LM head, las RMSNorms, los sesgos y las puertas del router se mantienen en FP16 para preservar la estabilidad numerica.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta version se centra exclusivamente en el proceso de cuantizacion, no en el entrenamiento. La innovacion tecnica destacable es precisamente el esquema de cuantizacion por bloques FP8 E4M3, que afecta a 2.904 tensores (matrices y expertos) y logia una reduccion del 49 por ciento en tamano con un RMSE global de pesos de 5,31e-04.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, segun los tags "conversational" e "indonesian" del repositorio.
- Razonamiento y comprension de lenguaje natural, evaluado mediante tareas de tipo cloze en indonesio (IndoMMLU, IndoCulture, IndoStoryCloze).
- Capacidad multilingue limitada a los dos idiomas declarados (id, en).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con infraestructuras de despliegue gestionadas.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente en indonesio: el modelo puede gestionar conversaciones multi-turno en indonesio para mercados del sudeste asiatico, con un coste de inferencia reducido gracias a sus aproximadamente 100 millones de parametros activos por token.
- Clasificacion y etiquetado de texto en indonesio: aprovechando su rendimiento en tareas cloze tipo IndoMMLU e IndoCulture, puede emplearse para clasificar contenido cultural o de conocimiento general en pipelines de moderacion.
- Generacion de contenido editorial en indonesio e ingles: redaccion de resumenes, descripciones de producto o articulos breves donde el coste por token es un factor critico.
- Despliegue en entornos con VRAM limitada: al ocupar menos de 1 GB en FP8, cabe en GPUs de consumo con Compute Capability 8.9 o superior, permitiendo prototipado local de asistentes conversacionales.
- Investigacion sobre cuantizacion FP8: sirve como caso de estudio reproducible de cuantizacion por bloques (128, 128) con metricas de fidelidad publicadas (similitud coseno, RMSE, degradacion en benchmarks).
- Evaluacion de modelos MoE de baja activacion: util para experimentos academicos sobre eficiencia de mezcla de expertos con un presupuesto de computo minimo.
- Traduccion asistida indonesio-ingles en contextos de bajo recursos, como herramienta de preprocesamiento o generacion de borradores.

## Benchmarks y rendimiento

La model card proporciona comparativas de fidelidad entre la version FP16 y la FP8 en tareas de evaluacion en indonesio:

| Metrica | FP16 original | FP8 E4M3 |
|---|---|---|
| Tamano en SafeTensors | 1931,5 MiB | 984,5 MiB (-49,0 por ciento) |
| Tensores cuantizados | 0 | 2.904 |
| Similitud coseno media | 1,000000 | 0,999644 |
| RMSE global de pesos | 0,0 | 5,31e-04 |
| IndoMMLU Cloze (n=499) | 26,1 por ciento | 26,3 por ciento |
| IndoCulture Cloze (n=240) | 25,0 por ciento | 26,2 por ciento |
| IndoStoryCloze (n=1135) | 50,7 por ciento | 50,7 por ciento |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU estandar, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para los pesos en FP8 (984,5 MiB), mas overhead de activaciones y cache KV; en la practica, unos 2-3 GB para inferencia con contexto moderado.
- GPU recomendadas: cualquier GPU con Compute Capability 8.9 o superior, es decir, Ada Lovelace (RTX 4090, L40S) o Hopper (H100, H200). La carga nativa de pesos FineGrainedFP8 en Transformers, vLLM o SGLang requiere este requisito.
- Cabe en GPU de consumo: si, en RTX 4090 y otras tarjetas Ada Lovelace. En GPUs anteriores (Ampere, Turing) o en CPU debe usarse la version GGUF del repositorio hermano.
- Opciones de despliegue: Transformers, vLLM, SGLang (soporte nativo de FP8); para hardware no compatible, llama.cpp u Ollama con los GGUF (F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniIndo-1B-A100M-MoE-FP8 | 1,01 B | aprox. 100 M | no disponible | Apache 2.0 | Hugging Face (FP8, FP16, GGUF) |
| Qwen1.5-MoE-A2.7B | 14,3 B | 2,7 B | 32 K (segun version) | Apache 2.0 | Hugging Face |
| Qwen2-1.5B | 1,5 B | denso | 32 K | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad. El modelo de artorialabs se distingue por su enfoque especifico en indonesio y su baja activacion (aproximadamente 100 M), lo que lo situa en un regimen de eficiencia distinto al de los MoE de mayor escala.

## Limitaciones y advertencias

- La cuantizacion FP8 requiere GPUs con Compute Capability 8.9 o superior; en hardware anterior la carga nativa falla y debe recurrirse a los GGUF.
- El modelo solo declara soporte para indonesio e ingles; su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Los resultados en IndoMMLU (26,3 por ciento) e IndoCulture (26,2 por ciento) son bajos en terminos absolutos, lo que sugiere un conocimiento factual limitado y un riesgo elevado de alucinacion en preguntas de conocimiento.
- No se documentan sesgos conocidos, pero al ser un modelo de 1B parametros entrenado principalmente en indonesio e ingles, es esperable un sesgo hacia contenido de esos idiomas y culturas.
- La longitud de contexto no esta especificada, lo que impide garantizar conversaciones de contexto largo en produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y su proceso de entrenamiento no estan documentados, por lo que no puede verificarse la procedencia de los datos de entrenamiento.
- El numero de descargas (30) y likes (0) indica una adopcion muy limitada; no hay evidencia de uso en produccion ni validacion independiente de las metricas publicadas.

## Enlaces

- Modelo FP8 en Hugging Face: https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE-FP8
- Modelo base FP16: https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE
- Version GGUF: https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE-GGUF

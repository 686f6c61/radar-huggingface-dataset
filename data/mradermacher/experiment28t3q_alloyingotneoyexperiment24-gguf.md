# mradermacher/Experiment28T3q_AlloyingotneoyExperiment24-GGUF

## Resumen

Experiment28T3q_AlloyingotneoyExperiment24-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo MaziyarPanahi/Experiment28T3q_AlloyingotneoyExperiment24, un merge de modelos de 7.241.732.096 parametros (aproximadamente 7,2 mil millones). El modelo base es un experimento de fusion creado por MaziyarPanahi, y esta version GGUF facilita su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve el problema practico de desplegar un modelo de 7B en entornos sin GPUs de datacenter: las cuantizaciones van desde Q2_K (2,8 GB) hasta f16 (14,6 GB), cubriendo desde equipos con poca VRAM hasta configuraciones de alta fidelidad. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que el modelo original no publica informacion sobre arquitectura interna, datos de entrenamiento ni benchmarks; esta cuantizacion hereda esas carencias. Se trata, por tanto, de un artefacto de conveniencia para inferencia local mas que de un modelo con documentacion tecnica completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base; detalles no disponibles) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Se sabe que es un merge (fusion de pesos) de modelos previos, segun la etiqueta "merge" de la model card, y que cuenta con 7.241.732.096 parametros segun los safetensors del modelo original. No se especifican el numero de capas, la dimension oculta, el numero de cabezas de atencion ni el tipo de atencion empleado.

Tampoco se documentan los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning. Al ser un merge, el "entrenamiento" consiste en la combinacion de pesos de modelos existentes, pero los modelos de origen no se detallan en la informacion proporcionada. Esta cuantizacion concreta ha sido generada por mradermacher con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf); no hay cuantizaciones ponderadas/imatrix disponibles segun la model card.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Al ser un merge de modelos de 7B, se espera capacidad de razonamiento basico y generacion de codigo, aunque no hay documentacion que lo confirme.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatible con text-generation-inference y endpoints_compatible segun las etiquetas.

## Casos de uso

- Inferencia local en equipos de consumo: con la cuantizacion Q4_K_M (4,5 GB) el modelo cabe en GPUs de 6-8 GB de VRAM, lo que permite ejecutar generacion de texto en un portatil gaming o una RTX 3060 sin depender de la nube.
- Prototipado rapido de aplicaciones de texto: al ser un modelo de 7B con licencia Apache 2.0, sirve para validar pipelines de generacion antes de migrar a modelos mayores o con documentacion completa.
- Despliegue en CPU con llama.cpp: las cuantizaciones Q2_K y Q3_K permiten ejecucion en CPU con RAM modesta (3-4 GB), util para entornos embebidos o servidores sin GPU.
- Experimentacion con merges de modelos: investigadores que quieran estudiar el comportamiento de fusiones de pesos pueden usar esta version GGUF para comparar rapidamente sin descargar safetensors completos.
- Generacion de texto en ingles para tareas auxiliares: resumen, parafraseo o clasificacion simple en ingles, aprovechando la ventana de contexto (no documentada) y el bajo coste de inferencia.
- Base para fine-tuning ligero con adaptadores: aunque el formato GGUF no es el ideal para entrenamiento, el modelo base en safetensors puede servir de punto de partida para LoRA en tareas especificas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 o A100/H100 para f16 o Q8_0 con contexto largo.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB (Q2_K/Q3_K) hasta una RTX 4070 (Q6_K). Para Q8_0 se recomienda 8-10 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (segun etiquetas), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Experiment28T3q_AlloyingotneoyExperiment24-GGUF | 7,2B | no disponible | Apache 2.0 | GGUF | Merge experimental, documentacion escasa |
| Mistral-7B-Instruct-v0.2 | 7,2B | 32k | Apache 2.0 | safetensors, GGUF | Modelo de referencia con benchmarks publicos |
| Llama-3.1-8B-Instruct | 8,0B | 128k | Llama 3.1 Community | safetensors, GGUF | Mayor contexto y documentacion completa |
| Qwen2.5-7B-Instruct | 7,6B | 128k | Apache 2.0 | safetensors, GGUF | Multilingue, benchmarks publicos |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no hay datos de rendimiento del modelo evaluado para comparar directamente.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se conocen arquitectura interna, datos de entrenamiento ni contexto maximo, lo que dificulta evaluar su idoneidad en produccion.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre la fiabilidad factual del modelo.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento ni los modelos de origen del merge, no se pueden identificar sesgos conocidos.
- Limitacion idiomatica: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es un merge cuyos componentes originales no se detallan, por lo que conviene verificar las licencias de los modelos de origen antes de un despliegue comercial.
- Sin cuantizaciones imatrix: la model card indica que no hay cuantizaciones ponderadas, lo que puede reducir la calidad en cuantizaciones bajas (Q2_K, Q3_K) frente a alternativas con imatrix.
- Modelo experimental: el nombre "Experiment" sugiere que no es un modelo estable ni mantenido; el repo se actualizo en 2026 pero sin garantias de soporte.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Experiment28T3q_AlloyingotneoyExperiment24-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment28T3q_AlloyingotneoyExperiment24
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Experiment28T3q_AlloyingotneoyExperiment24-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

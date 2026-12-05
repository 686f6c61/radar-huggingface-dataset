# mradermacher/tardis-27b-body-GGUF

## Resumen

tardis-27b-body-GGUF es la version cuantizada en formato GGUF del modelo tardis-27b-body, desarrollado originalmente por el usuario CodeMasterCody3D y convertido a GGUF por mradermacher, un conocido publicador de cuantizaciones para llama.cpp. El modelo base cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y esta orientado a tareas conversacionales en ingles, segun los metadatos disponibles.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 27B en hardware de consumo mediante cuantizaciones que van desde Q2_K (11,0 GB) hasta Q8_0 (29,1 GB), pasando por opciones intermedias como Q4_K_M (16,9 GB) o Q5_K_M (19,6 GB). El repositorio ocupa 189,2 GB en total porque incluye todas las variantes de cuantizacion estaticas.

Sin embargo, la informacion publica es muy escasa: no se especifican la arquitectura interna, la longitud de contexto, la licencia, los datos de entrenamiento ni resultados de benchmarks. Esta ficha documenta lo que se puede verificar y marca explicitamente como "no disponible" todo lo que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 27B, inferido del tamano; no confirmado) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers presumiblemente safetensors, no confirmado |
| Tamano del repositorio | 189,2 GB |
| Modelo base | CodeMasterCody3D/tardis-27b-body |
| Cuantizador | mradermacher |
| Descargas | 112 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. Por el numero de parametros (27,3B) y la libreria declarada (transformers), se trata con alta probabilidad de un transformer decoder-only, pero no se confirma ni el tipo de atencion, ni si emplea mezcla de expertos, ni la composicion del dataset de entrenamiento. Tampoco consta si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: mradermacher ha generado cuantizaciones estaticas (sin imatrix ni pesos ponderados, segun indica la propia model card) con la version 2 del esquema de cuantizacion y conversion desde el formato Hugging Face. La model card advierte que las cuantizaciones con imatrix "no parecen estar disponibles" en el momento de la publicacion y que, si no aparecen en una semana, probablemente no se planifiquen salvo peticion expresa en la seccion de discusiones de la comunidad.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere uso en despliegues tipo API.
- Ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio, etc.) gracias al formato GGUF.
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales en ingles: con la cuantizacion Q4_K_M (16,9 GB) el modelo cabe en una GPU de consumo de 24 GB, lo que permite iterar en un chatbot de escritorio sin depender de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes del mismo modelo, util para medir el impacto de la cuantizacion en perplejidad y calidad de respuesta sobre una carga de trabajo concreta.
- Despliegue en estaciones de trabajo con una sola GPU: la variante Q8_0 (29,1 GB) se ajusta a GPUs profesionales de 32 GB o superiores, ofreciendo la maxima fidelidad respecto al modelo original.
- Fine-tuning ligero sobre el modelo base: al existir el checkpoint original en transformers (CodeMasterCody3D/tardis-27b-body), se puede partir de el para ajuste supervisado y despues cuantizar con el mismo pipeline de mradermacher.
- Generacion de texto por lotes en CPU: las variantes Q2_K (11,0 GB) y Q3_K_S (12,4 GB) permiten ejecucion en equipos sin GPU dedicada, adecuadas para tareas de clasificacion o resumen no criticas en latencia.
- Investigacion sobre degradacion por cuantizacion: comparar Q2_K frente a Q8_0 en tareas de razonamiento permite caracterizar el punto de ruptura de calidad en modelos de ~27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache KV): 11,0 GB (Q2_K), 12,4 GB (Q3_K_S), 13,6 GB (Q3_K_M), 14,7 GB (Q3_K_L), 15,5 GB (IQ4_XS), 15,9 GB (Q4_K_S), 16,9 GB (Q4_K_M), 19,1 GB (Q5_K_S), 19,6 GB (Q5_K_M), 22,5 GB (Q6_K), 29,1 GB (Q8_0). Hay que anadir varios GB para el contexto y el cache KV.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB, H100 o RTX 6000 Ada para Q8_0; GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con cuantizaciones Q3 o IQ4_XS y contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M o inferiores; en GPUs de 16 GB con Q3_K_M o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en transformers, vLLM o TGI si la arquitectura es soportada (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas verificables. Se comparan alternativas de tamano similar ampliamente documentadas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tardis-27b-body | 27,3B | no disponible | no disponible | GGUF | Sin benchmarks publicos; solo ingles |
| Gemma 2 27B | 27B | 8K | Gemma license | safetensors, GGUF | Benchmarks publicos, multilingue |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | safetensors, GGUF | Benchmarks publicos, tool calling |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | safetensors, GGUF | Benchmarks publicos, multilingue |

La comparativa muestra que tardis-27b-body carece de la documentacion, licencia clara y benchmarks que si acompanan a las alternativas establecidas, lo que limita su adopcion en produccion frente a estas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es un riesgo legal relevante antes de desplegar en produccion.
- Ausencia total de benchmarks: no hay evidencia publica de calidad en MMLU, HumanEval, GSM8K ni tareas conversacionales.
- Solo ingles: los metadatos declaran unicamente el idioma `en`, sin soporte multilingue documentado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo.
- Riesgo de alucinacion: no cuantificado; al no haber evaluaciones publicas, se desconoce su tasa de error factico.
- Sesgos: no documentados.
- Cuantizaciones estaticas sin imatrix: la propia model card indica que las variantes ponderadas no estan disponibles, lo que puede suponer mayor degradacion en las cuantizaciones bajas (Q2_K, Q3_K_S) frente a alternativas con imatrix.
- Popularidad muy baja (112 descargas, 0 likes): escasa validacion por parte de la comunidad y poca probabilidad de soporte o correcciones.
- Proyecto de autor individual: sin garantias de mantenimiento a largo plazo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/tardis-27b-body-GGUF
- Modelo base: https://huggingface.co/CodeMasterCody3D/tardis-27b-body
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#tardis-27b-body-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por tipo de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests

# mradermacher/llama2-7b-dpo-full-wo-kqa_golden-ep3-GGUF

## Resumen

`mradermacher/llama2-7b-dpo-full-wo-kqa_golden-ep3-GGUF` es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo `Minbyul/llama2-7b-dpo-full-wo-kqa_golden-ep3`. El modelo subyacente es un ajuste fino de Llama 2 de 7.000 millones de parametros (6.738.415.616 pesos segun los metadatos del Hub) entrenado con DPO (Direct Preference Optimization) sobre el dataset `HuggingFaceH4/ultrafeedback_binarized`, empleando las librerias `alignment-handbook` y `trl`.

La relevancia de esta publicacion es practica: el autor original solo distribuye los pesos en formato Hugging Face, mientras que esta version ofrece 12 cuantizaciones GGUF (desde Q2_K de 2,6 GB hasta f16 de 13,6 GB) que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o LM Studio. El modelo esta orientado exclusivamente al idioma ingles y no dispone de informacion publicada sobre licencia, benchmarks ni configuracion de inferencia recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2), no disponible el detalle exacto de la configuracion |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Llama 2 base soporta 4.096 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (12 archivos); el modelo base se distribuye en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo base es Llama 2 7B, un transformer decoder-only con atencion causal. Sobre el se aplico un ajuste fino con DPO (Direct Preference Optimization) utilizando `alignment-handbook` y `trl`, con el dataset `HuggingFaceH4/ultrafeedback_binarized` como fuente de pares de preferencia. El identificador del modelo (`wo-kqa_golden-ep3`) sugiere un entrenamiento de 3 epocas con una variante o ablation relacionada con "kqa", aunque no se documenta en la model card el significado exacto de esa nomenclatura ni la composicion detallada del dataset.

Las cuantizaciones GGUF han sido generadas por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`. La model card indica que en el momento de la publicacion no habia cuantizaciones ponderadas o con imatrix disponibles por parte de este autor. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto en ingles con ajuste por preferencias humanas (DPO), lo que tiende a producir respuestas mas alineadas que el Llama 2 base.
- Razonamiento general y respuesta a instrucciones conversacionales, heredadas del pipeline de alineamiento con `ultrafeedback_binarized`.
- Generacion de codigo y matematicas basicas como capacidades derivadas de Llama 2 7B; no hay evaluacion publicada que las cuantifique.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del modelo.
- No se documentan capacidades de vision, audio ni etiquetas think.

## Casos de uso

- Prototipado local de asistentes conversacionales en ingles: las cuantizaciones Q4_K_M (4,2 GB) o Q5_K_M (4,9 GB) permiten ejecutar el modelo en una GPU de consumo de 8 GB o en CPU con llama.cpp, suficiente para experimentar con respuestas alineadas por DPO sin infraestructura cloud.
- Evaluacion comparativa de tecnicas de alineamiento: investigadores que quieran reproducir o comparar el efecto de DPO sobre Llama 2 7B pueden desplegar esta variante junto al modelo base y medir diferencias cualitativas en helpfulness y harmlessness.
- Generacion de texto en pipelines offline: al ser GGUF, el modelo se integra en herramientas como Ollama o LM Studio para tareas de redaccion, resumen o clasificacion de texto en ingles sin dependencia de APIs externas.
- Educacion y formacion en cuantizacion: el repositorio sirve como ejemplo practico de la escalera completa de cuantizaciones (de Q2_K a f16) y de sus compromisos de tamano y calidad, util para entender el impacto de la cuantizacion en modelos de 7B.
- Experimentacion con hardware limitado: las variantes Q2_K (2,6 GB) y Q3_K_S (3,0 GB) permiten probar el modelo en equipos con 4 GB de VRAM o en Raspberry Pi y mini-PCs, a costa de una calidad notablemente inferior.
- Base para ajustes posteriores en ingles: al estar disponible en formato Hugging Face (modelo original) y GGUF (esta version), puede usarse como punto de partida para LoRA o fine-tuning adicional en dominios concretos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,6 GB; Q3_K_S ~3,0 GB; Q3_K_M ~3,4 GB; Q3_K_L ~3,7 GB; IQ4_XS ~3,7 GB; Q4_K_S ~4,0 GB; Q4_K_M ~4,2 GB; Q5_K_S ~4,8 GB; Q5_K_M ~4,9 GB; Q6_K ~5,6 GB; Q8_0 ~7,3 GB; f16 ~13,6 GB. A estas cifras hay que anadir el overhead de la ventana de contexto y del runtime (tipicamente 0,5-2 GB adicionales segun longitud de contexto).
- GPU recomendadas: para f16, una GPU con 16 GB o mas (RTX 4080, RTX 4090, A10, L4); para Q8_0, 8-10 GB (RTX 3070/4060 Ti 16 GB, RTX 4070); para Q4_K_M y Q5_K_M, 6-8 GB (RTX 3060 12 GB, RTX 4060, RTX 2070); para Q2_K y Q3_K_S, 4 GB (GTX 1650, RTX 3050).
- Cabe en GPU de consumo: si, en toda la gama RTX 30/40 con 8 GB o mas usando Q4_K_M o inferior; las variantes Q2_K a Q3_K_S caben incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI (el tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints). No se recomienda vLLM ni TGI para GGUF sin conversion previa a safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `mradermacher/llama2-7b-dpo-full-wo-kqa_golden-ep3-GGUF` | 6.738 M | no disponible | no disponible | GGUF | Ajuste DPO sobre Llama 2 7B con ultrafeedback_binarized; solo ingles |
| Llama 2 7B Chat (Meta) | 6.738 M | 4.096 | Llama 2 Community License | safetensors, GGUF | Modelo oficial con RLHF; ampliamente evaluado y con licencia conocida |
| Mistral 7B Instruct v0.2 | 7.242 M | 32.768 | Apache 2.0 | safetensors, GGUF | Mejor contexto y licencia permisiva; referencia habitual en 7B |
| Zephyr 7B Beta | 7.242 M | 32.768 | MIT | safetensors, GGUF | Tambien entrenado con DPO sobre ultrafeedback; alternativa directa en el mismo paradigma |

La comparativa se basa en caracteristicas conocidas de los modelos alternativos; no hay datos de benchmarks de este modelo que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Llama 2 7B y de `ultrafeedback_binarized`, es esperable heredar los sesgos del modelo base y del dataset de preferencias, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado; los modelos de 7B presentan tasas de alucinacion significativas en tareas factuales y de razonamiento complejo.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada y no debe asumirse superior a la de Llama 2 base (4.096 tokens) sin verificacion.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada. Dado que el modelo base es Llama 2, es razonable esperar que aplique la Llama 2 Community License y sus restricciones (umbral de 700 millones de usuarios mensuales, atribucion, politica de uso aceptable), pero debe verificarse en el repositorio del modelo original antes de cualquier uso comercial.
- Caveats para produccion: el modelo es un ajuste experimental con nomenclatura no documentada (`wo-kqa_golden`), sin benchmarks ni evaluaciones de seguridad publicadas; no se recomienda su despliegue en produccion sin una evaluacion propia. Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card (Q3_K_M marcada como "lower quality"); para produccion se recomienda Q4_K_M o superior. No hay cuantizaciones imatrix disponibles, lo que puede penalizar la calidad en tamanos bajos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/llama2-7b-dpo-full-wo-kqa_golden-ep3-GGUF
- Modelo base: https://huggingface.co/Minbyul/llama2-7b-dpo-full-wo-kqa_golden-ep3
- Pagina de descargas y vision general: https://hf.tst.eu/model#llama2-7b-dpo-full-wo-kqa_golden-ep3-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized

# mradermacher/hemma-inkling-2-mini-v0.6-i1-GGUF

## Resumen

`mradermacher/hemma-inkling-2-mini-v0.6-i1-GGUF` es la version cuantizada en formato GGUF del modelo base `naiss-se/hemma-inkling-2-mini-v0.6`, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con aproximadamente 26.070 millones de parametros totales, desarrollado por NAISS-SE y orientado principalmente al sueco y al ingles. La cuantizacion la firma mradermacher, un autor conocido por publicar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo destaca por combinar una arquitectura MoE con cuantizacion NVFP4 (segun las etiquetas de la model card) y un ajuste posterior mediante GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo. Se trata de un checkpoint intermedio de la serie Hemma Inkling, lo que implica que no es necesariamente una version final de produccion. Su relevancia radica en ofrecer un modelo MoE de ~26B parametros con soporte conversacional y capacidades de vision (la model card indica explicitamente que es un modelo de vision), disponible bajo licencia Apache 2.0 y con un amplio abanico de cuantizaciones que van desde 8,7 GB (IQ1_S) hasta 23,6 GB (Q6_K).

La disponibilidad de cuantizaciones intermedias con imatrix permite desplegar el modelo en hardware muy variado, desde GPUs de consumo con 12-16 GB de VRAM hasta servidores con GPUs profesionales, manteniendo un equilibrio ajustable entre calidad y huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) |
| Parametros totales | 26.070.385.152 (~26,1B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base `naiss-se/hemma-inkling-2-mini-v0.6` emplea una arquitectura Mixture-of-Experts (MoE), segun las etiquetas de la model card. La cuantizacion NVFP4 mencionada en las etiquetas sugiere que el modelo base fue entrenado o convertido con precision de 4 bits en formato NVFP4, una representacion de punto flotante de 4 bits optimizada para hardware NVIDIA. El ajuste posterior incluye GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo que optimiza las respuestas del modelo mediante comparaciones dentro de grupos de muestras generadas.

La model card del repositorio cuantizado no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El modelo se etiqueta como "intermediate-checkpoint", lo que indica que forma parte de una serie de checkpoints intermedios durante el entrenamiento o ajuste. La presencia de la etiqueta "conversational" sugiere que ha sido ajustado para mantener dialogos multi-turno.

## Capacidades

- Generacion de texto conversacional en sueco e ingles, segun los idiomas declarados en la model card.
- Capacidades de vision: la model card indica explicitamente "This is a vision model", aunque los archivos mmproj (proyeccion multimodal) se encuentran en el repositorio estatico separado (`mradermacher/hemma-inkling-2-mini-v0.6-GGUF`).
- Ajuste mediante GRPO, lo que sugiere capacidades de razonamiento y seguimiento de instrucciones mejoradas respecto a un modelo base sin ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a sueco e ingles segun los metadatos.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco gracias a su ajuste conversacional y a su entrenamiento especifico en ese idioma, lo que lo hace adecuado para empresas nordicas que necesiten asistencia automatizada en su lengua local.
- Procesamiento de documentos con imagenes: al ser un modelo de vision (con los archivos mmproj del repositorio estatico), puede extraer informacion de capturas, formularios o documentos escaneados en flujos de digitalizacion para administraciones publicas suecas.
- Asistentes de codigo en entornos bilingues sueco-ingles: el modelo puede generar y explicar codigo en ingles mientras mantiene conversaciones y comentarios en sueco, util para equipos de desarrollo en Suecia.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS (14,5 GB) o Q4_K_M (17,6 GB) permiten ejecutar el modelo en GPUs de consumo como la RTX 4090 (24 GB) o incluso en configuraciones con 16 GB usando cuantizaciones IQ3, facilitando prototipado local sin infraestructura cloud.
- Investigacion academica en PLN sueco: al ser un modelo open source bajo Apache 2.0 con checkpoint intermedio, es util para estudiar el efecto de GRPO y cuantizacion NVFP4 en modelos MoE de tamano medio.
- Clasificacion y resumen de texto en sueco: el modelo puede utilizarse para tareas de resumen, extraccion de entidades y clasificacion de documentos en sueco, aprovechando su entrenamiento especifico en ese idioma.
- Integracion en pipelines con llama.cpp: las cuantizaciones GGUF con imatrix permiten integrar el modelo en aplicaciones existentes basadas en llama.cpp, Ollama o servidores compatibles con la API de OpenAI (la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints estandar).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del archivo GGUF, mas overhead de contexto y KV cache):
  - i1-IQ1_S: ~8,7 GB
  - i1-IQ2_M: ~10,8 GB
  - i1-IQ3_S: ~12,7 GB
  - i1-IQ4_XS: ~14,5 GB
  - i1-Q4_K_M: ~17,6 GB (recomendada por el autor)
  - i1-Q5_K_M: ~20,0 GB
  - i1-Q6_K: ~23,6 GB
- GPU recomendadas:
  - GPUs de consumo: RTX 4090 (24 GB) puede ejecutar Q4_K_M, Q5_K_M y Q6_K con margen; RTX 4080 (16 GB) puede ejecutar IQ3_S o IQ4_XS; RTX 4070 Ti (12 GB) requiere cuantizaciones IQ2 o IQ3 bajas.
  - GPUs profesionales: A100 (40/80 GB), H100 (80 GB) o L40S (48 GB) permiten ejecutar el modelo en Q6_K o en el formato original safetensors con precision completa, ademas de soportar contextos largos y mayor throughput.
- Cabe en consumer GPU: si, en GPUs con 12 GB o mas usando cuantizaciones IQ2/IQ3, y con 16-24 GB usando IQ4_XS o Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF y la API de OpenAI (la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints estandar). vLLM y TGI no soportan GGUF de forma nativa, por lo que para esos motores seria necesario usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Al ser un modelo MoE, el throughput dependera del numero de parametros activos, dato no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de parametros activos del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas MoE de tamano similar.

| Modelo | Parametros totales | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hemma-inkling-2-mini-v0.6 (este) | ~26,1B (MoE) | no disponible | sv, en | Apache 2.0 | GGUF, safetensors |
| Mixtral 8x7B | ~46,7B (MoE, ~12,9B activos) | 32K | multilingue | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-32B | ~32,5B (denso) | 128K | multilingue | Apache 2.0 | GGUF, safetensors |
| DeepSeek-MoE-16B | ~16,4B (MoE, ~2,8B activos) | 4K | multilingue | MIT | GGUF, safetensors |

La comparativa con estos modelos es aproximada: no se dispone de datos de rendimiento del modelo evaluado que permitan establecer una comparacion cuantitativa. La principal diferencia del modelo evaluado es su especializacion en sueco y su entrenamiento con GRPO y cuantizacion NVFP4, frente a alternativas mas generalistas y multilingues.

## Limitaciones y advertencias

- Checkpoint intermedio: el modelo se etiqueta como "intermediate-checkpoint", por lo que puede presentar un rendimiento inferior al de una version final y no se recomienda su uso en produccion sin evaluacion previa.
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible, pero al estar entrenado principalmente en sueco e ingles, puede presentar sesgos culturales y linguisticos propios de esos datos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; como todo modelo de lenguaje, existe riesgo de generar informacion incorrecta, especialmente en cuantizaciones muy bajas (IQ1, IQ2).
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que impide garantizar el rendimiento en conversaciones o documentos largos.
- Limitaciones de idioma: el soporte multilingue se limita a sueco e ingles segun los metadatos; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero el modelo base y la cuantizacion deben conservar la licencia y los avisos correspondientes.
- Caveats para produccion: al ser una cuantizacion GGUF generada por un tercero (mradermacher), la calidad puede variar respecto al modelo base; se recomienda validar las cuantizaciones IQ1/IQ2 frente a Q4_K_M o superiores antes de desplegar. Los archivos mmproj para vision estan en el repositorio estatico separado, no en este repositorio i1.
- El repositorio ocupa 311,6 GB en total, lo que refleja la suma de todas las cuantizaciones; cada archivo individual es mucho menor, pero conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1): https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.6-i1-GGUF
- Repositorio Hugging Face (cuantizacion estatica, incluye mmproj): https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.6-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.6
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#hemma-inkling-2-mini-v0.6-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

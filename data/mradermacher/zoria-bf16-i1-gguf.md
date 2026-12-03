# mradermacher/Zoria-BF16-i1-GGUF

## Resumen

Zoria-BF16-i1-GGUF es la coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Zoria-BF16, publicado por zoria-lm. Se trata de un modelo de lenguaje de aproximadamente 30.700 millones de parametros (30,7 B) orientado a tareas de razonamiento y conversacion, con soporte declarado para ucraniano e ingles. La model card lo etiqueta como modelo de vision (Gemma 4), lo que implica que los archivos mmproj, si existen, se distribuyen en el repositorio estatico complementario.

El interes practico de esta publicacion no reside en el modelo original, sino en la disponibilidad de cuantizaciones con matriz de importancia (imatrix) en una amplia gama de tipos, desde IQ1_S (7,3 GB) hasta Q6_K (25,3 GB). Esto permite desplegar un modelo de ~30 B en hardware de consumo con perdidas de calidad controladas, algo relevante para investigadores que necesitan evaluar el modelo en local sin acceso a GPUs de datacenter.

La licencia Apache 2.0 facilita el uso comercial y la modificacion, aunque la informacion disponible sobre el modelo base es escasa: no se detallan datos de entrenamiento, longitud de contexto ni resultados de benchmarks. La ficha se limita, por tanto, a lo verificable en los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como Gemma 4 en la model card; detalles no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix) |
| Idiomas soportados | ucraniano (uk), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Zoria-BF16. La model card lo etiqueta con el tag `gemma4`, lo que sugiere que deriva de la familia Gemma 4 de Google, pero no se confirma la configuracion exacta (numero de capas, dimensiones ocultas, mecanismo de atencion). El tag `reasoning` indica que el modelo esta orientado a tareas de razonamiento, posiblemente con modos de pensamiento extendido, aunque no se documenta el esquema de entrenamiento.

Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares. Los archivos publicados en este repositorio son cuantizaciones con matriz de importancia (imatrix) generadas por mradermacher, no el modelo original; el proceso de cuantizacion usa pesos de importancia calculados sobre el modelo BF16 para preservar mejor la calidad en tipos de baja precision.

## Capacidades

- Generacion de texto conversacional en ucraniano e ingles.
- Razonamiento multi-paso (tag `reasoning` en la model card).
- Capacidades de vision segun la model card ("This is a vision model"), con archivos mmproj en el repositorio estatico complementario; no se detalla que tareas de vision cubre.
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente.

## Casos de uso

- Evaluacion local de modelos de ~30 B: las cuantizaciones Q4_K_M (18,8 GB) e IQ4_XS (16,8 GB) permiten ejecutar el modelo en una GPU de consumo de 24 GB, facilitando la comparacion con otros modelos de la misma escala sin necesidad de infraestructura de datacenter.
- Procesamiento de texto en ucraniano: el modelo declara soporte nativo de ucraniano, lo que lo hace util para tareas de resumen, traduccion o generacion en ese idioma, un nicho poco cubierto por modelos generalistas.
- Razonamiento asistido en entornos con recursos limitados: los quants IQ2/IQ3 (8,8-14,5 GB) permiten desplegar capacidades de razonamiento en GPUs de 12-16 GB, con la perdida de calidad asociada.
- Chat conversacional autoalojado: con licencia Apache 2.0 y formato GGUF, se puede integrar en llama.cpp u Ollama para asistentes privados sin dependencia de APIs externas.
- Experimentacion con cuantizacion: la disponibilidad de 23 variantes con imatrix permite estudiar la relacion entre tipo de cuantizacion y calidad en un modelo de 30 B, util para investigacion sobre compresion de modelos.
- Prototipado de pipelines multimodales: si se confirman las capacidades de vision mediante los archivos mmproj, el modelo podria usarse para descripcion de imagenes o VQA en local, aunque esta capacidad no esta documentada en detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del archivo GGUF):
  - IQ1_S: ~7,3 GB; IQ1_M: ~7,8 GB.
  - IQ2_XXS a IQ2_M: ~8,8-11,0 GB.
  - Q2_K a IQ3_M: ~11,1-14,5 GB.
  - IQ3_M a Q3_K_L: ~14,5-16,7 GB.
  - IQ4_XS a Q4_1: ~16,8-19,6 GB.
  - Q5_K_S a Q5_K_M: ~21,4-21,9 GB.
  - Q6_K: ~25,3 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o IQ4_XS; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para BF16 y quants altos con contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con Q4_K_M o inferiores; en GPUs de 16 GB con IQ3_M o Q3_K_L; en GPUs de 12 GB con IQ2_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base usa transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zoria-BF16-i1-GGUF | ~30,7 B | no disponible | Apache 2.0 | GGUF (23 quants) | Ucraniano/ingles, vision segun model card |
| Gemma 2 27B (referencia de familia) | 27 B | no disponible en esta ficha | Gemma license | safetensors, GGUF | Familia citada como origen; sin confirmar |
| Modelos ~30 B GGUF de mradermacher | variable | variable | variable | GGUF | Mismo pipeline de cuantizacion imatrix |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No se han publicado datos de entrenamiento, contexto ni benchmarks; la evaluacion del modelo requiere pruebas propias.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- El soporte linguistico declarado se limita a ucraniano e ingles; el rendimiento en castellano no esta verificado.
- Las capacidades de vision no estan documentadas en detalle y los archivos mmproj, si existen, estan en otro repositorio.
- Riesgo de alucinacion inherente a modelos de ~30 B sin datos publicados de evaluacion; no se conocen sesgos especificos.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce si el modelo base impone restricciones adicionales no reflejadas en los metadatos.
- El repositorio ocupa 334,8 GB; la descarga de todas las variantes no es practica, conviene seleccionar un unico quant.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Zoria-BF16-i1-GGUF
- Modelo base: https://huggingface.co/zoria-lm/Zoria-BF16
- Repositorio de quants estaticos: https://huggingface.co/mradermacher/Zoria-BF16-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Zoria-BF16-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

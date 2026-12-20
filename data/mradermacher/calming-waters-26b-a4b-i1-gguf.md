# mradermacher/Calming-Waters-26B-A4B-i1-GGUF

## Resumen

Calming-Waters-26B-A4B-i1-GGUF es una colección de cuantizaciones GGUF (con calibración imatrix) del modelo Sorihon/Calming-Waters-26B-A4B, publicada por el usuario mradermacher. El modelo base es un merge generado con mergekit, con aproximadamente 25.971 millones de parámetros totales según los metadatos del Hub; la nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con unos 4.000 millones de parámetros activos, aunque no se proporciona confirmación explícita en la información disponible.

El interés práctico de esta publicación reside en que ofrece variantes GGUF desde 8,6 GB (i1-IQ1_S) hasta 23,3 GB (i1-Q6_K), lo que permite ejecutar un modelo de ~26B en GPUs de consumo mediante llama.cpp y derivados. La model card indica además que el modelo base es multimodal (visión), con los ficheros mmproj disponibles en el repositorio estático complementario.

El repositorio acumula 3.968 descargas y el modelo base está etiquetado como conversacional y en inglés. No se dispone de licencia declarada, datos de entrenamiento ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre "A4B" sugiere MoE con ~4B activos; sin confirmar) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base Sorihon/Calming-Waters-26B-A4B está etiquetado con mergekit y merge, lo que indica que se trata de un merge de pesos de otros modelos, no de un entrenamiento desde cero. La model card no detalla la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La model card de esta cuantización indica que el modelo es multimodal (visión): los ficheros mmproj, si existen, se distribuyen en el repositorio estático hermano (mradermacher/Calming-Waters-26B-A4B-GGUF). Las cuantizaciones i1 se han generado con calibración imatrix, que según la documentación de mradermacher suele ofrecer mejor calidad que cuantizaciones estáticas de tamaño similar en rangos bajos. No se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en los metadatos).
- Capacidad multimodal de visión según la model card (ficheros mmproj en el repositorio estático), aunque no se detallan tareas concretas.
- Soporte multilingüe limitado al inglés según los metadatos declarados.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.
- No se documentan capacidades de agentes o razonamiento multi-paso.
- No se documentan capacidades de audio ni otras modalidades.

## Casos de uso

- Chat conversacional local en inglés: el modelo puede desplegarse con llama.cpp u Ollama en una estación de trabajo con GPU de consumo usando cuantizaciones Q4_K_M (17,3 GB) o IQ4_XS (14,4 GB), ofreciendo un asistente conversacional sin dependencia de la nube.
- Prototipado de pipelines multimodales: al tratarse de un modelo con visión (mmproj en el repositorio estático), puede emplearse para experimentar con descripción de imágenes o preguntas sobre imágenes en entornos de investigación con recursos limitados.
- Evaluación de merges comunitarios: útil para investigadores que quieran comparar el efecto de distintos merges de ~26B frente a sus modelos originales antes de decidir un despliegue.
- Despliegue en edge con cuantizaciones agresivas: las variantes IQ2/IQ3 (9,6-12,8 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, adecuadas para pruebas de concepto o entornos con VRAM restringida.
- Generación de texto por lotes en inglés: con vLLM o llama.cpp server se puede servir el modelo para tareas de resumen, reescritura o clasificación textual en inglés en un servidor único.
- Base para fine-tuning o experimentación con mergekit: el modelo base en transformers permite partir de él para nuevos merges o ajustes, aunque la licencia no declarada obliga a verificar los términos antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): ~9-11 GB para IQ1/IQ2, ~12-15 GB para IQ3/IQ4_XS, ~16-18 GB para Q4_K_S/Q4_K_M, ~19-24 GB para Q5/Q6.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 4080/4070 Ti (12-16 GB) para IQ3/IQ4_XS; A100/H100 solo si se necesita contexto largo o throughput alto (no confirmado).
- Cabe en GPU de consumo: sí, desde GPUs de 12 GB con cuantizaciones IQ3, y de forma cómoda en 24 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el modelo base puede servirse con transformers/vLLM si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles (dependen de la GPU, la cuantización y el contexto; no se aportan mediciones).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparación rigurosa. Como referencia estructural, se indican alternativas de tamaño comparable en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Calming-Waters-26B-A4B-i1-GGUF | ~26B (activos no disponibles) | no disponible | no disponible | GGUF en HF |
| Modelos MoE de ~26B con ~4B activos (p. ej. familia Mixtral-like) | ~26B | variable | variable | GGUF en HF |
| Merges comunitarios de ~24-27B en GGUF | ~24-27B | variable | variable | GGUF en HF |

La comparación cuantitativa (rendimiento, calidad por cuantización) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin verificar los términos del modelo base Sorihon/Calming-Waters-26B-A4B y de los modelos que lo componen.
- Idioma: los metadatos solo declaran inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: al ser un merge sin documentación de entrenamiento ni benchmarks, no hay evidencia publicada sobre su fiabilidad factual.
- Cuantizaciones muy bajas (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- Contexto desconocido: no se especifica la longitud de contexto soportada, lo que dificulta planificar casos de uso con ventanas largas.
- Modelo multimodal con mmproj en repositorio separado: hay que descargar los ficheros adicionales del repositorio estático para usar la visión.
- Repositorio de 309 GB: requiere seleccionar únicamente la cuantización deseada, no clonar el repositorio completo.
- Sin datos de benchmarks ni de entrenamiento: no se puede evaluar su rendimiento frente a alternativas sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Calming-Waters-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Calming-Waters-26B-A4B
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Calming-Waters-26B-A4B-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Calming-Waters-26B-A4B-i1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

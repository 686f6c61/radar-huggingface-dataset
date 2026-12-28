# mradermacher/Voidspark-26B-A4B-i1-GGUF

## Resumen

Voidspark-26B-A4B-i1-GGUF es una cuantización en formato GGUF, generada con el método imatrix (i1) de mradermacher, del modelo Voidspark-26B-A4B de armstrong64. Se trata de un merge realizado con mergekit sobre una arquitectura de la familia Gemma 4, con 25.971.339.550 parámetros totales según los metadatos del Hub y una nomenclatura "A4B" que sugiere un diseño de mezcla de expertos con aproximadamente 4.000 millones de parámetros activos. El modelo está orientado a escritura creativa y conversación, con etiquetas que indican una cabeza de salida "untied" y soporte de visión.

La relevancia de esta ficha reside en que ofrece el modelo en una gran variedad de niveles de cuantización (desde IQ1_S de 8,6 GB hasta Q6_K de 23,3 GB), lo que permite ejecutarlo en hardware de consumo desde GPUs de 12 GB en adelante, algo imposible con los pesos completos. El repositorio ocupa 309 GB e incluye todos los ficheros GGUF, el fichero imatrix para generar cuantizaciones propias y referencias a la versión estática de las cuantizaciones.

La model card es muy escueta: no documenta datos de entrenamiento, benchmarks, licencia ni longitud de contexto. Toda la información técnica disponible proviene de los metadatos del Hub y de la propia model card de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 con diseño de mezcla de expertos (nomenclatura A4B); detalles internos no disponibles |
| Parametros totales | 25.971.339.550 (aprox. 26B) |
| Parametros activos | Aproximadamente 4B según la nomenclatura A4B; cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizacion imatrix i1); pesos originales en formato transformers no incluidos en este repositorio |

## Arquitectura y entrenamiento

El modelo base es armstrong64/Voidspark-26B-A4B, un merge producido con mergekit a partir de componentes de la familia Gemma 4 (etiqueta `gemma4`). La nomenclatura A4B indica una arquitectura de mezcla de expertos con alrededor de 4.000 millones de parámetros activos sobre un total de 25,97 mil millones, lo que reduce el coste de inferencia por token respecto a un modelo denso equivalente. La etiqueta `untied-head` señala que la matriz de proyección de salida (cabeza LM) no está atada a los embeddings de entrada, una decisión de diseño habitual en modelos de escritura creativa para mejorar la fidelidad del vocabulario de salida.

El repositorio de mradermacher no aporta información sobre el entrenamiento del modelo original: no se documentan tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card indica que el modelo es también un modelo de visión y que los ficheros mmproj, si existen, se encuentran en el repositorio estático (Voidspark-26B-A4B-GGUF). Las cuantizaciones se generaron con el fichero imatrix incluido (Voidspark-26B-A4B.imatrix.gguf, 0,2 GB), que permite crear cuantizaciones propias.

## Capacidades

- Generacion de texto conversacional y escritura creativa (etiquetas `creative-writing` y `conversational`).
- Razonamiento y generacion de texto en ingles; rendimiento en otros idiomas no documentado.
- Capacidad de vision mencionada en la model card (la cuantizacion principal no incluye mmproj; disponible en el repositorio estático).
- Soporte de endpoints compatibles (etiqueta `endpoints_compatible` del Hub).
- Compatibilidad con transformers y llama.cpp/GGUF.
- Tool calling, function calling, modo de razonamiento explícito o agentes: no documentado en la información disponible.

## Casos de uso

- Escritura creativa asistida: el modelo está etiquetado explícitamente como `creative-writing` y `conversational`, por lo que puede usarse para redacción de relatos, guiones y continuaciones narrativas en inglés con la cuantización Q4_K_M (17,3 GB) o Q5_K_M (19,7 GB) para máxima calidad.
- Chat conversacional en local: con las cuantizaciones Q4_K_S (16 GB) o Q4_K_M (17,3 GB) se puede desplegar un asistente conversacional en una GPU de consumo, aprovechando el diseño MoE para reducir el coste por token.
- Despliegue en servidores con llama.cpp o vLLM: el formato GGUF con imatrix está optimizado para llama.cpp, y la etiqueta `endpoints_compatible` facilita la integración en endpoints HTTP compatibles con la API de generación.
- Prototipado de agentes conversacionales: la naturaleza conversacional y el tamaño reducido de pesos activos permiten iterar rápidamente en entornos de desarrollo con presupuesto limitado de VRAM.
- Generacion de contenido con vision (si se descarga el mmproj del repositorio estático): descripción de imágenes y conversaciones multimodales, según lo indicado en la model card.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye desde IQ1_S hasta Q6_K, lo que permite estudiar la degradación de calidad por nivel de cuantización en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 10 GB con i1-Q4_K_S (16,0 GB de fichero, que se mapea en memoria) hasta 23,3 GB con i1-Q6_K. Para las cuantizaciones más agresivas (IQ1_S de 8,6 GB, IQ2_M de 10,8 GB) puede bastar una GPU de 12 GB, aunque con calidad degradada. La model card advierte explícitamente que Q2_K_S es de "muy baja calidad" y que IQ1_S es "para desesperados".
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K o Q5_K_M; RTX 4080/4070 Ti (16 GB) para Q4_K_S o Q4_K_M; A100 40/80 GB y H100 para cargas de producción con contexto largo y batch alto.
- Cabe en GPU de consumo: sí, desde GPUs de 12 GB (con cuantizaciones IQ2/IQ3) hasta 24 GB (Q6_K). El diseño MoE reduce el tiempo por token respecto a un modelo denso de 26B.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints de la API de generación (etiqueta `endpoints_compatible`). vLLM no soporta GGUF de forma generalizada; para vLLM y TGI sería necesario convertir a safetensors del modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Voidspark-26B-A4B-i1-GGUF (este) | 26B totales / ~4B activos | No disponible | No disponible | GGUF cuantizado en HF |
| armstrong64/Voidspark-26B-A4B (base) | 26B totales / ~4B activos | No disponible | No disponible | Pesos originales en HF |
| mradermacher/Voidspark-26B-A4B-GGUF (estatico) | 26B totales / ~4B activos | No disponible | No disponible | GGUF estático + mmproj |

No se dispone de datos de benchmarks ni de contexto para comparar con alternativas de la misma categoría (mezcla de expertos en torno a 26B con ~4B activos). La información disponible no permite establecer una comparativa numérica fiable.

## Limitaciones y advertencias

- Modelo orientado exclusivamente a inglés; no hay evidencia de capacidades multilingües.
- La licencia no está disponible en los metadatos ni en la model card; no se recomienda uso comercial sin verificar la licencia del modelo base (armstrong64/Voidspark-26B-A4B).
- La model card de cuantización advierte que las cuantizaciones por debajo de IQ3 tienen degradación notable de calidad (Q2_K_S: "very low quality"; IQ1_S: "for the desperate").
- La cuantización principal no incluye los ficheros mmproj de visión; hay que descargarlos del repositorio estático.
- Procede de un merge con mergekit: la calidad final depende de la combinación de componentes y no se documentan evaluaciones.
- Riesgo de alucinación y sesgos: no documentados, pero inherentes a un modelo conversacional descendiente de Gemma 4.
- El repositorio pesa 309 GB; descargar todas las cuantizaciones es inviable fuera de un almacenamiento dedicado.

## Enlaces

- [Hugging Face: mradermacher/Voidspark-26B-A4B-i1-GGUF](https://huggingface.co/mradermacher/Voidspark-26B-A4B-i1-GGUF)
- [Modelo base: armstrong64/Voidspark-26B-A4B](https://huggingface.co/armstrong64/Voidspark-26B-A4B)
- [Cuantizaciones estaticas: mradermacher/Voidspark-26B-A4B-GGUF](https://huggingface.co/mradermacher/Voidspark-26B-A4B-GGUF)
- [Pagina de resumen del modelo](https://hf.tst.eu/model#Voidspark-26B-A4B-i1-GGUF)
- [FAQ y peticiones de cuantizacion de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [Gist de Artefact2 sobre cuantizaciones](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [Grafico comparativo de calidad de cuantizaciones](https://www.nethype.de/huggingface_embed/quantpplgraph.png)

# mradermacher/cellgemma-e4b-i1-GGUF

## Resumen

CellGemma E4B es un modelo de Google especializado en biología computacional y transcriptómica de célula única, publicado originalmente como `google/cellgemma-e4b`. La ficha que nos ocupa es la cuantización GGUF realizada por mradermacher bajo la etiqueta `cellgemma-e4b-i1-GGUF`, que emplea cuantización con matriz de importancia (imatrix) para preservar la calidad en tamaños reducidos. El modelo base cuenta con 7.730.531.626 parámetros (aproximadamente 7,7 mil millones) según los pesos en safetensors.

El modelo está orientado a tareas de predicción de perturbaciones génicas, modelado de expresión génica y análisis de datos de célula única, según las etiquetas declaradas (single-cell, transcriptomics, perturbation-prediction, gene-expression). La etiqueta `gemma4` sugiere que se apoya en la familia Gemma 4 de Google, aunque la model card no detalla la arquitectura interna ni el contexto de entrenamiento.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas del modelo base en formato GGUF, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo imposible con el modelo original en precisión completa dado el tamaño del repositorio (116 GB). La licencia Apache 2.0 facilita su uso comercial y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4`; familia Gemma de Google) |
| Parametros totales | 7.730.531.626 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (con imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card de esta ficha no proporciona detalles sobre la arquitectura interna del modelo base. La etiqueta `gemma4` indica que deriva de la familia Gemma 4 de Google, pero no se especifica si se trata de un transformer denso, un modelo híbrido o una variante con atención lineal. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

Lo que sí se documenta es el proceso de cuantización: mradermacher ha generado cuantizaciones GGUF con matriz de importancia (imatrix) a partir de `google/cellgemma-e4b`, empleando la herramienta de cuantización de llama.cpp. El repositorio incluye también el propio fichero imatrix (`cellgemma-e4b.imatrix.gguf`, 0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Se indica que las cuantizaciones estáticas están disponibles en un repositorio separado (`mradermacher/cellgemma-e4b-GGUF`).

## Capacidades

- Análisis de datos de célula única (single-cell): el modelo está etiquetado para transcriptómica y expresión génica.
- Predicción de perturbaciones génicas: capacidad declarada mediante la etiqueta `perturbation-prediction`.
- Modelado de expresión génica: orientado a tareas de biología computacional.
- Generación de texto en inglés: el modelo declara únicamente el idioma `en`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think) en la información disponible.

## Casos de uso

- Predicción de efectos de perturbaciones génicas: el modelo puede emplearse para estimar cómo cambia el perfil de expresión de una célula ante una perturbación (por ejemplo, un knockout o un fármaco), gracias a su especialización declarada en `perturbation-prediction`.
- Análisis exploratorio de datos de scRNA-seq: dado su etiquetado en transcriptómica de célula única, puede asistir en la interpretación de matrices de expresión génica y en la identificación de patrones.
- Investigación en biología computacional: como modelo base afinado para tareas biológicas, sirve para experimentos de modelado de expresión génica en entornos de investigación.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (5,6 GB) e i1-Q5_K_M (6,0 GB) permiten ejecutar el modelo en GPUs de consumo con 8-12 GB de VRAM, facilitando prototipado local sin infraestructura de datacenter.
- Generación de hipótesis en pipelines de descubrimiento: integrable en flujos de trabajo que requieran generar texto técnico en inglés sobre resultados de expresión génica.
- Reproducibilidad y experimentación con cuantizaciones: el fichero imatrix incluido permite a otros investigadores generar sus propias cuantizaciones y comparar calidades, útil para estudios de robustez de cuantización en modelos biológicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF): desde ~3,6 GB (i1-IQ1_S) hasta ~6,5 GB (i1-Q6_K), más overhead de contexto y KV cache.
- Cuantización recomendada por el autor: i1-Q4_K_M (5,6 GB, "fast, recommended") e i1-Q4_K_S (5,5 GB, "optimal size/speed/quality").
- GPU recomendadas: no especificadas por el autor. Por tamaño, las cuantizaciones Q4 caben en GPUs de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070); las Q6 requieren 8-10 GB.
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones Q4 y Q5 con 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, llama-cpp-python); el modelo base es de transformers, pero esta ficha es exclusivamente GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (biología computacional / célula única) en la información proporcionada. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cellgemma-e4b-i1-GGUF (esta ficha) | 7,73 B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| google/cellgemma-e4b (base) | 7,73 B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| mradermacher/cellgemma-e4b-GGUF (estáticas) | 7,73 B | no disponible | Apache 2.0 | GGUF | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado predominantemente en inglés y datos biológicos, puede presentar sesgos en otros dominios.
- Riesgo de alucinación: no cuantificado; como modelo generativo, puede producir afirmaciones biológicas plausibles pero incorrectas, especialmente en cuantizaciones de baja precisión (IQ1, IQ2, Q2_K).
- Limitaciones de contexto e idioma: el modelo declara únicamente inglés (`en`); no se especifica la longitud de contexto, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el enlace de licencia de Google (`https://ai.google.dev/gemma/apache_2`) por posibles términos adicionales de la familia Gemma.
- Caveat para producción: las cuantizaciones de muy baja precisión (i1-IQ1_S, i1-IQ1_M, i1-IQ2_*) están marcadas por el autor como "for the desperate" o "mostly desperate", con degradación de calidad esperada; para producción se recomienda Q4_K_M o superior.
- El repositorio ocupa 116 GB, por lo que la descarga completa de todas las cuantizaciones es costosa; conviene descargar solo el fichero GGUF necesario.
- No se documentan métricas de calidad de las cuantizaciones ni comparaciones con el modelo base en precisión completa.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/mradermacher/cellgemma-e4b-i1-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/cellgemma-e4b-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#cellgemma-e4b-i1-GGUF
- Licencia Gemma Apache 2.0: https://ai.google.dev/gemma/apache_2
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests

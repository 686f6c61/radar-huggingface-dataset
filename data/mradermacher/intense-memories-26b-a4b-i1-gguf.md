# mradermacher/Intense-Memories-26B-A4B-i1-GGUF

## Resumen

Intense-Memories-26B-A4B-i1-GGUF es la colección de cuantizaciones GGUF en formato i1 (imatrix) que mradermacher ha generado sobre el modelo base Sorihon/Intense-Memories-26B-A4B. Se trata de un modelo de tipo merge creado con mergekit a partir de otros modelos, con aproximadamente 25.971.339.550 parámetros en sus pesos completos y una nomenclatura "A4B" que sugiere un diseño de mezcla de expertos (MoE) con unos 4.000 millones de parámetros activos, aunque este dato no está confirmado en la información disponible.

La relevancia de esta publicación está en que permite ejecutar un modelo de 26.000 millones de parámetros en hardware de consumo mediante cuantización IQ, con ficheros que van desde los 8,6 GB del IQ1_S hasta los 23,3 GB del Q6_K. La model card indica además que el modelo base es un modelo de visión, aunque los ficheros mmproj deben descargarse del repositorio estático. El modelo está etiquetado únicamente en inglés y la licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de tipo merge creado con mergekit; la nomenclatura A4B sugiere MoE, sin confirmar) |
| Parametros totales | 25.971.339.550 |
| Parametros activos | No disponible en la model card (nomenclatura A4B sugiere ~4B activos, dato no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Inglés (según metadatos de la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizado); repositorio estático no-i1 en mradermacher/Intense-Memories-26B-A4B-GGUF |

Tamaño exacto de cada cuantización (según la tabla de la model card):

| Cuantizacion | Tamaño (GB) | Nota del autor |
|---|---|---|
| imatrix | 0,2 | Fichero de imatrix para generar cuantizaciones propias |
| i1-IQ1_S | 8,6 | "for the desperate" |
| i1-IQ1_M | 9,0 | "mostly desperate" |
| i1-IQ2_XXS | 9,6 |  |
| i1-IQ2_XS | 10,2 |  |
| i1-IQ2_S | 10,3 |  |
| i1-IQ2_M | 10,8 |  |
| i1-Q2_K | 10,9 | Recomienda IQ3_XXS |
| i1-Q2_K_S | 11,0 | Calidad muy baja |
| i1-IQ3_XXS | 11,7 | Calidad baja |
| i1-IQ3_XS | 12,1 |  |
| i1-IQ3_S | 12,6 | Mejor que Q3_K* |
| i1-Q3_K_S | 12,6 | Recomienda IQ3_XS |
| i1-IQ3_M | 12,8 |  |
| i1-Q3_K_M | 13,7 | Recomienda IQ3_S |
| i1-Q3_K_L | 14,2 | Recomienda IQ3_M |
| i1-IQ4_XS | 14,4 |  |
| i1-Q4_0 | 15,0 | Rápido, baja calidad |
| i1-Q4_K_S | 16,0 | Tamaño/velocidad/calidad óptimos |
| i1-Q4_1 | 16,5 |  |
| i1-Q4_K_M | 17,3 | Rápido, recomendado |
| i1-Q5_K_S | 18,6 |  |
| i1-Q5_K_M | 19,7 |  |
| i1-Q6_K | 23,3 | Prácticamente como Q6_K estático |

## Arquitectura y entrenamiento

El modelo base Sorihon/Intense-Memories-26B-A4B es el resultado de un merge realizado con mergekit (etiquetas mergekit y merge en los metadatos). No se dispone de información sobre la arquitectura interna (transformer denso frente a MoE, número de capas, dimensiones de atención o uso de atención lineal), los datos de entrenamiento (número de tokens, composición del dataset) ni si se aplicó RLHF, DPO u otro ajuste posterior. Tampoco se detalla el proceso de fusión de pesos más allá del uso de mergekit.

La model card de esta publicación confirma que el autor del merge es Sorihon y que la cuantización la realiza mradermacher con su pipeline habitual de cuantización i1 basada en imatrix. Las etiquetas de metadatos internos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que describe el procedimiento de conversión y cuantización, no características del training. La model card señala que el modelo es multimodal (visión) y que los ficheros mmproj, si existen, se alojan en el repositorio estático, pero no se detalla la arquitectura del codificador visual.

## Capacidades

- Generación de texto en inglés según la etiqueta de idioma de la model card.
- Capacidades de visión: la model card indica explícitamente "This is a vision model", con mmproj disponibles en el repositorio estático si existen.
- Razonamiento y conocimiento general atribuibles a un modelo de 26B, sin datos específicos verificados.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible.
- Capacidades especiales (audio, multimodalidad extendida): no disponibles; solo se confirma visión.
- Capacidades multilingües: el modelo está etiquetado únicamente en inglés.

## Casos de uso

- **Ejecución local en GPU de consumo:** el cuantizado i1-Q4_K_M ocupa 17,3 GB, por lo que el modelo puede cargarse en una RTX 4090 de 24 GB o en una RTX 3090 y usarse como asistente de texto interactivo en inglés sin depender de servicios en la nube.
- **Asistente con entrada de imágenes:** al ser un modelo de visión, permite consultar capturas de pantalla, diagramas o documentos escaneados y pedir descripciones o respuestas en inglés; los mmproj se descargan del repositorio estático y se cargan junto al GGUF.
- **Prototipado con llama.cpp:** el fichero i1-IQ4_XS de 14,4 GB junto con el fichero imatrix permite ajustar la cuantización a la VRAM disponible, útil para experimentar con diferentes compromisos calidad/velocidad en investigación.
- **Despliegue en estaciones de trabajo sin GPU:** con las variantes Q4_K_S (16,0 GB) o Q3_K_M (13,7 GB) se puede ejecutar en CPU con llama.cpp o Ollama, aunque con throughput mucho menor.
- **Generación de cuantizaciones propias:** el fichero imatrix de 0,2 GB permite que terceros generen sus propios quants con la herramienta de cuantización de llama.cpp, útil para equipos que quieren calibrar la calidad según su corpus.
- **Integración con endpoints compatibles:** los metadatos incluyen la etiqueta endpoints_compatible, lo que sugiere que el modelo puede exponerse mediante APIs que consuman ficheros GGUF (por ejemplo, servidores locales estilo OpenAI), siempre verificando la licencia antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** la propia tabla de la model card da el tamaño en disco por cuantización, que sirve como base para la VRAM: alrededor de 8,6 GB (IQ1_S) hasta 23,3 GB (Q6_K); se recomienda añadir margen para la KV cache que depende del contexto, dato no disponible.
- **GPU recomendadas:** con i1-Q4_K_M (17,3 GB) cabe en RTX 4090, RTX 3090, A6000 o A100 de 40/80 GB; con i1-Q6_K (23,3 GB) queda al límite de una GPU de 24 GB; con i1-IQ4_XS (14,4 GB) se puede usar en RTX 4080 o RTX 5080 de 16 GB; con variantes de 2 y 3 bits (9,6-12,8 GB) caben en GPUs de 12-16 GB como RTX 3060 12 GB o RTX 4060 Ti.
- **Cabe en GPU de consumo:** sí, en cualquier GPU con 12 GB o más usando cuantizaciones IQ2/IQ3, y en GPUs de 16 GB o más con cuantizaciones de 4 bits.
- **Opciones de despliegue:** llama.cpp, Ollama (con ficheros GGUF), y servidores compatibles con endpoints GGUF; la etiqueta transformers indica la librería declarada, aunque el formato entregado es GGUF.
- **Latencia y throughput:** no disponibles; dependen de la cuantización, la GPU y la longitud de contexto, y no se han publicado mediciones en la información proporcionada.
- **Modelo de visión:** requiere además los ficheros mmproj del repositorio estático, cuyo tamaño adicional no está detallado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables con la misma configuración, tamaño y licencia en la información proporcionada. Los únicos datos disponibles para comparar son las propias cuantizaciones de este repositorio frente al repositorio estático mradermacher/Intense-Memories-26B-A4B-GGUF, que ofrece cuantizaciones no imatrix y los ficheros mmproj.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intense-Memories-26B-A4B-i1-GGUF (este modelo) | 25.971.339.550 | No disponible | No disponible | No disponible | Hugging Face, 4.074 descargas, 1 like |
| Intense-Memories-26B-A4B-GGUF (estático) | 25.971.339.550 | No disponible | No disponible | No disponible | Hugging Face |
| Intense-Memories-26B-A4B (modelo base) | 25.971.339.550 | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- **Licencia sin declarar:** la licencia del modelo base y de esta cuantización no está disponible en la información proporcionada. No se debe asumir uso comercial libre sin verificar el repositorio de Sorihon/Intense-Memories-26B-A4B.
- **Modelo de merge:** al ser un merge de otros modelos, hereda los sesgos y limitaciones de sus componentes, que no se han documentado.
- **Riesgo de alucinación:** el riesgo de alucinación de un modelo merge de 26B no está caracterizado; no hay evals públicas en la información disponible.
- **Cuantizaciones de baja calidad:** el propio autor advierte de que las cuantizaciones IQ1/IQ2 y Q2_K_S son de calidad muy baja ("for the desperate", "very low quality"); no son aptas para producción si la precisión importa.
- **Idioma:** solo inglés según los metadatos; el uso en castellano degradará el rendimiento sin datos que lo confirmen.
- **Contexto desconocido:** no se ha publicado la longitud de contexto, lo que impide planificar casos de uso que requieran ventanas largas.
- **Visión condicionada:** la funcionalidad de visión requiere ficheros mmproj del repositorio estático, cuya disponibilidad y tamaño no están confirmados en la información proporcionada.
- **Fichero de 309 GB en el repo:** el tamaño total del repositorio es de 309 GB por incluir todas las variantes; no es necesario descargar el repositorio completo, solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mradermacher/Intense-Memories-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Intense-Memories-26B-A4B
- Repositorio de cuantizaciones estáticas y mmproj: https://huggingface.co/mradermacher/Intense-Memories-26B-A4B-GGUF
- Página de resumen del modelo (hf.tst.eu): https://hf.tst.eu/model#Intense-Memories-26B-A4B-i1-GGUF
- Guía de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests

# mradermacher/Cyberdonia-24B-v13-i1-GGUF

## Resumen

Cyberdonia-24B-v13-i1-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo Cyberdonia-24B-v13, generada por el usuario mradermacher a partir del checkpoint original publicado en 24B-Suite/Cyberdonia-24B-v13. El modelo base tiene 23.572.403.200 parámetros (aproximadamente 23,6 mil millones), lo que lo sitúa en la categoría de modelos densos de unos 24B parámetros. El repositorio incluye cuantizaciones realizadas con método imatrix (importance matrix), lo que permite reducir el tamaño de los pesos manteniendo una calidad de inferencia superior a las cuantizaciones tradicionales sin matriz de importancia.

La relevancia de esta publicación reside en que facilita la ejecución del modelo en hardware con memoria limitada mediante llama.cpp y derivados (Ollama, LM Studio, koboldcpp), ofreciendo un abanico muy amplio de niveles de cuantización desde Q2_K hasta Q6_K, además de variantes de precisión mixta (IQ1, IQ2, IQ3, IQ4). El repositorio ocupa 139,4 GB en total, reflejo de la acumulación de todas las variantes cuantizadas de un modelo de ~24B parámetros.

La información pública disponible sobre el modelo base es muy escasa: no se especifican la arquitectura detallada, la longitud de contexto nativa, los idiomas soportados ni la licencia. El tag "conversational" sugiere un ajuste orientado a diálogo, pero no hay datos verificables sobre el proceso de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo denso de ~24B parámetros; arquitectura concreta no especificada) |
| Parámetros totales | 23.572.403.200 (~23,6B) |
| Parámetros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con imatrix; conversión desde HF) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Cyberdonia-24B-v13. Los metadatos indican únicamente que se trata de un modelo de 23.572.403.200 parámetros, lo que corresponde a un transformer denso de aproximadamente 24B parámetros. El tag "conversational" apunta a un ajuste orientado a conversación, pero no hay datos sobre el dataset de entrenamiento, el número de tokens, la composición del corpus ni si se emplearon técnicas de RLHF, DPO u otras.

La innovación técnica destacable de esta publicación es el uso de cuantizaciones con imatrix (importance matrix), generadas con la herramienta de cuantización de llama.cpp a partir del checkpoint original en formato Hugging Face (convert_type: hf). El uso de imatrix permite ponderar la cuantización según la importancia de cada tensor, lo que mejora la perplejidad y la calidad de generación respecto a cuantizaciones estándar, especialmente en niveles agresivos como IQ1, IQ2 y Q2.

## Capacidades

- Generación de texto y conversación multi-turno (según el tag "conversational").
- Compatible con endpoints de la API de Hugging Face (tag "endpoints_compatible").
- Ejecución local mediante llama.cpp y sus derivados.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (thinking) o etiquetas think: no disponible.

## Casos de uso

- **Asistente conversacional local**: el modelo puede desplegarse en un equipo con GPU consumer mediante una cuantización Q4_K_M o Q5_K_M, gestionando diálogos multi-turno sin depender de servicios en la nube. Es adecuado porque el formato GGUF y el amplio rango de cuantizaciones permiten ajustar el equilibrio entre calidad y memoria.
- **Prototipado de chatbots en entornos con recursos limitados**: las variantes IQ2 e IQ3 permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM o incluso en CPU con RAM suficiente, útil para pruebas de concepto antes de escalar a modelos mayores.
- **Generación de texto en pipelines offline**: al ser un modelo de ~24B parámetros, puede emplearse en tareas de redacción, resumen o reescritura en entornos sin conectividad, siempre que el hardware lo permita.
- **Integración en aplicaciones de escritorio**: mediante Ollama o LM Studio, el modelo puede incrustarse en herramientas de escritorio que consuman la API local compatible con OpenAI.
- **Evaluación comparativa de cuantizaciones**: la disponibilidad de más de 20 variantes en un mismo repositorio permite a investigadores medir el impacto de la cuantización en la calidad de salida para un mismo modelo base.
- **Servidores de inferencia con vLLM o TGI**: aunque el formato nativo es GGUF, el checkpoint original en HF puede desplegarse con frameworks de servidor para entornos de producción con mayor throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: depende de la cuantización. Aproximadamente Q2_K ~9-10 GB, Q3_K_M ~11-12 GB, Q4_K_M ~14-15 GB, Q5_K_M ~17-18 GB, Q6_K ~20-21 GB, IQ1_M ~5-6 GB, IQ2_M ~8-9 GB (estimaciones basadas en el tamaño de 23,6B parámetros; no confirmadas por el autor).
- **GPU recomendadas**: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para cuantizaciones altas y mayor contexto.
- **Cabe en GPU consumer**: sí, en GPUs de 12-24 GB con cuantizaciones IQ2 a Q5_K_M. En GPUs de 8 GB solo con cuantizaciones muy agresivas (IQ1/IQ2) o descarga parcial a RAM.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, koboldcpp, llama-cpp-python; el checkpoint original en HF puede usarse con vLLM o TGI si se dispone de VRAM suficiente.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes sobre el modelo base ni sobre alternativas equivalentes en la información proporcionada para establecer una comparativa rigurosa. Como referencia de categoría, los modelos densos de ~24B parámetros suelen compararse con Mistral-Small-24B, Gemma-2-27B o Qwen2.5-32B, pero no hay datos de rendimiento de Cyberdonia-24B-v13 que permitan una comparación válida.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cyberdonia-24B-v13 (GGUF) | ~23,6B | no disponible | no disponible | Hugging Face (mradermacher) |
| Mistral-Small-24B | ~24B | no disponible en esta ficha | Apache 2.0 (según publicación original) | Hugging Face |
| Gemma-2-27B | ~27B | no disponible en esta ficha | Gemma Terms | Hugging Face |
| Qwen2.5-32B | ~32B | no disponible en esta ficha | Apache 2.0 (según publicación original) | Hugging Face |

## Limitaciones y advertencias

- **Licencia desconocida**: no se especifica la licencia del modelo base ni de las cuantizaciones, lo que impide confirmar si el uso comercial está permitido. Es imprescindible consultar el repositorio original 24B-Suite/Cyberdonia-24B-v13 antes de usarlo en producción.
- **Información escasa**: no hay datos sobre arquitectura, contexto, idiomas, entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad para tareas concretas.
- **Riesgo de alucinación**: no cuantificado; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en dominios especializados.
- **Sesgos**: no documentados por el autor.
- **Cuantizaciones agresivas**: las variantes IQ1, IQ2 y Q2 pueden degradar notablemente la calidad de salida; se recomienda validar con evaluaciones propias antes de usar en producción.
- **Repositorio de terceros**: esta publicación es una recopilación de cuantizaciones de mradermacher, no el modelo original; conviene verificar la integridad de los archivos y la procedencia del checkpoint base.
- **Sin datos de contexto**: se desconoce la ventana de contexto nativa, lo que limita el diseño de aplicaciones que dependan de contexto largo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyberdonia-24B-v13-i1-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v13

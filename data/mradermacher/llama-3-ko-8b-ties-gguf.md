# mradermacher/Llama-3-Ko-8B-ties-GGUF

## Resumen

Llama-3-Ko-8B-ties-GGUF es el paquete de cuantizaciones GGUF publicado por mradermacher sobre el modelo mergeado kuotient/Llama-3-Ko-8B-ties, un modelo de lenguaje de 8.030 millones de parametros orientado al coreano y construido mediante mergekit a partir de la familia Llama 3. No es un modelo entrenado desde cero: es una fusión de pesos (merge) de modelos Llama 3 afinados al coreano, empaquetada posteriormente en formato GGUF para su ejecución local.

El interés de esta publicación reside en que facilita el despliegue en CPU y GPU de consumo de un modelo conversacional especializado en coreano, con 12 variantes de cuantización que van desde Q2_K (3,3 GB) hasta f16 (16,2 GB). La licencia es la de Llama 3 (etiquetada como "other", license_name: llama3), por lo que el uso está sujeto a los términos de la licencia comunitaria de Meta.

El repositorio tiene 525 descargas y 1 like, con un tamaño total de 71,8 GB repartido entre las distintas cuantizaciones. La longitud de contexto y los detalles de entrenamiento del modelo base no se documentan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3, fusionada con mergekit) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Coreano (ko) |
| Licencia | llama3 (etiquetada como "other", license_name: llama3) |
| Formato de pesos | GGUF (cuantizaciones estáticas; no se ofrecen quants ponderados/imatrix) |

Tamaños por variante según la model card:

| Tipo | Tamano (GB) | Notas |
|---|---|---|
| Q2_K | 3,3 | |
| Q3_K_S | 3,8 | |
| Q3_K_M | 4,1 | calidad inferior |
| Q3_K_L | 4,4 | |
| IQ4_XS | 4,6 | |
| Q4_K_S | 4,8 | rápido, recomendado |
| Q4_K_M | 5,0 | rápido, recomendado |
| Q5_K_S | 5,7 | |
| Q5_K_M | 5,8 | |
| Q6_K | 6,7 | muy buena calidad |
| Q8_0 | 8,6 | rápido, mejor calidad |
| f16 | 16,2 | 16 bpw, sobredimensionado |

## Arquitectura y entrenamiento

El modelo subyacente, kuotient/Llama-3-Ko-8B-ties, es el resultado de una fusión de pesos realizada con mergekit (etiquetas "mergekit" y "merge" en el repositorio), partiendo de arquitecturas Llama 3. El sufijo "ties" hace referencia a la técnica TIES (Trim, Elect Sign & Merge), habitual en fusiones de modelos, aunque la model card de la cuantización no detalla la receta exacta, los modelos fuente ni la composición del dataset.

No se documenta el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO ni innovaciones técnicas específicas. Tampoco se indica la longitud de contexto nativa del modelo base. La información disponible se limita a que se trata de cuantizaciones estáticas generadas con un flujo de conversión marcado como "quantize_version: 2" y "output_tensor_quantised: 1", sin quants ponderados ni imatrix publicados por el autor.

## Capacidades

- Generación de texto en coreano (único idioma declarado en el repositorio).
- Conversación multi-turno: el repositorio se etiqueta como "conversational".
- Compatible con endpoints de inferencia (tag "endpoints_compatible").
- Ejecución local mediante el formato GGUF en motores compatibles (llama.cpp, Ollama, etc.).
- No se documentan capacidades de código, matemáticas, visión, tool calling, uso de agentes, modo thinking, audio ni otras habilidades especiales.

## Casos de uso

- Inferencia local en coreano para prototipado: usando Q4_K_M (5,0 GB) en una GPU de consumo con 8 GB de VRAM, se puede desplegar un asistente conversacional en coreano sin conectividad.
- Procesamiento por lotes en CPU: la variante Q2_K (3,3 GB) permite ejecutar generación de texto en servidores sin GPU, adecuada para tareas de resumen o clasificación de baja exigencia de calidad.
- Traducción asistida y redacción en coreano: el modelo declara soporte exclusivo de coreano, por lo que es utilizable como generador en ese idioma en pipelines de contenido, siempre que se valide la calidad de la fusión.
- Generación de respuestas conversacionales en aplicaciones de mensajería: como modelo conversacional, puede integrarse en backends que atiendan a usuarios coreanohablantes.
- Evaluación de técnicas de fusión de modelos: al ser un merge TIES empaquetado en GGUF, sirve como caso de estudio para comparar cuantizaciones y recetas de merge en tareas en coreano.
- Benchmarking de cuantizaciones: el repositorio ofrece 12 niveles de cuantización del mismo modelo, lo que permite medir el impacto de la cuantización en perplejidad y latencia de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (según variante): Q2_K alrededor de 3,3 GB; Q4_K_M alrededor de 5,0 GB; Q8_0 alrededor de 8,6 GB; f16 alrededor de 16,2 GB (más la memoria adicional para el contexto, no cuantificada en la model card).
- Cabe en GPU de consumo: las variantes Q2_K a Q5_K_M caben en GPUs de 8 GB de VRAM; Q6_K (6,7 GB) y Q8_0 (8,6 GB) requieren 10 GB o más; f16 exige 24 GB (p. ej. RTX 4090) o superior.
- GPU profesionales: no se especifican recomendaciones; A100/H100 son sobredimensionadas para un modelo de 8B, aunque pueden usar f16 sin problemas.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp, Ollama y cualquier motor que lea GGUF; el repositorio etiqueta "endpoints_compatible". No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base para establecer una comparación fiable. A continuación se indican alternativas de la misma categoría (modelos de ~8B para coreano en formato GGUF), con los datos disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| mradermacher/Llama-3-Ko-8B-ties-GGUF | 8,03B | no disponible | llama3 | GGUF | no disponible |
| kuotient/Llama-3-Ko-8B-ties (base) | 8,03B | no disponible | llama3 | safetensors (inferido) | no disponible |
| Otros modelos Llama 3 8B fusionados para coreano | no disponible | no disponible | llama3 | GGUF | no disponible |

La comparación cuantitativa con modelos de la competencia no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el repositorio declara únicamente coreano (ko); el rendimiento en castellano u otros idiomas no está documentado y no debe asumirse.
- Naturaleza del modelo: es una fusión de pesos (mergekit/TIES), no un entrenamiento completo; la calidad resulta de combinar modelos existentes y puede presentar degradaciones no documentadas.
- Cuantización sin imatrix: la model card indica que no hay quants ponderados/imatrix publicados, lo que puede implicar menor calidad en las cuantizaciones bajas (Q2_K, Q3_K_M).
- Riesgo de alucinación: no se documenta ninguna evaluación, por lo que el riesgo es desconocido.
- Licencia: Llama 3 (license_name: llama3), sujeta a los términos de la licencia comunitaria de Meta; es necesario revisar las condiciones de uso comercial antes de producción.
- Contexto: la longitud de contexto no está documentada; no debe planificarse su uso en ventanas largas sin verificación empírica.
- Repositorio de baja adopción: 525 descargas y 1 like; no hay evidencia comunitaria de calidad ni mantenedores activos.
- El tamaño del repositorio (71,8 GB) implica descargar todas las variantes si no se selecciona un archivo concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3-Ko-8B-ties-GGUF
- Modelo base: https://huggingface.co/kuotient/Llama-3-Ko-8B-ties
- Página de descargas del autor: https://hf.tst.eu/model#Llama-3-Ko-8B-ties-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/

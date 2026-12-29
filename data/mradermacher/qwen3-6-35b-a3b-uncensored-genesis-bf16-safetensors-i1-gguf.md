# mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-i1-GGUF

## Resumen

El modelo `Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-i1-GGUF` es una cuantización en formato GGUF (con fichero imatrix) realizada por mradermacher sobre el modelo base `LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors`. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con aproximadamente 35,5 mil millones de parámetros totales, de los cuales alrededor de 3 mil millones están activos por token (A3B), lo que permite un equilibrio entre capacidad y eficiencia computacional.

El modelo se presenta como una variante "uncensored" y "Genesis" del supuesto Qwen 3.6, orientada a tareas de generación de texto, razonamiento, programación, roleplay y uso agéntico. Incluye capacidades multimodales (visión), soporte para multi-token prediction (MTP) y está entrenado para conversaciones multilingües (inglés, chino y otros idiomas). Su licencia `apache-2.0-with-hauhaucs-attribution` es restrictiva en cuanto a atribución, y su disponibilidad en GGUF facilita el despliegue local en consumer GPUs mediante herramientas como llama.cpp u Ollama.

La relevancia actual radica en la combinación de un MoE de ~35B con solo ~3B activos, lo que reduce los requisitos de VRAM y latencia frente a modelos densos equivalentes. La cuantización i1-GGUF de mradermacher ofrece múltiples niveles de compresión (desde IQ1_S hasta Q6_K) con un fichero imatrix que optimiza la calidad por bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer multimodal (vision) con MTP |
| Parametros totales | 35.505.251.456 (~35,5B) |
| Parametros activos | ~3B (A3B, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, y demás variantes de la lista estática |
| Idiomas soportados | inglés (en), chino (zh), multilingüe |
| Licencia | apache-2.0-with-hauhaucs-attribution (otra, con enlace a LICENSE) |
| Formato de pesos | GGUF (cuantización i1-GGUF con imatrix); modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

La arquitectura es MoE (Mixture of Experts) con aproximadamente 35,5B de parámetros totales y ~3B activos por token, lo que reduce el coste computacional por generación. El modelo base está en safetensors BF16 y es multimodal (visión), con soporte para MTP (multi-token prediction) según las etiquetas del repositorio. La model card de esta cuantización no proporciona detalles sobre el número de expertos, la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF, DPO o similares.

La innovación principal de esta publicación es el proceso de cuantización i1-GGUF con fichero imatrix (0,5 GB), que guía la asignación de bits por capa y mejora la calidad de cuantizaciones de baja precisión (IQ). El repositorio advierte que es un modelo de visión y que los ficheros mmproj, si existen, se encuentran en el repositorio estático asociado (`mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF`). La lista completa de cuantizaciones incluye desde IQ1_S (7,9 GB) hasta Q6_K, con notas del autor sobre calidad relativa (por ejemplo, IQ3_S "beats Q3_K*", IQ3_XXS "lower quality").

## Capacidades

- Generación de texto y conversación multi-turno (etiquetas conversational, roleplay, rp).
- Razonamiento y capacidades agénticas (agentic).
- Generación de código (coding).
- Capacidades multimodales de visión (vision).
- Soporte de multi-token prediction (MTP).
- Soporte multilingüe: inglés, chino y otros idiomas (multilingual).
- Compatibilidad con endpoints (endpoints_compatible) y librería transformers.
- Variante "uncensored": sin las restricciones habituales de contenido del modelo original.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Roleplay y ficción interactiva: el modelo está etiquetado específicamente como uncensored y roleplay/rp, por lo que se adecúa a escenarios creativos sin restricciones de contenido. El formato GGUF permite ejecutarlo en local con llama.cpp u Ollama.
- Asistentes personales en local: al ser un MoE con ~3B activos, puede desplegarse en GPUs de consumo con cuantizaciones IQ4_XS o Q4_K_M (19-20 GB), manteniendo conversaciones multi-turno sin depender de la nube.
- Generación de código asistida: las etiquetas coding y agentic sugieren uso en pipelines de desarrollo, aunque no hay datos de benchmarks que lo confirmen. Se integraría mediante herramientas compatibles con GGUF.
- Investigación en seguridad y alineamiento: al ser una variante uncensored, es útil para estudiar comportamientos sin filtros y comparar con el modelo original en experimentos de evaluación de sesgos.
- Despliegue multimodal en edge: la versión i1-GGUF con visión permite procesar imágenes en entornos con recursos limitados usando los ficheros mmproj del repositorio estático.
- Prototipado de agentes autónomos: las etiquetas agentic y MTP permiten explorar flujos de razonamiento multi-paso en entornos de laboratorio con cuantizaciones Q4_0 o IQ4_XS para balancear velocidad y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde ~8 GB (IQ1_S, 7,9 GB) hasta ~20 GB (Q4_0, 20,4 GB) para las cuantizaciones i1-GGUF; las versiones de mayor calidad (Q5/Q6) superan los 20 GB y no aparecen en el listado truncado de la model card.
- GPU recomendadas: para cuantizaciones IQ4_XS o Q4_0 (~19-20 GB), una RTX 4090 (24 GB) o una A100/H100; para IQ2/IQ3 (~10-17 GB), RTX 3090/4080 o similares.
- Consumer GPU: sí, cabe en RTX 4090 con cuantizaciones IQ4_XS/Q4_0; en GPUs de 12-16 GB (RTX 3060 12GB, RTX 4060 Ti 16GB) con IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF), y el modelo base en vLLM/transformers (BF16 safetensors).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored-Genesis (este) | ~35,5B totales, ~3B activos | no disponible | apache-2.0-with-hauhaucs-attribution | GGUF i1 y estático, safetensors BF16 |
| Modelo base LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors | ~35,5B totales, ~3B activos | no disponible | apache-2.0-with-hauhaucs-attribution | safetensors BF16 |
| Alternativas MoE de ~30-40B (p. ej. Mixtral 8x7B) | ~47B totales, ~13B activos | no disponible | Apache 2.0 (Mixtral) | GGUF, safetensors |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored", puede generar contenido inapropiado o no alineado con políticas de seguridad; no recomendado para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados.
- La licencia `apache-2.0-with-hauhaucs-attribution` impone requisitos de atribución; revisar el fichero LICENSE antes de uso comercial.
- Los ficheros mmproj para visión no están en este repositorio sino en el estático; verificar su disponibilidad antes de desplegar multimodalidad.
- Las cuantizaciones IQ1/IQ2 tienen calidad muy reducida (el propio autor las etiqueta como "for the desperate", "mostly desperate", "very low quality").
- El repositorio ocupa 381 GB por la cantidad de cuantizaciones; la descarga selectiva de un solo fichero es necesaria.
- No hay información sobre longitud de contexto, tool calling ni modo thinking, lo que limita la evaluación de su idoneidad para agentes en producción.
- El nombre del modelo hace referencia a "Qwen3.6" y "qwen4" en etiquetas, pero no hay confirmación oficial de que sea un modelo Qwen; tratarlo como una variante comunitaria.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-i1-GGUF
- Modelo base: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

# mradermacher/bonito-gemma-2b-GGUF

## Resumen

bonito-gemma-2b-GGUF es un conjunto de cuantizaciones estáticas en formato GGUF del modelo base Cartinoe5930/bonito-gemma-2b, publicadas por el usuario mradermacher el 18 de diciembre de 2024. No se trata de un modelo entrenado desde cero, sino de una conversión a GGUF de un modelo derivado de la familia Gemma 2 de Google, con 2.506.172.416 parámetros totales (aproximadamente 2,5 mil millones). El objetivo de esta publicación es facilitar la inferencia local del modelo base en hardware de consumo mediante llama.cpp y herramientas compatibles, ofreciendo múltiples niveles de cuantización.

El modelo base bonito-gemma-2b es un ajuste fino de Gemma 2B, una arquitectura transformer decoder-only con atención multi-cabeza estándar. La model card del repositorio no documenta los detalles del ajuste fino original (datos de entrenamiento, método de alineación ni propósito específico del fine-tuning), por lo que buena parte de las características del modelo base no están disponibles en la información proporcionada.

La relevancia de esta ficha radica en que permite evaluar rápidamente si esta cuantización es adecuada para despliegues locales: un modelo de 2,5 mil millones de parámetros cuantizado a 4 bits ocupa alrededor de 1,7 GB, lo que lo hace viable en GPUs de consumo modestas y en CPU. Sin embargo, la ausencia de datos de benchmarks, de licencia explícita y de documentación sobre el fine-tuning limita seriamente su uso en producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma 2B) |
| Parametros totales | 2.506.172.416 (aproximadamente 2,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | En (inglés, según la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 2B, un transformer decoder-only de Google con aproximadamente 2,5 mil millones de parámetros. El modelo base bonito-gemma-2b es un ajuste fino de Cartinoe5930 sobre dicha arquitectura, pero la model card de esta cuantización no documenta el proceso de entrenamiento: no se indica el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se detallan innovaciones técnicas específicas del fine-tuning.

La contribución de mradermacher se limita a la conversión y cuantización estática del modelo a formato GGUF. Según las notas de la model card, las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicación, solo las estáticas. Se ofrecen doce variantes que van desde Q2_K (1,3 GB) hasta f16 (5,1 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

## Capacidades

- Generación de texto en inglés, heredada de la arquitectura Gemma 2B.
- Razonamiento básico y respuesta a instrucciones, presumiblemente tras el ajuste fino del modelo base, aunque no se documenta el alcance.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la model card (etiqueta de idioma "en").
- No se documenta modo de razonamiento (etiquetas think), visión, audio ni otras capacidades especiales.
- Ejecutable en llama.cpp y herramientas compatibles con GGUF, lo que permite inferencia local en CPU y GPU.

## Casos de uso

- Prototipado local en estaciones de trabajo sin GPU dedicada: la cuantización Q4_K_M (1,7 GB) puede ejecutarse en CPU con llama.cpp para probar flujos de generación de texto antes de migrar a modelos mayores.
- Generación de texto de bajo coste en dispositivos de borde: con Q2_K o Q3_K_S (1,3-1,4 GB) el modelo cabe en dispositivos con poca memoria, útil para tareas simples de autocompletado o clasificación de texto en inglés.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes, lo que permite medir el impacto de la cuantización en la perplejidad y la calidad de salida sobre un mismo modelo base.
- Filtrado y resumen de textos en inglés en pipelines por lotes: al ser un modelo pequeño, puede procesar grandes volúmenes de documentos cortos en servidores sin GPU, siempre que la calidad sea suficiente tras una validación previa.
- Base para experimentos de ajuste fino ligero: al disponer del modelo original en transformers (Cartinoe5930/bonito-gemma-2b), se puede partir de él para LoRA o QLoRA y luego cuantizar de nuevo a GGUF.
- Docencia y demostraciones de inferencia local: su tamaño reducido y su formato GGUF facilitan mostrar el funcionamiento de un LLM en un portátil sin infraestructura cloud.
- No se recomienda para atención al cliente en producción ni para generación de código crítica sin una evaluación exhaustiva, dada la falta de benchmarks y de documentación del fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB (Q2_K), 1,7 GB (Q4_K_M), 2,2 GB (Q6_K), 2,8 GB (Q8_0) y 5,1 GB (f16), sin contar el espacio para el contexto y el runtime.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para cuantizaciones de 4 bits (por ejemplo, GTX 1650, RTX 3050, RTX 4060). Para f16 se recomienda una GPU con 6 GB o más (RTX 3060, RTX 4060 Ti).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más para cuantizaciones de 4-5 bits; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama (mediante importación del GGUF), LM Studio, y servidores compatibles con GGUF como llama-cpp-python. No se recomienda vLLM ni TGI para este formato sin conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del tamaño de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| bonito-gemma-2b-GGUF (este) | 2,5 mil millones | No disponible | No disponible | GGUF | Hugging Face |
| Gemma 2B (original de Google) | 2,5 mil millones | 8K (según documentación pública de Gemma) | Términos de uso de Gemma | Safetensors, GGUF (comunidad) | Hugging Face, Kaggle |
| Qwen2.5-1.5B-Instruct | 1,5 mil millones | 32K (según documentación pública) | Apache 2.0 | Safetensors, GGUF | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 mil millones | 8K (según documentación pública) | Apache 2.0 | Safetensors, GGUF | Hugging Face |

La comparación con Gemma 2B original es la más directa, ya que bonito-gemma-2b deriva de ella; sin embargo, no se dispone de datos que permitan afirmar si el fine-tuning mejora o degrada el rendimiento respecto al original. Frente a Qwen2.5-1.5B y SmolLM2-1.7B, este modelo ofrece un tamaño similar pero carece de licencia clara y de benchmarks publicados, lo que lo sitúa en desventaja para uso comercial o para selección basada en evidencia.

## Limitaciones y advertencias

- La licencia no está disponible, lo que impide determinar si se permite uso comercial; debe consultarse la licencia del modelo base Cartinoe5930/bonito-gemma-2b y, en última instancia, los términos de Gemma.
- No hay benchmarks publicados, por lo que no se puede verificar la calidad del fine-tuning ni compararla con el modelo original.
- El modelo está etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación inherente a modelos de 2,5 mil millones de parámetros, agravado por la falta de documentación sobre el proceso de alineación.
- No se documentan sesgos conocidos, pero al derivar de Gemma 2B hereda los sesgos potenciales de los datos de entrenamiento originales, que no se detallan.
- La longitud de contexto no está especificada; asumir la de Gemma 2B sin confirmación puede provocar fallos en prompts largos.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia; la model card recomienda Q4_K_S o Q4_K_M como opciones rápidas y Q6_K por calidad.
- No hay cuantizaciones imatrix o ponderadas disponibles en el momento de la publicación, lo que limita la calidad máxima alcanzable en tamaños pequeños.
- Para producción se recomienda validar el modelo contra un conjunto de evaluación propio antes de desplegarlo, dado el vacío documental.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mradermacher/bonito-gemma-2b-GGUF
- Modelo base: https://huggingface.co/Cartinoe5930/bonito-gemma-2b
- Página de descargas del autor para este modelo: https://hf.tst.eu/model#bonito-gemma-2b-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub de mradermacher: https://github.com/mradermacher

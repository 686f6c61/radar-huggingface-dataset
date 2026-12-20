# mradermacher/Qwen4-35B-A3B-Swift-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Swift-Uncensored-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo JCFrags/Qwen4-35B-A3B-Swift-Uncensored, publicada por el usuario mradermacher. El modelo base es un merge de tipo MoE (Mixture of Experts) derivado de la familia Qwen4, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura "35B-A3B". La variante "Swift-Uncensored" indica un ajuste orientado a eliminar rechazos de contenido, lo que la hace relevante para desarrolladores que necesitan un modelo local sin filtros de seguridad restrictivos.

El repositorio ofrece cuantizaciones estáticas en múltiples niveles de precisión, desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), además de suplementos multimodales mmproj en Q8_0 y f16. Esto permite desplegar el modelo en hardware de consumo con VRAM limitada o en servidores con GPU de mayor capacidad, manteniendo un equilibrio entre calidad y requisitos de memoria. El modelo está licenciado bajo Apache 2.0 y se distribuye con 6.017 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub); 35B-A3B según nomenclatura |
| Parámetros activos | ~3B (según nomenclatura "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas), bf16 en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por inferencia en comparación con un modelo denso del mismo tamaño. La nomenclatura "Qwen4" indica que deriva de la familia Qwen4, aunque no se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La etiqueta "reasoning" sugiere que el modelo está entrenado para tareas de razonamiento, probablemente con etiquetas think, aunque la model card no lo detalla explícitamente.

El modelo base es un merge ("Swift-Uncensored") que combina pesos de modelos Qwen4, probablemente mediante técnicas de model merging. La variante "Uncensored" implica un ajuste para reducir los rechazos de contenido, aunque no se especifica el método exacto (fine-tuning, abliteración, etc.). No se dispone de información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento (etiqueta "reasoning" en los tags del modelo).
- Capacidades multimodales: el repositorio incluye suplementos mmproj (Q8_0 y f16), lo que indica soporte de visión o entrada multimodal.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la etiqueta "reasoning" sugiere cierta capacidad.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo "uncensored": el modelo está ajustado para evitar rechazos de contenido, lo que puede ser útil en aplicaciones donde se requiere respuestas sin filtros de seguridad.

## Casos de uso

- Generación de texto creativo sin restricciones: el ajuste "Uncensored" permite generar contenido que otros modelos rechazarían, útil para escritura de ficción, guiones o narrativa adulta.
- Asistente conversacional local: con cuantizaciones Q4_K_M (36,7 GB) o Q5_K_M (41,6 GB), el modelo puede ejecutarse en estaciones de trabajo con GPU de 48 GB o en configuraciones multi-GPU, ofreciendo conversaciones multi-turno en inglés.
- Procesamiento multimodal: los suplementos mmproj permiten integrar entrada de imágenes, útil para tareas de descripción de imágenes o análisis visual en entornos locales.
- Razonamiento técnico: la etiqueta "reasoning" y la arquitectura MoE lo hacen adecuado para tareas de resolución de problemas y análisis, aunque sin benchmarks publicados no se puede cuantificar su rendimiento.
- Investigación en seguridad de IA: al ser un modelo "uncensored", puede utilizarse para estudiar comportamientos de modelos sin filtros y comparar con versiones alineadas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (25,7 GB) y Q3_K_S (27,9 GB) permiten ejecutar el modelo en GPUs de 24-32 GB, aunque con pérdida de calidad.
- Fine-tuning y experimentación: el formato GGUF y la licencia Apache 2.0 facilitan su uso como base para experimentos de cuantización o ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Q2_K requiere ~25,7 GB; Q4_K_M ~36,7 GB; Q8_0 ~60,4 GB. Añadir ~0,7-1,0 GB para el suplemento multimodal mmproj si se usa.
- GPU recomendadas: para Q4_K_M, una GPU con 48 GB (A6000, A100 40GB no suficiente, L40S) o dos GPUs de 24 GB (RTX 4090 en configuración multi-GPU). Para Q8_0, se necesita una GPU de 80 GB (A100 80GB, H100) o varias.
- ¿Cabe en consumer GPU? Sí, en cuantizaciones bajas (Q2_K, Q3_K_S) cabe en una RTX 4090 (24 GB) con offloading parcial a CPU, aunque el rendimiento será limitado. Para Q4_K_M se requiere al menos 48 GB de VRAM, lo que excluye GPUs de consumo individuales.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), text-generation-webui. El formato GGUF es compatible con la mayoría de runners locales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Swift-Uncensored-GGUF | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en HF |
| Qwen2.5-32B-Instruct | 32B densos | 128K | Apache 2.0 | GGUF, safetensors |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | GGUF, safetensors |
| DeepSeek-V2-Lite | 15,7B totales / 2,4B activos | 32K | MIT | GGUF, safetensors |

La comparativa se basa en modelos de arquitectura MoE o tamaño similar. Qwen4-35B-A3B-Swift-Uncensored destaca por su ajuste "uncensored" y su soporte multimodal (mmproj), pero carece de datos públicos de contexto y benchmarks, lo que limita la comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible, pero al ser un modelo "uncensored" puede generar contenido sesgado o inapropiado sin filtros.
- Riesgo de alucinación: no cuantificado; los modelos MoE de este tamaño suelen presentar alucinaciones en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: solo inglés según la model card; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el ajuste "uncensored" puede implicar riesgos legales o éticos en producción.
- Caveats para producción: la falta de benchmarks y de especificaciones de contexto dificulta la evaluación de su idoneidad. El tamaño del repositorio (413 GB) y las cuantizaciones de gran tamaño requieren hardware significativo. La naturaleza "uncensored" puede violar políticas de contenido en plataformas comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Swift-Uncensored-GGUF
- Modelo base: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Swift-Uncensored
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Swift-Uncensored-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-Swift-Uncensored-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/

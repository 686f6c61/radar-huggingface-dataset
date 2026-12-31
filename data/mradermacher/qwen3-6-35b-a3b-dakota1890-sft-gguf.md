# mradermacher/Qwen3.6-35B-A3B-Dakota1890-SFT-GGUF

## Resumen

Qwen3.6-35B-A3B-Dakota1890-SFT-GGUF es la recopilación de cuantizaciones GGUF estáticas que mradermacher publica del modelo HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-SFT. Se trata de un modelo derivado de una arquitectura Qwen3.5 MoE identificada con el tag qwen3_5_moe, con 34.660.610.688 parámetros totales (unos 34,7 mil millones), adaptado mediante fine-tuning supervisado (SFT) a la lengua dakota (código dak) y al inglés.

El objetivo del modelo es cubrir tareas de lingüística histórica y lenguas indígenas con pocos recursos, incorporando etiquetas relacionadas con tool-use, MCP y verifiers. El dataset declarado por el autor es HarleyCooper/riggs1890-lexicon-graph, un grafo léxico vinculado al diccionario Riggs de 1890. El autor de las cuantizaciones concentra el valor práctico de este repositorio en ofrecer versiones GGUF listas para ejecutar en entornos locales (llama.cpp, Ollama) con distintos niveles de calidad y tamaño.

La relevancia actual es doble: por un lado, demuestra el uso de modelos MoE de tamaño medio para lenguas de bajos recursos; por otro, facilita el despliegue de un modelo de ~35B con cuantizaciones que van de 13,1 GB (Q2_K) a 37,0 GB (Q8_0), además de suplementos multimodales mmproj.

Datos clave: arquitectura MoE Qwen3.5 con vocabulario/idiomas dak y en, licencia Apache 2.0, formato GGUF en 11 cuantizaciones más dos mmproj.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (tag qwen3_5_moe); resto de detalles no disponible |
| Parámetros totales | 34.660.610.688 (~34,7 B) |
| Parámetros activos | No disponible (el nombre indica A3B, ~3 B activos como orientación) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, más mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | dak (dakota), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base original |
| Tamaño del repositorio | 238,9 GB (incluye todas las cuantizaciones) |
| Librería | transformers |
| Pipeline | No disponible |
| Autor de las cuantizaciones | mradermacher |
| Modelo base | HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-SFT |

## Arquitectura y entrenamiento

La arquitectura corresponde a un modelo Mixture-of-Experts de la familia Qwen3.5, según el tag qwen3_5_moe. Los 34,7 mil millones de parámetros totales y la nomenclatura "35B-A3B" sugieren una configuración MoE con aproximadamente 3 mil millones de parámetros activos por token, típica de modelos Qwen3 de este tamaño, aunque el número exacto de expertos y de parámetros activos no está publicado en la información disponible. Se distribuye material multimodal (ficheros mmproj-Q8_0 y mmproj-f16), lo que indica soporte para entradas de imagen en el modelo base.

El entrenamiento ha consistido en un fine-tuning supervisado (SFT) del modelo Qwen3.6-35B-A3B sobre el dataset HarleyCooper/riggs1890-lexicon-graph, orientado a la lengua dakota y a lingüística histórica. El autor señala etiquetas relacionadas con verifiers, MCP y tool-use, por lo que es probable que el ajuste haya incluido datos o plantillas para uso de herramientas, aunque no se detalla la composición del dataset ni el número de tokens. No consta información sobre fases de RLHF, DPO u otras alineaciones posteriores en la información proporcionada.

## Capacidades

- Generación de texto y conversación en dakota (dak) e inglés (en), con etiqueta conversational.
- Capacidades de razonamiento y respuesta conversacional heredadas de la familia Qwen3.6 (detalles específicos no disponibles).
- Uso de herramientas (tool-use) según las etiquetas declaradas (verifiers, mcp, tool-use).
- Integración con MCP (Model Context Protocol) y verificación de resultados, según tags.
- Soporte multimodal en el modelo base, evidenciado por los ficheros mmproj-Q8_0 y mmproj-f16.
- Tareas de lingüística histórica y de lenguas con pocos recursos derivadas del fine-tuning con el grafo léxico Riggs 1890.
- Capacidad multilingüe limitada a dak y en según los metadatos del Hub.

## Casos de uso

- **Traducción y asistencia en dakota**: el modelo puede generar y traducir texto entre inglés y dakota gracias al ajuste sobre el grafo léxico Riggs 1890; es adecuado para proyectos de documentación lingüística y aplicaciones de aprendizaje de la lengua.
- **Consulta léxica asistida**: integrado en un chat o API, puede responder preguntas sobre entradas del diccionario dakota, ofreciendo explicaciones bilingües en inglés.
- **Chatbot de apoyo cultural/lingüístico**: conversaciones multi-turno con hablantes o estudiantes, aprovechando la etiqueta conversational y los dos idiomas soportados.
- **Pipelines de tool-use con MCP**: al estar etiquetado con mcp y verifiers, puede usarse como backend de agentes que invocan herramientas para búsquedas léxicas o consultas de datos.
- **Investigación en lingüística histórica**: como modelo experimental para analizar corpus de dakota del siglo XIX y evaluar alineamientos entre grafías históricas y modernas.
- **Ejecución local en portátiles o estaciones**: mediante las cuantizaciones GGUF (Q2_K a Q4_K_M, entre 13 y 21 GB), se puede desplegar con llama.cpp u Ollama en equipos con GPU consumer de gama alta o con CPU y mucha RAM.
- **Evaluación de modelos MoE en lenguas de bajos recursos**: sirve como referencia para comparar el impacto del SFT en tareas de traducción y generación en lenguas indígenas.
- **Prototipado de asistentes multimodales**: gracias a los ficheros mmproj, se puede probar el modelo con entradas de imagen en configuraciones GGUF compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada (solo pesos)**: según la cuantización, aproximadamente 13,1 GB (Q2_K), 16,9 GB (Q3_K_M), 20,0 GB (Q4_K_S), 21,3 GB (Q4_K_M), 24,8 GB (Q5_K_M), 28,6 GB (Q6_K) y 37,0 GB (Q8_0). A estos números hay que sumar la memoria del contexto (KV cache) y, si se usa multimodal, el mmproj de 0,7 o 1,0 GB.
- **GPU recomendadas**: para Q4_K_M o superiores, tarjetas con 24 GB o más (RTX 3090/4090, A5000, L40, A100 40/80 GB, H100) permiten cargar la cuantización completa con contexto moderado. Para Q2_K o Q3_K_S puede emplearse una tarjeta de 16 GB (por ejemplo, RTX 4060 Ti 16 GB, RTX A4000) con contexto ajustado. Para Q8_0 hacen falta 40 GB o más, lo que apunta a A100 40/80 GB o H100.
- **Cabe en GPU consumer**: sí, al menos en tarjetas de 16-24 GB con cuantizaciones Q2_K a Q4_K_M, reduciendo la longitud de contexto. Con 24 GB, Q4_K_M es una opción razonable.
- **CPU y RAM**: en ejecución puramente CPU con llama.cpp, se recomienda un mínimo de 24-32 GB de RAM para Q4_K_S/Q4_K_M y de 48 GB o más para Q8_0, además de CPU con AVX2 o superior.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF. Para el modelo en safetensors original se puede usar vLLM o TGI si la arquitectura está soportada, aunque no se confirma en la información disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Dakota1890-SFT-GGUF | ~34,7 B totales (MoE) | No disponible | dak, en | Apache 2.0 | GGUF |
| HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-SFT (base) | ~34,7 B | No disponible | dak, en | Apache 2.0 | safetensors |
| Modelo Qwen3.6-35B-A3B sin ajuste (referencia de familia) | ~34,7 B (MoE) | No disponible | multilingüe | Apache 2.0 (según familia Qwen3) | safetensors, GGUF |

No se dispone de otros modelos especializados en dakota con datos publicados para comparar métricas concretas; no disponible.

## Limitaciones y advertencias

- Modelo especializado en dakota e inglés: el rendimiento en otros idiomas (incluido el castellano) no está garantizado ni documentado.
- Al ser un fine-tuning sobre un dataset léxico muy específico (riggs1890-lexicon-graph), puede mostrar sesgos hacia el vocabulario y las grafías de esa fuente, con riesgo de respuestas poco naturales o alucinadas fuera de ese dominio.
- Riesgo de alucinación en traducciones y en explicaciones gramaticales, especialmente en una lengua de bajos recursos con menos datos de entrenamiento.
- No se publican benchmarks ni evaluación de calidad; la utilidad real del ajuste debe verificarse empíricamente.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; para producción conviene Q4_K_M o superior.
- El repositorio pesa 238,9 GB por incluir todas las cuantizaciones: planificar el espacio en disco antes de descargar.
- Las cuantizaciones ponderadas/imatrix no están disponibles en el momento de la publicación según mradermacher; solo hay cuantizaciones estáticas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base y del dataset Riggs 1890 antes de un despliegue comercial.
- El contexto máximo no está documentado en la información disponible; hay que validarlo empíricamente en el runner elegido.

## Enlaces

- [Repositorio GGUF en Hugging Face](https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-Dakota1890-SFT-GGUF)
- [Modelo base (safetensors)](https://huggingface.co/HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-SFT)
- [Dataset HarleyCooper/riggs1890-lexicon-graph](https://huggingface.co/datasets/HarleyCooper/riggs1890-lexicon-graph)
- [Página de descarga de cuantizaciones de mradermacher](https://hf.tst.eu/model#Qwen3.6-35B-A3B-Dakota1890-SFT-GGUF)
- [Peticiones de modelos de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [README de referencia de TheBloke sobre ficheros GGUF](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Notas de Artefact2 sobre cuantización](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)

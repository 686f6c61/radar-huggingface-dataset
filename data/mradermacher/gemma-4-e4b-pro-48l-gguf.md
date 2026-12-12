# mradermacher/gemma-4-E4B-pro-48L-GGUF

## Resumen

gemma-4-E4B-pro-48L-GGUF es la versión cuantizada en formato GGUF del modelo Firworks/gemma-4-E4B-pro-48L, publicada por el usuario mradermacher. Se trata de una derivación de la familia Gemma 4 de Google, concretamente una variante "pro-tune" de 48 capas que incorpora innovaciones arquitectónicas etiquetadas por el autor como block-expansion, zero-kv-overhead y loop-regularized. El modelo cuenta con 8.422.801.456 parámetros totales según los pesos en safetensors del modelo base.

La relevancia de esta ficha reside en que ofrece un conjunto de cuantizaciones estáticas listas para usar en llama.cpp y entornos compatibles con GGUF, lo que permite ejecutar un modelo de aproximadamente 8.400 millones de parámetros en hardware de consumo. El modelo está orientado a razonamiento y dispone de modo "thinking" según las etiquetas de la model card, y soporta entrada multimodal a través de los ficheros mmproj incluidos.

El repositorio tiene un tamaño de 85,9 GB e incluye cuantizaciones desde Q2_K (5,0 GB) hasta f16 (17,0 GB), además de dos variantes del proyector multimodal (mmproj-Q8_0 y mmproj-f16). La licencia es la Gemma License de Google, y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4, con block-expansion y loop-regularized (según etiquetas del autor); detalles exactos no disponibles |
| Parámetros totales | 8.422.801.456 |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma License) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es Firworks/gemma-4-E4B-pro-48L, una variante de Gemma 4 con 48 capas y ajuste "pro-tune". Las etiquetas de la model card mencionan block-expansion, zero-kv-overhead y loop-regularized, lo que sugiere modificaciones sobre la arquitectura transformer estándar de Gemma orientadas a reducir el coste de la caché KV y a regularizar el entrenamiento mediante bucles. No se dispone de detalles técnicos publicados sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

El proceso de cuantización lo realiza mradermacher de forma estática (quantize_version 2, output_tensor_quantised 1, convert_type hf). La model card indica que las cuantizaciones ponderadas o con imatrix no están disponibles por el momento, y que el autor no las ha planificado salvo petición en la discusión comunitaria. Se incluyen ficheros mmproj para el procesamiento multimodal, lo que confirma que el modelo base incorpora capacidad de visión.

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" declarado en las etiquetas (etiquetas think).
- Procesamiento multimodal de imágenes mediante los ficheros mmproj-Q8_0 y mmproj-f16.
- Conversación multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Razonamiento multi-paso orientado a tareas de reasoning.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente conversacional en inglés: el modelo puede gestionar diálogos multi-turno gracias a su naturaleza conversational, adecuado para prototipos de atención al cliente en entornos de habla inglesa.
- Razonamiento con modo thinking: útil para tareas que requieren cadenas de razonamiento explícitas, como resolución de problemas matemáticos o análisis de casos, aprovechando la etiqueta reasoning del modelo.
- Procesamiento de documentos con imágenes: mediante los ficheros mmproj, se pueden enviar capturas, diagramas o formularios escaneados junto a texto para extracción de información.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (6,1 GB) y Q5_K_M (6,6 GB) permiten ejecutar el modelo en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp u Ollama.
- Experimentación e investigación: al ser una variante pro-tune con modificaciones arquitectónicas (block-expansion, loop-regularized), sirve para estudiar el impacto de estas técnicas frente a Gemma 4 estándar.
- Integración en pipelines de inferencia compatibles con GGUF: la etiqueta endpoints_compatible facilita su uso en servidores de inferencia que aceptan este formato, como llama.cpp server o plataformas que exponen API compatible con OpenAI.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización, lo que permite medir el compromiso entre tamaño, velocidad y calidad en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB (Q2_K), 6,1 GB (Q4_K_M), 7,1 GB (Q6_K), 9,1 GB (Q8_0) y 17,0 GB (f16), sin contar el espacio adicional para la caché KV y el proyector multimodal (0,7-1,1 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para cuantizaciones altas; A100 o H100 para f16 y despliegues concurrentes.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q8_0 en tarjetas con 8-12 GB de VRAM; f16 requiere 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints compatibles según la etiqueta endpoints_compatible. No se indica soporte nativo en vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B-pro-48L-GGUF | 8.422.801.456 | no disponible | gemma | GGUF | Variante pro-tune de 48 capas con block-expansion y loop-regularized |
| Gemma 4 E4B (base estándar) | no disponible | no disponible | gemma | safetensors/GGUF | Referencia de la familia sin el ajuste pro-tune |
| Qwen3-30B-A3B-abliterated-GGUF | 30B (3B activos, MoE) | no disponible | no disponible | GGUF | Alternativa MoE cuantizada por el mismo autor, mayor tamaño |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su uso en castellano u otros idiomas puede degradar la calidad.
- No se han publicado benchmarks, por lo que el rendimiento real frente a Gemma 4 estándar es desconocido.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; la model card recomienda Q4_K_S y Q4_K_M como opciones rápidas y Q6_K/Q8_0 para mayor fidelidad.
- No hay cuantizaciones ponderadas ni imatrix disponibles, lo que limita la optimización de calidad por tamaño.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Google antes de desplegar en producción.
- El modelo se publicó el 12 de diciembre de 2026 y no registra descargas ni likes, por lo que carece de validación comunitaria.
- El repositorio ocupa 85,9 GB, lo que exige espacio de almacenamiento considerable si se descargan todas las cuantizaciones.
- No se dispone de información sobre sesgos conocidos ni sobre el proceso de alineación del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-E4B-pro-48L-GGUF
- Modelo base: https://huggingface.co/Firworks/gemma-4-E4B-pro-48L
- Página de descargas del autor: https://hf.tst.eu/model#gemma-4-E4B-pro-48L-GGUF
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher

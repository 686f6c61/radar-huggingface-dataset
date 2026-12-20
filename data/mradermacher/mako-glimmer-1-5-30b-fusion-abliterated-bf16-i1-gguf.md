# mradermacher/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-i1-GGUF

## Resumen

Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-i1-GGUF es una recopilación de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16. El repositorio no contiene un modelo entrenado desde cero, sino conversiones cuantizadas (con método imatrix/weighted) de un modelo de aproximadamente 27.850 millones de parámetros, orientado a uso conversacional.

La relevancia de esta publicación radica en que facilita la ejecución local del modelo mediante llama.cpp y derivados (Ollama, LM Studio, etc.), ofreciendo múltiples niveles de compresión que van desde Q2_K hasta Q6_K, además de variantes IQ (IQ1_M, IQ2_XXS, IQ3_S, IQ4_XS, etc.). El tamaño del repositorio (209,7 GB) refleja la acumulación de todos los ficheros cuantizados.

No se dispone de información sobre la arquitectura interna, el proceso de entrenamiento, la licencia ni los idiomas soportados más allá de los metadatos del Hub y la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_M, IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con imatrix/weighted) |

## Arquitectura y entrenamiento

No se ha proporcionado información sobre la arquitectura del modelo base (transformer, MoE, híbrido, etc.), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card únicamente indica que se trata de cuantizaciones ponderadas con imatrix del modelo SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16, con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`.

El sufijo "Abliterated" en el nombre del modelo base sugiere que se ha aplicado una técnica de ablación de pesos (abliteration) para reducir rechazos o restricciones de contenido, pero no se dispone de documentación técnica que confirme el procedimiento exacto ni su alcance.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Ejecución local mediante el formato GGUF y el ecosistema llama.cpp.
- Capacidades específicas de razonamiento, código, matemáticas, visión, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Ejecución local en estaciones de trabajo: el modelo puede desplegarse con llama.cpp u Ollama en equipos con GPU consumer o CPU, eligiendo la cuantización Q4_K_M o Q5_K_M para equilibrar calidad y consumo de memoria.
- Prototipado de asistentes conversacionales: al estar etiquetado como `conversational` y ser compatible con endpoints, puede integrarse en entornos de desarrollo para probar diálogos multi-turno antes de pasar a producción.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de veinte variantes (desde Q2_K hasta Q6_K e IQ), lo que permite medir empíricamente la degradación de calidad frente al modelo BF16 original.
- Despliegue en entornos con memoria limitada: las variantes IQ1_M, IQ2_XXS o Q2_K permiten cargar un modelo de ~27,8B parámetros en GPUs con poca VRAM, a costa de una pérdida notable de precisión.
- Investigación sobre ablación de pesos: al derivar de un modelo "Abliterated", puede servir para estudiar el efecto de la ablación en el comportamiento del modelo frente a su versión original.
- Integración en pipelines de inferencia compatibles con GGUF: herramientas como llama-server, text-generation-webui o LM Studio pueden consumir directamente los ficheros del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según el tamaño del modelo de ~27,8B parámetros y la cuantización):
  - Q2_K / IQ2_XXS: en torno a 10-12 GB.
  - Q3_K_M / IQ3_S: en torno a 13-15 GB.
  - Q4_K_M / IQ4_XS: en torno a 16-18 GB.
  - Q5_K_M: en torno a 19-21 GB.
  - Q6_K: en torno a 22-24 GB.
  - BF16 original: en torno a 56 GB.
- GPU recomendadas: A100 40/80 GB, H100 para el modelo BF16; RTX 4090 (24 GB) para cuantizaciones Q5_K_M o Q6_K; RTX 3090/4080 (16-24 GB) para Q4_K_M o inferiores.
- Cabe en GPU consumer: sí, en RTX 3090, 4080, 4090 y similares con cuantizaciones Q4_K_M o inferiores; las variantes IQ2/IQ3 pueden caber en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, llama-server y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-i1-GGUF | ~27,8B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16 | ~27,8B | no disponible | no disponible | safetensors (BF16) | Hugging Face (SharkQuant) |
| Alternativas de ~27-32B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- La licencia no está especificada en los metadatos ni en la model card; no puede asumirse uso comercial sin verificar la licencia del modelo base SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16.
- El sufijo "Abliterated" indica que el modelo base ha sido modificado para reducir rechazos; esto puede implicar una menor adherencia a políticas de seguridad y un mayor riesgo de generar contenido inapropiado.
- Las cuantizaciones de baja precisión (Q2_K, IQ1_M, IQ2_XXS) introducen degradación de calidad frente al BF16 original; no se han publicado evaluaciones cuantitativas de dicha degradación.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto efectiva ni riesgo de alucinación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del funcionamiento de las cuantizaciones.
- El tamaño del repositorio (209,7 GB) implica que descargar todas las variantes requiere un espacio de almacenamiento considerable; conviene seleccionar únicamente la cuantización deseada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-i1-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16

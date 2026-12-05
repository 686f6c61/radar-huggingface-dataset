# CanadaApollo6/Qwen3.8-Flash-Next-M3TiS-v2

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje causal con codificador de visión, publicado por el equipo Qwen (Alibaba) como una vista previa experimental de la arquitectura que sustentará la próxima generación Qwen4. Emplea una arquitectura híbrida que combina Gated DeltaNet (atención lineal) con Qwen Sparse Attention (QSA), un esquema de atención dispersa a nivel de micro-bloque, además de innovaciones como Gated Residual y embeddings de n-gram. El modelo totaliza 125B parámetros con solo 6B activados por token (más 51B en embeddings de n-gram y 4B en MTP), lo que lo sitúa en la categoría de MoE disperso de gran escala.

La ficha que nos ocupa, CanadaApollo6/Qwen3.8-Flash-Next-M3TiS-v2, es un espejo sin modificaciones de turboderp/Qwen3.8-Flash-Next-exl3 (revisión `2.68bpw_h6_ng8`), una cuantización EXL3 de 2,68 bits por peso. El repositorio pesa 98,4 GB y el recuento real de parámetros en safetensors es de 23.185.448.448, coherente con el proceso de cuantización. La relevancia de esta ficha es doble: por un lado documenta una arquitectura fronteriza en eficiencia de contexto largo y cargas agénticas; por otro, ilustra el ecosistema de cuantizaciones comunitarias que permiten ejecutar modelos de 125B en hardware más modesto.

El contexto nativo es de 262.144 tokens, extensible hasta 1.000.000, y el pipeline declarado es image-text-to-text, lo que confirma capacidades multimodales. La licencia es la Qwen Community License 1.0, con restricciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention (QSA) + MoE, con Gated Residual, embeddings de n-gram y MTP |
| Parametros totales | 125B (6B activados) + 51B en embeddings de n-gram + 4B en MTP; el checkpoint cuantizado reporta 23.185.448.448 en safetensors |
| Parametros activos | 6B por token (10 expertos enrutados + 1 compartido de 512 totales) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | EXL3 a 2,68 bits por peso (revisión `2.68bpw_h6_ng8`); el modelo original admite otras cuantizaciones, no detalladas aquí |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | safetensors (EXL3); compatible con Transformers, vLLM, SGLang y TokenSpeed según la model card original |

## Arquitectura y entrenamiento

La arquitectura se organiza en 48 capas con un layout oculto de 12 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). Gated DeltaNet emplea 48 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 24 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 compartida, con un presupuesto de 512 bloques o 2.048 tokens. La dimensión oculta es 2560, el embedding de tokens 248.320 (con padding) y el embedding de n-gram 20.000.000 (bigramas y trigramas en la capa 2). El MoE cuenta con 512 expertos, 10 enrutados más 1 compartido activados, y dimensión intermedia de experto 640. Gated Residual tiene 4 ramas y rango de cuello de botella 320. El MTP consta de 1 capa entrenada con múltiples pasos.

El entrenamiento combina pre-entrenamiento y post-entrenamiento. La receta aplica Muon y AdamW a categorías de pesos específicas, elimina los warmups tradicionales de tamaño de batch comenzando directamente en el tamaño objetivo y utiliza leyes de escalado reajustadas para soportar tasas de aprendizaje mayores con convergencia estable. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ni confirma explícitamente RLHF o DPO, aunque el término "post-trained model" sugiere fases de alineación. Las innovaciones destacadas son la atención dispersa a nivel de micro-bloque (QSA), que reduce la latencia en contexto largo, el Gated Residual con compuertas de lectura y escritura dependientes de datos, y los embeddings de n-gram como eje de escalado de parámetros más apto para offloading que el MoE.

## Capacidades

- Generación de texto y razonamiento multi-paso en contextos largos, con ventana nativa de 262.144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de visión integrado.
- Razonamiento matemático y generación de código, presumiblemente reforzado en la fase de post-entrenamiento (no se detallan benchmarks específicos).
- Soporte de tool calling y function calling, orientado a cargas agénticas según la model card.
- Capacidades multimodales de entrada (imagen + texto) para tareas de descripción, extracción y respuesta sobre documentos visuales.
- Decodificación especulativa mediante la capa MTP (multi-token prediction).
- Compatibilidad con vLLM, SGLang, TokenSpeed y Transformers para despliegue.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar, manteniendo coherencia a lo largo de sesiones largas.
- Análisis de documentos extensos con imágenes: al combinar entrada image-text-to-text y contexto largo, resulta adecuado para procesar informes, contratos o expedientes con gráficos y tablas, extrayendo información estructurada en una sola pasada.
- Agentes autónomos con tool calling: la atención dispersa QSA reduce la latencia en cargas agénticas de muchos pasos, y el soporte de function calling permite orquestar APIs, navegación y ejecución de código en pipelines multi-paso.
- Generación de código en producción: integrable en CI/CD mediante vLLM o SGLang para revisión de parches, generación de tests y documentación técnica, aprovechando el modo de razonamiento y el contexto largo para analizar repositorios completos.
- Investigación sobre arquitecturas eficientes: al ser una vista previa de la arquitectura Qwen4, sirve como banco de pruebas para estudiar el comportamiento de Gated DeltaNet, QSA y embeddings de n-gram en tareas de contexto largo.
- Asistencia sobre bases de conocimiento internas: con contexto de hasta 1M tokens (extensible), puede ingerir manuales técnicos completos y responder preguntas con citas, reduciendo la necesidad de RAG fragmentado.
- Despliegue en hardware con memoria limitada: la cuantización EXL3 a 2,68 bits permite ejecutar un modelo de 125B en GPUs de gama alta para consumidores, habilitando prototipado local de aplicaciones multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original incluye una tabla de resultados con estilos CSS, pero los valores numéricos no están presentes en la información proporcionada, por lo que no se reproducen para no inventar datos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint EXL3 de 2,68 bpw pesa 98,4 GB, por lo que requiere al menos ~100 GB de VRAM para cargar los pesos completos en una sola GPU; con offloading a CPU/RAM es posible reducir el requisito de VRAM a costa de latencia.
- GPU recomendadas: H100 80GB en configuración multi-GPU (2×H100), A100 80GB en multi-GPU, o GPUs con 96 GB o más (RTX 6000 Ada, H200) para una sola tarjeta.
- ¿Cabe en consumer GPU? No en una sola unidad de 24 GB o 48 GB sin offloading agresivo; la cuantización EXL3 está pensada para GPUs de 48-96 GB o configuraciones multi-GPU. En RTX 4090 (24 GB) requeriría offloading parcial y pérdida de throughput.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed según la model card; EXL3 requiere el runtime específico de ExLlamaV3/turboderp para aprovechar la cuantización.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La arquitectura QSA y la decodificación MTP están diseñadas para reducir latencia en contexto largo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next (este) | 125B totales, 6B activos + 51B n-gram + 4B MTP | 262.144 nativo, hasta 1M | Qwen Community License 1.0 | Pesos abiertos (EXL3 mirror) |
| Qwen3.8-Flash (versión oficial) | no disponible | 1M por defecto | Qwen Community License 1.0 | API gestionada en Qwen Cloud |
| turboderp/Qwen3.8-Flash-Next-exl3 (original) | idénticos | idénticos | Qwen Community License 1.0 | Pesos abiertos EXL3 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento de modelos comparables, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un espejo no oficial: CanadaApollo6 no es el autor original; el crédito corresponde a turboderp y al equipo Qwen. La integridad del espejo debe verificarse antes de usarlo en producción.
- Cuantización EXL3 a 2,68 bits: la pérdida de precisión frente al modelo original puede afectar a tareas sensibles a la fidelidad numérica o de razonamiento fino.
- Licencia Qwen Community License 1.0: contiene restricciones para uso comercial y para ciertos despliegues; es imprescindible revisar el texto completo antes de integrarlo en productos.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad en la información disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en contexto largo.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe sin evaluación previa.
- Modelo experimental: la model card lo describe como vista previa de la arquitectura Qwen4, por lo que su estabilidad y soporte a largo plazo no están garantizados.
- Requisitos de memoria elevados: 98,4 GB de pesos EXL3 limitan el despliegue a hardware de gama alta o configuraciones con offloading.
- Sin datos de benchmarks verificables en esta ficha: no se puede comparar su rendimiento con alternativas sin consultar el informe técnico original.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/CanadaApollo6/Qwen3.8-Flash-Next-M3TiS-v2
- Repositorio original EXL3: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Blog oficial: https://qwen.ai/blog?id=qwen3.8-flash-next
- Informe técnico: https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/main/tech_report.pdf
- Repositorio GitHub: https://github.com/QwenLM/Qwen3.8-Flash-Next
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen3.8-Flash: https://www.qwencloud.com/models/qwen3.8-flash

# mradermacher/JonathanColetti-Qwen3.8-27B-Uncensored-i1-GGUF

## Resumen

JonathanColetti-Qwen3.8-27B-Uncensored-i1-GGUF es una cuantización GGUF con calibración imatrix del modelo JonathanColetti-Qwen3.8-27B-Uncensored, un derivado de la familia Qwen3.8 de 27.320 millones de parámetros (27,32 B) que ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo y censura del modelo original. El autor de la cuantización es mradermacher, un publicador habitual de cuantizaciones GGUF en Hugging Face, mientras que el modelo base lo firma el usuario jaromer. La ficha que nos ocupa es, por tanto, un artefacto de inferencia local, no un modelo entrenado desde cero.

El modelo base incorpora etiquetas que indican capacidades multimodales (vision) y un mecanismo MTP (multi-token prediction), además de la arquitectura transformer propia de la familia Qwen3.8. El repositorio ofrece un abanico muy amplio de cuantizaciones, desde IQ1_S de 8,3 GB hasta Q6_K y superiores, lo que permite desplegarlo desde equipos con 12 GB de VRAM hasta estaciones de trabajo con GPUs profesionales. El interés actual radica en la posibilidad de ejecutar un modelo de 27 B con capacidades de visión y contexto conversacional en hardware de consumo, a costa de renunciar a los filtros de seguridad del modelo original.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque la naturaleza "uncensored/abliterated" introduce riesgos de contenido que el integrador debe mitigar por su cuenta. El repositorio acumula 28.162 descargas y un tamaño total de 311,6 GB, coherente con la gran cantidad de variantes publicadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8), con MTP (multi-token prediction) y soporte de visión según etiquetas del modelo base |
| Parametros totales | 27.320.697.856 (27,32 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_S, IQ3_XS, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, entre otras; también existe repositorio de cuantizaciones estáticas |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas del modelo base: se trata de un transformer de la familia Qwen3.8 con 27,32 B de parámetros, con soporte declarado de visión y un componente MTP (multi-token prediction). No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto nativa. Tampoco se documentan los datos de entrenamiento: número de tokens, composición del corpus, fases de RLHF/DPO o procesos de alineación. La única transformación documentada es el proceso de abliteration aplicado por el autor del modelo base para eliminar las respuestas de rechazo, y la posterior cuantización con imatrix realizada por mradermacher.

La cuantización i1 utiliza una matriz de importancia (imatrix) generada a partir de un corpus de calibración, lo que mejora la preservación de pesos relevantes en comparaciones de baja precisión frente a las cuantizaciones estáticas. El repositorio incluye el propio fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias variantes. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá del MTP implícito en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational" del repositorio.
- Procesamiento de imágenes: el modelo base está etiquetado como "vision"; los ficheros mmproj, si existen, se alojan en el repositorio estático de cuantizaciones.
- Razonamiento y generación de código: capacidades heredadas de la familia Qwen3.8, aunque no se documentan explícitamente en la información disponible.
- Multilingüismo limitado a inglés y chino (en, zh).
- Comportamiento "uncensored/abliterated": ausencia de rechazos ante peticiones que el modelo original bloquearía.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo varía el comportamiento de un LLM al eliminar los mecanismos de rechazo, comparando respuestas con el modelo base original. Es adecuado porque el proceso de abliteration está documentado en el modelo base y la licencia Apache 2.0 facilita el análisis.
- Despliegue local en estaciones de trabajo con GPU de consumo: con cuantizaciones Q4_K_M (16,9 GB) o IQ4_XS (15,4 GB) cabe en GPUs de 24 GB como la RTX 4090, permitiendo conversaciones privadas sin enviar datos a la nube.
- Procesamiento de documentos con imágenes: gracias al soporte de visión declarado, puede emplearse para extraer información de capturas, diagramas o formularios escaneados, siempre que se cargue el fichero mmproj correspondiente del repositorio estático.
- Generación creativa sin restricciones temáticas: escritura de ficción, guiones o contenido editorial donde los filtros del modelo original resultan demasiado restrictivos; requiere revisión humana posterior por el riesgo de contenido inapropiado.
- Asistente conversacional en inglés o chino: para aplicaciones de atención al cliente o tutoría en esos dos idiomas, aprovechando el formato GGUF para servidores con llama.cpp u Ollama.
- Prototipado rápido de pipelines de IA generativa: la variedad de cuantizaciones (desde 8,3 GB hasta más de 20 GB) permite ajustar el modelo al presupuesto de memoria disponible en cada fase del desarrollo.
- Experimentación con MTP y decodificación multi-token: útil para investigadores que quieran medir el impacto del multi-token prediction en latencia y calidad con pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ1_S ~8,3 GB; IQ2_M ~11,0 GB; IQ3_M ~12,9 GB; IQ4_XS ~15,4 GB; Q4_K_M ~16,9 GB; Q5_K_M ~19,6 GB (estimado por tamaño de fichero); Q6_K y superiores por encima de 20 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M e IQ4_XS con margen para contexto; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para cuantizaciones altas y contextos largos; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) para IQ2/IQ3 con contexto reducido.
- Cabe en GPU de consumo: sí, al menos hasta Q4_K_M en GPUs de 24 GB; las variantes IQ1/IQ2 caben en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para visión es necesario cargar el fichero mmproj del repositorio estático. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda el modelo base en safetensors para esos motores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| JonathanColetti-Qwen3.8-27B-Uncensored-i1-GGUF (este) | 27,32 B | no disponible | Apache 2.0 | GGUF (i1) | Cuantización imatrix de un modelo abliterated con visión |
| JonathanColetti-Qwen3.8-27B-Uncensored-GGUF (estático) | 27,32 B | no disponible | Apache 2.0 | GGUF | Mismo modelo base, cuantizaciones estáticas; aloja los mmproj |
| jaromer/JonathanColetti-Qwen3.8-27B-Uncensored (base) | 27,32 B | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar; requiere ~55 GB en fp16 |
| Qwen3.8-27B (modelo original de la familia) | 27,32 B (presumible) | no disponible | no disponible | no disponible | Modelo con alineación estándar; no se dispone de datos verificados en esta búsqueda |

No se dispone de información verificada sobre benchmarks comparativos entre estas variantes.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o explícitamente sexual sin filtros, lo que exige moderación externa en cualquier despliegue público.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que cuantifiquen la degradación introducida por la abliteration o por cuantizaciones de baja precisión (IQ1, IQ2).
- Idiomas limitados a inglés y chino: el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar experimentalmente el límite real.
- Las cuantizaciones IQ1 e IQ2 (8-11 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La licencia Apache 2.0 del artefacto no exime del cumplimiento de normativas locales sobre contenido generado; el integrador asume la responsabilidad legal del uso.
- El repositorio tiene 0 likes y no cuenta con una model card detallada más allá de la información de cuantización, lo que reduce la trazabilidad sobre el entrenamiento y la alineación del modelo base.
- No se documentan sesgos específicos, pero al derivar de un modelo entrenado principalmente en inglés y chino, es previsible un sesgo cultural y lingüístico hacia esos idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/JonathanColetti-Qwen3.8-27B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/jaromer/JonathanColetti-Qwen3.8-27B-Uncensored
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/JonathanColetti-Qwen3.8-27B-Uncensored-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#JonathanColetti-Qwen3.8-27B-Uncensored-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

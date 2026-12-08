# mradermacher/Ayan-Unmark-1B-GGUF

## Resumen

Ayan-Unmark-1B es un modelo de lenguaje de 1.235.814.432 parámetros (aproximadamente 1,2 mil millones) desarrollado originalmente por el usuario Akaksssss y publicado en Hugging Face. La versión aquí descrita es una cuantización estática en formato GGUF realizada por mradermacher, un conocido autor de cuantizaciones para la comunidad. El modelo se presenta como un "humanizer", es decir, orientado a la generación de texto con un estilo más natural y humano, y ha sido afinado mediante técnicas de DPO (Direct Preference Optimization) y QAT (Quantization-Aware Training), según las etiquetas de la model card.

El modelo base es Akaksssss/Ayan-Unmark-1B, del que no se dispone de información técnica detallada en la documentación proporcionada. La arquitectura se etiqueta como "llama", lo que sugiere una arquitectura transformer tipo Llama, y la licencia es llama3.2, lo que implica que hereda las restricciones de la licencia de la familia Llama 3.2 de Meta. El modelo está orientado únicamente al inglés ("en") y su pipeline es text-generation.

La relevancia de esta ficha radica en que se trata de una cuantización GGUF de un modelo pequeño (1,2B), lo que permite su despliegue en hardware de consumo. Sin embargo, la información pública disponible es muy limitada: no se han publicado benchmarks, no hay detalles sobre el dataset de entrenamiento ni sobre la longitud de contexto, y el número de descargas y likes es cero en el momento de la consulta. Esta ficha refleja, por tanto, únicamente lo que puede verificarse a partir de los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según etiqueta "llama" de la model card) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original presumiblemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna más allá de la etiqueta "llama", que apunta a un transformer decoder-only con atención multi-cabeza estándar. El tamaño de 1,2B parámetros es coherente con un modelo pequeño de la familia Llama, aunque no se especifica el número de capas, dimensiones ocultas ni el tamaño del vocabulario. Tampoco se indica la longitud de contexto soportada, un dato crítico para evaluar su idoneidad en producción.

En cuanto al entrenamiento, las etiquetas "dpo" y "qat" sugieren que el modelo base fue afinado mediante Direct Preference Optimization y que se aplicó Quantization-Aware Training, lo que podría mejorar la calidad de las cuantizaciones posteriores. La etiqueta "humanizer" indica que el objetivo del ajuste es generar texto con un estilo más humano, probablemente alejado de la rigidez típica de los modelos alineados de forma convencional. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF adicionales. La cuantización realizada por mradermacher es estática (no hay cuantizaciones ponderadas/imatrix disponibles según la model card), lo que implica que se usaron escalas de cuantización fijas en lugar de derivadas de datos de calibración.

## Capacidades

- Generación de texto en inglés con un estilo orientado a sonar más natural o humano, según la etiqueta "humanizer".
- Afinado mediante DPO, lo que sugiere cierta capacidad de seguir preferencias de estilo, aunque no se detallan los criterios.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingües: limitadas al inglés según el campo "language".
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que indica que puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face.

## Casos de uso

- Generación de texto creativo en inglés: el modelo puede emplearse para redactar borradores de artículos, correos o publicaciones con un tono más natural, gracias a su ajuste "humanizer". Su tamaño de 1,2B permite ejecutarlo en local con cuantizaciones Q4.
- Prototipado rápido de aplicaciones de chat: al ser un modelo pequeño y disponible en GGUF, se puede integrar en entornos de desarrollo con llama.cpp u Ollama para validar flujos conversacionales antes de escalar a modelos mayores.
- Experimentación con técnicas de humanización: investigadores interesados en estudiar cómo el DPO afecta al estilo de generación pueden usar este modelo como caso de estudio de bajo coste computacional.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones Q2_K y Q3_K_S (0,7 GB) permiten ejecutar el modelo en Raspberry Pi o portátiles antiguos, aunque con pérdida de calidad.
- Filtrado o reescritura de texto: puede usarse para reformular frases generadas por otros modelos con el fin de reducir la detección automática de texto sintético, si bien esta aplicación conlleva consideraciones éticas.
- Educación y demostraciones: adecuado para talleres o cursos sobre cuantización GGUF y despliegue local de modelos, dado su reducido tamaño y la variedad de cuantizaciones disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,7 GB (Q2_K) y 1,4 GB (Q8_0) para los pesos; añadir overhead de contexto y KV cache (no cuantificado en la mayoría de implementaciones), que para contextos largos puede sumar varios cientos de MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, GTX 1660 o superiores para Q8_0 con contexto moderado.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de Hugging Face (etiqueta "endpoints_compatible"). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda llama.cpp para GGUF.
- Latencia y throughput estimados: no disponibles. Para un modelo de 1,2B en Q4_K_M, es razonable esperar decenas de tokens por segundo en GPU de consumo, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ayan-Unmark-1B (este) | 1,2B | No disponible | llama3.2 | GGUF | Afinado DPO/QAT, orientado a humanización |
| Llama 3.2 1B | 1,2B | 128k (según Meta) | llama3.2 | Safetensors, GGUF | Modelo base oficial de Meta, multilingüe |
| Qwen2.5-1.5B | 1,5B | 32k | Apache 2.0 | Safetensors, GGUF | Multilingüe, buena capacidad de código |
| SmolLM2-1.7B | 1,7B | 8k | Apache 2.0 | Safetensors, GGUF | Entrenado en 11T tokens, orientado a eficiencia |

La comparación con Llama 3.2 1B es la más directa, ya que Ayan-Unmark-1B parece derivar de esa familia (licencia llama3.2). Sin embargo, no se dispone de datos que permitan afirmar que supere o iguale al modelo oficial en tareas estándar. Qwen2.5-1.5B y SmolLM2-1.7B ofrecen licencias más permisivas (Apache 2.0) y contextos documentados, lo que los hace más adecuados para producción si se necesita certeza legal y técnica.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un modelo afinado para "humanizar", podría amplificar sesgos estilísticos o de registro presentes en sus datos de preferencia, pero no hay información al respecto.
- Riesgo de alucinación: inherente a los modelos de 1,2B; la capacidad de razonamiento y verificación factual es limitada. No se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto desconocida, lo que impide garantizar su uso en conversaciones multi-turno largas o documentos extensos.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial (incluida la obligación de incluir aviso de licencia y restricciones para entidades con más de 700 millones de usuarios mensuales, entre otras). Es necesario revisar el texto completo de la licencia Llama 3.2 antes de un uso comercial.
- Caveats para producción: el modelo tiene cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación comunitaria. No hay benchmarks, ni información sobre el dataset, ni garantías de calidad. La cuantización es estática (sin imatrix), lo que puede degradar más la calidad en cuantizaciones bajas (Q2_K, Q3_K_S) en comparación con cuantizaciones ponderadas.
- La model card no documenta el proceso de alineación ni los datos de DPO, lo que dificulta evaluar su comportamiento en dominios sensibles.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/Ayan-Unmark-1B-GGUF
- Modelo base: https://huggingface.co/Akaksssss/Ayan-Unmark-1B
- Página de descargas de mradermacher para este modelo: https://hf.tst.eu/model#Ayan-Unmark-1B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher: https://www.nethype.de/

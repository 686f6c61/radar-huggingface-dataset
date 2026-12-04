# mradermacher/aletheia-weaver-0.5b-GGUF

## Resumen

Aletheia Weaver 0.5B es un modelo de lenguaje especializado construido sobre la arquitectura Qwen2, desarrollado originalmente por el usuario ahrazzle y distribuido en formato GGUF por mradermacher. El modelo base cuenta con 494.032.768 parámetros (aproximadamente 0,5 mil millones), lo que lo sitúa en la categoría de modelos ultraligeros aptos para despliegue en hardware muy modesto, incluidos dispositivos de borde y CPU.

La especialización declarada del modelo se orienta a la detección de "language smuggling" (contrabando de idioma) y a operadores de dominio cruzado ("cross-domain-operators"), según las etiquetas de la model card. Se trata de un modelo fusionado ("merged") que emplea técnicas descritas como "householder-orthogonal" en su construcción, un enfoque poco habitual que sugiere una combinación de pesos mediante transformaciones ortogonales en lugar de la fusión lineal convencional.

El interés práctico de esta ficha reside en la disponibilidad de cuantizaciones estáticas GGUF listas para usar (desde Q2_K hasta f16), lo que permite ejecutar el modelo en entornos con recursos limitados. No obstante, la documentación publicada es muy escasa: no se detallan datos de entrenamiento, benchmarks ni composición del dataset más allá de la referencia al conjunto `aletheia-specialists-s95-datasets`. La licencia Apache 2.0 facilita su uso comercial, aunque la falta de evaluación pública limita su adopción en producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención causal estándar y normalización RMSNorm, tal como corresponde a la familia Qwen2.5 de la que deriva el enlace de licencia. Con 494 millones de parámetros, se trata de la variante de menor tamaño de dicha familia. La model card indica que el modelo es una fusión ("merged") y menciona "householder-orthogonal" como técnica asociada, lo que sugiere que los pesos se combinaron mediante transformaciones ortogonales de Householder, un método que preserva la norma de los vectores y puede reducir interferencias entre los modelos fusionados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset (más allá de la referencia a `ahrazzle/aletheia-specialists-s95-datasets`), ni sobre si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La etiqueta "specialist" y la mención a "language-smuggling-detection" indican un ajuste orientado a una tarea concreta, pero no se aportan detalles técnicos sobre dicho ajuste.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational" y el pipeline declarado.
- Detección de "language smuggling": capacidad especializada declarada en las etiquetas del modelo, orientada a identificar intentos de ocultar o introducir contenido en idiomas no esperados.
- Operadores de dominio cruzado ("cross-domain-operators"): especialización declarada, sin documentación adicional sobre su funcionamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Filtrado de contenido en pipelines de moderación: el modelo puede emplearse como clasificador ligero para detectar intentos de "language smuggling" en entradas de usuario, aprovechando su especialización declarada y su bajo coste computacional.
- Preprocesamiento en sistemas de atención al cliente: al ser un modelo de 0,5B, puede ejecutarse en CPU para tareas de clasificación o enrutamiento de consultas antes de pasarlas a un modelo mayor.
- Detección de anomalías lingüísticas en registros: su orientación a operadores de dominio cruzado podría aplicarse a la identificación de patrones inconsistentes en logs o transcripciones, aunque requiere validación empírica.
- Prototipado rápido en entornos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (0,5 GB) permiten desplegar el modelo en Raspberry Pi o portátiles sin GPU para pruebas de concepto.
- Investigación en técnicas de fusión de modelos: el uso declarado de transformaciones de Householder lo convierte en un caso de estudio para quienes investigan métodos de merging alternativos a la interpolación lineal.
- Evaluación comparativa de cuantizaciones: la disponibilidad de 12 variantes GGUF permite analizar el impacto de la cuantización en un modelo pequeño, útil para calibrar pipelines de despliegue.
- Generación de texto auxiliar en inglés: para tareas conversacionales simples donde no se requiera alta calidad, puede actuar como modelo de respaldo o generador de borradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K/Q3_K_S) y 1,1 GB (f16), según el tamaño de las cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en GTX 1050 Ti, RTX 3050, RTX 4090, A100 o H100, aunque en estas últimas el modelo estará infrautilizado.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (0,5B), se espera throughput alto en CPU y muy alto en GPU, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aletheia Weaver 0.5B | 494 M | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en detección de language smuggling; documentación escasa |
| Qwen2.5-0.5B | 494 M | 32.768 tokens (según documentación pública de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base generalista; contexto y benchmarks documentados |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Variante ajustada para instrucciones; evaluación pública disponible |
| SmolLM2-360M | 360 M | 8.192 tokens (según documentación pública) | Apache 2.0 | safetensors, GGUF | Alternativa ultraligera generalista con benchmarks publicados |

La comparativa se limita a datos públicos de los modelos alternativos; para Aletheia Weaver no se dispone de contexto ni benchmarks verificables, por lo que la comparación de rendimiento no es posible.

## Limitaciones y advertencias

- Documentación muy escasa: no se detallan datos de entrenamiento, contexto, benchmarks ni composición del dataset, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinación elevado: los modelos de 0,5B tienen capacidad limitada de razonamiento y factualidad; no se recomienda su uso en tareas que requieran precisión factual sin verificación.
- Sesgos conocidos: no documentados; al derivar de Qwen2 y entrenarse presumiblemente con datos en inglés, es probable que herede sesgos de dicho corpus, pero no hay información específica.
- Limitación de idioma: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto desconocido: al no especificarse la longitud de contexto, no se puede asumir la ventana de 32.768 tokens de Qwen2.5 sin verificación.
- Especialización no validada: las capacidades de detección de "language smuggling" y operadores de dominio cruzado no cuentan con evaluación pública; deben validarse antes de usarse en producción.
- Licencia: Apache 2.0 permite uso comercial, pero el enlace de licencia apunta a Qwen2.5-0.5B, por lo que conviene revisar los términos heredados del modelo base.
- Fecha de creación futura (2026-11-26): el repositorio presenta metadatos con fechas posteriores a la actualidad, lo que puede indicar errores de catalogación o manipulación de metadatos; conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/aletheia-weaver-0.5b-GGUF
- Modelo base: https://huggingface.co/ahrazzle/aletheia-weaver-0.5b
- Dataset referenciado: https://huggingface.co/datasets/ahrazzle/aletheia-specialists-s95-datasets
- Licencia Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
- Página de overview del cuantizador: https://hf.tst.eu/model#aletheia-weaver-0.5b-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests

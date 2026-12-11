# mradermacher/Ultra-135M-Instruct-GGUF

## Resumen

Ultra-135M-Instruct es un modelo de lenguaje compacto de tipo instructivo desarrollado por ultra-labs, con 134,5 millones de parámetros totales. Esta ficha concreta corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo base se distribuye bajo licencia Apache 2.0 y está orientado a generación de texto conversacional en inglés.

Su principal atractivo es el tamaño reducido: con menos de 140 millones de parámetros, el modelo completo en cuantización Q4_K_M ocupa alrededor de 0,2 GB, lo que permite ejecutarlo en CPU, en dispositivos de borde o en GPUs de consumo muy modestas. Esto lo sitúa en la categoría de modelos "compact-lm", pensados para tareas de generación ligera, prototipado rápido y experimentación con pipelines de inferencia de bajo coste.

La información pública disponible sobre el modelo base es limitada: la model card del repositorio GGUF no detalla arquitectura interna, datos de entrenamiento ni resultados de benchmarks. Esta ficha refleja únicamente los datos verificables extraídos de la información proporcionada, indicando explícitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como "llama" y "compact-lm" en los tags) |
| Parametros totales | 134.515.008 (134,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base ultra-labs/Ultra-135M-Instruct en la documentación proporcionada. Los tags del repositorio lo clasifican como "llama" y "compact-lm", lo que sugiere una arquitectura transformer de tipo decoder-only con influencias de la familia Llama, pero no se confirma en la información disponible. Tampoco se especifican el número de capas, la dimensión de los embeddings, el número de cabezas de atención ni la longitud de contexto nativa.

Respecto al entrenamiento, no se han publicado en la información disponible datos sobre el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio GGUF es una plantilla estándar de mradermacher centrada en la generación de cuantizaciones estáticas, sin detalles técnicos del modelo original. Las cuantizaciones se han generado con quantize_version 2 y output_tensor_quantised 1, sin versiones ponderadas/imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en inglés, con formato instructivo.
- Razonamiento básico y respuesta a instrucciones de complejidad baja o media, coherente con su tamaño de 135 M de parámetros.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés según el campo `language` de la model card.
- No se documenta modo thinking, visión ni audio en la información disponible.
- Compatible con endpoints de inferencia estándar (tag `endpoints_compatible`).

## Casos de uso

- Prototipado rápido de chatbots conversacionales: el modelo puede generar respuestas multi-turno en inglés con un coste computacional mínimo, adecuado para validar flujos de conversación antes de escalar a modelos mayores.
- Inferencia en dispositivos de borde y sistemas embebidos: con cuantizaciones de 0,2 GB (Q4_K_M), cabe en placas como Raspberry Pi o dispositivos móviles con llama.cpp, permitiendo asistentes locales sin conexión.
- Generación de texto en pipelines de bajo coste: útil para tareas de completado, resumen breve o reformulación donde no se requiere alta precisión y el volumen de peticiones es elevado.
- Filtrado y clasificación ligera de texto: puede emplearse como primer paso en cascadas de modelos, derivando casos complejos a modelos mayores.
- Educación y experimentación: sirve para estudiar el comportamiento de modelos instructivos pequeños, comparar cuantizaciones GGUF y medir el impacto de la compresión en la calidad.
- Pruebas de integración con llama.cpp, Ollama u otros runners GGUF: el abanico de cuantizaciones disponibles (de Q2_K a f16) permite evaluar el equilibrio entre tamaño, velocidad y calidad en un mismo modelo.
- Generación de datos sintéticos a pequeña escala: para aumentar datasets en tareas específicas donde la calidad del texto no es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB (Q2_K–Q4_K_M) y 0,4 GB (f16) para los pesos; el consumo real de memoria incluye el contexto KV y el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; funciona también en CPU sin GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en iGPU y dispositivos de borde.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en tiempo real incluso en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ultra-135M-Instruct (esta ficha) | 134,5 M | No disponible | Apache 2.0 | GGUF, safetensors | Modelo compacto instructivo en inglés |
| SmolLM-135M-Instruct | 135 M | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño casi idéntico de Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Mayor tamaño y contexto, multilingüe |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Mayor capacidad, más recursos |

Los datos de SmolLM, Qwen2.5 y TinyLlama se incluyen como referencia de categoría; no se dispone de comparaciones de rendimiento publicadas para Ultra-135M-Instruct en la información proporcionada.

## Limitaciones y advertencias

- Tamaño muy reducido (135 M de parámetros): capacidad de razonamiento, conocimiento factual y coherencia limitadas en comparación con modelos de miles de millones de parámetros.
- Riesgo elevado de alucinación y de respuestas incoherentes en tareas complejas o con contexto largo.
- Solo soporta inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada; se desconoce el límite práctico de la ventana de atención.
- Ausencia de benchmarks publicados: no es posible validar su calidad frente a alternativas de forma objetiva.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad en producción.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base original.
- La model card del repositorio GGUF no aporta información sobre sesgos; se recomienda auditoría propia antes de desplegar en aplicaciones sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ultra-135M-Instruct-GGUF
- Modelo base: https://huggingface.co/ultra-labs/Ultra-135M-Instruct
- Página de descargas del cuantizador: https://hf.tst.eu/model#Ultra-135M-Instruct-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests

# mradermacher/Llama-3.2-1B-SAM-GGUF

## Resumen

Llama-3.2-1B-SAM-GGUF es la colección de cuantizaciones en formato GGUF del modelo sam-llm-dev/Llama-3.2-1B-SAM, publicada por el usuario mradermacher. Se trata de un ajuste fino (fine-tuning) del modelo base Llama 3.2 de 1B parámetros de Meta, orientado a tareas educativas y conversacionales, y entrenado sobre el dataset sam-llm-dev/SAM-Family-Dataset. El modelo original fue afinado mediante fine-tuning completo (FFT), según las etiquetas de la model card.

La relevancia de esta publicación radica en que ofrece versiones cuantizadas de un modelo de 1.235.814.432 parámetros (aproximadamente 1,2B) con un rango de cuantizaciones que va desde Q2_K (0,7 GB) hasta f16 (2,6 GB), lo que permite ejecutarlo en hardware de baja VRAM, incluso en GPUs de consumo. El repositorio ocupa 11,6 GB en total y acumula 482 descargas.

Al estar basado en Llama 3.2 1B, hereda la arquitectura transformer del modelo original y su licencia llama3.2, con soporte declarado únicamente para inglés. La información pública disponible sobre el modelo original es limitada, por lo que varios datos técnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.2 1B) |
| Parametros totales | 1.235.814.432 (~1,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino del Llama 3.2 1B de Meta, un transformer decoder-only de aproximadamente 1,2B parámetros. Según las etiquetas de la model card, el ajuste se realizó mediante fine-tuning completo (FFT) sobre el dataset sam-llm-dev/SAM-Family-Dataset, orientado a fines educativos y conversacionales. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución de esta publicación concreta es la generación de cuantizaciones estáticas en formato GGUF mediante el pipeline de mradermacher (quantize_version 2, convert_type hf). Se ofrecen cuantizaciones de distinto nivel de compresión, desde Q2_K hasta f16, permitiendo elegir el equilibrio entre calidad y tamaño. Existe además una variante con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Llama-3.2-1B-SAM-i1-GGUF.

## Capacidades

- Generación de texto conversacional en inglés, orientada a contextos educativos.
- Razonamiento básico y respuesta a preguntas, limitado por el tamaño de 1,2B parámetros.
- Capacidad de mantener conversaciones multi-turno (etiqueta "conversational").
- Ejecución en entornos de baja VRAM gracias a las cuantizaciones GGUF (etiqueta "low-vram").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Asistencia educativa en inglés: el modelo puede responder preguntas y explicar conceptos en un contexto de tutoría, aprovechando su ajuste específico sobre un dataset educativo.
- Prototipado rápido en local: con cuantizaciones de 0,7-0,9 GB (Q2_K a Q4_K_M) se puede ejecutar en portátiles o GPUs de gama baja para validar ideas antes de escalar a modelos mayores.
- Chat conversacional ligero: su naturaleza conversacional y su tamaño reducido lo hacen adecuado para chatbots de bajo coste en entornos con recursos limitados.
- Evaluación de pipelines GGUF: sirve como modelo de prueba para validar integraciones con llama.cpp, Ollama u otros runtimes GGUF antes de desplegar modelos más grandes.
- Educación e investigación sobre fine-tuning: al ser un ajuste fino de un modelo pequeño, es útil para estudiar el efecto del FFT sobre Llama 3.2 1B y comparar cuantizaciones.
- Despliegue en dispositivos periféricos: las versiones Q2_K/Q3_K (0,7-0,8 GB) permiten inferencia en dispositivos con poca memoria, como Raspberry Pi o mini-PCs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB con cuantizaciones Q4_K_M (0,9 GB de pesos) incluyendo overhead de contexto; alrededor de 2,5-3 GB con f16 (2,6 GB de pesos).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4060, GTX 1650 y similares. En GPUs de datacenter (A100, H100) funcionaría pero sería sobredimensionada.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes compatibles con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-SAM-GGUF | ~1,2B | No disponible | llama3.2 | GGUF | Ajuste fino educativo de Llama 3.2 1B |
| Llama 3.2 1B (base) | ~1,2B | 128K (según Meta) | llama3.2 | safetensors/GGUF | Modelo base original de Meta |
| Qwen2.5-1.5B | ~1,5B | 32K | Apache 2.0 | safetensors/GGUF | Alternativa multilingüe de tamaño similar |

La comparativa se limita a modelos de tamaño comparable; no hay datos de rendimiento publicados para el modelo SAM que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Llama 3.2 hereda los sesgos del modelo base de Meta.
- Riesgo de alucinación: elevado en un modelo de 1,2B parámetros, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: solo inglés declarado; la longitud de contexto no está documentada en la información disponible.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la política de uso aceptable de Meta) para uso comercial; es necesario revisar los términos antes de desplegar en producción.
- Caveats para producción: el modelo es un ajuste fino de nicho (educativo) con pocas descargas y sin benchmarks publicados; no se recomienda para tareas críticas sin evaluación previa. Las cuantizaciones Q2_K y Q3_K sacrifican calidad de forma notable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3.2-1B-SAM-GGUF
- Modelo base: https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama-3.2-1B-SAM-i1-GGUF
- Página de descargas: https://hf.tst.eu/model#Llama-3.2-1B-SAM-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

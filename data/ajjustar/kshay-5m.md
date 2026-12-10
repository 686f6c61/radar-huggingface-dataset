# Ajjustar/KSHAY-5M

## Resumen

KSHAY-5M es un modelo de lenguaje experimental de tipo GPT-2 entrenado desde cero por Ajay Kumar Saini (usuario Ajjustar en Hugging Face). Con 5.273.088 parámetros, está diseñado específicamente para la generación de historias cortas en inglés, empleando el dataset TinyStories como corpus de entrenamiento. Se trata de un modelo de escala muy reducida, orientado a la investigación y al aprendizaje, no a uso en producción general.

El modelo emplea la arquitectura GPT-2 canónica (transformer decoder-only) con un vocabulario de 8.000 tokens, entrenado sobre 9.000 historias de entrenamiento y 1.000 de validación durante 1.000 pasos. Su relevancia es limitada: se enmarca en la tradición de modelos pequeños tipo TinyStories que demuestran que modelos con pocos millones de parámetros pueden generar texto coherente en dominios restringidos.

El autor advierte explícitamente de que se trata de un modelo experimental temprano, propenso a repeticiones y a generar frases incorrectas, y que no es un chatbot de propósito general. No se dispone de información sobre licencia ni sobre la composición completa del dataset más allá de los datos declarados en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parámetros totales | 5.273.088 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar vía transformers/llama.cpp, no verificada) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Vocabulario | 8.000 tokens |
| Dataset | TinyStories (9.000 historias de entrenamiento, 1.000 de validación) |
| Pasos de entrenamiento | 1.000 |

## Arquitectura y entrenamiento

KSHAY-5M sigue la arquitectura GPT-2 estándar: un transformer decoder-only con atención causal y embeddings de tokens y posicionales aprendidos. Con 5,27 millones de parámetros y un vocabulario de 8.000 tokens, se sitúa en el rango de los modelos TinyStories, diseñados para demostrar que modelos muy pequeños pueden aprender gramática y coherencia narrativa básica cuando el dominio de entrenamiento es acotado.

El entrenamiento se realizó desde cero sobre el dataset TinyStories, con 9.000 historias para entrenamiento y 1.000 para validación, durante 1.000 pasos. No se documenta en la información disponible el número total de tokens procesados, la composición exacta del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto narrativo corto en inglés, orientado a historias simples tipo TinyStories.
- Generación de texto autoregresiva estándar mediante la librería transformers.
- Compatible con text-generation-inference y endpoints compatibles (según tags del repositorio).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Generación de cuentos infantiles sintéticos: el modelo puede producir historias cortas y simples en inglés, aprovechando su entrenamiento específico sobre TinyStories para generar narrativa básica con vocabulario reducido.
- Investigación educativa sobre entrenamiento de LLM: sirve como ejemplo práctico de entrenamiento desde cero de un modelo GPT-2 en miniatura, útil para docencia y experimentos de laboratorio.
- Pruebas de pipelines de inferencia: al ser un modelo de 5 MB, permite validar flujos de despliegue con transformers, text-generation-inference o endpoints compatibles sin coste de hardware significativo.
- Generación de datos sintéticos de texto simple: puede emplearse para crear corpus de historias cortas destinados a aumentar datasets de entrenamiento de modelos mayores en tareas narrativas básicas.
- Benchmarking de herramientas de cuantización y optimización: su tamaño mínimo permite comparar el comportamiento de distintas técnicas de cuantización y aceleración en un modelo de referencia.
- Prototipado rápido de aplicaciones de escritura creativa: para demos o pruebas de concepto donde se requiera generación de texto narrativo simple sin requisitos de calidad de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (fp32), dado que el modelo pesa aproximadamente 21 MB en fp32 y unos 10 MB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; incluso CPU es viable para inferencia.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) y en la mayoría de sistemas integrados.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (según tags), endpoints compatibles. No se documenta soporte explícito de vLLM, llama.cpp u Ollama, aunque la conversión a GGUF sería técnicamente posible.
- Latencia y throughput: no disponibles; por el tamaño del modelo, la latencia sería del orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KSHAY-5M | 5,27 M | no disponible | no disponible | Hugging Face |
| Modelos TinyStories de referencia (p. ej. roneneldan/TinyStories-1M) | ~1-33 M | ~512 tokens (típico) | variable según variante | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Hugging Face |

La comparación con modelos TinyStories de referencia es la más adecuada por dominio y escala; sin embargo, no se dispone de datos de benchmarks de KSHAY-5M que permitan una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo experimental temprano: el autor advierte de posibles repeticiones de palabras y frases incorrectas.
- No es un chatbot de propósito general; su uso fuera de la generación de historias simples en inglés no está recomendado.
- Entrenado únicamente en inglés; no soporta otros idiomas.
- Vocabulario muy reducido (8.000 tokens), lo que limita la cobertura léxica.
- Riesgo elevado de alucinación y de incoherencia narrativa fuera del dominio TinyStories.
- Licencia no disponible: no se puede confirmar el uso comercial; se recomienda contactar con el autor antes de cualquier uso en producción.
- Sin datos publicados de benchmarks, evaluación de sesgos ni análisis de seguridad.
- Solo 1.000 pasos de entrenamiento, lo que sugiere un ajuste limitado incluso dentro de su dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ajjustar/KSHAY-5M
- Dataset TinyStories (referencia del corpus de entrenamiento): https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759

# kaleidophon/u-tagging-qwen3.5-9b-amortized-ministral-3-8b-ambigqa

## Resumen

`kaleidophon/u-tagging-qwen3.5-9b-amortized-ministral-3-8b-ambigqa` es un modelo de generación de texto publicado en Hugging Face por el usuario kaleidophon. El identificador sugiere un ajuste fino o destilación sobre una base Qwen 3.5 de 9B (arquitectura `qwen3_5_text`) orientada a una tarea de etiquetado ("u-tagging") con un componente "amortized" derivado de Ministral 3 8B y evaluado o entrenado con el conjunto AmbigQA. Los metadatos del Hub confirman 8.953.803.264 parámetros en pesos y un repositorio de 17,9 GB en formato safetensors.

La model card está generada automáticamente y no contiene información sustantiva: todos los campos relevantes aparecen como "[More Information Needed]". No se declara licencia, idiomas, datos de entrenamiento ni procedimiento de evaluación. Por tanto, esta ficha se apoya únicamente en los metadatos del Hub y en las convenciones del ecosistema Qwen/Mistral, marcando explícitamente como "no disponible" todo lo que no se puede verificar.

El modelo es relevante como ejemplo de ajuste especializado de un LLM de ~9B para tareas de desambiguación y etiquetado estructurado, pero su falta de documentación y de licencia explícita limita su uso en producción hasta que el autor publique detalles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `qwen3_5_text` en el Hub) |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 17,9 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Compatibilidad | endpoints-compatible, región `us` |

## Arquitectura y entrenamiento

El tag `qwen3_5_text` indica que el modelo parte de la familia Qwen 3.5 en su variante de texto, con arquitectura transformer decoder-only y atención causal estándar. El nombre del repositorio sugiere un proceso de ajuste en dos etapas o con dos componentes: una base Qwen 3.5 9B y una componente "amortized" que referencia a Ministral 3 8B, probablemente como profesor o inicializador de un módulo de etiquetado. El sufijo "ambigqa" apunta a entrenamiento o evaluación sobre AmbigQA, un conjunto de preguntas ambiguas con múltiples respuestas válidas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card no documenta hiperparámetros, régimen de precisión (fp16/bf16/fp8) ni infraestructura de cómputo. Todo ello debe considerarse no disponible.

## Capacidades

- Generación de texto autoregresiva en formato conversacional (tag `conversational`).
- Etiquetado y desambiguación de preguntas ambiguas, según sugiere el nombre del repositorio y la referencia a AmbigQA.
- Compatibilidad con la librería `transformers` y con endpoints de inferencia compatibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Desambiguación de preguntas en sistemas de búsqueda: el modelo puede recibir una consulta ambigua y devolver etiquetas o interpretaciones candidatas, aprovechando su ajuste sobre AmbigQA para tareas de clarificación previa a la recuperación documental.
- Etiquetado automático de conjuntos de datos de preguntas y respuestas: útil para anotar corpus con etiquetas de ambigüedad antes de entrenar modelos de QA o sistemas de ranking.
- Preprocesado en pipelines de RAG: clasificar consultas de usuario como ambiguas o no ambiguas para decidir si se lanza una pregunta de clarificación al usuario antes de recuperar contexto.
- Evaluación comparativa de modelos de desambiguación: al estar ajustado sobre AmbigQA, sirve como baseline especializado frente a modelos generalistas de 7-9B en tareas de interpretación de preguntas.
- Generación de respuestas múltiples: en asistentes conversacionales, puede producir varias respuestas plausibles para una pregunta ambigua y dejar que un componente posterior seleccione o agregue.
- Investigación en destilación y ajuste amortizado: el nombre sugiere un esquema de "amortized inference" que puede interesar a investigadores que estudien cómo destilar un profesor (Ministral 3 8B) en un estudiante Qwen 3.5 9B para tareas de etiquetado.
- Prototipado de clasificadores de texto con LLM: al ser un modelo de ~9B en safetensors, puede cargarse con `transformers` para experimentos de etiquetado zero-shot o few-shot en entornos con una sola GPU de 24 GB en cuantización de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, AmbigQA ni de ninguna otra evaluación, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~18 GB de pesos más overhead de activaciones y KV cache; en la práctica, 20-24 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits (GPTQ/AWQ/INT8): ~9-10 GB de pesos, ~12-14 GB con overhead.
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M): ~5-6 GB de pesos, ~8 GB con overhead para contextos cortos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para producción en bf16; L40S o RTX 6000 Ada (48 GB) para bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado o 8 bits con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 o 8 bits, y en RTX 3090 (24 GB) con las mismas condiciones; en GPUs de 12-16 GB solo en cuantización de 4 bits.
- Opciones de despliegue: `transformers` (soporte nativo declarado), vLLM y TGI para servir en bf16, llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor), y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponible (no hay datos publicados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kaleidophon/u-tagging-qwen3.5-9b-amortized-ministral-3-8b-ambigqa | ~8,95B | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen 3.5 9B (base) | ~9B | no disponible en esta ficha | según familia Qwen (no verificada aquí) | Hugging Face |
| Ministral 3 8B | ~8B | no disponible en esta ficha | según familia Mistral (no verificada aquí) | Hugging Face |
| Llama 3.1 8B Instruct | ~8B | 128K | Llama 3.1 Community License | Hugging Face |

La comparación se limita a parámetros y disponibilidad porque no hay datos de rendimiento ni de contexto para el modelo evaluado. El modelo de kaleidophon es un ajuste especializado, no un modelo generalista, por lo que la comparación directa con bases generalistas no es equivalente en tareas de desambiguación.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al no documentarse los datos de entrenamiento, no se pueden evaluar sesgos de género, idioma o dominio.
- Riesgo de alucinación: no evaluado; como todo LLM de ~9B, puede generar etiquetas o interpretaciones plausibles pero incorrectas en preguntas ambiguas.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la ventana de contexto efectiva y los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no está declarada en el Hub, por lo que no se puede asumir uso comercial permitido. Es un bloqueo para producción hasta que el autor la especifique.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes, y la model card está sin completar; no hay evidencia de validación externa, pruebas de robustez ni mantenimiento.
- El nombre del repositorio mezcla referencias a Qwen 3.5 9B y Ministral 3 8B; no está documentado si el modelo es un fine-tune, una destilación o un ensamblado, lo que dificulta reproducir su entrenamiento.
- El tamaño del repositorio (17,9 GB) es coherente con pesos en bf16 de ~9B, pero no se publican cuantizaciones ni versiones optimizadas para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/kaleidophon/u-tagging-qwen3.5-9b-amortized-ministral-3-8b-ambigqa
- Paper de referencia citado en los tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos del modelo.

# carlosmendezucr/NutriScan-Qwen3-0.6B-LoRA

## Resumen

NutriScan-Qwen3-0.6B-LoRA es un adaptador LoRA publicado por el usuario carlosmendezucr sobre el modelo base Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros desarrollado por Alibaba Qwen. El adaptador está especializado en respuesta a preguntas nutricionales en español, dentro de un proyecto de investigación educativa denominado NutriScan que combina ajuste fino con parámetros eficientes (PEFT) y recuperación estructurada de conocimiento (RAG).

El modelo no pretende ser un asistente nutricional autónomo: el adaptador LoRA por sí solo aprende el formato y el comportamiento de la tarea, mientras que el conocimiento factual proviene de una base de conocimiento externa consultada mediante RAG. Según la model card, la combinación LoRA + RAG alcanzó un 100 % de precisión nutricional y un 100 % de precisión de formato sobre un conjunto de test de 20 productos, aunque estos resultados corresponden al sistema híbrido completo y no al adaptador aislado.

Es relevante ahora como ejemplo reproducible y de bajo coste de un pipeline PEFT + RAG en un dominio vertical y en español, entrenado íntegramente en CPU con 40 ejemplos. Su utilidad práctica es sobre todo metodológica y docente, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) con adaptador LoRA |
| Parametros totales | 0,6 mil millones (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible (el repositorio contiene solo el adaptador LoRA en safetensors) |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-0.6B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. La técnica de ajuste es LoRA (Low-Rank Adaptation), que congela los pesos del modelo base e introduce matrices de bajo rango entrenables, reduciendo drásticamente el coste de entrenamiento e inferencia adicional. El entrenamiento se realizó en CPU, lo que confirma la ligereza del enfoque.

Los datos de entrenamiento son muy reducidos: 40 ejemplos de entrenamiento, 5 de desarrollo y 20 de test. No se especifica en la información disponible el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal del proyecto no está en el adaptador en sí, sino en la arquitectura híbrida: el adaptador aporta estructura y comportamiento de tarea, y un sistema RAG externo aporta el conocimiento nutricional factual. No se han publicado detalles sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto en español orientada a respuestas nutricionales estructuradas.
- Formato de respuesta consistente: el adaptador alcanza un 100 % de precisión de formato en el conjunto de test evaluado.
- Integración con pipelines RAG: el sistema completo (LoRA + RAG) logra un 100 % de precisión nutricional sobre 20 productos de test.
- Coincidencia exacta (exact match) del 10 % en la configuración LoRA + RAG.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al español según la model card.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Prototipado de asistentes nutricionales verticales: el adaptador sirve como capa de formato sobre un RAG que recupera fichas de productos, permitiendo construir un prototipo funcional con un modelo de 0,6 B en CPU.
- Docencia e investigación en PEFT: el repositorio es un ejemplo reproducible de ajuste LoRA con 40 ejemplos en CPU, útil para cursos y talleres sobre fine-tuning eficiente.
- Evaluación de arquitecturas híbridas LoRA + RAG: permite comparar métricas de precisión nutricional, formato y exact match entre base, LoRA, RAG y la combinación, tal como reporta la model card.
- Generación de respuestas estructuradas en dominios regulados: el formato consistente del adaptador facilita integrar la salida en plantillas o bases de datos, siempre con validación humana.
- Extracción y normalización de información nutricional: el adaptador puede formatear datos recuperados de una base externa en un esquema fijo para su consumo por otras aplicaciones.
- Base para experimentos de bajo coste en español: al requerir solo CPU y un modelo de 0,6 B, es adecuado para entornos con recursos limitados o para pruebas de concepto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test (20 productos):

| Metrica | Base | LoRA | Base + RAG | LoRA + RAG |
|---|---:|---:|---:|---:|
| Precision nutricional | 0 % | 1,67 % | 100 % | 100 % |
| Precision de formato | 0 % | 100 % | 0 % | 100 % |
| Exact match | 0 % | 0 % | 0 % | 10 % |
| Tiempo medio de inferencia | 15,09 s | 5,30 s | 11,32 s | 8,71 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo de 0,6 B en FP16 ocupa aproximadamente 1,2 GB de pesos, más el adaptador LoRA (tamaño no especificado).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en la práctica; también es viable en CPU, como demuestra el entrenamiento del autor.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen3-0.6B con librerías como transformers + peft; para servicio se puede usar vLLM o TGI tras fusionar el adaptador con el modelo base; llama.cpp u Ollama requerirían conversión a GGUF tras la fusión.
- Latencia y throughput: la model card reporta tiempos medios de inferencia de 5,30 s (LoRA solo) y 8,71 s (LoRA + RAG) en el entorno de evaluación del autor, presumiblemente en CPU; no se especifican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NutriScan-Qwen3-0.6B-LoRA | 0,6 B (base) + LoRA | No disponible | LoRA + RAG nutricional en español | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-0.6B | 0,6 B | No disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de dominio público similares | Variable | Variable | PEFT vertical | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente el adaptador LoRA, no el modelo base ni la base de conocimiento externa; sin ambos, el adaptador no reproduce los resultados reportados.
- El 100 % de precisión nutricional se logró con la base de conocimiento externa sobre 20 productos de test, no con el adaptador aislado (que obtiene 1,67 % de precisión nutricional).
- El conjunto de evaluación es muy reducido (20 ejemplos de test, 40 de entrenamiento), por lo que los resultados tienen escasa significación estadística.
- Riesgo elevado de alucinación en conocimiento factual si se usa sin RAG.
- El modelo está orientado a fines educativos y de investigación; no debe usarse para decisiones médicas o nutricionales.
- Idiomas limitados al español según la model card.
- No se documentan sesgos específicos, pero al derivar de un modelo base generalista puede heredar sesgos de este.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero debe verificarse la licencia y condiciones del modelo base Qwen3-0.6B.
- Los tiempos de inferencia reportados corresponden al entorno del autor y no son necesariamente representativos de otros despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/carlosmendezucr/NutriScan-Qwen3-0.6B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Código fuente y dataset: https://github.com/carlosandres-mendez/NutriScan

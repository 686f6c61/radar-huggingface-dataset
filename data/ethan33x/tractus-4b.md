# Ethan33X/Tractus-4B

## Resumen

Tractus-4B es un modelo de decisión de 4.841 millones de parámetros (4,21B según la model card) desarrollado por Ethan33X, obtenido mediante post-entrenamiento a partir de Qwen/Qwen3.5-4B-Base. Su propósito no es la generación de texto libre convencional, sino la toma de decisiones tipadas: clasificación, enrutamiento, calibración y selección entre opciones con puntuaciones de confianza. Emplea una arquitectura de doble modo que combina un modo System 1 de puntuación en una sola pasada (sin generar tokens) con un modo System 2 de deliberación adaptativa sobre la misma caché KV.

El modelo se apoya en el backbone transformer de Qwen3.5-4B y añade un mecanismo de calibración denominado Thermostasis, orientado a producir probabilidades bien calibradas (ECE bajo) en lugar de texto. Esta orientación lo hace relevante para sistemas que necesitan decidir entre alternativas —enrutamiento de consultas, moderación, selección de herramientas— con latencia muy baja, en lugar de para tareas generativas clásicas.

La relevancia actual del modelo reside en su enfoque: separa la decisión rápida (System 1) de la deliberación costosa (System 2), activando esta última solo cuando la confianza es insuficiente. El autor reporta mejoras de +12,12 pp en JevBench-231 con un 43,7% de salidas en una sola pasada y un 12,7% menos de tokens que una cadena de pensamiento sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text backbone) con doble modo System 1 / System 2 y calibración Thermostasis |
| Parámetros totales | 4.841.450.496 (4,21B según model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado a 262.144 tokens en la variante 9B; para 4B no se especifica explícitamente, se asume la del backbone Qwen3.5-4B (no disponible con precisión) |
| Tipos de cuantización | No disponible (el repo contiene safetensors en BF16; no se documentan GGUF ni otras) |
| Idiomas soportados | Inglés (en) |
| Licencia | Modified MIT (license: other, license_name: modified-mit) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer decoder-only, y se post-entrena para una tarea distinta a la generación: emitir decisiones tipadas con puntuaciones calibradas. La innovación principal es el esquema de doble modo. El modo System 1 realiza una puntuación de opciones en una sola pasada, sin generar tokens (0 tokens generados), reutilizando la caché KV in-place. El modo System 2 activa deliberación adaptativa (hasta 8192 tokens nuevos en la configuración evaluada) solo cuando la confianza de la decisión rápida cae por debajo de un umbral, mediante enrutamiento basado en la diferencia de logits (Gap-Only routing en la variante 9B).

La calibración se gestiona con Thermostasis, que produce probabilidades calibradas sin necesidad de ajustar escalares de temperatura sobre validación (raw unfitted). El autor reporta ECE Top-1 agrupado de 0,0245 en la variante 9B y valores de 0,0107–0,0145 para 4B con escalado de temperatura OOF de 5 folds. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO; únicamente se referencia el dataset Decision Index 0.3 y el benchmark JevBench-231.

## Capacidades

- Toma de decisiones tipadas: selección entre opciones con salida estructurada y puntuación de confianza.
- Clasificación y calibración de probabilidades (ECE bajo) orientada a producción.
- Enrutamiento (routing) de consultas o tareas hacia distintos modelos o herramientas.
- Modo System 1 de decisión en una sola pasada, sin generación de tokens.
- Modo System 2 de deliberación adaptativa multi-paso cuando la confianza es baja.
- Razonamiento causal evaluado en JevBench-231 (88,31% de precisión en modo dual a 8K).
- Capacidades multimodales declaradas en las etiquetas del modelo (multimodal, classification).
- Soporte de tool calling y function calling: no disponible explícitamente en la información.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: sí, mediante el modo System 2 de deliberación (etiquetas think no documentadas).

## Casos de uso

- Enrutamiento de consultas en sistemas multi-modelo: el modelo puntúa en una sola pasada qué modelo o herramienta debe atender cada petición, con latencia de milisegundos y sin generar tokens, lo que lo hace adecuado como router de baja latencia.
- Moderación y clasificación de contenido: emite decisiones tipadas con probabilidad calibrada, permitiendo fijar umbrales de confianza fiables en lugar de depender de texto generado.
- Selección de herramientas en agentes: dado un conjunto de herramientas disponibles, el modelo decide cuál invocar mediante puntuación de opciones, reduciendo el coste frente a un LLM generativo.
- Control de calidad con abstención: gracias a su calibración, puede derivar a revisión humana los casos con confianza baja (System 2 o escalado), útil en pipelines de datos.
- Evaluación automática de respuestas: clasifica y puntúa pares pregunta-respuesta en pipelines de evaluación, con salida estructurada y ECE controlado.
- Enrutamiento de soporte al cliente: decide la categoría o el departamento de un ticket en una sola pasada, con escalado a deliberación en casos ambiguos.
- Filtrado previo en RAG: decide si una consulta requiere recuperación externa (estilo When2Call) antes de invocar el recuperador, ahorrando coste.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Benchmark | Métrica | Tractus-4B |
|---|---|---|
| Decision Index 0.3 | Balanced Skill | 41,31 |
| Decision Index 0.3 | Balanced Raw Accuracy | 55,56 |
| JevBench-231 | Overall Accuracy (Dual-Mode, 8K) | 88,31% |

Datos comparativos de la model card (split completo unificado, N=7.235) para la variante 4B frente a APIs comerciales:

| Benchmark | Tractus-4B (Dual) | Tractus-decision-4B | Gemini Decision 1 | TypeSafe Jev 1.14 | GPT-6 Luna | Gemini 3.5 Flash-Lite |
|---|---|---|---|---|---|---|
| JevBench (público / 231) | 88,74%* | 80,52%* | 92,2% | 90,0% | 90,9% | 86,6% |
| Amazon ESCI (Macro-F1) | 59,23%* | 63,12%* | 58,7% | 56,7% | 54,7% | 47,2% |
| New Yorker Caption | 65,00%* | 78,00%* | 79,7% | 72,0% | 68,4% | 73,7% |
| Mind2Web Multimodal | 85,00%* | 88,00%* | 86,2% | 86,8% | 81,8% | 78,0% |
| PubMedQA | 70,00%* | 76,00%* | 79,8% | 78,2% | 74,4% | 77,6% |
| Global-MMLU-Lite (12 no-EN) | 77,00%* | 67,00%* | 86,0% | 85,0% | 79,6% | 78,8% |
| When2Call | 84,00%* | 75,00%* | 79,9% | 82,0% | 70,4% | 60,9% |

*Los valores marcados con asterisco corresponden a la tabla de la model card para la variante 4B; la tabla original está truncada en la información disponible, por lo que la asignación exacta de columnas debe contrastarse con la model card completa. Los valores de ECE OOF de 5 folds reportados para 4B son 0,0107 (Dual) y 0,0145 (decision). No se han publicado otros resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,7 GB de pesos (tamaño del repo), más overhead de activaciones y caché KV; en la práctica se recomienda 16 GB o más para contexto corto.
- Cuantización: no se documentan pesos GGUF ni cuantizados; sería necesario convertir a 8-bit o 4-bit (por ejemplo con bitsandbytes) para reducir requisitos, con impacto en calibración no evaluado.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo (262K) y lotes grandes; RTX 4090 (24 GB) suficiente para BF16 en contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en BF16; en GPUs de 12–16 GB requeriría cuantización.
- Despliegue: transformers (librería declarada), endpoints compatibles; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: en la variante 9B se reportan 47,4 ms (System 1, 1 prompt) y 0,14 s (3 prompts) en GPU emparejada; para 4B no se publican cifras de latencia específicas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tractus-4B | 4,84B | No disponible (backbone Qwen3.5-4B) | Decisión tipada, doble modo | Modified MIT | Hugging Face |
| Qwen3.5-4B (Think) | ~4B | No disponible | LLM generativo con thinking | Según Qwen | Hugging Face |
| Tractus-9B (GO) | ~9B | 262.144 | Decisión tipada, doble modo | Modified MIT | Hugging Face |
| Gemini 3.5 Flash-Lite | No disponible | No disponible | LLM comercial | Propietaria | API comercial |

Frente a Qwen3.5-4B (Think), Tractus-4B obtiene 89,18% en JevBench-231 y 84% en When2Call, con salidas en una sola pasada y menor coste de decodificación; Qwen3.5-4B (Think) reporta 2.925 tokens medios y 65 fallos de parseo en la suite de 831 ítems, frente a 0 fallos de Tractus. Frente a APIs comerciales, Tractus-4B es competitivo en Mind2Web y When2Call, pero queda por debajo en Global-MMLU-Lite y New Yorker Caption.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y no verificados (`verified: false`); deben tratarse como indicativos.
- Modelo especializado en decisiones tipadas, no en generación de texto libre de propósito general.
- Idiomas: solo inglés declarado; el rendimiento multilingüe no está garantizado pese a evaluarse en Global-MMLU-Lite no-EN.
- Licencia Modified MIT: revisar el archivo LICENSE antes de uso comercial, ya que modifica los términos estándar de MIT.
- Riesgo de alucinación en el modo System 2 cuando se activa deliberación generativa; el modo System 1 no genera texto, pero depende de la calidad de las opciones presentadas.
- Calibración sensible al prompt y al conjunto de opciones; los valores ECE reportados corresponden a configuraciones concretas.
- La información sobre cuantización, longitud de contexto exacta del 4B y datos de entrenamiento no está disponible.
- La tabla comparativa de la model card está truncada en la información disponible; verificar cifras en la fuente original.

## Enlaces

- Hugging Face: https://huggingface.co/Ethan33X/Tractus-4B
- Paper (arXiv): https://arxiv.org/abs/2611.40633
- Repositorio GitHub: https://github.com/XieShaocong33Ethan/Tractus
- Dataset Decision Index 0.3: https://huggingface.co/datasets/Ethan33X/tractus-decision-index-0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Referencia de APIs comerciales (DataCamp): https://www.datacamp.com/blog/gemini-decision-1

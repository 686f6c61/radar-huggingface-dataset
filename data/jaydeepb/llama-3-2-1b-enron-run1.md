# jaydeepb/llama-3.2-1b-enron-run1

## Resumen

`llama-3.2-1b-enron-run1` es un ajuste fino de `meta-llama/Llama-3.2-1B` desarrollado por Jaydeep Borkar (junto con Niloofar Mireshghallah y David A. Smith) como artefacto de investigación para el artículo *Predicting Memorization Before Fine-Tuning Language Models* (EACL 2027). No es un modelo de propósito general: es la "Run 1" de un experimento diseñado para estudiar qué secuencias memoriza un modelo pequeño tras un ajuste fino controlado, de forma que esas secuencias sirvan para entrenar un clasificador que prediga la memorización a partir del modelo base antes de ajustar.

El modelo se ha entrenado durante una única época sobre una muestra de 1 millón de secuencias de 128 tokens del corpus de correos de Enron (`corbt/enron-emails`), con learning rate 5e-5 y schedule coseno. El resultado es un modelo de 1.235.814.400 parámetros (aproximadamente 1,24 mil millones) que reproduce fielmente fragmentos del corpus de entrenamiento, lo que lo convierte en una herramienta útil para investigación en privacidad, memorización y extracción de datos, pero inadecuado como asistente conversacional.

Su relevancia actual es metodológica: proporciona un punto de referencia empírico sobre memorización en modelos pequeños y dominio acotado, y permite reproducir los experimentos del paper. La licencia es la Llama 3.2 Community License, con las restricciones habituales de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, según modelo base) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (corpus de entrenamiento en inglés: correos de Enron) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Llama 3.2 1B: un transformer decoder-only con normalización RMSNorm, activaciones SwiGLU, RoPE y atención agrupada (GQA), según la especificación pública de la familia Llama 3.2. El ajuste fino se realizó sobre una muestra de 1 millón de secuencias de 128 tokens extraídas del dataset `corbt/enron-emails`, durante una sola época, con learning rate 5e-5 y schedule coseno. No se documentan en la model card fases de RLHF, DPO ni instrucción; se trata de un ajuste fino supervisado de próximo token sobre texto de correo electrónico.

La innovación no está en el modelo en sí, sino en su uso experimental: las secuencias memorizadas por esta "Run 1" se emplean para entrenar un clasificador que predice, a partir del modelo base antes del ajuste, qué secuencias acabarán siendo memorizadas. La model card no detalla el número total de tokens procesados (aunque 1M secuencias × 128 tokens equivalen a unos 128 millones de tokens), ni la composición exacta del dataset más allá de su origen.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada al dominio de correos electrónicos.
- Reproducción (memorización) de secuencias del corpus de Enron vistas durante el entrenamiento, que es precisamente el comportamiento que el paper estudia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el entrenamiento es monolingüe en inglés.
- No dispone de modo de razonamiento (thinking), visión, audio ni otras capacidades especiales.
- No es un modelo instruct; no se ha alineado para seguir instrucciones.

## Casos de uso

- Investigación sobre memorización: reproducir y analizar qué secuencias del corpus de Enron memoriza el modelo tras una época de ajuste fino, como base para el clasificador del paper.
- Auditoría de privacidad y extracción de datos: servir de caso de estudio controlado para medir la tasa de extracción de información personal o corporativa de un modelo pequeño ajustado sobre datos sensibles.
- Evaluación de metodologías de detección de memorización: comparar técnicas (canarios, ataques de extracción, métricas de pérdida) contra un modelo con memorización conocida y acotada.
- Reproducibilidad de experimentos: al estar publicados el dataset, el modelo base y los hiperparámetros, permite replicar la "Run 1" del paper en entornos de investigación.
- Estudio de ajuste fino en dominio acotado: analizar cómo un corpus especializado (correos corporativos) desplaza la distribución del modelo base con un presupuesto de entrenamiento mínimo.
- Docencia en seguridad de LLM: usar el modelo como ejemplo práctico de fuga de datos por ajuste fino en cursos y talleres de privacidad en machine learning.
- No se recomienda su uso en atención al cliente, generación de código en producción ni asistentes conversacionales, por su falta de alineación y su tendencia a reproducir datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 2,5 GB solo para pesos, más memoria para el contexto y el runtime (del orden de 4-6 GB en la práctica).
- En cuantización de 8 bits: en torno a 1,3 GB de pesos; en 4 bits, en torno a 0,7-0,9 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070) para fp16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer y en CPU con llama.cpp u Ollama si se generan pesos GGUF (no publicados por el autor; habría que convertirlos).
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp tras conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaydeepb/llama-3.2-1b-enron-run1 | 1,24 B | no disponible (entrenado a 128 tokens) | Investigación en memorización | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-1B | 1,24 B | 128 K tokens (según especificación de Meta) | Modelo base de propósito general | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128 K tokens | Asistente alineado para instrucciones | Llama 3.2 Community | Hugging Face |

La comparación con otros modelos de la misma categoría (ajustes finos de investigación sobre Enron) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: hereda los del modelo base y los del corpus de Enron, que refleja una cultura corporativa concreta y sesgos de género, jerarquía y lenguaje propios de la empresa.
- Alucinación y memorización: el modelo está entrenado para reproducir correos; puede generar contenido que parezca real pero sea inventado, o filtrar fragmentos literales del corpus de entrenamiento, incluidos datos personales.
- Contexto: el entrenamiento se realizó con secuencias de 128 tokens; no se documenta el comportamiento con ventanas largas, aunque el modelo base soporte hasta 128 K tokens.
- Idioma: no se documentan capacidades multilingües; el uso esperado es en inglés.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligación de cumplir la Acceptable Use Policy de Meta; conviene revisar los términos antes de cualquier despliegue.
- Producción: no es un modelo instruct ni alineado; no debe usarse como asistente sin un ajuste adicional de instrucción y evaluaciones de seguridad.
- Uso responsable: al estar entrenado sobre correos reales de Enron, su uso para generar o difundir contenido que suplante a personas reales es especialmente problemático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/llama-3.2-1b-enron-run1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/corbt/enron-emails
- Paper: https://arxiv.org/abs/2611.38437
- Licencia Llama 3.2: https://huggingface.co/jaydeepb/llama-3.2-1b-enron-run1/blob/main/LICENSE.txt
- Política de uso aceptable: https://huggingface.co/jaydeepb/llama-3.2-1b-enron-run1/blob/main/USE_POLICY.md

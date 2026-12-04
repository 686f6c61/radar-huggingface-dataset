# Ethan33X/Tractus-2B

## Resumen
Tractus-2B es un modelo de decisión de doble modo con 1.881.825.088 parámetros (aproximadamente 1,88B), desarrollado por el autor Ethan33X y post-entrenado a partir de Qwen/Qwen3.5-2B-Base. Su propósito no es la generación de texto libre, sino la toma de decisiones tipadas: puntuar opciones de forma calibrada y enrutar cuando conviene deliberar. Combina un modo "System 1" de una sola pasada (cero tokens generados) con un modo "System 2" de deliberación adaptativa, lo que lo sitúa en la categoría de modelos de clasificación, calibración y routing.

La relevancia del modelo está en su enfoque de eficiencia: en lugar de generar cadenas de razonamiento costosas, resuelve la mayoría de decisiones con una puntuación directa y solo escala a deliberación cuando es necesario. No obstante, el propio autor advierte que por debajo de 4B parámetros el modo System 2 sin restricciones sufre bucles de repetición (66,4% de fallos de parseo en un barrido uniforme de 4K), por lo que el modo recomendado por defecto en 2B es el de puntuación calibrada de una sola pasada (Tractus-decision-2B).

El modelo se distribuye con licencia "modified-mit" (licencia "other" en Hugging Face), soporta únicamente inglés y está pensado para entornos de clasificación, enrutamiento y calibración más que para conversación abierta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-2B-Base), con modo dual System 1 / System 2 |
| Parámetros totales | 1.881.825.088 (≈1,88B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los benchmarks del autor usan ventanas de 4K y 8K) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | modified-mit (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Tractus-2B parte de Qwen/Qwen3.5-2B-Base y se post-entrena como modelo de decisión tipada. La innovación central es el modo dual: un "System 1" que puntúa opciones en una sola pasada sin generar tokens, y un "System 2" de deliberación adaptativa que se activa según el caso. El autor describe mecanismos de enrutamiento (Gap-Only routing en la variante 9B, que escala solo si el margen entre opciones supera un umbral) y de calibración mediante "Thermostasis", con escalado de temperatura opcional mediante validación cruzada de 5 pliegues.

El modelo está orientado a clasificación, calibración y routing, con capacidades multimodales declaradas en las etiquetas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor advierte que en tamaños por debajo de 4B el modo System 2 sin restricciones genera bucles de repetición con frecuencia (66,4% de fallos de parseo en el barrido uniforme de 4K), de ahí la recomendación de usar el modo de puntuación calibrada como opción por defecto.

## Capacidades
- Toma de decisiones tipadas: puntuación de opciones con salida estructurada (modo Tractus-decision).
- Modo System 1 de una sola pasada con cero tokens generados.
- Modo System 2 de deliberación adaptativa (con las limitaciones de repetición señaladas en 2B).
- Clasificación y calibración de confianza (métricas ECE reportadas por el autor).
- Routing y enrutamiento entre modos según el margen de decisión.
- Capacidades multimodales declaradas en las etiquetas del modelo.
- Soporte de conversación (etiqueta "conversational").
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso
- Enrutamiento de consultas en sistemas de atención al cliente: el modelo puntúa la categoría o intención más probable en una sola pasada, sin generar texto, lo que reduce la latencia frente a un LLM generativo.
- Clasificación de tickets y triaje: asigna etiquetas tipadas a cada entrada y proporciona una puntuación de confianza calibrada para decidir si requiere revisión humana.
- Moderación y filtrado por confianza: el modo calibrado permite fijar umbrales de ECE y derivar casos dudosos a un revisor o a un modelo mayor.
- Enrutamiento de modelos en pipelines: decide si una petición se resuelve con un modelo pequeño o se escala a uno mayor, usando el margen entre opciones como señal.
- Evaluación de respuestas en sistemas RAG: puntúa qué documento o respuesta es más relevante para una consulta, con salida estructurada y calibrada.
- Clasificación multimodal: las etiquetas del modelo declaran capacidades multimodales, útiles para tareas de selección entre opciones con entrada de imagen y texto.
- Decisión con contexto largo: los benchmarks del autor emplean ventanas de 4K y 8K, adecuadas para decisiones sobre documentos extensos.

## Benchmarks y rendimiento
Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| Decision Index 0.3 | Balanced Skill | 29,27 |
| Decision Index 0.3 | Balanced Raw Accuracy | 46,83 |
| JevBench 231 | Overall Accuracy (Dual-Mode Tractus, 8K) | 65,37 |

La model card incluye además comparativas de las variantes 9B y 4B frente a APIs comerciales, pero no se aportan resultados específicos de la variante 2B en esas tablas más allá de los tres valores anteriores.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; con 1,88B parámetros, en BF16 rondaría los 3,8 GB de pesos, y en cuantizaciones de 8 y 4 bits sería inferior, aunque el autor no publica cifras.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí por tamaño (1,88B), pero no se confirma en la model card.
- Opciones de despliegue: la librería indicada es transformers; el autor menciona el script quickstart_dual_mode.py para el modo dual. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para la variante 2B; las cifras de latencia publicadas corresponden a las variantes 9B y 4B.

## Comparativa con modelos similares
No se dispone de datos comparativos específicos de la variante 2B frente a alternativas de su misma categoría en la información proporcionada. La model card compara las variantes 9B y 4B con Qwen3.5-9B, Qwen3.5-4B y APIs comerciales (Gemini Decision 1, TypeSafe Jev 1.14, GPT-6 Luna, Gemini 3.5 Flash-Lite), pero no ofrece una comparativa directa del modelo de 2B.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tractus-2B | ≈1,88B | no disponible | modified-mit | Hugging Face |
| Qwen3.5-2B-Base (modelo base) | ≈2B | no disponible | no disponible | Hugging Face |
| Alternativas de 2B de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- En tamaños inferiores a 4B, el modo System 2 sin restricciones sufre bucles de repetición: el autor reporta un 66,4% de fallos de parseo en el barrido uniforme de 4K, por lo que el modo recomendado por defecto es el de puntuación calibrada.
- Idioma limitado al inglés; no se declara soporte de castellano ni de otros idiomas.
- Los resultados de benchmarks son declarados por el autor y no están verificados.
- Riesgo de alucinación y de calibración incorrecta fuera de la distribución de entrenamiento; las métricas ECE publicadas corresponden a las variantes 9B y 4B, no a la 2B.
- Licencia "modified-mit": conviene revisar el archivo LICENSE antes de uso comercial, ya que no es MIT estándar.
- No se documentan garantías de tool calling ni de razonamiento multi-paso en esta variante.
- La información sobre cuantizaciones, contexto máximo y requisitos de hardware es escasa; validar en el entorno de producción antes de desplegar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Ethan33X/Tractus-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Paper: https://arxiv.org/abs/2611.40633
- Repositorio GitHub: https://github.com/XieShaocong33Ethan/Tractus
- Dataset Decision Index 0.3: https://huggingface.co/datasets/Ethan33X/tractus-decision-index-0.3
- Referencia de puntuaciones comerciales citada por el autor: https://www.datacamp.com/blog/gemini-decision-1

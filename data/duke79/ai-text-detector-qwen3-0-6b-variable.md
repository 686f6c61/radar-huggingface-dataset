# duke79/ai-text-detector-qwen3-0.6b-variable

## Resumen

`duke79/ai-text-detector-qwen3-0.6b-variable` es un clasificador binario de texto afinado a partir de Qwen3-0.6B para distinguir entre texto escrito por humanos (etiqueta 0) y texto generado por IA (etiqueta 1). El modelo emplea una estrategia de lectura en posición variable: inserta un token de lectura (EOS) inmediatamente después del texto de entrada, en lugar de rellenar hasta una longitud fija, lo que permite clasificar secuencias de longitud arbitraria sin desperdiciar cómputo en tokens de relleno.

El entrenamiento se realizó sobre el conjunto `rasbt/human-vs-ai-50k` con una longitud máxima de contexto de 1.024 tokens, aplicando escalado de temperatura en inferencia y alcanzando una precisión de validación del 99,92 %. El modelo se publica con licencia Apache 2.0, en formato safetensors, y está orientado a pipelines de detección de contenido generado por IA en inglés.

Su relevancia radica en que reutiliza un modelo de lenguaje pequeño (596 millones de parámetros) como backbone de clasificación, lo que permite un equilibrio razonable entre capacidad de representación semántica y coste computacional, con despliegue sencillo mediante `transformers` o Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con cabeza de clasificación de secuencia |
| Parametros totales | 596.051.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de 596 millones de parámetros, y se ajusta completamente (fine-tuning completo, no LoRA) como clasificador de secuencias con `AutoModelForSequenceClassification`. La innovación principal es el mecanismo de lectura en posición variable: en lugar de usar una posición fija con relleno hasta 1.024 tokens, se concatena el token EOS justo después del texto de entrada y se lee la representación en esa posición. Esto reduce el coste de inferencia para textos cortos y evita que el modelo dependa de posiciones absolutas.

El entrenamiento se realizó sobre `rasbt/human-vs-ai-50k`, un dataset de pares humano/IA, con una longitud máxima de 1.024 tokens. En inferencia se aplica escalado de temperatura (configurado en `detector-config.json`) para calibrar las probabilidades. La precisión de validación registrada es del 99,92 %. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación binaria de texto: humano (0) frente a generado por IA (1).
- Lectura en posición variable: clasifica textos de longitud arbitraria hasta 1.024 tokens sin relleno.
- Salida calibrada mediante escalado de temperatura, con probabilidad de IA interpretable.
- Integración con `transformers` (`AutoModelForSequenceClassification`) y con Text Embeddings Inference.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un clasificador, no un generador.

## Casos de uso

- Moderación de contenido en plataformas: filtrar automáticamente publicaciones o comentarios sospechosos de ser generados por IA antes de su publicación, usando la probabilidad calibrada como umbral configurable.
- Detección de ensayos y trabajos académicos: clasificar entregas en inglés para señalar posibles textos generados por IA, con revisión humana posterior dado que el score no es evidencia definitiva.
- Verificación en medios y fact-checking: priorizar manualmente piezas informativas con alta probabilidad de IA para revisión editorial.
- Filtrado de datos de entrenamiento: depurar datasets propios eliminando muestras generadas por IA antes de entrenar otros modelos, aprovechando el throughput alto de un modelo de 0,6B.
- Análisis de reseñas y opiniones en comercio electrónico: detectar reseñas sintéticas en inglés y alimentar sistemas anti-fraude.
- Clasificación por lotes en pipelines de datos: procesar grandes volúmenes de texto corto en CPU o GPU consumer gracias al bajo coste del backbone y a la lectura en posición variable.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión de validación (mejor registrada) | 99,92 % |
| Matriz de confusión en test | publicada como figura en el repositorio (sin cifras numéricas en la información disponible) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 1,2 GB de pesos más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; también viable en CPU para cargas por lotes.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM en precisión completa; con cuantización a 8 bits o 4 bits podría ejecutarse incluso en entornos muy limitados.
- Opciones de despliegue: `transformers`, Text Embeddings Inference (TEI), endpoints de Hugging Face; no se documenta soporte específico para vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duke79/ai-text-detector-qwen3-0.6b-variable | 596 M | 1.024 | Qwen3-0.6B, lectura variable | Apache 2.0 | Hugging Face |
| rasbt/ai-text-detector-qwen3-0.6b-fixed | ~596 M | 1.024 | Qwen3-0.6B, lectura fija | Apache 2.0 | Hugging Face |
| rasbt/ai-text-detector-distilbert | ~66 M | no disponible | DistilBERT fine-tuned | Apache 2.0 | Hugging Face |
| rasbt/ai-text-detector-modernbert | ~149 M | no disponible | ModernBERT fine-tuned | Apache 2.0 | Hugging Face |
| rasbt/ai-text-detector-gpt2-variable | ~124 M | no disponible | GPT-2, lectura variable | no disponible | Hugging Face |

El modelo aquí descrito es el de mayor tamaño de la familia de detectores de `rasbt`, lo que en principio aporta mayor capacidad semántica a costa de más cómputo que DistilBERT o GPT-2. La variante fija de Qwen3-0.6B es su alternativa directa con relleno hasta longitud fija.

## Limitaciones y advertencias

- El rendimiento puede degradarse con textos de generadores, dominios, idiomas o flujos de edición no representados en el conjunto de entrenamiento.
- Los textos cortos o parcialmente asistidos por IA son más difíciles de clasificar.
- La puntuación no debe tratarse como evidencia definitiva de autoría humana o artificial.
- Solo soporta inglés; no se garantiza comportamiento en otros idiomas.
- El contexto máximo de entrenamiento es de 1.024 tokens; textos más largos se truncan.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni evaluaciones de sesgo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El autor del repositorio (`duke79`) difiere del autor de los modelos relacionados (`rasbt`); conviene verificar la procedencia y reproducibilidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duke79/ai-text-detector-qwen3-0.6b-variable
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/rasbt/human-vs-ai-50k
- Repositorio de inferencia recomendado: https://github.com/rasbt/ai-detector
- Modelo relacionado (Qwen3-0.6B lectura fija): https://huggingface.co/rasbt/ai-text-detector-qwen3-0.6b-fixed
- Modelo relacionado (DistilBERT): https://huggingface.co/rasbt/ai-text-detector-distilbert
- Modelo relacionado (ModernBERT): https://huggingface.co/rasbt/ai-text-detector-modernbert
- Modelo relacionado (GPT-2 variable): https://huggingface.co/rasbt/ai-text-detector-gpt2-variable

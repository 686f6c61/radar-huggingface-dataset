# Lensarism/jev-sentiment-4b

## Resumen

jev-sentiment-4b es un conjunto de checkpoints de inferencia para análisis de sentimiento publicado por Lensarism bajo el framework Qev. Se construye sobre el modelo base Qwen/Qwen3.5-4B-Base mediante fine-tuning supervisado (SFT) y un posterior ajuste con recompensa de calibración (RLCR), y no se distribuye como un modelo monolítico, sino como dos subdirectorios (`sft/` y `rlcr/`) que contienen adaptadores LoRA, una cabeza de decisión, pesos conjuntos, metadatos del tokenizador y configuración del modelo.

El modelo resuelve una tarea acotada: clasificación de sentimiento con salida probabilística calibrada. El checkpoint SFT reporta, sobre un conjunto de test fijo de sentimiento, una precisión macro de 0,8017, un Brier score de 0,2722 y un ECE-10 de 0,0383, lo que indica una calibración razonable de las probabilidades emitidas. El checkpoint RLCR busca mejorar esa calibración mediante una recompensa específica, aunque el autor no publica métricas de test para él.

La relevancia de esta ficha es limitada y conviene ser explícito: el repositorio tiene 0 descargas y 1 like, no declara pipeline en Hugging Face, no especifica idiomas soportados y requiere el código del proyecto externo (`qev`) para cargarse. No es un modelo de propósito general, sino un artefacto de investigación reproducible para evaluación de sentimiento calibrada sobre una base de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B-Base) con adaptador LoRA y cabeza de decisión para clasificación de sentimiento |
| Parametros totales | No disponible (el modelo base es de 4B; el repo pesa 1,1 GB y contiene adaptadores y pesos conjuntos, no pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors de adaptadores y cabeza; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA, cabeza de decisión, pesos conjuntos, tokenizer y config) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer decoder-only de 4B parámetros, y añade sobre él un adaptador LoRA junto con una cabeza de decisión específica para la tarea de sentimiento. La carga se realiza mediante la función `load_model` del paquete `qev`, que recibe la ruta al subdirectorio del checkpoint, el dispositivo y el identificador del modelo base; es decir, no se puede usar con `AutoModelForCausalLM` ni con pipelines estándar de Hugging Face sin el código del proyecto.

El entrenamiento se organiza en dos fases. La primera es un fine-tuning supervisado (SFT) sobre datos de sentimiento, cuyo resultado es el checkpoint `sft/`. La segunda aplica un ajuste con recompensa de calibración (RLCR), presumiblemente para alinear las probabilidades emitidas con la frecuencia empírica de acierto, dando lugar al checkpoint `rlcr/`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni detalles del algoritmo de RLCR más allá de su nombre.

## Capacidades

- Clasificación de sentimiento con salida probabilística, evaluada mediante precisión macro, Brier score y ECE-10.
- Calibración de probabilidades: el checkpoint SFT reporta ECE-10 de 0,0383, un valor bajo que sugiere confianza bien ajustada en el conjunto de test del autor.
- Segunda variante (`rlcr/`) orientada explícitamente a mejorar la calibración mediante una recompensa dedicada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües; los idiomas soportados figuran como no disponibles.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- No se documenta generación de texto libre como capacidad objetivo; el artefacto está diseñado para inferencia de sentimiento.

## Casos de uso

- Monitorización de opinión en redes sociales: el modelo puede clasificar publicaciones y devolver una probabilidad calibrada de sentimiento, lo que permite agregar señales y fijar umbrales con significado estadístico gracias al ECE-10 reportado.
- Análisis de reseñas de producto: integrado en un pipeline de ingesta, clasifica reseñas por polaridad y permite priorizar las negativas con alta confianza para atención al cliente.
- Enrutamiento de tickets de soporte: la probabilidad calibrada sirve para derivar automáticamente casos con sentimiento muy negativo a un equipo humano, usando el umbral derivado del Brier score observado.
- Investigación en calibración de modelos: el par de checkpoints `sft/` y `rlcr/` permite comparar el efecto de una recompensa de calibración sobre las mismas predicciones, un caso de estudio útil en papers de incertidumbre.
- Evaluación de calidad de datasets de anotación: el modelo puede usarse como clasificador de referencia para detectar discrepancias entre anotadores humanos y predicciones del modelo en corpus de sentimiento.
- Filtrado de corpus para entrenamiento: clasificar grandes volúmenes de texto por sentimiento antes de incluirlos en un dataset de ajuste, aprovechando la salida probabilística para descartar casos ambiguos.
- Despliegue en investigación reproducible: al cargarse con el paquete `qev` y el modelo base público, permite reproducir exactamente las métricas publicadas por el autor en su conjunto de test fijo.

## Benchmarks y rendimiento

| Metrica | Checkpoint sft/ | Checkpoint rlcr/ |
|---|---|---|
| Precisión macro (source-macro accuracy) | 0,8017 | No disponible (requiere evaluación propia según el autor) |
| Brier score | 0,2722 | No disponible |
| ECE-10 | 0,0383 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores corresponden al conjunto de test fijo de sentimiento definido por el autor y no son comparables con benchmarks de propósito general.

## Requisitos de hardware

- El repositorio pesa 1,1 GB, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.5-4B-Base completo, no solo los adaptadores.
- VRAM estimada para el modelo base en precisión FP16: en torno a 8-9 GB solo para pesos, más memoria para activaciones y la cabeza de decisión; con cuantización de 4 bits podría situarse en torno a 3-4 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 o RTX 3090 para experimentación en una sola GPU consumer.
- Cabe en GPU consumer de gama alta (RTX 4090, 3090, 4080) en FP16; en GPUs de 8 GB requeriría cuantización no documentada por el autor.
- Opciones de despliegue: únicamente el paquete `qev` del proyecto (https://github.com/lens365/jev-sentiment) junto con `huggingface_hub` para descargar el snapshot. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jev-sentiment-4b (este) | Base 4B + LoRA | No disponible | Sentimiento calibrado | Apache 2.0 | Hugging Face, requiere `qev` |
| Qwen/Qwen3.5-4B-Base | 4B | No disponible en esta ficha | Modelo base de propósito general | Según modelo base | Hugging Face |
| Clasificadores de sentimiento tipo RoBERTa | ~0,1-0,4B | 512 tokens típicamente | Sentimiento | MIT / Apache 2.0 según variante | Hugging Face, pipelines estándar |

La comparación con clasificadores dedicados pequeños es pertinente por coste: un RoBERTa de sentimiento ocupa cientos de MB y se despliega con `transformers` sin código adicional, mientras que este modelo exige cargar una base de 4B y un paquete externo. La ventaja de jev-sentiment-4b no es el rendimiento bruto, sino la calibración documentada y la reproducibilidad del par SFT/RLCR. No se dispone de datos para comparar precisión frente a alternativas en el mismo conjunto de test.

## Limitaciones y advertencias

- El checkpoint `rlcr/` no tiene métricas de test publicadas; el autor indica explícitamente que requiere su propia evaluación antes de citar puntuaciones.
- Las métricas reportadas (0,8017 de precisión macro) corresponden a un conjunto de test fijo definido por el autor, no a un benchmark público, por lo que no son directamente comparables con otros modelos.
- No se declaran idiomas soportados; usar el modelo fuera del idioma de entrenamiento (no especificado) puede degradar gravemente el rendimiento.
- No se documenta la composición del dataset de entrenamiento, lo que impide evaluar sesgos de dominio, de género, de registro lingüístico o de polaridad.
- Riesgo de alucinación y de sobreconfianza en dominios distintos al de entrenamiento; el ECE-10 de 0,0383 solo es válido para la distribución del test del autor.
- Dependencia fuerte del código externo `qev`: no es un modelo cargable con `transformers`, lo que complica la integración en producción y añade riesgo de mantenimiento.
- El repositorio tiene 0 descargas y 1 like, sin pipeline declarado en Hugging Face; no hay evidencia de uso en producción ni de validación por terceros.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B-Base, que puede imponer condiciones adicionales.
- No se documentan cuantizaciones oficiales, por lo que el despliegue en hardware limitado requiere trabajo adicional no soportado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lensarism/jev-sentiment-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Código del proyecto: https://github.com/lens365/jev-sentiment

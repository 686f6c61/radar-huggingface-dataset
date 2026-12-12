# Lucasgitguy-co/Olmicro-275M-Sentiment-v2

## Resumen

Olmicro-275M-Sentiment-v2 es un modelo de clasificación binaria de sentimiento (positivo/negativo) construido como un fine-tune de tipo LoRA sobre el modelo base allenai/olmicro-275m-base, un transformer causal de 275 millones de parámetros desarrollado por el Allen Institute for AI (Ai2). El autor de la ficha es Lucasgitguy-co, que publica el modelo bajo licencia Apache 2.0 y lo orienta exclusivamente a inglés. A diferencia de los clasificadores de sentimiento tradicionales, este modelo reutiliza un LM causal completo y resuelve la tarea comparando los logits de los tokens ` positive` y ` negative`, lo que permite un pipeline de generación estándar sin cabeza de clasificación adicional.

La relevancia del modelo reside en su tamaño reducido y en la disponibilidad de cinco formatos de pesos (safetensors, MLX FP16, ONNX FP32, OpenVINO FP16 y GGUF FP16), lo que facilita el despliegue en CPU, Apple Silicon y entornos edge. El autor reporta una precisión agregada de 586/600 (97,7 %) sobre un conjunto de evaluación propio de reseñas cortas y claramente polarizadas en tres dominios (Amazon, IMDb y Yelp), frente a 577/600 de la versión v1 y 494/600 del modelo base sin fine-tune.

El modelo está entrenado con un LoRA de rango 8 sobre las proyecciones query y value del último bloque de atención, más las dos filas de etiquetas, lo que supone solo 27.904 parámetros entrenables. El entrenamiento se realizó en un Apple M4 con 16 GB de memoria unificada y PyTorch CPU, lo que da una idea de su ligereza. No obstante, la evaluación es limitada y no cubre texto neutro, sarcástico, largo o no inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (LM) de tipo Olmicro; fine-tune LoRA rango 8 sobre el último bloque de atención |
| Parametros totales | 275.493.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (incluye el wrapper `Review: {text}\nSentiment:`); el runner rechaza entradas mayores |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (MLX, OpenVINO, GGUF); safetensors en dtypes originales; no se documentan cuantizaciones INT4/INT8 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX, OpenVINO IR, GGUF (F16), MLX safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de 275M parámetros de Ai2, con atención híbrida según se describe en la model card (el backend GGUF incluye una implementación NumPy específica para la atención híbrida de Olmicro). El fine-tune no modifica la arquitectura: aplica un LoRA de rango 8 sobre las proyecciones query y value del último bloque de atención y entrena además las dos filas de logits correspondientes a los tokens ` negative` (id 8389) y ` positive` (id 6928). En total se entrenan 27.904 parámetros con AdamW, learning rate 0.002 para LoRA y 0.001 para las filas de etiquetas, weight decay 0.01, gradient clipping en 1, batch size 32 y semilla 42. El objetivo es cross-entropy de siguiente token sobre todo el vocabulario (100.352 logits).

Los datos provienen del dataset UCI Sentiment Labelled Sentences: de 3.000 reseñas originales quedaron 2.961 tras deduplicación y filtrado por longitud. Cada dominio aportó 50 ejemplos por clase para validación y 100 por clase para test, y los 2.061 restantes se usaron para entrenamiento. Se mantuvieron aparte 24 prompts originales manuscritos. Se entrenaron seis épocas y se guardó la época 1, la de menor pérdida de validación, fusionando las actualizaciones en los dtypes originales. La conversión a los cuatro formatos exportados se validó comparando logits contra el modelo safetensors recargado en 27 prompts (incluyendo entradas de 1 y 64 tokens), con coincidencia del token top en todos los casos; ONNX Runtime reprodujo de forma independiente 586/600 en el split completo de test.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en reseñas cortas en inglés, mediante comparación de logits de los tokens ` positive` y ` negative`.
- Generación de siguiente token sin restricción mediante el flag `--prompt` del runner, aunque el modelo está optimizado para la tarea de sentimiento.
- Inferencia en cinco backends: safetensors con Transformers (`trust_remote_code=True`), MLX en Apple Silicon, ONNX Runtime, OpenVINO y GGUF.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no; solo inglés.
- No dispone de modo thinking, visión ni audio.
- No es un modelo de chat ni de instrucciones generales; su uso previsto es la clasificación de polaridad.

## Casos de uso

- Moderación de reseñas en comercio electrónico: clasificar automáticamente reseñas de producto como positivas o negativas para enrutar las negativas a atención al cliente, aprovechando el tamaño reducido y la latencia baja en CPU.
- Análisis de opiniones en plataformas de contenido: procesar lotes de críticas de películas o series (dominio IMDb en el que el modelo reporta 195/200) para generar agregados de satisfacción.
- Monitorización de reseñas de restaurantes: usar el modelo en un pipeline de ingesta para etiquetar reseñas de Yelp (195/200 en la evaluación del autor) y alimentar dashboards de reputación.
- Despliegue en edge o dispositivos sin GPU: gracias a los formatos ONNX, OpenVINO y GGUF, el modelo puede ejecutarse en CPU o en Apple Silicon con MLX, integrándose en aplicaciones de escritorio o móviles que necesiten clasificación local sin enviar datos a la nube.
- Filtrado previo en pipelines de datos: etiquetar grandes volúmenes de reseñas cortas antes de un análisis más costoso con modelos mayores, reduciendo el coste computacional.
- Prototipado rápido de clasificadores de sentimiento: servir como baseline reproducible (el autor publica el recipe de entrenamiento y los checks de conversión) para comparar futuros fine-tunes sobre el mismo modelo base.

## Benchmarks y rendimiento

El autor reporta recuentos de predicciones binarias correctas sobre un split propio de 600 reseñas cortas y claramente polarizadas, más 24 ejemplos manuscritos separados:

| Conjunto de evaluacion | Ai2 base | v1 | v2 |
|---|---:|---:|---:|
| Amazon products | 171/200 | 194/200 | 196/200 |
| IMDb movies | 175/200 | 194/200 | 195/200 |
| Yelp restaurants | 148/200 | 189/200 | 195/200 |
| **Combinado** | **494/600** | **577/600** | **586/600** |
| Ejemplos manuscritos originales (separado) | 17/24 | 20/24 | 21/24 |

La cross-entropy media sobre el vocabulario completo en las 600 reseñas bajó de 0,1097 en v1 a 0,0856 en v2. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que los splits son propios y que se desconoce la exposición previa del modelo base durante el pretraining de Ai2.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 275M parámetros; en FP32 ocupa aproximadamente 1,1 GB y en FP16 unos 0,55 GB, más overhead de runtime.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 2 GB de memoria libre debería bastar en FP16. El autor entrenó en CPU (Apple M4 con 16 GB de memoria unificada).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, ONNX Runtime, OpenVINO, MLX (Apple Silicon) y GGUF con la implementación NumPy incluida. El autor indica que la compatibilidad con llama.cpp, Ollama o MLX-LM estándar no está verificada.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo está limitado a entradas de 64 tokens, lo que sugiere latencias muy bajas en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmicro-275M-Sentiment-v2 | 275M | 64 tokens | LM causal + comparación de logits de etiquetas | Apache 2.0 | Hugging Face, GitHub releases |
| Olmicro-275M-Sentiment (v1) | 275M | 64 tokens | Igual, versión anterior | Apache 2.0 | Hugging Face |
| allenai/olmicro-275m-base | 275M | no disponible | LM causal base sin fine-tune | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparables con clasificadores de sentimiento estándar (por ejemplo, modelos tipo BERT/DistilBERT fine-tuneados) en la información proporcionada, por lo que la comparación de rendimiento con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- El modelo siempre elige una polaridad en modo reseña; no contempla la clase neutra ni la ambigüedad.
- Se desconocen la precisión y el comportamiento en texto mixto, neutro, sarcástico, largo o no inglés.
- Se documentan regresiones conocidas: "I would gladly buy another one." se predice como negativo, y falla en "Every minute felt like an hour." y "I want to go back next week." en el test original.
- La exposición previa del modelo base durante el pretraining de Ai2 es desconocida, lo que puede inflar las métricas reportadas.
- La evaluación se basa en splits propios y cortos, no en benchmarks estándar.
- El límite de 64 tokens (incluyendo el wrapper) restringe su uso a reseñas muy cortas.
- La compatibilidad con llama.cpp, Ollama y MLX-LM estándar no está verificada; requiere el runner incluido.
- El backend Transformers ejecuta código Python incluido en el repositorio mediante `trust_remote_code=True`, lo que implica revisar y verificar los archivos antes de cargarlos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Olmicro-275M-Sentiment-v2
- Repositorio de archivos: https://huggingface.co/Lucasgitguy-co/Olmicro-275M-Sentiment-v2/tree/main
- GitHub releases v2.0.0: https://github.com/Gitguy268/Olmicro-275M-Sentiment-v2/releases/tag/v2.0.0
- Código de entrenamiento (recipe): https://github.com/Gitguy268/Olmicro-275M-Sentiment-v2/tree/main/recipe
- Modelo v1: https://huggingface.co/Lucasgitguy-co/Olmicro-275M-Sentiment
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base
- Dataset UCI Sentiment Labelled Sentences: https://archive.ics.uci.edu/static/public/331/sentiment+labelled+sentences.zip

# anonymous2paper/SketchLoRA-Qwen3.5-9B-MMLU-Pro

## Resumen

SketchLoRA-Qwen3.5-9B-MMLU-Pro es un conjunto de adaptadores LoRA que representa una posterior bayesiana aproximada sobre el modelo base Qwen/Qwen3.5-9B, entrenada sobre el conjunto de evaluación MMLU-Pro (preguntas de opción múltiple). Lo publica el usuario anónimo "anonymous2paper" como envío a ICML 2027 bajo revisión doble ciego, por lo que no se revela la identidad de los autores.

El interés del artefacto no está en ser un modelo nuevo, sino en ofrecer una forma práctica de estimar incertidumbre y calibrar respuestas: cada muestra de la posterior es un adaptador LoRA estándar de rango 40 que puede servirse con un motor de inferencia sin modificar, como vLLM. El repositorio incluye cinco posteriores, uno por semilla de entrenamiento, de 21,5 MB cada uno, y el tamaño total del repo es de 0,1 GB.

Es relevante ahora porque permite evaluar calibración y detección de incertidumbre en un modelo de ~9B con infraestructura estándar, sin necesidad de ensembles completos ni cambios en el servidor de inferencia. La licencia, los idiomas y el pipeline no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 40) sobre Qwen/Qwen3.5-9B; posterior bayesiana aproximada tipo SketchLoRA |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3.5-9B (tamaño exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (un archivo posterior.safetensors por semilla) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo sino una posterior bayesiana aproximada sobre el modelo base Qwen/Qwen3.5-9B, ajustada en la tarea MMLU-Pro. Cada muestra de la posterior es un adaptador LoRA de rango 40, de modo que cualquier motor de inferencia estándar puede servirla sin modificaciones. Los archivos safetensors contienen, por cada capa adaptada, cinco tensores: los puntos de inducción (`z_col`), sus escalas (`_d_col`), la media y la desviación estándar de las variables inducidas (`inducing_mean`, `_inducing_sd`) y la escala de ruido (`_lambda`).

Se publican cinco posteriores, uno por semilla (semillas 1 a 5), cada uno en el checkpoint con menor NLL de validación. Los pasos de entrenamiento registrados son 720 para la semilla 1, 1440 para las semillas 2 y 4 y 5, y 1260 para la semilla 3. El flujo de uso implica exportar 16 muestras de la posterior como adaptadores LoRA y servirlas en vLLM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y respuesta a preguntas de opción múltiple en el dominio de MMLU-Pro.
- Estimación de incertidumbre mediante muestreo de la posterior (16 muestras de pesos por pregunta en el flujo documentado).
- Calibración de predicciones, según las etiquetas del repositorio (uncertainty-estimation, calibration).
- Integración directa con motores de inferencia estándar al exportarse como adaptadores LoRA de rango 40.
- Soporte de tool calling, agentes, visión o audio: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de calibración en benchmarks académicos: servir las 16 muestras de la posterior con vLLM y medir la concordancia entre la dispersión de las predicciones y la exactitud, para estudiar fiabilidad de modelos de ~9B.
- Detección de preguntas fuera de distribución: comparar la varianza entre muestras de la posterior en consultas nuevas frente a consultas del dominio MMLU-Pro, y derivar a revisión humana las de mayor incertidumbre.
- Clasificación con abstención en sistemas de QA: usar la dispersión entre muestras para decidir cuándo el modelo debe responder y cuándo abstenerse, reduciendo errores en producción.
- Investigación en aprendizaje bayesiano profundo: reproducir el flujo de ICML 2027 con los cinco posteriores y comparar semillas mediante el script `train.py --test`.
- Selección de respuestas en exámenes o test estandarizados: agregar 16 muestras por pregunta mediante votación ponderada por la posterior como alternativa a una única pasada determinista.
- Análisis de sensibilidad de adaptadores LoRA: estudiar cómo varían los parámetros del adaptador entre semillas y su efecto sobre la precisión en MMLU-Pro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la evaluación sobre MMLU-Pro con 16 muestras de pesos por pregunta, pero no reporta cifras.

## Requisitos de hardware

- VRAM para el adaptador: despreciable; cada archivo posterior.safetensors ocupa 21,5 MB y el repo completo 0,1 GB.
- La VRAM real la determina el modelo base Qwen/Qwen3.5-9B, cuyos requisitos no están disponibles en la información proporcionada.
- Para servir 16 muestras de adaptadores con vLLM se necesita capacidad suficiente para el modelo base más los adaptadores LoRA; no se ofrecen cifras concretas.
- GPU recomendadas: no disponibles.
- Opciones de despliegue: vLLM (documentado en la model card mediante `serve_vllm.py`); otros motores no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchLoRA-Qwen3.5-9B-MMLU-Pro | Adaptador LoRA rango 40 sobre Qwen3.5-9B | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| SketchLoRA-Qwen3.5-9B-MATH | Adaptador LoRA sobre Qwen3.5-9B | No disponible | No disponible | No disponible | Hugging Face |
| SketchLoRA-Qwen3.5-9B-Open-Jev | Adaptador LoRA sobre Qwen3.5-9B | No disponible | No disponible | No disponible | Hugging Face |
| SketchLoRA-Qwen3.6-27B-MMLU-Pro | Adaptador LoRA sobre Qwen3.6-27B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de licencias para ninguna de las alternativas listadas en la model card.

## Limitaciones y advertencias

- Pesos anónimos para revisión doble ciego de ICML 2027: la disponibilidad a largo plazo del repositorio no está garantizada.
- Licencia no declarada: no se puede asumir uso comercial permitido.
- Idiomas y contexto no declarados; la información sobre el modelo base Qwen3.5-9B no está incluida en la ficha.
- Entrenado sobre MMLU-Pro, un conjunto de evaluación estándar: el rendimiento puede estar sobreajustado al dominio y no ser representativo en otras tareas.
- Riesgo de alucinación no caracterizado en la información disponible; el propósito del artefacto es precisamente medir incertidumbre, no eliminarla.
- No hay resultados de benchmarks publicados que permitan validar el rendimiento.
- El flujo requiere clonar código externo (`github.com/anonymouspaper987/SketchLoRA`) y ejecutar scripts de exportación y servicio; no se documenta compatibilidad con otros motores.
- La agregación de 16 muestras multiplica el coste de inferencia frente a una pasada única.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-MMLU-Pro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Código: https://github.com/anonymouspaper987/SketchLoRA
- SketchLoRA-Qwen3.6-27B-MMLU-Pro: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.6-27B-MMLU-Pro
- SketchLoRA-Gemma-4-31B-MMLU-Pro: https://huggingface.co/anonymous2paper/SketchLoRA-Gemma-4-31B-MMLU-Pro
- SketchLoRA-Qwen3.5-9B-MATH: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-MATH
- SketchLoRA-Qwen3.5-9B-Open-Jev: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-Open-Jev
- Archivos de pesos por semilla: seed1/posterior.safetensors, seed2/posterior.safetensors, seed3/posterior.safetensors, seed4/posterior.safetensors, seed5/posterior.safetensors en el repositorio

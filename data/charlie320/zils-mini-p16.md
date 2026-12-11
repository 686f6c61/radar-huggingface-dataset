# Charlie320/zils-mini-p16

## Resumen

zils-mini-p16 es un modelo de decisión de 4.539 millones de parámetros derivado de Qwen/Qwen3.5-4B, publicado por el usuario Charlie320 bajo licencia Apache 2.0. Forma parte del ecosistema Zils (subnet 127 de Bittensor) y actúa como "cuerpo" (body) del pool de modelos tipo soup denominado `d3-mini`. No es un modelo conversacional al uso: está especializado en tareas de decisión en formato de examen, entrenado sobre ítems de decisión redactados con la receta pública de autoría de Zils.

Técnicamente es un fine-tune completo de la mitad superior de Qwen3.5-4B obtenido mediante un "soup" uniforme de 16 miembros entrenados de forma independiente (fine-tunes completos a learning rates de 1,5e-6 y 3e-6, y LoRAs de rango 32 y 64), sin extrapolación. Los pesos se distribuyen en BF16 con safetensors, con un tamaño de repositorio de 9,1 GB, e incluyen la torre de visión heredada del modelo padre.

Su relevancia es acotada pero concreta: sirve como pieza de un pipeline de evaluación y decisión dentro de la subnet 127, y su publicación permite reproducir o auditar el proceso de mezcla de modelos. No se han publicado resultados de benchmarks ni detalles sobre idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B); no se detalla la variante exacta |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es un MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.500 millones de parámetros, e incorpora la torre de visión del modelo padre, por lo que mantiene capacidades multimodales de entrada de imagen. La capa de lenguaje ha sido entrenada ("language weights trained") mientras que la torre de visión se conserva tal cual del padre, según la model card.

El entrenamiento consiste en un soup uniforme de 16 miembros independientes, todos ellos fine-tunes de la mitad superior del modelo base. Los miembros combinan full fine-tunes con learning rates de 1,5e-6 y 3e-6, junto con LoRAs de rango 32 y 64. No se aplicó extrapolación en la mezcla. Los datos de entrenamiento son ítems de decisión en formato de examen generados con la receta pública `scripts/author_exam.py` por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos: splits de entrenamiento para las familias de tareas conocidas y filas de pools públicos de tareas de nuevo dominio (archivos de tareas BIG-bench y splits de validación/test de otros datasets, excluyendo las tareas BIG-bench usadas en los exámenes semilla públicos), además de respuestas del profesor relay público de Zils. No se usaron ítems del examen del validador ni ítems semilla públicos. No se especifica el número de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en formato de decisión (respuestas tipo examen de opción múltiple o ítems estructurados).
- Procesamiento de imágenes de entrada gracias a la torre de visión heredada de Qwen3.5-4B.
- Razonamiento multi-paso orientado a la selección de respuestas dentro de un conjunto de opciones.
- Capacidades multilingües: no confirmadas en la información disponible; dependen del modelo base.
- Tool calling / function calling: no documentado en la model card.
- Modo thinking: no documentado; no se mencionan etiquetas think en la información disponible.
- Especialización en tareas de nuevo dominio evaluadas mediante pools públicos (BIG-bench y otros).

## Casos de uso

- Evaluación de pipelines de decisión en la subnet 127 de Bittensor: el modelo actúa como cuerpo del pool `d3-mini` para responder ítems de examen y comparar su rendimiento frente a otros miembros del pool.
- Auditoría de técnicas de model soup: al ser una media uniforme de 16 miembros con hiperparámetros conocidos, permite estudiar el efecto del promediado sobre el rendimiento en tareas de decisión.
- Generación de respuestas a ítems de opción múltiple en dominios nuevos: útil para prototipar sistemas de evaluación automática sobre pools públicos de tareas.
- Investigación sobre fine-tuning de la mitad superior del modelo: sirve como referencia para comparar full fine-tunes frente a LoRAs de rango 32 y 64 en un modelo de 4.500 millones de parámetros.
- Tareas multimodales ligeras de clasificación o decisión sobre imágenes: la torre de visión del padre permite procesar entradas visuales en flujos de decisión estructurada.
- Reproducción de experimentos de autoría de datos: los ítems generados con `scripts/author_exam.py` pueden reutilizarse para entrenar o validar otros modelos de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 9-10 GB solo para pesos, más overhead de activaciones y caché KV; con cuantización a 8 bits bajaría a unos 5 GB y a 4 bits a unos 3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para BF16 en contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantización y en GPUs de 12 GB solo con cuantización agresiva.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (previa conversión) y transformers con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-p16 | 4.539 M | no disponible | Apache 2.0 | Hugging Face | Soup de 16 miembros, especializado en decisión |
| Qwen/Qwen3.5-4B | ~4.500 M | no disponible | no disponible en la información | Hugging Face | Modelo base del que deriva |
| qhoenix/zils-mini-decision-l13_avg678 | no disponible | no disponible | no disponible | Hugging Face | Modelo base relacionado del ecosistema Zils |
| joamCriff123/zils-mini-sx3 | no disponible | no disponible | no disponible | Hugging Face | Modelo base relacionado del ecosistema Zils |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: diseñado para tareas de decisión en formato de examen dentro del ecosistema Zils; su rendimiento en conversación general o generación libre no está documentado.
- Riesgo de alucinación: no evaluado; al ser un fine-tune de decisión, puede producir respuestas plausibles pero incorrectas en ítems fuera de distribución.
- Sesgos: no documentados; dependen de los datos públicos usados y de los modelos generadores de ítems (Claude Opus y un modelo abierto local).
- Idiomas: no confirmados; la model card no especifica cobertura lingüística.
- Contexto: longitud máxima no publicada, lo que impide planificar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor advierte de que los pesos derivan de datasets públicos cuyos términos deben revisarse antes de su reutilización.
- Sin métricas de evaluación publicadas: no hay benchmarks que permitan comparar su calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-p16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base relacionado: https://huggingface.co/qhoenix/zils-mini-decision-l13_avg678
- Modelo base relacionado: https://huggingface.co/joamCriff123/zils-mini-sx3

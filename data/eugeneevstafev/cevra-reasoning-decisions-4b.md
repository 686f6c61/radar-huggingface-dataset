# EugeneEvstafev/cevra-reasoning-decisions-4b

## Resumen

Cevra Reasoning Decisions 4B es un modelo de decisión derivado por ajuste fino de Qwen/Qwen3.5-4B, desarrollado por EugeneEvstafev. No es un modelo generativo de propósito general: su función es puntuar un par formado por una respuesta candidata y su razonamiento asociado frente a una pregunta y una referencia, devolviendo una puntuación en el rango 0–1. La puntuación se obtiene como la probabilidad asignada a la opción `1` dentro de una distribución de decisión de dos opciones, lo que convierte al modelo en un evaluador o juez automático (reward model ligero) más que en un asistente conversacional.

El modelo parte de la arquitectura de Qwen3.5-4B y conserva su tokenizador y su base multilingüe (inglés, francés, alemán, español, chino y ruso). Cuenta con 4.659.865.088 parámetros totales según los pesos en safetensors, y el repositorio ocupa 9,3 GB. Su interés actual radica en la evaluación automática de cadenas de razonamiento: permite verificar si una respuesta y su justificación son correctas sin depender de un LLM juez de mayor tamaño, con un coste computacional bajo y una calibración de probabilidad medida explícitamente.

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors. El ajuste se realizó con LoRA de rango 16 sobre el modelo base, con un conjunto de datos reducido (753 registros de entrenamiento y 109 de validación), lo que conviene tener en cuenta al interpretar su robustez fuera del dominio de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B), ajuste fino con LoRA; cabecera de decisión de dos opciones |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | en, fr, de, es, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B (revisión fijada 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Tarea | Puntuación de respuesta y razonamiento (escala 0–1) |
| Tamaño del repositorio | 9,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3.5-4B y se especializa mediante un ajuste fino con LoRA de rango 16. El entrenamiento se realizó con Tinker, con tasa de aprendizaje 0,0001, tamaño de lote 8 y una única época (95 pasos), sobre 753 registros de entrenamiento y 109 de validación. La formulación de la tarea es de clasificación binaria: el modelo recibe pregunta, referencia, respuesta candidata y razonamiento, y emite una distribución sobre dos opciones; la probabilidad de la opción `1` se interpreta directamente como la puntuación de calidad en el rango 0–1.

La innovación principal no está en la arquitectura, sino en el planteamiento: reutilizar un modelo de 4B como evaluador calibrado en lugar de emplear un LLM juez de mayor tamaño. La model card indica que el modelo fusionado (merged) alcanzó, sobre 113 registros reservados, un error absoluto medio de probabilidad (MAE) de 0,01452 y un Brier score de dos clases de 0,01020 frente a las puntuaciones del conjunto de datos. No se documentan detalles sobre la composición del dataset de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Puntuación de calidad de respuestas: asigna una puntuación continua en 0–1 a una respuesta candidata dada una pregunta y una referencia.
- Evaluación de cadenas de razonamiento: valora conjuntamente la respuesta y el razonamiento que la acompaña, no solo el resultado final.
- Calibración de probabilidad: la salida es una probabilidad de la opción `1`, con métricas de calibración publicadas (MAE y Brier score).
- Multilingüismo: soporte declarado para inglés, francés, alemán, español, chino y ruso, heredado del modelo base.
- Uso como componente de filtrado o ranking: permite ordenar múltiples candidatos por puntuación dentro de un pipeline.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Selección de mejores respuestas (best-of-N): generar varias candidatas con un LLM generador y usar Cevra para puntuar cada par respuesta-razonamiento, seleccionando la de mayor probabilidad en la opción `1`. Es adecuado por su bajo coste frente a un juez de mayor tamaño.
- Evaluación automática de datasets de razonamiento: puntuar respuestas de modelos frente a referencias para medir calidad sin anotación humana, aprovechando la calibración de probabilidad documentada.
- Filtrado de datos sintéticos: descartar muestras de baja puntuación antes de incorporarlas a un pipeline de entrenamiento, reduciendo ruido en datasets generados.
- Control de calidad en producción de asistentes: monitorizar respuestas de un sistema desplegado comparándolas con referencias y detectar degradaciones mediante umbrales sobre la puntuación.
- Evaluación de cadenas de razonamiento en investigación: comparar estrategias de prompting (por ejemplo, cadena de pensamiento frente a respuesta directa) midiendo si el razonamiento mejora la puntuación final.
- Ranking en sistemas de recuperación aumentada: puntuar respuestas candidatas generadas a partir de distintos fragmentos recuperados y elegir la mejor combinación.
- Evaluación multilingüe: aplicar el mismo evaluador a respuestas en inglés, francés, alemán, español, chino y ruso dentro de un mismo conjunto de pruebas.

## Benchmarks y rendimiento

La model card solo publica métricas de calibración sobre el conjunto de validación reservado (113 registros), no benchmarks estándar como MMLU, HumanEval o GSM8K.

| Metrica | Valor | Conjunto |
|---|---|---|
| MAE de probabilidad | 0,01452 | 113 registros reservados |
| Brier score (dos clases) | 0,01020 | 113 registros reservados |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 9,3 GB solo para pesos, más memoria para el contexto y el runtime; en la práctica, del orden de 10–12 GB.
- Cuantización: no se publican variantes GGUF ni cuantizadas; sería necesario generarlas a partir de los safetensors (por ejemplo, con llama.cpp o GPTQ/AWQ) para reducir requisitos.
- GPU recomendadas: A100 o H100 para lotes grandes y evaluación por lotes; RTX 4090 (24 GB) para inferencia en FP16 con margen; RTX 3090 o 4080 (16–24 GB) también viables en FP16.
- GPU de consumo: cabe en GPUs de 12 GB o más en FP16; en 8 GB requeriría cuantización no publicada.
- Opciones de despliegue: vLLM o TGI para servir en FP16; transformers para evaluación por lotes; llama.cpp u Ollama solo tras convertir los pesos a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cevra Reasoning Decisions 4B | 4,66B | no disponible | Puntuacion 0–1 de respuesta y razonamiento | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Generacion de texto general | no disponible en la informacion | Hugging Face |
| LLM juez de mayor tamano (p. ej., 70B) | 70B+ | variable | Evaluacion por generacion de texto | variable | variable |

La comparación con alternativas específicas de modelos de decisión o reward models no está disponible en la información proporcionada. Frente al modelo base, la diferencia clave es la especialización en puntuación con calibración medida; frente a un LLM juez grande, la ventaja es el coste y la desventaja, la menor generalidad y el reducido conjunto de entrenamiento.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeño (753 registros): la generalización fuera del dominio de evaluación es incierta y puede degradarse en tareas o idiomas poco representados.
- Riesgo de sobreajuste a la distribución de las referencias: si las referencias de entrada difieren en estilo o formato de las de entrenamiento, la puntuación puede no ser fiable.
- No es un modelo generativo: no produce texto, solo una puntuación; no debe usarse como asistente conversacional.
- Sesgos: no se documentan análisis de sesgo; al heredar el modelo base, puede reflejar sesgos presentes en Qwen3.5-4B y en los datos de ajuste.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de puntuaciones mal calibradas fuera del dominio de validación.
- Longitud de contexto no documentada: se desconoce el límite práctico para pares pregunta-referencia-respuesta largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo en el dominio propio antes de producción.
- No hay variantes cuantizadas publicadas, lo que limita el despliegue en hardware modesto sin trabajo adicional de conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EugeneEvstafev/cevra-reasoning-decisions-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Artículo en Zenodo: https://zenodo.org/records/24345143
- DOI: https://doi.org/10.5281/zenodo.24345143

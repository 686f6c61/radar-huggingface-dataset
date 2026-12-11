# Charlie320/zils-lite-f1

## Resumen

zils-lite-f1 es un modelo de decisión de 853 millones de parámetros publicado por el usuario Charlie320 en Hugging Face, construido como un fine-tune de Qwen/Qwen3.5-0.8B dentro del ecosistema Zils, un conjunto de modelos orientados a tareas de decisión sobre la subred Bittensor 127. El modelo se presenta como un "body" (cuerpo) para el pool de mezclas d3-lite, es decir, una pieza de un ensemble mayor que combina pesos de distintos fine-tunes mediante promediado uniforme.

Técnicamente, el modelo parte de la media ponderada uniforme de dos modelos base (1lock/zils-lite-astrid-g1 y bmars8218/zils-lite-body-2), ambos bajo licencia Apache-2.0, y sobre ese punto de partida se entrenaron cuatro fine-tunes independientes cuyos pesos se promediaron después: dos fine-tunes completos de todas las capas de lenguaje y dos ejecuciones LoRA de una época que se fusionaron. El resultado es un modelo BF16 con torre de visión heredada del padre y pesos de lenguaje entrenados.

La relevancia de este modelo es acotada y muy específica: no es un modelo de propósito general, sino una pieza de un pipeline de decisión con formato de examen (exam-format decision items) dentro de un pool de modelos. Su interés principal reside en la metodología de entrenamiento (promediado de pesos, pérdida Brier combinada con entropía cruzada, anclaje KL al modelo de partida) y en su integración en el ecosistema Zils/Bittensor, más que en capacidades generales de generación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B), con torre de visión heredada del modelo padre |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros, e incorpora la torre de visión del modelo padre, aunque los pesos de lenguaje son los que se han entrenado específicamente. El punto de partida es la media uniforme de pesos de 1lock/zils-lite-astrid-g1 (revisión ac979f3d) y bmars8218/zils-lite-body-2 (revisión 60b596b3), ambos Apache-2.0, correspondiente al pool d3-lite de la ronda d3-lite-2026-11-06.

Sobre ese punto de partida se entrenaron cuatro fine-tunes de forma independiente y luego se promediaron uniformemente: dos fine-tunes completos de todas las capas de lenguaje (learning rate 4e-6, schedule coseno, aproximadamente 200.000 filas cada uno, con pérdida de entropía cruzada más Brier y un anclaje KL al modelo de partida sobre 40.000 filas amplias) y dos ejecuciones LoRA de una época (rango 32, alpha 64, learning rate 1e-4, fusionadas) sobre 4.100 ítems en formato de examen. Los datos de entrenamiento son ítems de decisión en formato de examen generados con la receta pública de autoría de Zils (scripts/author_exam.py) por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos: splits de entrenamiento para las familias de tareas conocidas y, para las tareas de nuevo dominio, filas de pools públicos de tareas (archivos de tareas BIG-bench y splits de otros datasets, mayoritariamente de validación/test retenidos, excluyendo las tareas BIG-bench usadas en los exámenes semilla públicos), además de respuestas del profesor de relevo público de Zils. No se usaron ítems de exámenes del validador ni ítems semilla públicos.

## Capacidades

- Modelo de decisión en formato de examen: está diseñado para responder ítems de elección/decisión, no como chat generalista.
- Entrenamiento con pérdida Brier, lo que sugiere calibración de probabilidades en las respuestas de decisión.
- Torre de visión heredada del modelo padre, aunque no se documenta el alcance efectivo de las capacidades visuales tras el fine-tune.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Evaluación de modelos de decisión en pools Zils: el modelo sirve como "body" dentro del pool d3-lite de la subred Bittensor 127, donde se combina con otros cuerpos mediante promediado de pesos para producir un ensemble de decisión.
- Investigación sobre promediado de pesos (model soup): útil como caso de estudio reproducible de cómo se combinan dos fine-tunes completos y dos LoRA fusionadas sobre un mismo punto de partida.
- Estudio de calibración con pérdida Brier: apropiado para experimentos que midan la calibración de probabilidades en tareas de elección múltiple.
- Benchmarking de ítems en formato de examen: puede emplearse para comparar el rendimiento de distintos modelos sobre el mismo conjunto de ítems de decisión generados con la receta pública.
- Reproducción de pipelines de autoría de datos: el modelo y su receta (scripts/author_exam.py) permiten reproducir la generación de ítems de examen a partir de datasets públicos.
- Base para fine-tunes posteriores: al ser un modelo pequeño (853 M parámetros) con licencia Apache-2.0, es adecuado como punto de partida para experimentos de ajuste en tareas de decisión con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, alrededor de 2-3 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits, alrededor de 0,5 GB (aunque el autor no documenta cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060) es suficiente para inferencia en BF16 con contexto moderado; para mayor throughput, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: transformers con safetensors; llama.cpp/Ollama requerirían conversión a GGUF (no documentada); vLLM y TGI son viables si se soporta la arquitectura Qwen3.5-0.8B.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-f1 | 853 M | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (padre) | ~0,8 B | no disponible | no disponible en la información | Hugging Face |
| 1lock/zils-lite-astrid-g1 (padre) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| bmars8218/zils-lite-body-2 (padre) | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en ítems de decisión en formato de examen; no es un modelo de chat generalista ni un asistente conversacional.
- No se documentan idiomas soportados, por lo que el comportamiento multilingüe es incierto.
- No se documenta la longitud de contexto efectiva tras el fine-tune.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados que lo cuantifiquen.
- Sesgos conocidos: no documentados; los datos de entrenamiento provienen de datasets públicos y de respuestas generadas por Claude Opus y un modelo abierto local, con los sesgos que ello pueda introducir.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor advierte de que este repositorio solo contiene pesos y que deben verificarse los términos de los datasets de origen antes de reutilizarlos.
- El modelo forma parte de un pool (d3-lite) y su uso aislado puede no reflejar el rendimiento del ensemble completo.
- No se han publicado resultados de benchmarks ni métricas de evaluación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-lite-f1
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base 1lock/zils-lite-astrid-g1: https://huggingface.co/1lock/zils-lite-astrid-g1
- Modelo base bmars8218/zils-lite-body-2: https://huggingface.co/bmars8218/zils-lite-body-2

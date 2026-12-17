# algorithm-intelligence-llc/BOGO-Nemotron-3.5-Decision-8B-Kalshi

## Resumen

BOGO-Nemotron-3.5-Decision-8B-Kalshi es un ajuste fino completo (full fine-tune) del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16, desarrollado por Algorithm Intelligence LLC. El modelo parte de los 8.489.553.920 parámetros del base y se entrena durante una época sobre el conjunto de datos Kalshi Decision Tuning v1 (20.051 preguntas, 6,4 millones de tokens), orientado a la resolución de preguntas sobre mercados de predicción de Kalshi.

Su relevancia no reside tanto en la tarea final como en la demostración técnica: el ajuste se realizó con BOGO, el optimizador de memoria eficiente de Algorithm Intelligence, que permite actualizar todos los pesos del modelo en una única GPU NVIDIA L40S de 48 GB con un pico de 28,7 GB de memoria, y que también cabe en una A10G de 24 GB (16,3 GB de pico). Frente a AdamW con estado de optimizador de 8 bits (44,0 GB) o la receta LoRA de NVIDIA, BOGO reduce el consumo de memoria y el tiempo de entrenamiento.

El modelo se distribuye en formato safetensors con la configuración, tokenizador y código del modelo base sin cambios; solo difieren los pesos. La licencia es OpenMDW-1.1 y el idioma soportado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia ministral3, según tags del Hub); detalles internos no disponibles |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16; 17,0 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Safetensors (BF16) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 |
| Pipeline | feature-extraction (decision) |
| Requisitos de librería | Transformers 5.23.0 o superior, trust_remote_code=True |
| Dataset de entrenamiento | fireworks-ai/kalshi-decision-v1 |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura del base NVIDIA-Nemotron-3.5-Decision-8B-BF16 (etiquetado como ministral3 en el Hub), con 8,49B parámetros y pesos en BF16. No se modifican configuración, tokenizador, ajustes de decisión (`decision.json`) ni código: el ajuste es de pesos completos sin adaptadores ni capas congeladas.

El entrenamiento consistió en una época sobre el conjunto Kalshi Decision Tuning v1: 20.051 preguntas, 6,4 millones de tokens, 313 pasos de 64 preguntas, a una tasa sostenida de 2.830 tokens por segundo. El tiempo de entrenamiento fue de 37,8 minutos en una L40S (coste estimado de 1,14 dólares a 1,80 dólares/hora). El pico de memoria del asignador de PyTorch fue de 28,7 GB. La innovación destacable es el optimizador BOGO, que mantiene el estado del optimizador en el host y permite el ajuste completo en tarjetas de 24 GB y 48 GB donde AdamW de 8 bits no cabe o requiere paginación. No se menciona RLHF, DPO ni otras etapas de alineación adicionales.

## Capacidades

- Resolución de preguntas sobre mercados de predicción en el formato del dataset Kalshi: recibe un `state` y una lista de `questions` (con `type`, `instructions` y `criteria` para elección) y devuelve puntuaciones por opción.
- Clasificación y selección de opciones: la precisión se mide como el porcentaje de preguntas en que la opción de mayor puntuación coincide con el resultado liquidado.
- Puntuación de preguntas individuales con el diseño de atención por defecto del modelo base.
- Capacidades heredadas del modelo base (generación de texto, razonamiento, etc.) no evaluadas tras el ajuste.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Evaluación de preguntas de mercados de predicción históricos: el modelo puntúa opciones sobre mercados ya liquidados en el formato Kalshi, útil para analizar el comportamiento del modelo frente a resultados conocidos y calibrar estrategias de decisión.
- Investigación sobre optimizadores de memoria eficiente: sirve como caso reproducible para comparar BOGO frente a AdamW de 8 bits y LoRA en un ajuste completo de 8,49B parámetros en hardware de 24-48 GB.
- Benchmarking de ajuste fino en una sola GPU: el modelo y su receta permiten validar pipelines de entrenamiento en L40S, A10G o A100 con métricas de memoria, tiempo y coste documentadas.
- Análisis de generalización a temas no vistos: el conjunto de test incluye 3.567 preguntas sobre temas ausentes del entrenamiento, lo que permite estudiar la transferencia del ajuste fuera de la distribución de entrenamiento.
- Punto de partida para ajustes específicos de dominio: al conservar la configuración y el tokenizador del base, puede reutilizarse como checkpoint inicial para otras tareas de decisión con el mismo formato de petición.
- Estudio de calibración de probabilidades: las temperaturas de `decision.json` no se reajustaron tras el entrenamiento, lo que permite analizar el efecto del ajuste sobre la calibración de las puntuaciones.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test de Kalshi (33.712 preguntas sobre mercados liquidados, de las cuales las últimas 3.567 son de temas no vistos en entrenamiento) y un conjunto held-out de 1.024 preguntas del split dev (loss / accuracy). La precisión es la proporción de preguntas cuya opción de mayor puntuación coincide con el resultado liquidado.

| Modelo | Test (33.712) | Temas no vistos (3.567) | Held-out loss / accuracy (1.024) |
|---|---|---|---|
| Modelo base sin ajustar | 59,90% | 54,44% | 0,7334 / 63,28% |
| Siempre "no" y respuesta más común | 56,33% | No disponible | No disponible |
| Este modelo (BOGO, todos los pesos) | 63,05% | 57,05% | 0,6376 / 66,02% |
| AdamW con estado de 8 bits, todos los pesos | 63,17% | 57,28% | 0,6288 / 66,99% |
| Receta LoRA de NVIDIA sin modificar | 62,30% | 56,97% | 0,6399 / 66,31% |
| BOGO, ejecución anterior del mismo entrenamiento | 63,01% | 56,88% | 0,6398 / 65,53% |

El error estándar de una puntuación sobre las 33.712 preguntas es de aproximadamente 0,26 puntos. Los resultados corresponden a una única ejecución y una única semilla. No se evaluaron otras tareas del modelo base.

## Requisitos de hardware

- Inferencia en BF16: el modelo ocupa 17,0 GB en disco y pesos; se requiere VRAM suficiente para pesos más activaciones y caché KV (no se proporciona cifra exacta de VRAM de inferencia).
- GPU de entrenamiento documentadas: NVIDIA L40S (48 GB, pico de 28,7 GB con BOGO), NVIDIA A10G (24 GB, pico de 16,3 GB con BOGO y estado del optimizador en el host), NVIDIA A100 (80 GB).
- Cabe en GPU de consumo: no se indica; por tamaño de pesos (17 GB en BF16) encajaría en tarjetas de 24 GB en BF16, pero no hay datos confirmados en la información disponible.
- Despliegue: mediante `transformers` (pipeline `decision`) con `trust_remote_code=True` y Transformers 5.23.0 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento de entrenamiento: 2.830 tokens/s sostenidos en L40S; una época completa en 37,8 minutos (37,7 min en L40S, 33,2 min en A100, 108 min en A10G según las tasas de pilotos).
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Kalshi (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Nemotron-3.5-Decision-8B-Kalshi | 8,49B | No disponible | 63,05% | OpenMDW-1.1 | Hugging Face |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 (base) | 8,49B | No disponible | 59,90% | No disponible | Hugging Face |
| Nemotron-3.5-Decision-8B + AdamW 8-bit (todos los pesos) | 8,49B | No disponible | 63,17% | No disponible | No publicado como checkpoint |
| Nemotron-3.5-Decision-8B + LoRA de NVIDIA | 8,49B (adaptadores) | No disponible | 62,30% | No disponible | No publicado como checkpoint |

La comparación se limita al mismo modelo base y a las variantes de entrenamiento evaluadas por el autor; no se dispone de datos de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Entrenado para una única tarea: preguntas sobre mercados de predicción en el formato del dataset Kalshi; no se ha evaluado fuera de ella.
- Una época completa supera el mínimo de pérdida en held-out: en las ejecuciones de BOGO la pérdida mínima se alcanzó aproximadamente a un cuarto de la época (en AdamW, hacia la mitad) y después aumentó; las puntuaciones reportadas son del final de la época.
- AdamW con estado de 8 bits alcanzó una pérdida en held-out inferior (0,6288) a la de la ejecución anterior de BOGO (0,6398), aunque en test ambos están a menos de 0,2 puntos.
- Las probabilidades por opción usan las temperaturas del modelo base (`decision.json`) sin reajustar tras el entrenamiento.
- Entrenado con mercados históricos ya liquidados: no constituye asesoramiento financiero ni una previsión de mercados en vivo.
- Resultados de una única ejecución con una única semilla; el error estándar en test es de unos 0,26 puntos.
- Se aplican las limitaciones y notas de seguridad del modelo base.
- Idioma limitado al inglés.
- Licencia OpenMDW-1.1: deben revisarse sus términos para uso comercial.
- No se han medido las capacidades del modelo base ajenas a la tarea de decisión tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Nemotron-3.5-Decision-8B-Kalshi
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/fireworks-ai/kalshi-decision-v1

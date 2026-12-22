# alejandroele/hodl-lite-v2

## Resumen

HODL Lite V2 es un modelo experimental derivado de zils-ai/z3-lite-weekly (semana 2026-W52), a su vez basado en Qwen3.5-0.8B. Lo publica el usuario alejandroele en Hugging Face y está orientado a tareas de decisión dentro del pool d3-lite de la subred SN127 de Bittensor. El modelo se evalúa con el readout fijo y el preprocesado definidos por dicho pool, por lo que su uso está pensado para ese entorno concreto más que para aplicaciones generales.

La modificación respecto al modelo base es acotada: el 21 de diciembre de 2026 se actualizó la proyección down del MLP final del bloque de lenguaje mediante una actualización de bajo rango entrenada con tareas sintéticas de decisión en inglés y español. La torre de visión no se ha modificado y los tensores resultantes están en BF16. Con 852.985.920 parámetros y un repositorio de 1,7 GB, es un modelo pequeño, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de visión (Qwen3.5, según tags y model card) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponibles (entrenamiento sintético de decisión en inglés y español según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo parte de zils-ai/z3-lite-weekly, un derivado de Qwen3.5-0.8B, y conserva su arquitectura de transformer multimodal con torre de visión. La única modificación documentada es la sustitución de la proyección down del MLP final del bloque de lenguaje por una actualización de bajo rango, entrenada sobre tareas sintéticas de decisión en inglés y español. La torre de visión queda intacta y los tensores resultantes se almacenan en BF16.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset sintético, ni si se emplearon técnicas de RLHF o DPO. El tag `custom_code` indica que la carga del modelo requiere código personalizado del repositorio, probablemente por la definición de la arquitectura Qwen3.5.

## Capacidades

- Generación de texto y capacidades heredadas del modelo base Qwen3.5-0.8B (no detalladas para esta variante).
- Tareas de decisión sintéticas en inglés y español, que son el objetivo declarado del ajuste.
- Capacidades multimodales por la torre de visión heredada, no modificada en esta versión.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades multilingües: no disponibles más allá de la mención a inglés y español en el entrenamiento.

## Casos de uso

- Evaluación en el pool d3-lite de SN127 (Bittensor): el modelo está diseñado para ser evaluado con el readout fijo y el preprocesado del pool, por lo que su uso principal es participar en esa competición concreta.
- Clasificación o decisión binaria sobre entradas de texto en inglés y español: el ajuste de bajo rango se entrenó con tareas sintéticas de decisión, por lo que puede emplearse como clasificador ligero en esos idiomas.
- Prototipado de agentes de decisión de bajo coste: con menos de 1.000 millones de parámetros, cabe en GPUs de consumo y permite iterar rápidamente sobre pipelines de decisión.
- Investigación sobre actualizaciones de bajo rango: sirve como ejemplo reproducible de cómo modificar una única proyección de un modelo base sin reentrenarlo por completo.
- Experimentación multimodal ligera: al conservar la torre de visión de Qwen3.5-0.8B, puede usarse para tareas de visión-lenguaje básicas en entornos con recursos limitados (no evaluado en esta variante).
- Base para fine-tuning posterior en tareas de decisión específicas: su tamaño reducido y licencia Apache 2.0 facilitan adaptarlo a dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB de pesos más overhead de activaciones y contexto; cómodo en GPUs con 4 GB o más.
- En cuantización de 8 bits: alrededor de 0,9 GB; en 4 bits: alrededor de 0,5 GB (estimación basada en el número de parámetros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers con `trust_remote_code=True` (por el tag `custom_code`); vLLM, llama.cpp, Ollama o TGI no están confirmados como compatibles con esta arquitectura concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HODL Lite V2 | 852.985.920 | no disponible | Apache 2.0 | Hugging Face (10 descargas) |
| Qwen3.5-0.8B | ~0,8B (según model card) | no disponible | no disponible en esta ficha | Hugging Face |
| zils-ai/z3-lite-weekly | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos mencionados en la información proporcionada; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Los resultados experimentales en tareas sintéticas de decisión pueden depender del fraseo de las entradas.
- No se ha realizado una evaluación independiente ni se declara idoneidad para decisiones de alto impacto.
- El modelo está pensado para el readout y preprocesado fijos del pool d3-lite; fuera de ese entorno su comportamiento no está validado.
- Requiere `trust_remote_code=True` por el tag `custom_code`, lo que implica ejecutar código del repositorio al cargar el modelo.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y avisos de licencia; no se documentan restricciones adicionales.
- Idiomas: solo se menciona entrenamiento sintético en inglés y español; el soporte real en otros idiomas no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/alejandroele/hodl-lite-v2
- Modelo base: https://huggingface.co/zils-ai/z3-lite-weekly/tree/bb5bd8fd336b8333165aa4f30a0b3c5b7e80a829

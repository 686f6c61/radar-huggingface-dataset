# Charlie320/zils-mini-t2k

## Resumen

zils-mini-t2k es un ajuste fino del modelo Qwen/Qwen3.5-4B publicado por el usuario Charlie320 en Hugging Face. Forma parte del ecosistema Zils, un conjunto de modelos de decisión orientados al pool de "soup" `d3-mini` de la subred 127 de Bittensor. El modelo se distribuye como un "body" (cuerpo) dentro de esa arquitectura de ensamblaje, con pesos en BF16 y una torre de visión heredada del modelo padre.

El modelo parte de una media uniforme de los dos cuerpos actuales del pool z3-mini junto con el cuerpo de linaje propio zils-mini-hg3, sobre la que se aplica un único entrenamiento LoRA de rango 64 (learning rate 5e-5, dos épocas) que posteriormente se fusiona. Los datos de entrenamiento consisten en ítems de decisión en formato de examen generados con la receta pública de autoría de Zils, a partir de filas de datasets públicos y respuestas del profesor relay de Zils.

Con 4.539.265.536 parámetros y un tamaño de repositorio de 9,1 GB, el modelo se posiciona en la gama de 4B con licencia Apache 2.0. Su relevancia radica en su pertenencia a un pipeline de modelos de decisión dentro de Bittensor, un caso de uso emergente que combina ajuste fino eficiente (LoRA) con ensamblaje de modelos (model soup) para tareas de evaluación y decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), con torre de visión heredada del padre |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4.500 millones de parámetros. La innovación principal no reside en la arquitectura base, sino en el proceso de ensamblaje: se parte de una media uniforme de tres cuerpos (los dos cuerpos actuales del pool z3-mini y el cuerpo de linaje propio zils-mini-hg3), sobre la que se ejecuta un ajuste LoRA de rango 64 con learning rate 5e-5 durante dos épocas, que después se fusiona en los pesos. Los pesos de lenguaje están entrenados y la torre de visión se hereda del modelo padre.

Los datos de entrenamiento son ítems de decisión en formato de examen, redactados con la receta pública de autoría de Zils (`scripts/author_exam.py`) por Claude Opus y por un modelo abierto local. Provienen de filas de datasets públicos: splits de entrenamiento para las familias de tareas conocidas y, para las tareas de nuevo dominio, filas de los pools públicos listados en dicha receta (archivos de tareas de BIG-bench y splits de otros datasets públicos, en su mayoría de validación/test retenidos; se excluyeron las tareas de BIG-bench usadas en los exámenes semilla públicos), además de las respuestas del profesor relay de Zils. No se usaron ítems de exámenes de validador ni ítems semilla públicos. El repositorio contiene solo pesos.

## Capacidades

- Generación de texto y razonamiento sobre la base de Qwen3.5-4B.
- Capacidades de visión gracias a la torre de visión heredada del modelo padre.
- Modelo de decisión: entrenado específicamente para responder ítems en formato de examen y tareas de decisión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación automatizada de modelos de decisión: el modelo puede emplearse como "cuerpo" dentro del pool d3-mini de Bittensor para responder ítems de examen y contribuir a la puntuación del pool.
- Investigación en model souping: sirve como ejemplo reproducible de cómo fusionar varios cuerpos mediante media uniforme y un LoRA posterior para estudiar el efecto del ensamblaje en el rendimiento.
- Ajuste fino eficiente con LoRA: el pipeline documentado (rango 64, lr 5e-5, dos épocas, fusión posterior) puede replicarse para experimentar con adaptaciones de bajo coste sobre modelos de 4B.
- Tareas de decisión con formato de examen: útil para prototipar sistemas que deban elegir entre opciones en preguntas estructuradas, aprovechando el entrenamiento específico en ítems de examen.
- Procesamiento multimodal básico: la torre de visión heredada permite experimentar con entradas de imagen junto a texto, aunque sin garantías de rendimiento específico.
- Generación de datos sintéticos de examen: el modelo puede usarse para redactar ítems de decisión siguiendo la receta de autoría de Zils, como generador auxiliar en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 12-16 GB en BF16 para contexto moderado).
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para BF16; RTX 4090 (24 GB) y RTX 3090 (24 GB) para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en cuantización, y en 24 GB en BF16.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son opciones plausibles dado el formato safetensors y la arquitectura Qwen, aunque no se confirman en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-t2k | 4.539 M | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (padre) | ~4 B | No disponible | No disponible | Hugging Face |
| zils-mini-hg3 (cuerpo de linaje) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: diseñado para el pool de soup d3-mini de Bittensor, por lo que su rendimiento fuera de ese contexto no está validado.
- Sesgos: no documentados por el autor; al entrenarse con datos generados por Claude Opus y un modelo abierto local, puede heredar sesgos de esos generadores.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 4B; no se han publicado evaluaciones específicas.
- Limitaciones de contexto e idioma: no disponibles; no se confirma el soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte de que el repositorio contiene solo pesos y que deben revisarse los términos de los datasets de origen antes de reutilizarlos.
- Caveat de producción: al ser un ajuste LoRA fusionado sobre una media de modelos, la reproducibilidad exacta del ensamblaje depende de los cuerpos originales del pool, que pueden cambiar.
- Sin métricas publicadas: no hay benchmarks ni evaluaciones independientes que respalden su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-t2k
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuerpo de linaje zils-mini-hg3: https://huggingface.co/Charlie320/zils-mini-hg3
- Cuerpo zils-mini-s3l: https://huggingface.co/Charlie320/zils-mini-s3l
- Cuerpo jaysun007/zils-mini-body-m10: https://huggingface.co/jaysun007/zils-mini-body-m10

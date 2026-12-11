# Charlie320/zils-mini-t2p

## Resumen

zils-mini-t2p es un modelo de decisión de 4.539.265.536 parámetros publicado por el usuario Charlie320 en Hugging Face, derivado de Qwen/Qwen3.5-4B mediante un proceso de fine-tuning tipo "soup" (promediado de pesos más fusión de un LoRA). Forma parte del pool de modelos denominado Zils `d3-mini`, asociado a la subred 127 de Bittensor, y está diseñado específicamente para tareas de decisión en formato de examen, no como un modelo conversacional de propósito general.

El modelo parte de una media uniforme de dos cuerpos del pool z3-mini junto con el cuerpo propio zils-mini-p16, sobre la que se aplicó un único entrenamiento LoRA de rango 64 (learning rate 5e-5, una época) que posteriormente se fusionó en los pesos base. Los datos de entrenamiento consisten en ítems de decisión en formato de examen generados con la receta pública de autoría de Zils, a partir de filas de datasets públicos y respuestas de un profesor relay también público.

La relevancia de esta ficha es acotada: se trata de un modelo experimental con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y sin datos de benchmarks publicados. Su interés principal reside en documentar el ecosistema de modelos de subred de Bittensor y las técnicas de model souping aplicadas a un modelo base Qwen de 4B, más que en su uso productivo inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, con torre de visión heredada del modelo padre) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.500 millones de parámetros, e incorpora una torre de visión heredada del modelo padre, lo que sugiere capacidades multimodales de entrada visual, aunque la model card no detalla la configuración exacta de dicha torre. El layout se describe como "chassis", un término propio del ecosistema Zils que no se especifica con más detalle en la información disponible.

El entrenamiento combina tres fuentes de pesos: los dos cuerpos actuales del pool z3-mini y el cuerpo zils-mini-p16, promediados de forma uniforme, seguido de un LoRA de rango 64 con learning rate 5e-5 durante una época, fusionado posteriormente en el modelo resultante. Los datos de entrenamiento son ítems de decisión en formato de examen generados por Claude Opus y por un modelo abierto local mediante la receta pública `scripts/author_exam.py`, a partir de splits de entrenamiento de familias de tareas conocidas y de pools de tareas de nuevo dominio (archivos de tareas BIG-bench y splits de validación/test de otros datasets públicos, excluyendo las tareas BIG-bench usadas en los exámenes semilla públicos), más respuestas del profesor relay público de Zils. No se usaron ítems de exámenes de validador ni ítems semilla públicos. No se menciona RLHF ni DPO.

## Capacidades

- Generación de respuestas a ítems de decisión en formato de examen, que es la tarea principal para la que fue entrenado.
- Razonamiento sobre tareas de familias conocidas y de nuevos dominios cubiertas por los pools públicos de BIG-bench y otros datasets.
- Procesamiento de entrada visual gracias a la torre de visión heredada del modelo padre, aunque no se detallan las capacidades concretas.
- Capacidades de lenguaje heredadas de Qwen/Qwen3.5-4B, sin que la model card las enumere explícitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluación de modelos de decisión en subredes Bittensor: el modelo puede desplegarse como cuerpo candidato en el pool `d3-mini` de la subred 127 y compararse con otros cuerpos mediante los exámenes del validador, ya que su formato de salida está alineado con esa tarea.
- Investigación sobre model souping: sirve como caso de estudio reproducible de promediado uniforme de pesos más fusión de LoRA de rango 64 sobre un modelo base Qwen de 4B, útil para estudiar el efecto de estas técnicas en el rendimiento downstream.
- Generación de ítems de examen sintéticos: aunque el modelo está entrenado para responder, su familiaridad con el formato de la receta `author_exam.py` permite usarlo como referencia al validar pipelines de autoría de datos de decisión.
- Pruebas de pipelines de inferencia multimodal: al incluir torre de visión, puede emplearse para verificar el correcto funcionamiento de servidores de inferencia con entradas de imagen y texto en modelos de 4B.
- Experimentos de alineación en dominios acotados: el modelo permite estudiar cómo un fine-tuning LoRA de una sola época sobre datos de examen afecta al comportamiento de un modelo base, sin necesidad de reentrenar desde cero.
- Docencia y divulgación sobre ecosistemas de modelos abiertos: sirve como ejemplo concreto de las prácticas de publicación (pesos safetensors, licencia Apache 2.0, herencia de modelo base) en comunidades de subredes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV, por lo que se recomienda un mínimo de 12-16 GB de VRAM.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,5-5 GB para pesos; en 4 bits, alrededor de 2,5-3 GB, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con concurrencia; RTX 4090, RTX 3090 o RTX A6000 para uso individual en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para pesos convertidos a GGUF (no publicados), así como transformers con PyTorch para BF16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-t2p | 4.539.265.536 | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Fine-tune de decisión sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B | ~4B (no confirmado) | no disponible | no disponible en la informacion | Hugging Face | Modelo base del que deriva |
| Charlie320/zils-mini-p16 | no disponible | no disponible | no disponible en la informacion | Hugging Face | Cuerpo del pool usado en el promediado |
| jaysun007/zils-mini-body-m10 | no disponible | no disponible | no disponible en la informacion | Hugging Face | Cuerpo del pool usado en el promediado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción ni validación externa.
- No se han publicado resultados de benchmarks, por lo que se desconoce su rendimiento real frente a alternativas.
- El entrenamiento se limita a ítems de decisión en formato de examen; su comportamiento fuera de ese formato no está caracterizado.
- Riesgo de alucinación no evaluado; al derivar de un modelo de 4B, es esperable una tasa de error mayor que en modelos de mayor tamaño.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no especificados; no se garantiza un buen rendimiento en castellano.
- Longitud de contexto: no especificada; no debe asumirse la del modelo base sin verificación.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte de que este repositorio contiene solo pesos y de que deben revisarse los términos de los datasets de origen antes de reutilizarlos.
- La torre de visión se hereda del modelo padre sin que se detalle su entrenamiento o ajuste; su calidad no está garantizada.
- No se han publicado pesos cuantizados oficiales; cualquier conversión a GGUF o GPTQ corre por cuenta del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Charlie320/zils-mini-t2p
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuerpo del pool jaysun007/zils-mini-body-m10: https://huggingface.co/jaysun007/zils-mini-body-m10
- Cuerpo del pool Charlie320/zils-mini-s3l: https://huggingface.co/Charlie320/zils-mini-s3l
- Cuerpo del pool Charlie320/zils-mini-p16: https://huggingface.co/Charlie320/zils-mini-p16
- Receta de autoría de exámenes (referenciada en la model card): `scripts/author_exam.py` (no se proporciona URL directa)
- Subred 127 de Bittensor (Zils): no se proporciona URL directa en la información disponible

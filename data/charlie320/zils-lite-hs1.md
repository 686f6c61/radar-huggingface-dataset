# Charlie320/zils-lite-hs1

## Resumen

zils-lite-hs1 es un fine-tune de Qwen/Qwen3.5-0.8B publicado por el usuario Charlie320 (organización Zils) como "cuerpo" (body) del pool de modelos tipo soup denominado d3-lite, asociado a la subred 127 de Bittensor. El modelo parte del cuerpo base vllm-sr/d3-lite y se obtiene mediante un promedio uniforme de pesos de cuatro fine-tunes: dos fine-tunes completos (con cross-entropy suave más término Brier, filas de anclaje KL hacia el modelo de partida y learning rate de 4e-6, aproximadamente 1,3 horas cada uno) y dos fine-tunes LoRA de rango 32 (una época, learning rate de 1e-4). El resultado se distribuye en BF16 con los pesos de lenguaje entrenados y la torre de visión heredada del modelo padre.

El modelo está etiquetado como "decision-model" y "soup-body", lo que indica que su propósito es servir como componente evaluable dentro de un mecanismo de decisión tipo examen, no como un asistente conversacional de propósito general. El entrenamiento se realizó sobre ítems de decisión en formato de examen generados con la receta pública de autoría de Zils (scripts/author_exam.py) a partir de filas de datasets públicos, incluyendo tareas de BIG-bench y respuestas de un profesor de relay público. No se utilizaron ítems de validadores ni ítems semilla públicos.

Con 852.985.920 parámetros y un repositorio de 1,7 GB, es un modelo pequeño orientado a inferencia económica. Su relevancia actual es acotada: se trata de un artefacto de investigación dentro de un ecosistema de subred descentralizada, con cero descargas y cero "likes" en el momento de la consulta, y sin model card que documente benchmarks, idiomas o pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B, con torre de visión del padre) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,85 mil millones de parámetros, al que se añade una torre de visión heredada del modelo padre. El modelo se construye como un "soup": promedio uniforme de los pesos de cuatro fine-tunes independientes del cuerpo base vllm-sr/d3-lite. Dos de ellos son fine-tunes completos entrenados con una combinación de cross-entropy suave y pérdida Brier, con filas de anclaje KL hacia el modelo de partida para limitar la deriva, learning rate de 4e-6 y una duración de aproximadamente 1,3 horas cada uno. Los otros dos son adaptadores LoRA de rango 32 entrenados durante una época con learning rate de 1e-4.

Los datos de entrenamiento consisten en ítems de decisión en formato de examen generados por Claude Opus y por un modelo abierto local, siguiendo la receta pública scripts/author_exam.py de Zils. Las filas de origen provienen de splits de entrenamiento de familias de tareas conocidas y, para las tareas de dominio nuevo, de pools públicos de tareas de dominio nuevo listados en dicha receta (archivos de tareas de BIG-bench y splits de otros datasets públicos, en su mayoría de validación y test reservados), excluyendo las tareas de BIG-bench ya usadas en los exámenes semilla públicos. Se añadieron además respuestas del profesor de relay público de Zils. No se emplearon ítems de exámenes de validadores ni ítems semilla públicos. No se documenta el número total de tokens de entrenamiento ni la composición porcentual del dataset.

## Capacidades

- Generación de texto y razonamiento de base heredados de Qwen3.5-0.8B, sin documentación específica de rendimiento tras el fine-tune.
- Clasificación y decisión en formato de examen: el modelo está entrenado explícitamente sobre ítems de decisión, por lo que su salida esperada es una elección entre opciones, no texto libre.
- Procesamiento de visión: incorpora la torre de visión del modelo padre, aunque no se documenta si los pesos de visión fueron reentrenados (la model card indica que solo se entrenaron los pesos de lenguaje).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de mecanismos de consenso en subredes descentralizadas: el modelo sirve como cuerpo candidato del pool d3-lite de la subred 127 de Bittensor, donde se compara su tasa de acierto en exámenes de decisión frente a otros cuerpos del pool; su tamaño de 0,85 mil millones permite ejecutar muchos candidatos en paralelo con coste reducido.
- Clasificación de ítems de opción múltiple en pipelines de evaluación automatizada: al estar entrenado con cross-entropy suave y Brier, produce distribuciones de probabilidad calibradas sobre las opciones, útiles para agregar votos ponderados por confianza.
- Investigación sobre calibración de modelos pequeños: la inclusión de la pérdida Brier y del anclaje KL lo convierte en un sujeto adecuado para estudiar cómo afecta la calibración a la precisión en tareas de decisión con opciones cerradas.
- Destilación y comparación de profesores: al haberse entrenado con respuestas de un profesor de relay público y de Claude Opus, puede usarse para medir la transferencia de comportamiento de distintos profesores a un modelo de 0,85 mil millones.
- Prototipado de bajo coste en entornos con GPU de consumo: con 852 millones de parámetros en BF16 (aproximadamente 1,7 GB de pesos), cabe en GPUs consumer de 8 GB o más, lo que permite iterar sobre la receta de autoría de exámenes sin infraestructura dedicada.
- Estudio de técnicas de model soup: el repositorio documenta explícitamente la composición del promedio (dos fine-tunes completos y dos LoRA), por lo que sirve como caso reproducible para analizar el efecto del promediado de pesos sobre el rendimiento en tareas de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,9 GB para pesos; en 4 bits, alrededor de 0,5 GB. No se documentan cuantizaciones oficiales publicadas.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM es suficiente en BF16; para despliegue en servidor, A100 o H100 resultan sobredimensionadas para un modelo de este tamaño y solo se justifican por agregación de muchas instancias.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes con 8 GB o más.
- Opciones de despliegue: vLLM (el modelo base se distribuye desde el espacio vllm-sr, lo que sugiere compatibilidad con vLLM), llama.cpp y Ollama previa conversión a GGUF, y TGI. No se documenta compatibilidad explícita con ninguno de ellos para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-hs1 | 852.985.920 | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Fine-tune de decisión sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B | aproximadamente 0,8 mil millones | no disponible | no disponible en la informacion | Hugging Face | Modelo base; capacidades generales de texto y visión |
| vllm-sr/d3-lite | no disponible | no disponible | Apache-2.0 | Hugging Face | Cuerpo base del pool; punto de partida del fine-tune |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse sobre ítems generados por Claude Opus y un modelo abierto local a partir de datasets públicos, puede heredar sesgos de esos generadores y de las filas de origen.
- Riesgo de alucinación: el modelo está especializado en tareas de decisión con opciones cerradas; fuera de ese formato, su comportamiento no está validado y la generación libre puede ser poco fiable.
- Limitaciones de contexto e idioma: la model card no declara longitud de contexto ni idiomas soportados; no debe asumirse un rendimiento multilingüe.
- Restricciones de licencia: los pesos se distribuyen bajo Apache-2.0, pero la model card advierte explícitamente de que el repositorio contiene solo pesos y de que deben comprobarse los términos de los datasets de origen antes de reutilizarlos. Los ítems de examen generados con la receta de Zils pueden estar sujetos a condiciones adicionales.
- Caveat para producción: con cero descargas y cero "likes", sin benchmarks publicados y sin pipeline declarado, el modelo no tiene validación externa. No se recomienda su uso en producción sin una evaluación propia sobre el dominio objetivo.
- Trazabilidad: la model card está redactada en inglés y no documenta el número de tokens de entrenamiento, la composición del dataset ni los hiperparámetros completos de los cuatro fine-tunes promediados.
- Uso previsto acotado: está diseñado como cuerpo de un pool de modelos para una subred de Bittensor, no como asistente general; emplearlo fuera de ese contexto requiere verificación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-lite-hs1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuerpo base del pool: https://huggingface.co/vllm-sr/d3-lite

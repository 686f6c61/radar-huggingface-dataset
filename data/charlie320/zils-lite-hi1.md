# Charlie320/zils-lite-hi1

## Resumen

zils-lite-hi1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B, publicado por el usuario Charlie320 en Hugging Face. Se presenta como un "body" (cuerpo de pesos) para el pool de mezclas denominado Zils `d3-lite`, asociado a la subred 127 de Bittensor. El modelo parte del cuerpo base internlm/Intern-Decision-0.8B y se entrena en un esquema de dos etapas para tareas de decisión en formato de examen.

El interés del modelo radica en su enfoque de entrenamiento: no es un modelo conversacional generalista, sino un ajuste orientado a producir respuestas de tipo decisión (elección entre opciones) con una función de pérdida que combina entropía cruzada y pérdida de Brier, además de un anclaje KL al modelo de partida para preservar capacidades. Con 852.985.920 parámetros y pesos en BF16, es un modelo pequeño que puede ejecutarse en hardware de consumo.

Es relevante en el contexto de la experimentación con modelos de decisión ligeros y de los ecosistemas de subredes de Bittensor, donde los "bodies" se combinan en "soups" (mezclas de pesos) para producir modelos evaluados por validadores. La información pública disponible es escasa y proviene casi exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B); incluye torre de visión heredada del modelo padre |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Qwen/Qwen3.5-0.8B, ajustado sobre el cuerpo base internlm/Intern-Decision-0.8B (Apache-2.0). Segun la model card, conserva la torre de visión del modelo padre y entrena únicamente los pesos de lenguaje en el denominado "chassis layout". El entrenamiento se realizó en dos etapas: la primera consistió en un ajuste fino completo de todas las capas de lenguaje con tasa de aprendizaje 4e-6, programación coseno, aproximadamente 234.000 filas, pérdida de entropía cruzada combinada con pérdida de Brier y un anclaje KL al cuerpo de partida sobre 40.000 filas amplias. La segunda etapa aplicó una época de LoRA (rango 32, alpha 64, tasa 2e-4) sobre 4.100 ítems en formato de examen, con los pesos fusionados posteriormente. El cuerpo final es la media uniforme de los pesos de ambas etapas.

Los datos de entrenamiento son ítems de decisión en formato de examen generados con la receta pública de autoría de Zils (scripts/author_exam.py) por Claude Opus y por un modelo abierto local, a partir de filas de conjuntos de datos públicos: particiones de entrenamiento para las familias de tareas conocidas y filas de pools públicos de tareas de nuevo dominio (archivos de tareas de BIG-bench y particiones de otros conjuntos, mayoritariamente validación/test reservados). Se excluyeron las tareas de BIG-bench usadas por los exámenes semilla públicos y no se emplearon ítems de exámenes de validadores ni ítems semilla públicos. El autor indica que el repositorio contiene solo pesos y que deben revisarse los términos de los conjuntos de datos de origen antes de su reutilización.

## Capacidades

- Generación de respuestas en formato de decisión (selección entre opciones tipo examen), que es la tarea principal para la que fue entrenado.
- Razonamiento de opción múltiple sobre familias de tareas conocidas y de nuevo dominio, segun la composicion de los datos de entrenamiento.
- Procesamiento de lenguaje natural heredado del modelo base Qwen/Qwen3.5-0.8B, aunque el ajuste está orientado a decisión y no a conversación general.
- Capacidades de visión potenciales por la torre de visión heredada del padre; no se detalla su funcionamiento ni su calidad en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multietapa: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Evaluación de modelos de decisión en subredes de Bittensor: el modelo está diseñado como "body" para el pool Zils `d3-lite` de la subred 127, por lo que su uso natural es participar en mezclas de pesos evaluadas por validadores.
- Experimentación con mezclas de pesos (model soups): al ser un cuerpo intermedio, puede combinarse con otros cuerpos del mismo pool para estudiar el efecto de la media uniforme de pesos en el rendimiento de decisión.
- Clasificación y selección de opciones en entornos de bajo cómputo: con menos de 1.000 millones de parámetros y pesos BF16, puede desplegarse en una GPU de consumo para tareas de elección múltiple.
- Investigación sobre funciones de pérdida: su combinación de entropía cruzada, pérdida de Brier y anclaje KL lo hace útil como caso de estudio para comparar objetivos de entrenamiento en tareas de decisión.
- Generación de datos sintéticos de examen: el modelo puede emplearse para producir ítems de decisión en el mismo formato con el que fue entrenado, útil para aumentar conjuntos de evaluación.
- Reproducción de experimentos de ajuste fino en dos etapas: sirve como referencia para estudiar el efecto de un ajuste completo seguido de LoRA fusionado y media de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB solo para los pesos (852.985.920 parámetros × 2 bytes), más memoria para activaciones y caché KV; en la práctica, entre 2 y 4 GB según la longitud de contexto y el lote.
- En cuantización de 8 bits, el peso se reduce a aproximadamente 0,9 GB; en 4 bits, a unos 0,45 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU de consumo con al menos 4-6 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, con holgura en modelos con 8 GB o más.
- Opciones de despliegue: al publicarse solo en safetensors y sin pipeline declarado, se requiere cargarlo con bibliotecas compatibles con transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la conversión a GGUF no está disponible de forma oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-hi1 | 852.985.920 | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | no disponible | no disponible en la informacion | Hugging Face |
| internlm/Intern-Decision-0.8B (cuerpo de partida) | ~0,8B | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en tareas de decisión en formato de examen; su rendimiento en conversación general, código o matemáticas no está documentado y probablemente sea limitado tras el ajuste.
- Riesgo de alucinación y de sobreajuste al formato de examen: al entrenarse con ítems generados por modelos, puede reproducir sesgos o errores de esos generadores.
- No se documentan sesgos conocidos, idiomas soportados ni evaluación de seguridad.
- La licencia apache-2.0 permite uso comercial, pero el autor advierte de que deben revisarse los términos de los conjuntos de datos de origen antes de reutilizar los pesos.
- El repositorio contiene solo pesos; no se incluyen scripts de inferencia, tokenizador propio ni configuración de pipeline, lo que complica el despliegue directo.
- El modelo tiene 0 descargas y 0 likes, y no hay evidencia pública de validación independiente; su calidad no está contrastada fuera del ecosistema Zils.
- La fecha de creación indicada (2026) y la referencia a Qwen3.5 deben tomarse como datos de la ficha original, no verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-lite-hi1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuerpo de partida: https://huggingface.co/internlm/Intern-Decision-0.8B

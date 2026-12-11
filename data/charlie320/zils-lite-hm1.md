# Charlie320/zils-lite-hm1

## Resumen

zils-lite-hm1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B publicado por el usuario Charlie320 en Hugging Face. Se presenta como un "body" (cuerpo de pesos) para el pool de modelos tipo soup denominado `d3-lite`, asociado a la subred 127 de Bittensor, una red descentralizada de entrenamiento de IA. El modelo parte del cuerpo base Maincode/Matilda-Decision-v1-Edge y se especializa en tareas de decisión en formato de examen (exam-format decision items).

El modelo tiene 852.985.920 parámetros (aproximadamente 0,85 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 1,7 GB, lo que sugiere pesos en BF16. La arquitectura subyacente es la de Qwen3.5-0.8B, un transformer denso, e incluye una torre de visión heredada del modelo padre. Se entrenó en dos etapas: un ajuste fino completo de todas las capas de lenguaje seguido de un LoRA fusionado, con un promedio uniforme de pesos entre ambas etapas.

La relevancia de este modelo es acotada: se trata de un artefacto experimental dentro de un ecosistema de subred (Bittensor subnet 127) orientado a modelos de decisión, con cero descargas y cero likes en el momento de la consulta. No dispone de pipeline declarado ni de idiomas especificados en la model card, y su utilidad práctica está ligada al ecosistema Zils más que a un uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Qwen/Qwen3.5-0.8B) con torre de visión heredada del modelo padre |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,85 mil millones de parámetros, en el "chassis layout" del ecosistema Zils, con pesos de lenguaje entrenados y la torre de visión tomada del modelo padre. El entrenamiento se realizó en dos etapas sobre el cuerpo base Maincode/Matilda-Decision-v1-Edge (Apache-2.0). La etapa 1 consistió en un ajuste fino completo de todas las capas de lenguaje con tasa de aprendizaje 4e-6, programación coseno, aproximadamente 234.000 filas, función de pérdida de entropía cruzada combinada con Brier loss y un ancla KL hacia el cuerpo de partida sobre 40.000 filas amplias. La etapa 2 aplicó una época de LoRA con rango 32, alpha 64 y tasa 2e-4 sobre 4.100 ítems en formato de examen, fusionada posteriormente. Los pesos finales son el promedio uniforme de los pesos de la etapa 1 y la etapa 2.

Los datos de entrenamiento son ítems de decisión en formato de examen generados con la receta pública de autoría de Zils (`scripts/author_exam.py`) por Claude Opus y por un modelo abierto local, a partir de filas de conjuntos de datos públicos: particiones de entrenamiento de las familias de tareas conocidas y, para las tareas de nuevo dominio, filas de los pools públicos de tareas de nuevo dominio listados en dicho script (archivos de tareas BIG-bench y particiones de otros conjuntos públicos, mayoritariamente validación/test reservados; se excluyeron las tareas BIG-bench usadas en los exámenes semilla públicos), además de respuestas del profesor relay público de Zils. No se usaron ítems del examen del validador ni ítems semilla públicos. El repositorio contiene solo pesos; deben revisarse los términos de los conjuntos de datos de origen antes de su reutilización.

## Capacidades

- Generación de texto y razonamiento dentro del dominio de tareas de decisión en formato de examen (exam-format decision items), que es el objetivo declarado del ajuste.
- Capacidad de visión heredada de la torre del modelo padre (Qwen3.5-0.8B), aunque no se documenta su rendimiento tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no especifica idiomas.
- Capacidades especiales (modo thinking, audio): no disponibles. La model card no menciona etiquetas think ni modalidades adicionales.

## Casos de uso

- Evaluación de modelos de decisión en el ecosistema Zils: el modelo sirve como cuerpo candidato para el pool `d3-lite` de la subred 127 de Bittensor, donde se compara su rendimiento frente a otros cuerpos en tareas de examen estandarizadas.
- Investigación sobre ajuste fino con pérdida combinada: el uso de entropía cruzada más Brier loss con ancla KL permite estudiar cómo afecta esta combinación a la calibración de probabilidades en tareas de decisión, un caso de interés para investigadores que trabajan en calibración.
- Estudio de promediado de pesos (model soup): al ser el promedio uniforme de dos etapas de entrenamiento (full fine-tune y LoRA fusionado), es un caso concreto para analizar el efecto del weight averaging en modelos pequeños.
- Prototipado de clasificación/decisión de bajo coste: con menos de mil millones de parámetros y 1,7 GB en BF16, puede ejecutarse en hardware modesto para experimentos de decisión sobre ítems tipo examen.
- Base para experimentos de destilación o ajuste posterior: al estar bajo licencia Apache-2.0 y en safetensors, puede servir como punto de partida para fine-tunes adicionales en tareas de decisión, siempre revisando los términos de los datos de origen.
- Análisis de linaje de modelos en subredes descentralizadas: permite estudiar cómo se compone un cuerpo a partir de un modelo base generalista (Qwen3.5-0.8B) y un cuerpo específico de decisión (Matilda-Decision-v1-Edge) dentro de un pipeline de dos etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 852.985.920 parámetros ocupan aproximadamente 1,7 GB de pesos, por lo que se necesitan en torno a 2-3 GB de VRAM incluyendo overhead de activaciones y contexto. En cuantización de 8 bits bajaría a ~0,9 GB y en 4 bits a ~0,5 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o más de VRAM es suficiente para BF16; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para despliegue en servidor, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer con 4 GB o más de VRAM.
- Opciones de despliegue: al ser safetensors con arquitectura Qwen, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión). No se documentan recetas oficiales de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-hm1 | 852.985.920 | No disponible | Apache-2.0 | Hugging Face (0 descargas) | Ajuste de decisión sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B | ~0,8B (no confirmado en la informacion) | No disponible | No disponible en la informacion | Hugging Face | Modelo base generalista del que deriva |
| Maincode/Matilda-Decision-v1-Edge | No disponible | No disponible | Apache-2.0 | Hugging Face | Cuerpo de partida del ajuste |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en ítems de decisión en formato de examen; su rendimiento en tareas generales de lenguaje no está documentado y probablemente sea inferior al de su base Qwen3.5-0.8B tras el ajuste.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo pequeño y ajustado en un dominio estrecho, la generación fuera de dominio puede ser poco fiable.
- Sesgos conocidos: no documentados. Los datos de entrenamiento provienen de conjuntos públicos y de respuestas generadas por Claude Opus y un modelo abierto local, lo que puede introducir sesgos de esos generadores.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están especificados en la model card.
- Restricciones de licencia: los pesos son Apache-2.0, pero el repositorio contiene solo pesos y la model card advierte de que deben revisarse los términos de los conjuntos de datos de origen antes de su reutilización.
- El modelo tiene cero descargas y cero likes, sin pipeline declarado, lo que indica que no ha sido validado por la comunidad.
- La torre de visión se hereda del padre sin documentar su comportamiento tras el ajuste; no debe asumirse que las capacidades de visión se mantengan intactas.
- Uso en producción: no recomendado sin una evaluación propia previa, dado el carácter experimental del artefacto y la ausencia de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Charlie320/zils-lite-hm1
- Modelo base generalista: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuerpo de partida: https://huggingface.co/Maincode/Matilda-Decision-v1-Edge

# Charlie320/zils-mini-hc8

## Resumen

zils-mini-hc8 es un modelo de decisión (decision-model) publicado por el usuario Charlie320 en Hugging Face, construido como un "body" para el pool de modelos tipo soup denominado Zils `d3-mini`, asociado a la subred 127 de Bittensor. Se trata de un fine-tune de Qwen/Qwen3.5-4B en el formato de chasis (chassis layout) del pool, con pesos en BF16 y torre de visión heredada del modelo padre. El modelo resuelve tareas de decisión en formato de examen (exam-format decision items), un formato de evaluación típico de los pools de modelos de Bittensor.

Técnicamente, el modelo parte de la media uniforme de pesos de cuatro cuerpos Apache-2.0 del pool d3-mini (torchcast-ai/torchcast-decision-4b, perplexity-ai/pplx-decider-flash-v1.2, vllm-sr/d3-mini y Maincode/Matilda-Decision-v1-Mini), sobre la que se aplicaron ocho fine-tunes LoRA independientes de una época (rango 32, lr 1e-4, semillas 1-8) fusionados en los pesos, promediados después de forma uniforme. El resultado es un modelo de 4.539.265.536 parámetros (aproximadamente 4,5 mil millones) con licencia Apache-2.0.

La relevancia de este modelo es acotada y muy específica: se trata de un artefacto de un ecosistema de competición descentralizada (Bittensor), no de un modelo de propósito general. Su interés radica en documentar las técnicas de model soup y LoRA merging aplicadas a un modelo base de 4B, y en servir como referencia para quienes trabajan con pools de modelos de decisión en subredes de Bittensor. No hay información pública sobre benchmarks, idiomas soportados ni pipeline de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-4B en chassis layout; torre de visión heredada del padre) |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Qwen/Qwen3.5-4B, adaptado al "chassis layout" del pool Zils `d3-mini`. La construcción sigue un proceso de dos etapas: primero se calcula la media uniforme de los pesos de cuatro cuerpos Apache-2.0 del pool (torchcast-ai/torchcast-decision-4b en el commit 492bfb19, perplexity-ai/pplx-decider-flash-v1.2 en 9ff7cf98, vllm-sr/d3-mini en df99bf4c y Maincode/Matilda-Decision-v1-Mini en 39479a8a); después se entrenan ocho fine-tunes LoRA independientes de una sola época sobre ese punto de partida, con rango 32, learning rate 1e-4 y semillas 1-8, que se fusionan en los pesos y se promedian de forma uniforme para producir el cuerpo final. La pérdida combina entropía cruzada y Brier loss, lo que sugiere un objetivo orientado a calibración de probabilidades además de la predicción de tokens.

Los datos de entrenamiento consisten en 7.120 ítems en formato de examen escritos con Claude Opus y con un modelo abierto local, siguiendo la receta pública de autoría de Zils (scripts/author_exam.py). Los ítems provienen de filas de datasets públicos: splits de entrenamiento de las familias de tareas conocidas y, para las tareas de estilo de dominio nuevo, filas de los pools públicos de tareas de dominio nuevo listados en el script (archivos de tareas de BIG-bench y splits de otros datasets públicos, en su mayoría validación/test reservados, excluyendo las tareas de BIG-bench usadas por los exámenes semilla públicos), además de las respuestas del profesor de relay público de Zils. No se usaron ítems de exámenes del validador ni ítems semilla públicos. La torre de visión se hereda del modelo padre y los pesos de lenguaje se entrenan.

## Capacidades

- Generación de texto y razonamiento en formato de decisión (exam-format decision items), que es el objetivo principal del fine-tune.
- Predicción calibrada de opciones, dado el uso de Brier loss junto a entropía cruzada.
- Capacidades de visión heredadas del modelo padre (torre de visión presente en el chasis).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de modelos de decisión en pools de Bittensor: el modelo sirve como cuerpo candidato en el pool Zils `d3-mini` (subred 127), donde se evalúa frente a otros cuerpos en tareas de examen; su construcción mediante soup y LoRA merging lo hace adecuado para experimentar con estrategias de ensemble de pesos.
- Investigación en model soups: el repositorio documenta de forma explícita la receta (media uniforme de cuatro cuerpos, ocho LoRA de una época, promedio final), lo que permite reproducir y comparar variantes de merging en modelos de 4B.
- Estudio de calibración de probabilidades: el uso de Brier loss en el entrenamiento lo convierte en un candidato para analizar la calibración de las predicciones en tareas de elección múltiple.
- Prototipado de tareas de razonamiento con visión: al heredar la torre de visión del padre, puede emplearse en experimentos que combinen entrada visual y decisión, siempre que se valide el comportamiento real del chasis.
- Base para fine-tunes posteriores: al ser Apache-2.0 y estar en safetensors, puede servir como punto de partida para adaptaciones LoRA en dominios específicos de decisión.
- Docencia y experimentación con técnicas de merging: su tamaño de 4,5B permite ejecutar experimentos de promedio de pesos y LoRA en hardware de gama alta de consumo, aunque con requisitos de memoria considerables en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos (4,539B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 12-16 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,5-5 GB para pesos; en 4 bits: alrededor de 2,5-3 GB, más overhead. No se confirman cuantizaciones publicadas para este modelo.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en BF16 en tarjetas de 16 GB o más con contexto limitado, y en cuantizaciones de 8/4 bits en tarjetas de 8-12 GB, aunque no se han publicado archivos GGUF en el repositorio.
- Opciones de despliegue: vLLM y TGI para safetensors en BF16; llama.cpp/Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-hc8 | 4,539B | no disponible | Apache-2.0 | Hugging Face (Charlie320) | Fine-tune de decisión sobre Qwen3.5-4B, soup de 4 cuerpos + 8 LoRA |
| Qwen/Qwen3.5-4B | aproximadamente 4B | no disponible | no disponible en la información | Hugging Face | Modelo base del que deriva el chasis |
| Maincode/Matilda-Decision-v1-Mini | no disponible | no disponible | Apache-2.0 (según el pool) | Hugging Face | Uno de los cuatro cuerpos del pool d3-mini usados en la media inicial |
| torchcast-ai/torchcast-decision-4b | no disponible | no disponible | Apache-2.0 (según el pool) | Hugging Face | Otro de los cuerpos del pool d3-mini |

## Limitaciones y advertencias

- Modelo de nicho: está diseñado como cuerpo para un pool de decisión de Bittensor, no como modelo de propósito general; su comportamiento fuera de ese formato de examen no está documentado.
- Sin benchmarks públicos: no hay resultados de MMLU, HumanEval, GSM8K ni métricas equivalentes, por lo que no puede compararse objetivamente con alternativas.
- Idiomas y contexto no documentados: se desconoce la cobertura lingüística y la longitud de contexto efectiva, lo que impide garantizar su uso en producción multilingüe o con contextos largos.
- Riesgo de alucinación: no evaluado; al ser un fine-tune de un modelo de 4B, es esperable un riesgo de alucinación similar o superior al del modelo base, sin datos que lo cuantifiquen.
- Sesgos: no documentados; los datos de entrenamiento provienen de datasets públicos y de ítems generados por Claude Opus, lo que puede introducir sesgos de esos generadores.
- Licencia: Apache-2.0 permite uso comercial, pero el repositorio solo contiene pesos y el autor advierte de que deben revisarse los términos de los datasets de origen antes de su reutilización.
- Procedencia de datos: el entrenamiento usa respuestas de un profesor de relay público y tareas de BIG-bench, con posibles restricciones derivadas de los términos de esos datasets.
- Sin archivos cuantizados publicados: el repositorio solo contiene safetensors en BF16, lo que limita el despliegue en hardware de gama baja sin conversión previa.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Charlie320/zils-mini-hc8
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuerpo del pool: https://huggingface.co/torchcast-ai/torchcast-decision-4b
- Cuerpo del pool: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Cuerpo del pool: https://huggingface.co/vllm-sr/d3-mini
- Cuerpo del pool: https://huggingface.co/Maincode/Matilda-Decision-v1-Mini
- Repositorio de la receta de autoría de Zils (scripts/author_exam.py): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada

# Charlie320/zils-mini-t2g

## Resumen

zils-mini-t2g es un modelo de decisión de 4.539.265.536 parámetros (aproximadamente 4,5 mil millones) publicado por el usuario Charlie320 en Hugging Face, concebido como un "body" (cuerpo) para el pool de soups `d3-mini` del ecosistema Zils, asociado a la subnet 127 de Bittensor. Se trata de un fine-tune de Qwen/Qwen3.5-4B en el denominado "chassis layout", distribuido en BF16 con los pesos de lenguaje entrenados y la torre de visión heredada del modelo padre.

El modelo parte de un promedio uniforme de los dos cuerpos del soup z3-mini vigentes y del cuerpo propio zils-mini-sg3, sobre el que se aplicó un único entrenamiento LoRA de rango 64 (learning rate 5e-5, una época) que posteriormente se fusionó en el punto de partida. Los datos de entrenamiento consisten en ítems de decisión en formato de examen, generados con la receta pública de autoría de Zils (`scripts/author_exam.py`) a partir de filas de datasets públicos.

Su relevancia es acotada y muy específica: no es un modelo de propósito general orientado a producto, sino un artefacto de un pipeline de competición/evaluación descentralizada (Bittensor) que busca mejorar la toma de decisiones en tareas tipo examen. La información pública disponible es escasa: no hay pipeline declarado, ni idiomas documentados, ni resultados de benchmarks, y el repositorio no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Qwen/Qwen3.5-4B en chassis layout), con torre de visión heredada del padre |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card (pesos publicados en BF16; safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,5 mil millones de parámetros, reutilizado aquí en el denominado chassis layout del ecosistema Zils. El modelo conserva la torre de visión del padre, de modo que la parte visual no ha sido reentrenada en este fine-tune, mientras que los pesos de lenguaje sí se han entrenado. El repositorio ocupa 9,1 GB, coherente con pesos en BF16 más componentes auxiliares.

El proceso de entrenamiento es un "soup fine-tune": el punto de partida es la media uniforme de los dos cuerpos z3-mini del soup y del cuerpo zils-mini-sg3; sobre esa media se ejecuta una LoRA de rango 64 con learning rate 5e-5 durante una época, que se fusiona en los pesos base. Los datos son ítems de decisión en formato de examen, redactados con la receta pública `scripts/author_exam.py` por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos: splits de entrenamiento de las familias de tareas conocidas y, para las tareas de nuevo dominio, filas de los pools públicos listados en dicha receta (archivos de tareas BIG-bench y splits de otros datasets públicos, mayoritariamente validación/test reservados), además de las respuestas del profesor de relay público de Zils. Se declara explícitamente que no se usaron ítems de examen del validador ni ítems semilla públicos. No se documentan detalles sobre RLHF, DPO ni sobre el volumen total de tokens de entrenamiento.

## Capacidades

- Toma de decisiones en formato de examen: el modelo está especializado en resolver ítems de decisión con el formato definido por la receta de autoría de Zils.
- Generación de texto y razonamiento: hereda las capacidades del transformer Qwen3.5-4B sobre el que se construye.
- Visión: incorpora la torre de visión del modelo padre, aunque no se detalla el alcance ni el rendimiento de esa capacidad tras el fine-tune.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluación en competiciones descentralizadas: el modelo está diseñado como cuerpo para el pool de soups `d3-mini` de la subnet 127 de Bittensor, por lo que su uso natural es participar en los mecanismos de evaluación de esa subnet y comparar su rendimiento frente a otros cuerpos del pool.
- Clasificación y decisión sobre ítems tipo examen: puede emplearse para responder preguntas de opción múltiple o ítems de decisión con el formato exacto de la receta Zils, integrándose en pipelines de evaluación automatizada.
- Generación de datos sintéticos de examen: dado que se entrenó con la receta `scripts/author_exam.py`, puede servir como generador de ítems de decisión adicionales para ampliar pools de entrenamiento, siempre verificando la calidad de las salidas.
- Investigación sobre model soups y LoRA: su construcción (media uniforme de cuerpos más LoRA de rango 64 fusionada) lo convierte en un caso práctico para estudiar el efecto de los soups y de las fusiones LoRA en modelos de 4,5 B.
- Experimentación con modelos multimodales ligeros: al conservar la torre de visión del padre, permite probar tareas que combinen texto e imagen en un tamaño que cabe en GPUs de gama alta de consumo, aunque el rendimiento visual no está documentado.
- Base para nuevos fine-tunes en el ecosistema Zils: al ser un cuerpo del pool, puede actuar como punto de partida para futuros cuerpos o variantes dentro de la misma familia, reutilizando el chassis layout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 4,539 mil millones de parámetros requieren aproximadamente 9,1 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 4,5-5 GB y en 4 bits a unos 2,5-3 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: para BF16 sin cuantizar, GPU con 16-24 GB de VRAM (RTX 4090, A100 40 GB, H100); para cuantización de 8 o 4 bits, GPU de consumo con 8-12 GB podrían ser suficientes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) en BF16 y en tarjetas de 8-12 GB con cuantización, si bien no hay confirmación del autor.
- Opciones de despliegue: no disponible en la información proporcionada; al publicarse solo safetensors en BF16, sería necesario convertir a GGUF para llama.cpp u Ollama, o cargarlo con vLLM/TGI si la arquitectura Qwen3.5-4B es compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-t2g | 4.539.265.536 | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tune de decisión para subnet 127 de Bittensor |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base del que deriva |
| Charlie320/zils-mini-s3l | no disponible | no disponible | no disponible en esta ficha | Hugging Face | Cuerpo previo de la misma familia, usado en el soup |
| jaysun007/zils-mini-body-m10 | no disponible | no disponible | no disponible en esta ficha | Hugging Face | Cuerpo del pool usado en el soup |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datasets públicos y salidas de modelos generadores (Claude Opus y un modelo abierto local), puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje de 4,5 B; el entrenamiento en formato de examen no elimina la posibilidad de respuestas incorrectas o inventadas.
- Limitaciones de contexto e idioma: no se declara la longitud de contexto ni los idiomas soportados, lo que impide garantizar un comportamiento adecuado fuera del inglés o en contextos largos.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, pero la model card advierte de que el repositorio solo contiene pesos y que deben verificarse los términos de los datasets de origen antes de reutilizarlos; además, la licencia del modelo base Qwen3.5-4B no se detalla en la información disponible y conviene comprobarla.
- Uso en producción: el modelo está orientado a un ecosistema de competición concreto (subnet 127 de Bittensor) y no cuenta con pipeline declarado, benchmarks ni documentación de despliegue, por lo que no es recomendable asumir su idoneidad para productos generales sin evaluación previa.
- Procedencia de los datos: se declara el uso de respuestas de un "relay teacher" público y de salidas de modelos generadores, lo que puede introducir artefactos o estilos concretos en las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-t2g
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuerpo previo de la familia: https://huggingface.co/Charlie320/zils-mini-s3l
- Cuerpo del pool: https://huggingface.co/jaysun007/zils-mini-body-m10
- Cuerpo zils-mini-sg3: https://huggingface.co/Charlie320/zils-mini-sg3

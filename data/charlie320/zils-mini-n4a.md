# Charlie320/zils-mini-n4a

## Resumen

zils-mini-n4a es un modelo de decisión de 4.539.265.536 parámetros (aproximadamente 4,54 mil millones) publicado por Charlie320 como cuerpo ("body") del pool de modelos tipo soup denominado `d3-mini` de Zils, asociado a la subred 127 de Bittensor. Se trata de un fine-tune de Qwen/Qwen3.5-4B dispuesto en el llamado "chassis layout", en precisión BF16, con los pesos de lenguaje entrenados y la torre de visión heredada del modelo padre.

El modelo no es un asistente conversacional generalista, sino un "decision-model": está entrenado para resolver ítems de decisión en formato de examen, es decir, preguntas de opción múltiple o de elección entre alternativas sobre familias de tareas conocidas y de nuevo dominio. Su relevancia radica en que forma parte de un ecosistema de evaluación descentralizada (subred 127 de Bittensor) donde distintos "bodies" compiten o se combinan para responder exámenes generados con una receta pública de autoría.

Técnicamente es un transformer de unos 4,5 mil millones de parámetros con capacidad multimodal (torre de visión heredada), empaquetado como safetensors en un repositorio de 9,1 GB. La información publicada no detalla la longitud de contexto, los idiomas soportados ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-4B en chassis layout, con torre de visión del padre) |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,5 mil millones de parámetros, y se ha dispuesto en el "chassis layout" propio del ecosistema Zils, conservando la torre de visión del modelo padre y entrenando únicamente los pesos de lenguaje. El resultado es un modelo multimodal en formato BF16 con capacidad de procesar tanto texto como imagen.

El entrenamiento se describe como un "soup fine-tune": se parte de la media uniforme de los dos cuerpos soup `z3-mini` vigentes y se fusiona (merge) sobre esa base la media uniforme de cuatro ejecuciones de LoRA de rango 64, con learning rate 5e-5, dos épocas y semillas distintas, entrenadas sobre un subconjunto de nuevo dominio de 16.687 filas y 452 familias de tareas. Los datos de entrenamiento son ítems de decisión en formato de examen generados con la receta pública de autoría de Zils (`scripts/author_exam.py`) por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos: splits de entrenamiento de las familias de tareas conocidas y, para las tareas de nuevo dominio, filas de los pools públicos listados en dicha receta (archivos de tareas de BIG-bench y splits de otros datasets públicos, mayoritariamente de validación y test retenidos; se excluyeron las tareas de BIG-bench usadas en los exámenes semilla públicos), además de las respuestas del profesor de retransmisión (relay teacher) público de Zils. No se usaron ítems de examen de validador ni ítems semilla públicos. No se documenta el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Resolución de ítems de decisión en formato de examen: elección entre alternativas sobre familias de tareas conocidas y de nuevo dominio.
- Razonamiento sobre tareas derivadas de BIG-bench y de otros datasets públicos de evaluación.
- Procesamiento multimodal de imagen gracias a la torre de visión heredada del modelo padre (Qwen3.5-4B).
- Generación de texto en precisión BF16 con los pesos de lenguaje entrenados.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información publicada.
- Capacidades multilingües: no disponibles en la información publicada.
- Capacidades especiales (modo thinking, audio): no disponibles; la model card no las menciona.

## Casos de uso

- Evaluación en subredes de Bittensor: el modelo se despliega como "body" del pool `d3-mini` de la subred 127 para responder exámenes de validador y competir con otros cuerpos del pool; su formato de salida y su entrenamiento están alineados con ese protocolo.
- Clasificación y decisión sobre alternativas: dado un enunciado con opciones, el modelo selecciona la respuesta; es adecuado porque se ha entrenado específicamente con ítems de examen de 452 familias de tareas.
- Benchmarking interno de modelos de decisión: sirve como referencia base (fine-tune de Qwen3.5-4B) para medir el efecto de técnicas de soup y LoRA sobre el rendimiento en tareas de elección.
- Investigación sobre fusión de modelos: al estar construido mediante media uniforme de cuerpos y merges de LoRA de rango 64, es un caso de estudio reproducible para estudiar model soups en modelos de 4,5 mil millones de parámetros.
- Tareas multimodales ligeras: la torre de visión heredada permite procesar entradas de imagen en flujos de decisión, aunque no se documenta el rendimiento en dichas tareas.
- Prototipado de pipelines de evaluación automática: al ser un modelo de 4,5 mil millones de parámetros en BF16 (unos 9 GB), cabe en una GPU de consumo alta y permite iterar rápidamente sobre conjuntos de ítems de examen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4,5 a 5 GB de pesos; en 4 bits, aproximadamente 2,5 a 3 GB (no se publican variantes cuantizadas oficiales).
- GPU recomendadas: A100 o H100 para despliegue en producción con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16 en una sola GPU.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM en BF16; en 8 GB requeriría cuantización, que no está publicada.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan conversiones GGUF; al no publicarse cuantizaciones, el despliegue directo es con safetensors en BF16 mediante transformers o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-n4a | 4,54 mil millones | no disponible | Apache 2.0 | Hugging Face (Charlie320) | Fine-tune de decisión del pool Zils `d3-mini` |
| Qwen/Qwen3.5-4B | aproximadamente 4 mil millones | no disponible | no disponible en esta ficha | Hugging Face (Qwen) | Modelo base del que deriva |
| Charlie320/zils-mini-s3l | no disponible | no disponible | no disponible | Hugging Face (Charlie320) | Modelo base del fine-tune |
| jaysun007/zils-mini-body-m10 | no disponible | no disponible | no disponible | Hugging Face (jaysun007) | Modelo base del fine-tune |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en ítems de decisión en formato de examen; no está diseñado como asistente conversacional generalista y su comportamiento fuera de ese formato no está documentado.
- No se publican resultados de benchmarks, por lo que no es posible verificar su calidad frente a alternativas.
- Riesgo de alucinación y de sesgo heredado de los datos de entrenamiento (generados por Claude Opus y un modelo abierto local a partir de datasets públicos) y del modelo base Qwen3.5-4B; no se documentan evaluaciones de sesgo.
- No se especifican los idiomas soportados; el entrenamiento se describe sobre datos en inglés (BIG-bench y datasets públicos), por lo que el rendimiento en castellano es incierto.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación empírica.
- Licencia Apache 2.0 permite uso comercial, pero la model card advierte de que los pesos derivan de datasets públicos cuyos términos deben comprobarse antes de su reutilización.
- El repositorio contiene solo pesos; no se incluyen scripts de inferencia ni tokenizador propios, por lo que hay que reutilizar los del modelo base.
- Al ser un modelo de 4,5 mil millones de parámetros, su capacidad de razonamiento complejo es limitada en comparación con modelos de mayor tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-n4a
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base intermedio: https://huggingface.co/jaysun007/zils-mini-body-m10
- Modelo base del fine-tune: https://huggingface.co/Charlie320/zils-mini-s3l

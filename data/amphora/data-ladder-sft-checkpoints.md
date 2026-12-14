# amphora/data-ladder-sft-checkpoints

## Resumen

`amphora/data-ladder-sft-checkpoints` es un repositorio de puntos de control (checkpoints) de ajuste fino supervisado (SFT) publicado por el usuario amphora sobre la familia Qwen3.5, en concreto sobre las variantes de 4B y 9B de parámetros. No se trata de un modelo único, sino de una colección organizada en "peldaños" (rungs) que documenta una escalera de datos: cada peldaño entrena al mismo estudiante con la misma receta de SFT pero con datos de distinta naturaleza, desde preguntas de investigación abiertas hasta trazas agénticas verificadas.

El objetivo del autor es estudiar cómo influye la calidad y el tipo de datos de entrenamiento (respuestas de un profesor débil frente a uno fuerte, respuestas verificadas frente a no verificadas, trazas agénticas frente a respuestas de un solo turno) en el rendimiento final del modelo ajustado. Para ello emplea varios profesores (Qwen3-30B-A3B, Qwen3.8-27B y GPT-6.1 Sol) y mantiene constante el número de instancias de entrenamiento por peldaño: 9.830 filas, salvo el peldaño 4′, que añade 10.673 filas adicionales.

El repositorio es relevante ahora porque publica los pesos en fp32 listos para cargar como directorios HF, con config, tokenizer y chat template, lo que permite reproducir y auditar cada etapa del entrenamiento. En el momento de la consulta solo estaban subidos 11 de los 48 checkpoints previstos, todos ellos de la variante de 4B; los de 9B permanecen pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5) |
| Parametros totales | 4B (variante qwen3.5-4b) y 9B (variante qwen3.5-9b) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (tope usado en el entrenamiento) |
| Tipos de cuantizacion | no disponible (los pesos subidos estan en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), con config, tokenizer y chat template |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5 en sus variantes de 4B y 9B, un transformer decoder-only. El autor no describe cambios arquitectónicos propios: el valor del repositorio está en la receta de SFT. Todos los peldaños usan ajuste fino completo con TRL SFTTrainer y FSDP2 sobre 2 GPUs, con learning rate 1e-5, schedule cosine, 5% de warm-up, 32 filas por paso de optimizador, 6 épocas y un tope de 65.536 tokens. Esto da 1.848 pasos para los peldaños r1–r4 y 3.846 pasos para r4p.

Los datos se organizan en seis peldaños. r1 usa ResearchMath-77k con una traza `\boxed{}` por problema en un solo turno, generada por Qwen3-30B-A3B. r2 repite los mismos problemas con respuestas de Qwen3.8-27B. r3a contiene tareas de investigación verificables respondidas sin herramientas, aceptando cualquier respuesta bien formada; r3b conserva solo los intentos que pasan el checker de la tarea. r4 introduce trazas agénticas (Harbor terminal) sobre las tareas verificables. r4p añade a r4 respuestas de GPT-6.1 Sol sin razonamiento, con una pérdida CoT-proxy, hasta 20.503 filas. Las trazas de Qwen reciben supervisión completa (razonamiento y respuesta).

## Capacidades

- Generación de texto y razonamiento matemático, con énfasis en problemas de investigación y respuestas en formato `\boxed{}`.
- Resolución de tareas de investigación verificables con y sin uso de herramientas.
- Razonamiento agéntico multi-paso en entorno de terminal (peldaño r4), con trazas verificadas.
- Ajuste fino supervisado sobre trazas de profesor, incluyendo destilación de cadenas de razonamiento.
- Soporte de chat template incluido en cada directorio de checkpoint.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Estudio de escaleras de datos: comparar el efecto de distintos profesores (Qwen3-30B-A3B frente a Qwen3.8-27B) sobre el mismo conjunto de problemas, usando los checkpoints r1 y r2 como pares controlados.
- Investigación sobre verificación de datos: analizar la diferencia entre r3a (cualquier respuesta bien formada) y r3b (solo respuestas que pasan el checker) para medir cuánto aporta el filtrado por verificador.
- Entrenamiento de agentes de terminal: partir del checkpoint r4 de 4B para reproducir o extender trazas agénticas verificadas en tareas de investigación.
- Destilación con pérdida CoT-proxy: usar r4p para estudiar cómo influyen las respuestas sin razonamiento de un profesor fuerte (GPT-6.1 Sol) en el estudiante.
- Reproducibilidad de recetas SFT: los directorios incluyen config, tokenizer y chat template, lo que permite recargar cada checkpoint y repetir el pipeline con TRL SFTTrainer y FSDP2.
- Evaluación de puntos intermedios: los checkpoints guardados en los pasos 900, 1200 y 1500 (y 1900, 2600, 3200 en r4p) permiten trazar curvas de aprendizaje dentro de las épocas 3, 4 y 5.
- Base para ajuste posterior: al estar bajo Apache 2.0 y en formato safetensors, cualquier checkpoint puede servir como punto de partida para SFT adicional o para cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; los pesos subidos están en fp32, lo que para 4B supone del orden de 16 GB solo en pesos, y para 9B del orden de 36 GB, sin contar activaciones ni caché KV.
- GPU recomendadas: el entrenamiento se realizó con FSDP2 sobre 2 GPUs, pero el autor no especifica el modelo de GPU empleado.
- ¿Cabe en GPU de consumo? Los checkpoints en fp32 de 4B probablemente no caben en GPUs de consumo de 16 GB sin cuantizar; los de 9B requieren cuantización o GPUs de mayor memoria. No hay datos oficiales al respecto.
- Opciones de despliegue: al ser directorios HF estándar, son compatibles con el ecosistema Hugging Face (transformers); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| amphora/data-ladder-sft-checkpoints (4B) | 4B | 65.536 | Apache 2.0 | Parcial (11/48 checkpoints) |
| amphora/data-ladder-sft-checkpoints (9B) | 9B | 65.536 | Apache 2.0 | Pendiente (0/24 checkpoints) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | Público en HF |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | Público en HF |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Repositorio incompleto: solo 11 de 48 checkpoints están subidos, y todos corresponden a la variante de 4B; los de 9B están pendientes.
- Los peldaños r2, r3a y r3b de 4B solo tienen parcialmente subidos sus checkpoints (r2 sin ninguno, r3a y r3b solo step_900).
- Pesos en fp32: el tamaño del repositorio (269,1 GB) y el formato dificultan el despliegue directo sin conversión o cuantización.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad.
- No se documentan los idiomas soportados ni el comportamiento multilingüe.
- El modelo está especializado en matemáticas y tareas de investigación verificables; su rendimiento en dominios generales no está caracterizado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los modelos base Qwen3.5 y de los datos de entrenamiento (ResearchMath-77k, trazas de GPT-6.1 Sol) antes de un uso comercial.
- El uso de trazas generadas por GPT-6.1 Sol en r4p puede arrastrar limitaciones o sesgos del profesor, además de posibles restricciones de los términos de uso del proveedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amphora/data-ladder-sft-checkpoints
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- TRL SFTTrainer: https://github.com/huggingface/trl
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web.

# lugman/Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3to5-3000-SFT

## Resumen

Qwen2.5-1.5B-KK-Flow es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles de caballeros y escuderos (Knights and Knaves), un tipo de problema de razonamiento lógico en el que cada personaje miente siempre o dice siempre la verdad. El ajuste se ha realizado sobre 3.000 puzles con soluciones paso a paso generadas por Claude Haiku 5.5, empleadas tal cual se escribieron.

Se trata de un modelo pequeño, con 1.543.714.304 parámetros totales, derivado de la arquitectura transformer densa de Qwen2.5. Su relevancia es acotada: no busca competir en capacidades generales, sino servir como caso de estudio de especialización mediante SFT sobre una tarea de razonamiento concreta. Los resultados publicados muestran una mejora clara en puzles de 3 a 5 personas (72,0 % de precisión) y un rendimiento mucho más bajo en puzles de 6 a 8 personas (33,4 %), lo que sugiere una especialización limitada al rango de dificultad visto en entrenamiento.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, y declara únicamente el idioma inglés. El repositorio ocupa 9,3 GB e incluye ramas con los pesos tras la primera y la segunda época de las tres totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), fine-tune de Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso con atención causal estándar. Sobre esa base se aplica un ajuste fino supervisado (SFT) con 3.000 ejemplos del dataset lugman/KK-Haiku-5.5-Flow-3to5-3000, compuesto por puzles de Knights and Knaves de entre 3 y 5 personas con soluciones paso a paso redactadas por Claude Haiku 5.5. La semilla de entrenamiento empleada fue 3407 y el proceso constó de tres épocas, con ramas `epoch-1` y `epoch-2` que contienen los pesos intermedios.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de su temática, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describen innovaciones arquitectónicas propias: el interés técnico reside en el procedimiento de destilación de razonamiento desde un modelo mayor (Claude Haiku 5.5) hacia un modelo pequeño mediante datos sintéticos de cadena de pensamiento.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base.
- Razonamiento lógico estructurado sobre puzles de Knights and Knaves, con soluciones paso a paso.
- Resolución de problemas de matemáticas en cierta medida (21,2 % en MATH).
- Seguimiento de instrucciones básico (28,7 % en IFEval).
- Generación de código limitada (37,5 % de pass rate en MBPP).
- Razonamiento científico de nivel básico (55,9 % en ARC-Challenge).
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta soporte de visión, audio ni modo de razonamiento explícito con etiquetas think.
- Capacidad multilingüe no disponible: solo se declara inglés.

## Casos de uso

- Investigación sobre especialización mediante SFT: el modelo sirve para estudiar cómo un ajuste fino con 3.000 ejemplos afecta al rendimiento en una tarea de razonamiento concreta y cómo se degrada fuera del rango de dificultad entrenado.
- Generación de soluciones paso a paso para puzles lógicos de 3 a 5 personas: adecuado como generador de explicaciones en herramientas educativas de lógica, dado su 72,0 % de precisión en ese rango.
- Evaluación de destilación de razonamiento: permite comparar el comportamiento de un modelo de 1,5B ajustado con trazas de un modelo mayor frente al modelo base sin ajustar.
- Prototipado de tutores de lógica: puede integrarse en entornos de práctica de puzles de caballeros y escuderos para generar borradores de solución que un humano revise.
- Benchmark de referencia para técnicas de SFT: al publicar pesos intermedios por época, facilita experimentos sobre sobreajuste y generalización en tareas de razonamiento.
- Filtrado y clasificación de soluciones: puede emplearse para generar candidatos de respuesta en pipelines de anotación de puzles lógicos, siempre con verificación posterior.
- No se recomienda para atención al cliente, generación de código en producción ni tareas generales multilingües, dado su rendimiento bajo en esos benchmarks.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje, según la model card del autor.

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 72,0 |
| Knights and Knaves, 6-8 personas (accuracy) | 33,4 |
| MATH (accuracy) | 21,2 |
| IFEval (accuracy) | 28,7 |
| ARC-Challenge (accuracy) | 55,9 |
| MBPP (pass rate) | 37,5 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en la misma configuración de evaluación, por lo que no es posible cuantificar la mejora atribuible al ajuste fino a partir de la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 4-5 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,8-1 GB para pesos.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, entre otras, incluso en fp16.
- GPU de datacenter recomendadas para mayor throughput: A100, H100, L40S.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente), endpoints compatibles; llama.cpp y Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-Flow (este modelo) | 1,54B | No disponible | Knights and Knaves 3-5 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | No disponible en esta ficha | Uso general, instrucciones | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B (base) | 1,54B | No disponible en esta ficha | Modelo base preentrenado | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada, más allá de los resultados del modelo ajustado. La comparación cuantitativa con alternativas especializadas en razonamiento lógico no está disponible.

## Limitaciones y advertencias

- Especialización estrecha: el rendimiento cae del 72,0 % al 33,4 % al pasar de puzles de 3-5 personas a 6-8, lo que indica poca generalización fuera del rango entrenado.
- Riesgo de sobreajuste al formato de las soluciones de Claude Haiku 5.5, que pueden no coincidir con el estilo o la notación esperados por otros sistemas.
- Rendimiento bajo en tareas generales: 21,2 % en MATH, 28,7 % en IFEval y 37,5 % en MBPP, insuficientes para uso en producción fuera de su nicho.
- Riesgo de alucinación en cadenas de razonamiento largas, especialmente en puzles con más personajes de los vistos en entrenamiento.
- Solo se declara inglés; no hay evidencia de capacidades en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos derivados de un modelo de terceros pueden estar sujetos a condiciones adicionales que conviene revisar.
- No se documentan sesgos específicos, pero al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base.
- El repositorio incluye pesos intermedios por época; debe verificarse qué rama se carga por defecto antes de desplegar.
- Solo 83 descargas y ningún like en el momento de la consulta: no hay validación comunitaria independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3to5-3000-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Haiku-5.5-Flow-3to5-3000
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

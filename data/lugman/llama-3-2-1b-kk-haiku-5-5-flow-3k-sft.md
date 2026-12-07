# lugman/Llama-3.2-1B-KK-Haiku-5.5-Flow-3K-SFT

## Resumen

Llama-3.2-1B-KK-Haiku-5.5-Flow-3K-SFT es un ajuste fino (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct realizado por el usuario lugman. El objetivo es especializar el modelo base en la resolución de puzles lógicos del tipo "caballeros y escuderos" (knights and knaves) con tres a cinco participantes, tareas en las que cada personaje miente o dice la verdad de forma consistente y hay que deducir su naturaleza a partir de sus afirmaciones.

El entrenamiento se ha realizado sobre un conjunto de 3.000 puzles con soluciones paso a paso generadas por Claude Haiku 5.5, publicados como el dataset lugman/KK-Haiku-5.5-Flow-3to5-3000. El modelo conserva la arquitectura transformer decoder-only del Llama 3.2 original, con 1.235.814.400 parámetros, y se distribuye en formato safetensors bajo licencia llama3.2.

Su relevancia es acotada: se trata de un experimento de especialización estrecha sobre un modelo pequeño, útil para estudiar cómo el SFT sobre una tarea de razonamiento concreto afecta al rendimiento generalista del modelo base. Los resultados publicados muestran una mejora clara en la tarea objetivo (77,0 % en puzles de 3-5 personas) acompañada de un deterioro notable en benchmarks generales como MATH (4,9 %) o IFEval (32,8 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama-3.2-1B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-1B-Instruct, un transformer decoder-only denso de aproximadamente 1,24 mil millones de parámetros. El ajuste fino se ha realizado mediante SFT supervisado sobre 3.000 puzles de caballeros y escuderos con tres a cinco personajes, cada uno acompañado de una solución paso a paso redactada por Claude Haiku 5.5. La model card indica que el dataset se usó tal cual (denominado "Flow set") y que el entrenamiento se ejecutó durante tres épocas con semilla 3407; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda época respectivamente.

No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de su origen sintético, ni si se aplicaron técnicas adicionales como RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas propias: el modelo mantiene la arquitectura y el tokenizador del Llama 3.2 base, por lo que hereda sus características de atención y decodificación.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo instruct base.
- Resolución de puzles lógicos de caballeros y escuderos con tres a cinco personajes, incluyendo razonamiento paso a paso.
- Razonamiento deductivo estructurado sobre restricciones lógicas explícitas.
- Capacidad parcial de resolver puzles con seis a ocho personajes (39,9 % de acierto según la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no documentado más allá del razonamiento paso a paso dentro de la tarea de puzles.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre especialización estrecha: usar el modelo como caso de estudio de cómo el SFT sobre una única tarea de razonamiento afecta al rendimiento generalista, comparando los pesos de `epoch-1` y `epoch-2` con el modelo base.
- Generación de soluciones paso a paso para puzles de caballeros y escuderos: el modelo puede producir cadenas de deducción para puzles de tres a cinco personajes, útil como generador de datos sintéticos o como referencia en entornos educativos de lógica.
- Evaluación de robustez ante generalización: medir su caída de rendimiento al pasar de puzles de 3-5 a 6-8 personajes (77,0 % frente a 39,9 %) para estudiar los límites de la generalización fuera de distribución.
- Prototipado de tutores de lógica: integrar el modelo en una aplicación educativa que plantee puzles de caballeros y escuderos y explique la solución, aceptando que su ámbito queda restringido a esa familia de problemas.
- Baseline para comparativas de ajuste fino: servir como referencia en experimentos que comparen distintas estrategias de SFT (número de épocas, tamaño del dataset, origen de las soluciones) sobre un modelo de 1B.
- Experimentos de destilación: utilizar las soluciones generadas por Claude Haiku 5.5 presentes en el dataset como objetivo de destilación hacia modelos aún más pequeños, empleando este modelo como punto de partida.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 77,0 |
| Knights and Knaves, 6-8 personas (accuracy) | 39,9 |
| MATH (accuracy) | 4,9 |
| IFEval (accuracy) | 32,8 |
| ARC-Challenge (accuracy) | 33,4 |
| MBPP (pass rate) | 33,4 |

No se han publicado en la información disponible resultados del modelo base Llama-3.2-1B-Instruct en estos mismos benchmarks para establecer una comparación directa.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 2,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,3-1,5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,7-0,9 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 3060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (librería indicada en el repositorio), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se distribuyen en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-Haiku-5.5-Flow-3K-SFT | 1,24 B | No disponible | SFT especializado en puzles knights and knaves | llama3.2 | Hugging Face (89 descargas) |
| meta-llama/Llama-3.2-1B-Instruct (modelo base) | 1,24 B | No disponible en la informacion proporcionada | Instruct generalista | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | No disponible en la informacion proporcionada | Instruct generalista de mayor tamaño | llama3.2 | Hugging Face |

La comparación se limita al modelo base y a la variante de 3B de la misma familia, ya que no se dispone de datos de benchmarks del modelo base en la información proporcionada para cuantificar la mejora y el coste en rendimiento generalista.

## Limitaciones y advertencias

- Especialización muy estrecha: el ajuste sobre 3.000 puzles degrada el rendimiento generalista; MATH cae a 4,9 % e IFEval a 32,8 %, valores bajos para un modelo instruct.
- Generalización limitada fuera de distribución: el acierto baja de 77,0 % en puzles de 3-5 personajes a 39,9 % en puzles de 6-8, pese a que el formato es el mismo.
- Riesgo de alucinación en el razonamiento paso a paso: el modelo puede producir cadenas de deducción plausibles pero incorrectas, especialmente en puzles más grandes o con restricciones atípicas.
- Idioma: solo se declara inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de un despliegue en producción.
- Dataset sintético: las soluciones de entrenamiento fueron generadas por Claude Haiku 5.5, por lo que los errores sistemáticos del generador pueden haberse transferido al modelo.
- Sin datos de benchmarks del modelo base: no es posible cuantificar con precisión cuánto del rendimiento en la tarea objetivo se debe al ajuste fino y cuánto al modelo original.
- Advertencia de producción: no se recomienda su uso como asistente generalista ni en aplicaciones de atención al cliente o generación de código; su ámbito razonable es la investigación y la tarea de puzles lógicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-Haiku-5.5-Flow-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Haiku-5.5-Flow-3to5-3000
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct

# Bartu0nder/longcot-qwen2.5-0.5b-lora-d3-t1

## Resumen

longcot-qwen2.5-0.5b-lora-d3-t1 es un adaptador LoRA de investigación entrenado por Bartu Önder sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El objetivo del experimento era estudiar el efecto del entrenamiento con trazas de razonamiento largas (long chain-of-thought) sobre un modelo pequeño, empleando 8.000 trazas del dataset open-r1/OpenR1-Math-220k. El adaptador tiene rango 64 y alpha 128, y se entrenó durante 4 épocas con una longitud máxima de 16.384 tokens.

El resultado del experimento es negativo: el autor declara explícitamente que la precisión en MATH-500 cayó muy por debajo de la del modelo base, con una pérdida de 17,3 puntos porcentuales. En AIME 2024 la precisión fue del 0,0 % y en AMC 2023 del 5,0 %. Además, el 41,2 % de las respuestas de MATH-500 no terminaron dentro del límite de 16.384 tokens generados.

Se trata, por tanto, de un artefacto de investigación publicado para estudio, no de un modelo destinado a uso en producción. Su relevancia es metodológica: documenta de forma rigurosa (con intervalos de confianza, semillas, identificadores de datos y generaciones publicadas) cómo el fine-tuning con cadenas de razonamiento largas puede degradar el rendimiento de un modelo de 0,5 mil millones de parámetros en lugar de mejorarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (rango 64, alpha 128) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó longitud máxima de 16.384 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros. El entrenamiento consistió en un fine-tuning LoRA con rango 64 y alpha 128, tasa de aprendizaje 2e-4, 4 épocas, batch global de 8 y longitud máxima de 16.384 tokens, ejecutado en una GPU NVIDIA A40 con semilla 1 y el subconjunto de datos 3. El dataset empleado son 8.000 trazas de open-r1/OpenR1-Math-220k (revisión e4e141ec9dea9f8326f4d347be56105859b2bd68), cuyos identificadores se publican en training_ids.csv con hash sha256 verificable.

Las trazas de entrenamiento proceden originalmente de NuminaMath 1.5 y fueron generadas por DeepSeek-R1, según indica la model card. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna innovación técnica adicional más allá del propio fine-tuning supervisado sobre trazas largas. La evaluación se realizó con temperatura 0,6 y top-p 0,95, desactivando top-k y la penalización por repetición del generation_config del modelo base, con un máximo de 16.384 tokens nuevos.

## Capacidades

- Generación de texto y razonamiento matemático: el adaptador está entrenado específicamente sobre trazas de matemáticas, aunque los resultados muestran que esta capacidad se degradó respecto al modelo base.
- Razonamiento de cadena larga: el entrenamiento busca producir trazas de razonamiento extensas (hasta 16.384 tokens), si bien en la práctica el 41,2 % de las respuestas de MATH-500 no terminaron dentro de ese límite.
- Herencia del modelo base: al ser un adaptador sobre Qwen2.5-0.5B-Instruct, conserva las capacidades del modelo base en la medida en que el fine-tuning no las haya degradado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponible en la información proporcionada.

## Casos de uso

- Estudio académico del efecto de las cadenas de razonamiento largas: el adaptador sirve como evidencia empírica de que entrenar con trazas largas sobre modelos pequeños puede degradar el rendimiento; útil para investigadores que diseñan experimentos de destilación de razonamiento.
- Reproducción de experimentos: los identificadores de datos, la semilla, el commit de código y las generaciones publicadas permiten reproducir y auditar el entrenamiento y la evaluación.
- Análisis de fallos en generación larga: el conjunto de generaciones (longcot-noise-floor-generations) permite estudiar por qué el 41,2 % de las respuestas no terminan dentro del límite de tokens.
- Línea base negativa en comparativas: puede emplearse como referencia de "suelo de ruido" al evaluar otros adaptadores de razonamiento sobre Qwen2.5-0.5B.
- Docencia sobre fine-tuning con PEFT: el ejemplo de código de la model card muestra el flujo completo de carga de un adaptador LoRA sobre un modelo base con revisión fijada.
- No se recomienda su uso en atención al cliente, generación de código en producción, agentes autónomos ni ninguna aplicación práctica, dado el carácter explícitamente investigador del artefacto y su degradación de rendimiento.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia frente al base [IC 95 %] |
|---|---|---|---|
| aime24 | 8 | 0,0 % | -1,2 [-3,3, +0,0] puntos |
| amc23 | 8 | 5,0 % | -4,4 [-9,4, +0,9] puntos |
| math500 | 4 | 13,5 % | -17,3 [-20,0, -14,6] puntos |

Evaluación con temperatura 0,6, top-p 0,95 y un máximo de 16.384 tokens nuevos. El 41,2 % de las respuestas de MATH-500 no finalizaron dentro de ese límite.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5 mil millones de parámetros en bfloat16 ocupa aproximadamente 1 GB de pesos; el adaptador LoRA añade una fracción pequeña (el repositorio completo ocupa 0,1 GB). En la práctica, la inferencia cabe holgadamente en cualquier GPU de consumo moderna.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el entrenamiento se realizó en una NVIDIA A40. Para inferencia basta una RTX 3060, RTX 4060 o superior.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales con 4 GB o más de VRAM, incluso en cuantizaciones de precisión completa del modelo base.
- Opciones de despliegue: el adaptador se carga con PEFT y Transformers según el ejemplo de la model card; al ser un adaptador LoRA, puede fusionarse con el modelo base para su uso con vLLM, llama.cpp u Ollama, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada. La generación de hasta 16.384 tokens nuevos implica latencias altas en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d3-t1 | 0,5 mil millones (base) + adaptador LoRA | no disponible | 13,5 % | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (modelo base) | 0,5 mil millones | no disponible | 30,8 % (implícito: 13,5 % + 17,3 puntos) | Apache-2.0 | Hugging Face |
| Alternativas de razonamiento de 0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con el modelo base se deduce de la tabla de evaluación del autor: la diferencia de -17,3 puntos en MATH-500 implica que el modelo base obtuvo aproximadamente un 30,8 %. No se dispone de datos de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Degradación severa del rendimiento: el adaptador pierde 17,3 puntos en MATH-500, 4,4 en AMC 2023 y 1,2 en AIME 2024 respecto al modelo base; el autor lo describe como un resultado negativo del experimento.
- Tasa alta de respuestas truncadas: el 41,2 % de las respuestas de MATH-500 no terminan dentro de los 16.384 tokens, lo que indica que el modelo genera trazas excesivamente largas sin converger.
- Carácter investigador: la model card declara explícitamente que es un resultado de investigación no destinado a uso más allá de su estudio.
- Riesgo de alucinación: no cuantificado en la información disponible, pero esperable en un modelo de 0,5 mil millones de parámetros con razonamiento degradado.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los del modelo base Qwen2.5-0.5B-Instruct.
- Limitaciones de idioma: solo inglés según la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el propio autor desaconseja su uso en producción; además, las trazas de entrenamiento derivan de NuminaMath 1.5, cuya licencia no se especifica por fuente.
- Sin datos de despliegue: no se documentan requisitos de VRAM, latencia ni compatibilidad con servidores de inferencia más allá de PEFT y Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d3-t1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Código, preregistro y fuente del artículo: https://github.com/bartuonder/longcot-noise-floor
- Dataset original NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo DeepSeek-R1 (generador de las trazas): https://huggingface.co/deepseek-ai/DeepSeek-R1
- Informe técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

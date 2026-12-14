# Bartu0nder/longcot-qwen2.5-0.5b-lora-d3-t1

## Resumen

longcot-qwen2.5-0.5b-lora-d3-t1 es un adaptador LoRA de investigación entrenado por Bartu Önder sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador se ha afinado sobre 8.000 trazas de razonamiento largo del dataset open-r1/OpenR1-Math-220k, con el objetivo declarado de estudiar el efecto del entrenamiento con cadenas de pensamiento extensas en modelos pequeños. No es un modelo pensado para producción: el propio autor lo describe como un resultado de investigación cuyo rendimiento en matemáticas es sustancialmente inferior al de su modelo base.

La relevancia del artefacto es metodológica más que práctica. El autor publica el código, la preregistración, el paper y las generaciones completas, lo que permite reproducir y auditar el experimento. Los resultados muestran una caída de precisión en MATH-500 de 17,3 puntos respecto al base, con un 41,2 % de respuestas que ni siquiera terminan dentro del límite de 16.384 tokens generados. Es, por tanto, un ejemplo documentado de "suelo de ruido" (noise floor) en el ajuste fino con trazas largas sobre modelos de muy baja capacidad.

El adaptador ocupa 0,1 GB, se distribuye en formato safetensors con la librería PEFT y requiere cargar el modelo base Qwen2.5-0.5B-Instruct en bfloat16 para funcionar. Está etiquetado únicamente en inglés y bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | no disponible (adaptador LoRA sobre un base de 0,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5 soporta contexto nativo de 32.768 tokens; el entrenamiento uso maximo de 16.384) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite cuantizacion GGUF/AWQ por separado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros con atención por ventanas deslizantes y atención completa combinadas, según la arquitectura Qwen2.5 descrita en el informe técnico arXiv:2412.15115. El ajuste fino se realizó con LoRA de rango 64 y alpha 128, tasa de aprendizaje 2e-4, 4 épocas, batch global de 8 y longitud máxima de 16.384 tokens. El entrenamiento se ejecutó en una GPU NVIDIA A40 con semilla 1 y el subconjunto de datos número 3.

Los datos de entrenamiento son 8.000 trazas del dataset open-r1/OpenR1-Math-220k (revisión e4e141ec9dea9f8326f4d347be56105859b2bd68), cuyos identificadores exactos se publican en training_ids.csv con su hash sha256. Las trazas proceden originalmente de NuminaMath 1.5 y fueron generadas por DeepSeek-R1, por lo que el adaptador aprende el estilo de razonamiento largo de un modelo mucho mayor. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna innovación de decodificación especulativa; el experimento se limita a imitar trazas largas mediante supervisión.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matemático con cadenas de pensamiento largas: el adaptador está entrenado específicamente para producir trazas extensas, aunque los resultados medidos son peores que los del base.
- Capacidad de seguir instrucciones conversacionales básicas, procedente del base instruct.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la cadena de pensamiento.
- Capacidades multilingües limitadas al inglés según la etiqueta del modelo.
- No se documentan capacidades de visión, audio ni modo thinking explícito con etiquetas think en la información disponible.

## Casos de uso

- Estudio académico del efecto de las trazas largas en modelos pequeños: el adaptador sirve para reproducir el experimento de "noise floor" y comparar curvas de precisión frente al base en MATH-500, AIME24 y AMC23.
- Auditoría de metodología de ajuste fino: el código, la preregistración y las generaciones publicadas permiten verificar cómo se comporta un LoRA de rango 64 sobre un modelo de 0,5B con 16.384 tokens de longitud máxima.
- Docencia sobre evaluación de modelos: las tablas de precisión con intervalos de confianza al 95 % y el porcentaje de respuestas truncadas (41,2 % en MATH-500) son material útil para explicar por qué no basta con mirar la pérdida de entrenamiento.
- Investigación sobre truncamiento y presupuesto de tokens: el hecho de que casi la mitad de las respuestas no terminen en 16.384 tokens permite estudiar la relación entre longitud de generación y precisión en modelos pequeños.
- Análisis de contaminación y procedencia de datos: los identificadores publicados en training_ids.csv permiten rastrear las trazas hasta NuminaMath 1.5 y DeepSeek-R1.
- Reproducción de experimentos en hardware modesto: al ser un adaptador de 0,1 GB sobre un base de 0,5B, se puede cargar en una GPU consumer para replicar las evaluaciones con temperatura 0,6 y top-p 0,95.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs base [IC 95 %] |
|---|---|---|---|
| aime24 | 8 | 0,0 % | -1,2 [-3,3, +0,0] puntos |
| amc23 | 8 | 5,0 % | -4,4 [-9,4, +0,9] puntos |
| math500 | 4 | 13,5 % | -17,3 [-20,0, -14,6] puntos |

Las evaluaciones se muestrearon con temperatura 0,6 y top-p 0,95, desactivando top-k y la penalización por repetición del generation_config.json del base (que fija top-k 20 y penalización 1,1), con un máximo de 16.384 tokens nuevos. El 41,2 % de las respuestas de MATH-500 no terminaron dentro de ese límite. Las generaciones completas están publicadas en el dataset Bartu0nder/longcot-noise-floor-generations.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,1 GB; el modelo base en bfloat16 requiere aproximadamente 1 GB de pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA A40.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en GPUs integradas con cuantización del base.
- Opciones de despliegue: transformers + peft (el método documentado por el autor); para el base se puede usar llama.cpp, Ollama o vLLM, aunque el adaptador LoRA requiere fusión previa o carga vía PEFT.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el límite de 16.384 tokens nuevos implica generaciones muy lentas en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d3-t1 | 0,5B (LoRA) | no disponible | 13,5 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (nativo) | 30,8 % (implícito: 13,5 + 17,3) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (nativo) | no disponible en la información | Apache-2.0 | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens (nativo) | no disponible en la información | MIT | Hugging Face |

La comparación con el base es la más relevante: el adaptador pierde 17,3 puntos en MATH-500 respecto a Qwen2.5-0.5B-Instruct, lo que confirma la advertencia del autor de que el ajuste fino con trazas largas degrada el rendimiento en modelos de este tamaño.

## Limitaciones y advertencias

- El propio autor indica que es un resultado de investigación y no debe usarse más allá de su estudio.
- Precisión en MATH-500 muy inferior al base: 13,5 % frente a aproximadamente 30,8 %, una caída de 17,3 puntos.
- El 41,2 % de las respuestas de MATH-500 se truncan antes de terminar, lo que invalida muchas generaciones.
- En AIME24 la precisión es 0,0 % y en AMC23 solo 5,0 %, con intervalos de confianza que en AMC23 incluyen el cero.
- Riesgo elevado de alucinación y de razonamientos largos pero incorrectos, dado el estilo de las trazas de DeepSeek-R1 imitadas por un modelo de 0,5B.
- Solo soporta inglés según la etiqueta del modelo.
- Licencia Apache-2.0 permite uso comercial del adaptador, pero el modelo base Qwen2.5 y los datos de entrenamiento tienen sus propias condiciones (NuminaMath 1.5 no da licencia por fuente; DeepSeek-R1 es MIT).
- No hay datos publicados de sesgos específicos, tool calling ni despliegue en producción.
- El adaptador requiere cargar el base en la revisión exacta 7ae557604adf67be50417f59c2c2f167def9a775 para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d3-t1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Repositorio de código, preregistración y paper: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Código (DOI): https://doi.org/10.5281/zenodo.25068432
- Informe técnico Qwen2.5: https://arxiv.org/abs/2412.15115
- NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

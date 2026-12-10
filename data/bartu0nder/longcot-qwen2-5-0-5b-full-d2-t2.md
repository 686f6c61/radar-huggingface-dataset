# Bartu0nder/longcot-qwen2.5-0.5b-full-d2-t2

## Resumen

longcot-qwen2.5-0.5b-full-d2-t2 es un fine-tuning completo del modelo Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder como parte de un estudio de investigación sobre el efecto de entrenar con trazas de razonamiento largas (long chain-of-thought) en modelos pequeños. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 494 millones de parámetros, y se ha ajustado sobre 8.000 trazas matemáticas del dataset OpenR1-Math-220k, generadas originalmente por DeepSeek-R1.

El objetivo declarado del autor es puramente investigador: estudiar si el fine-tuning con cadenas de razonamiento extensas mejora o degrada el rendimiento matemático en modelos de escala reducida. Los resultados publicados en la propia model card muestran una degradación significativa respecto al modelo base, con una caída de 16,8 puntos en MATH-500, lo que convierte al modelo en una pieza de análisis sobre el llamado "ruido de suelo" (noise floor) en el entrenamiento con CoT largo.

Por su naturaleza experimental y su bajo rendimiento, no está pensado para uso en producción ni para aplicaciones reales. Es relevante únicamente como evidencia empírica en la literatura sobre razonamiento en modelos pequeños y sobre la conveniencia de entrenar con trazas largas en modelos de menos de mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó longitud máxima de 16.384 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención de múltiples cabeceras con query/key/value biases, activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). No incorpora innovaciones arquitectónicas propias; el interés del trabajo reside en el procedimiento de fine-tuning.

El ajuste se realizó mediante full fine-tuning (no LoRA) sobre 8.000 trazas del dataset open-r1/OpenR1-Math-220k, con una tasa de aprendizaje de 5e-5, 4 épocas, batch global de 8 y longitud máxima de 16.384 tokens, usando una NVIDIA A40. La semilla de entrenamiento fue 2 y el subconjunto de datos el 2. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineación posteriores; el autor describe el resultado como un "research output, not intended for use beyond studying it".

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matemático con cadenas de pensamiento largas (long CoT), aunque con rendimiento degradado respecto al base.
- Generación de trazas de razonamiento extensas, con respuestas que en muchos casos superan los 16.384 tokens.
- Capacidad de instrucción y seguimiento de formato conversacional básico.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad fiable; el modelo está orientado a investigación.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking especial: no disponible más allá del estilo de razonamiento largo inducido por los datos de entrenamiento.
- Visión y audio: no disponibles.

## Casos de uso

- Estudio académico del efecto del long CoT en modelos pequeños: reproducir el experimento del autor comparando el rendimiento del modelo base frente al fine-tune en MATH-500, AIME24 y AMC23 con los mismos hiperparámetros de muestreo.
- Análisis de "noise floor" en fine-tuning: utilizar el modelo como caso de estudio de cómo el entrenamiento con trazas largas puede degradar el rendimiento cuando el modelo tiene capacidad limitada para aprovechar el contexto extendido.
- Investigación sobre longitud de respuesta y precisión: analizar el 27,3% de respuestas de MATH-500 que no terminan dentro de los 16.384 tokens para estudiar la relación entre verbosidad y acierto.
- Reproducibilidad de experimentos: el autor publica training_ids.csv con los identificadores exactos de las 8.000 trazas y el commit del código, lo que permite replicar el pipeline completo.
- Docencia en cursos de NLP: ejemplo práctico de fine-tuning completo con transformers sobre un modelo de 0,5B, útil para ilustrar el flujo de entrenamiento y evaluación.
- Evaluación de metodologías de benchmark: servir como referencia negativa en comparativas de técnicas de destilación de razonamiento en modelos sub-1B.
- No se recomienda su uso en atención al cliente, generación de código en producción, agentes autónomos ni aplicaciones comerciales, dado su bajo rendimiento matemático y su naturaleza experimental.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor, con muestreo a temperatura 0,6, top-p 0,95, top-k y penalización por repetición desactivados, y hasta 16.384 tokens nuevos:

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs. base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,0% | -1,2 [-3,3; +0,0] puntos |
| amc23 | 8 | 5,9% | -3,4 [-7,8; +0,6] puntos |
| math500 | 4 | 14,0% | -16,8 [-19,5; -14,2] puntos |

El 27,3% de las respuestas de MATH-500 no finalizaron dentro del límite de 16.384 tokens. Las generaciones completas están disponibles en el dataset Bartu0nder/longcot-noise-floor-generations.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para los pesos (494M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 2 y 4 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,5 GB para pesos; en 4 bits, alrededor de 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; NVIDIA A40 fue la usada en entrenamiento. Para inferencia basta una RTX 3060, RTX 4060 o superior.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer moderna con 6 GB o más, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (el modelo está etiquetado como endpoints_compatible), vLLM, llama.cpp y Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Dado el tamaño reducido, se espera un throughput alto en GPU modernas, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d2-t2 | 494M | no disponible (entrenado a 16.384) | 14,0% | apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494M | 32.768 tokens (según Qwen2.5) | 30,8% (implícito: 14,0% + 16,8) | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | no disponible en esta ficha | apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens | no disponible en esta ficha | MIT | Hugging Face |

La comparación más directa es con su modelo base, Qwen2.5-0.5B-Instruct, que supera al fine-tune en 16,8 puntos en MATH-500. No se dispone de datos de benchmarks de los otros modelos en la información proporcionada; las cifras de contexto de Qwen2.5 y la licencia MIT de DeepSeek-R1 provienen de las model cards referenciadas por el autor.

## Limitaciones y advertencias

- Rendimiento matemático degradado: pierde 16,8 puntos en MATH-500, 3,4 en AMC23 y 1,2 en AIME24 respecto al modelo base. El propio autor lo describe como "research output, not intended for use beyond studying it".
- Verbosidad excesiva: el 27,3% de las respuestas de MATH-500 no terminan en 16.384 tokens, lo que indica una tendencia a generar trazas largas sin converger a una respuesta.
- Sesgos conocidos: no documentados en la información disponible; al heredar de Qwen2.5-0.5B-Instruct, puede arrastrar los sesgos del modelo base y de los datos de OpenR1-Math-220k.
- Riesgo de alucinación: elevado en tareas matemáticas, dado el bajo rendimiento medido y la tendencia a producir cadenas de razonamiento largas sin garantía de corrección.
- Limitación de idioma: solo inglés según la model card; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen2.5 tiene su propia licencia Apache-2.0 y las trazas de OpenR1-Math-220k derivan de DeepSeek-R1 (MIT) y NuminaMath 1.5 (Apache-2.0 sin licencia por fuente); el autor advierte de esta cadena de licencias.
- Caveat para producción: no usar en pipelines comerciales, agentes autónomos ni sistemas que requieran precisión matemática. Su valor es exclusivamente como artefacto de investigación reproducible.
- Contexto de entrenamiento: aunque se entrenó con longitud máxima de 16.384 tokens, no se especifica la longitud de contexto efectiva del modelo resultante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d2-t2
- Dataset de generaciones: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Repositorio del proyecto (código, preregistro y paper): https://github.com/bartuonder/longcot-noise-floor
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset original de problemas: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo generador de trazas: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

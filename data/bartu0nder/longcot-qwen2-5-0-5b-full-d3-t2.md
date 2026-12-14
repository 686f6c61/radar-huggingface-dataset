# Bartu0nder/longcot-qwen2.5-0.5b-full-d3-t2

## Resumen

longcot-qwen2.5-0.5b-full-d3-t2 es un ajuste fino completo del modelo Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder como parte de un experimento de investigación sobre el efecto del entrenamiento con trazas de razonamiento largas (long chain-of-thought) en modelos de pequeño tamano. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 494 millones de parámetros, y se entrena sobre 8.000 trazas del dataset OpenR1-Math-220k, generadas originalmente por DeepSeek-R1.

El objetivo del experimento es medir si el ajuste fino con cadenas de razonamiento extensas mejora o degrada el rendimiento matemático en modelos pequeños. El resultado es negativo: el modelo pierde accuracy en MATH-500 (12,8% frente al base, una caída de 18,1 puntos), en AMC23 (4,4%, -5,0 puntos) y en AIME24 (0,0%, -1,2 puntos). Además, el 32% de las respuestas de MATH-500 no terminan dentro del límite de 16.384 tokens generados.

Se trata, por tanto, de un artefacto de investigación y no de un modelo destinado a producción. Su interés es metodológico: documenta con rigor (semilla, subconjunto de datos, commit de código, hardware) el fenómeno de la "noise floor" o suelo de ruido en el ajuste fino con trazas largas, y publica las generaciones completas para su análisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-0.5B-Instruct); entrenamiento con longitud máxima de 16.384 |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; compatible con cuantizaciones estándar de transformers/llama.cpp no verificadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas, RoPE y normalización RMSNorm, con 494 millones de parámetros. El ajuste fino es completo (no LoRA), con learning rate 5e-5, 4 épocas, batch global de 8 y longitud máxima de 16.384 tokens. Se usó la semilla 2 y el subconjunto de datos 3 del dataset OpenR1-Math-220k (8.000 trazas), sobre una GPU NVIDIA A40. El commit de código del experimento es `5a3df351c9352944885e87fe9130034b7c482b61`.

Los datos de entrenamiento son trazas de razonamiento matemático producidas por DeepSeek-R1 sobre problemas de NuminaMath 1.5, recopiladas en OpenR1-Math-220k. No se aplicó RLHF ni DPO posterior; el experimento se limita al ajuste supervisado sobre trazas largas. La evaluación se realizó con temperatura 0,6, top-p 0,95, sin top-k ni penalización por repetición (a diferencia de la generación por defecto del modelo base, que usa top-k 20 y penalización 1,1), permitiendo hasta 16.384 tokens nuevos.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matemático con cadenas de pensamiento largas (el modelo tiende a producir trazas extensas, aunque con menor precisión que el base).
- Generación de código y respuesta a instrucciones generales, limitada por el tamano del modelo (0,5B).
- Soporte de tool calling y function calling: heredado del formato de chat de Qwen2.5, aunque no verificado en este ajuste.
- Capacidades multilingües: limitadas al inglés según la model card, pese a que el base soporta más idiomas.
- No dispone de visión, audio ni modo thinking explícito con etiquetas think.

## Casos de uso

- Estudio académico del efecto de las trazas largas: el modelo sirve como punto de comparación controlado para investigar por qué el ajuste con cadenas de razonamiento extensas degrada el rendimiento en modelos pequeños.
- Análisis de la "noise floor": las generaciones publicadas en el dataset longcot-noise-floor-generations permiten examinar casos de respuestas truncadas y errores sistemáticos.
- Reproducibilidad de experimentos: con semilla, subconjunto y commit documentados, se puede replicar el ajuste en una A40 para validar resultados.
- Docencia sobre ajuste fino: ejemplo didáctico de full fine-tuning con transformers y de evaluación con múltiples muestras por pregunta.
- Baseline negativo en benchmarks matemáticos: útil para calibrar la dificultad de MATH-500, AMC23 y AIME24 en modelos de 0,5B.
- Pruebas de pipelines de evaluación: su tendencia a generar respuestas largas permite validar sistemas de truncado y límites de tokens en infraestructura de evaluación.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Accuracy | Diferencia vs base [IC 95%] |
|---|---|---|---|
| AIME24 | 8 | 0,0% | -1,2 [-3,3; +0,0] puntos |
| AMC23 | 8 | 4,4% | -5,0 [-8,8; -1,9] puntos |
| MATH-500 | 4 | 12,8% | -18,1 [-20,8; -15,3] puntos |

Muestreo con temperatura 0,6 y top-p 0,95, hasta 16.384 tokens nuevos. El 32,0% de las respuestas de MATH-500 no finalizaron dentro de ese límite.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 2 y 4 GB según longitud de contexto.
- GPU recomendadas: NVIDIA A40 (usada en el entrenamiento), A100, H100 para entrenamiento; cualquier GPU con al menos 4 GB para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU con cuantización.
- Opciones de despliegue: transformers (recomendado por el autor), text-generation-inference, endpoints compatibles; llama.cpp y Ollama no verificados pero plausibles por el formato Qwen2.
- Latencia y throughput: no disponible. Cabe esperar generaciones muy largas (hasta 16.384 tokens) que incrementan la latencia en comparación con el base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d3-t2 | 0,49B | 32.768 | 12,8% | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,49B | 32.768 | 30,9% (implícito: 12,8% + 18,1) | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | no disponible en la información | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | 32.768 | no disponible en la información | MIT | Hugging Face |

La comparación con el base es la más relevante: el ajuste con trazas largas reduce la accuracy de MATH-500 en 18,1 puntos, lo que convierte a este modelo en un caso de degradación documentada más que en una mejora.

## Limitaciones y advertencias

- Rendimiento matemático claramente inferior al modelo base en los tres benchmarks evaluados.
- Alto porcentaje de respuestas truncadas: el 32% de las de MATH-500 no terminan en 16.384 tokens, lo que indica tendencia a la verbosidad sin cierre.
- El propio autor declara que es un resultado de investigación y no debe usarse más allá de su estudio.
- Idiomas: solo inglés declarado; el multilingüismo del base puede haberse degradado.
- Riesgo de alucinación elevado por el tamano del modelo (0,5B) y por el ajuste sobre trazas largas sin verificación.
- Sesgos: no documentados en la información disponible; hereda los del base y los del dataset OpenR1-Math-220k.
- Licencia Apache-2.0 permite uso comercial, pero el autor desaconseja explícitamente su uso en producción.
- El dataset de trazas proviene de DeepSeek-R1 (MIT) y NuminaMath 1.5 (Apache-2.0), con posibles restricciones por fuente no detalladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d3-t2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Repositorio del proyecto: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Código (DOI): https://doi.org/10.5281/zenodo.25068432
- Informe técnico Qwen2.5: https://arxiv.org/abs/2412.15115
- Dataset NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1

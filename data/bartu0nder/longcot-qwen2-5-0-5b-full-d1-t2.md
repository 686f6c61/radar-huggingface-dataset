# Bartu0nder/longcot-qwen2.5-0.5b-full-d1-t2

## Resumen

longcot-qwen2.5-0.5b-full-d1-t2 es un ajuste fino completo del modelo Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder como parte de un experimento de investigación sobre el efecto del razonamiento de cadena larga (long chain-of-thought) en modelos pequeños. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 494 millones de parámetros, y se entrena sobre 8.000 trazas de razonamiento del dataset OpenR1-Math-220k, generadas originalmente por DeepSeek-R1.

El objetivo del experimento es medir si el ajuste fino sobre trazas de razonamiento largas mejora o degrada el rendimiento matemático de un modelo de 0,5B parámetros. El resultado documentado por el autor es una degradación significativa: la precisión en MATH-500 cae 17,3 puntos respecto al modelo base. El propio autor lo describe como un "resultado de investigación" y advierte explícitamente de que no está pensado para uso más allá de su estudio.

Por tanto, esta ficha describe un artefacto de investigación con valor metodológico (documenta un "suelo de ruido" en el ajuste fino con CoT largo en modelos pequeños), no un modelo listo para producción. Es relevante para investigadores que estudian la destilación de razonamiento y los límites de capacidad en modelos sub-1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), basado en Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento y evaluación (la ventana nativa de Qwen2.5-0.5B es mayor; el autor fija 16.384 para el experimento) |
| Tipos de cuantizacion | no disponible en la model card (pesos en bfloat16; cuantización GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 494M parámetros con atención causal estándar. No se introducen cambios arquitectónicos: se reutiliza la pila del modelo base y se reentrenan todos los pesos. El entrenamiento usó learning rate 5e-5, 4 épocas, batch global de 8, longitud máxima de 16.384 tokens, semilla 2 y el subconjunto de datos "d1" (8.000 trazas de OpenR1-Math-220k). Se ejecutó en una GPU NVIDIA A40.

Los datos de entrenamiento son trazas de razonamiento matemático de OpenR1-Math-220k, un dataset derivado de NuminaMath 1.5 cuyas trazas fueron generadas por DeepSeek-R1. Los identificadores exactos de las 8.000 muestras están en `training_ids.csv`, con hash sha256 documentado. No se menciona RLHF ni DPO; es un ajuste fino supervisado sobre trazas de razonamiento. La innovación metodológica no está en el modelo sino en el diseño experimental: el autor publica preregistro, código y paper en el repositorio `bartuonder/longcot-noise-floor`, y evalúa con un protocolo explícito (temperatura 0,6, top-p 0,95, sin top-k ni penalización por repetición, hasta 16.384 tokens nuevos).

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matemático de cadena larga: el ajuste busca producir trazas de razonamiento extensas, aunque el autor documenta que degrada la precisión final.
- Generación de código y matemáticas básicas: capacidades limitadas por el tamaño del modelo base (0,5B).
- Soporte de tool calling / function calling: no documentado en la model card; heredable del base solo si el ajuste no lo ha degradado, sin garantía.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo inglés declarado (`language: en`).
- Modo "thinking": el modelo se entrena sobre trazas con etiquetas think, pero no se documenta un modo de razonamiento controlable.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Estudio del efecto del CoT largo en modelos pequeños: el modelo sirve como punto de comparación controlado frente a su base para medir cuánto degrada o mejora el ajuste con trazas de razonamiento largas en MATH-500, AIME24 y AMC23.
- Reproducción de experimentos de destilación de razonamiento: con el preregistro, el código y los IDs de entrenamiento publicados, un investigador puede replicar el ajuste y verificar la caída de precisión documentada.
- Análisis de "suelo de ruido" en fine-tuning: útil para estudiar cuándo el ajuste fino sobre datos sintéticos de un modelo grande (DeepSeek-R1) aporta señal y cuándo solo añade ruido en modelos de 0,5B.
- Evaluación de protocolos de decoding: el autor publica las generaciones en `longcot-noise-floor-generations`, lo que permite analizar el efecto de temperatura, top-p y longitud máxima en la calidad de las respuestas.
- Docencia y formación: ejemplo práctico de cómo un ajuste fino mal calibrado puede degradar un modelo base, útil en cursos de post-entrenamiento.
- Baseline negativo en papers: como referencia de un ajuste que empeora el rendimiento, para comparar con métodos que sí mejoran (p. ej., destilación selectiva, RL con verificación).

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs. base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,0% | -1,2 [-3,3, +0,0] puntos |
| amc23 | 8 | 3,8% | -5,6 [-10,0, -1,9] puntos |
| math500 | 4 | 13,5% | -17,3 [-20,0, -14,8] puntos |

Evaluado con temperatura 0,6, top-p 0,95, sin top-k ni penalización por repetición, y hasta 16.384 tokens nuevos. El 33,3% de las respuestas de MATH-500 no terminaron dentro de ese límite, lo que indica que el modelo genera trazas excesivamente largas sin converger a una respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 (494M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, 2-3 GB con contexto de 16.384 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una NVIDIA A40, pero la inferencia cabe en GPUs consumer.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU con llama.cpp si se generan pesos GGUF (no publicados por el autor).
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). vLLM y llama.cpp son viables técnicamente pero no están documentados por el autor.
- Latencia y throughput: no disponibles. El tamaño del repo es de 1,0 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d1-t2 | 494M | 16.384 (experimento) | 13,5% | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494M | mayor que 16.384 (nativo) | ~30,8% (implícito: 13,5% + 17,3) | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | mayor que 16.384 (nativo) | no disponible en la información | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 (según su card) | no disponible en la información | MIT | Hugging Face |

La comparación directa más relevante es con el modelo base: el ajuste pierde 17,3 puntos en MATH-500, 5,6 en AMC23 y 1,2 en AIME24. Los demás modelos se incluyen como referencia de categoría; sus cifras de MATH-500 no están en la información proporcionada.

## Limitaciones y advertencias

- Degradación documentada: el ajuste empeora el rendimiento matemático respecto al base en los tres benchmarks evaluados; el autor lo declara explícitamente como resultado de investigación y no apto para uso más allá de su estudio.
- Longitud excesiva de las trazas: el 33,3% de las respuestas de MATH-500 no terminan en 16.384 tokens, lo que provoca fallos por truncamiento y aumenta el coste de inferencia.
- Sesgos: no documentados por el autor; heredables del modelo base y de las trazas de DeepSeek-R1 y NuminaMath 1.5.
- Riesgo de alucinación: elevado en matemáticas, dado que el modelo genera razonamientos largos que no convergen a una respuesta correcta.
- Idioma: solo inglés declarado; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja su uso en producción; además, las trazas de entrenamiento provienen de DeepSeek-R1 (MIT) y NuminaMath 1.5 (Apache-2.0), cuya cadena de licencias el autor documenta pero no garantiza por fuente.
- Modelo de 0,5B: capacidad intrínseca limitada para razonamiento matemático complejo, tool calling fiable y tareas multi-paso.
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ oficiales, lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d1-t2
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Código, preregistro y paper: https://github.com/bartuonder/longcot-noise-floor
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Qwen2.5 Technical Report: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

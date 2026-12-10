# Bartu0nder/longcot-qwen2.5-0.5b-full-d1-t1

## Resumen

longcot-qwen2.5-0.5b-full-d1-t1 es un ajuste fino completo (full fine-tuning) del modelo Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder como artefacto de investigación. El objetivo del experimento es estudiar el efecto de entrenar sobre trazas de razonamiento largas (long chain-of-thought) en un modelo pequeño, empleando 8.000 trazas del dataset open-r1/OpenR1-Math-220k generadas por DeepSeek-R1. El resultado es un modelo que, según su propia model card, rinde peor que su base en tareas de matemáticas.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5, con 494.032.768 parámetros totales y licencia Apache-2.0. No está pensado para uso en producción: el autor lo describe explícitamente como "research output, not intended for use beyond studying it". Su interés es metodológico, ya que documenta un caso de degradación por sobreajuste a trazas largas en un modelo de 0,5B de parámetros.

La relevancia actual es limitada pero concreta: sirve como referencia negativa para quienes investigan destilación de razonamiento en modelos pequeños y quieren entender por qué el long CoT no siempre transfiere bien a escalas reducidas. La evaluación publicada muestra caídas de hasta 16,1 puntos en MATH-500 respecto al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó longitud máxima de 16.384 tokens) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct en la revisión `7ae557604adf67be50417f59c2c2f167def9a775`, un transformer decoder-only denso con atención causal estándar y RoPE. El ajuste fino fue completo (no LoRA), con learning rate 5e-5, 4 épocas, batch global de 8 y longitud máxima de 16.384 tokens, ejecutado sobre una GPU NVIDIA A40 con semilla 1 y el subconjunto de datos 1 (commit de código `5a3df351c9352944885e87fe9130034b7c482b61`).

Los datos de entrenamiento son 8.000 trazas de open-r1/OpenR1-Math-220k (revisión `e4e141ec9dea9f8326f4d347be56105859b2bd68`), un dataset de problemas matemáticos derivado de NuminaMath 1.5 cuyas trazas fueron generadas por DeepSeek-R1. Los identificadores exactos están en `training_ids.csv`. No se menciona RLHF, DPO ni ninguna innovación arquitectónica adicional; el experimento se limita a imitar trazas de razonamiento largas mediante supervisión.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matemático con trazas largas (long chain-of-thought), aunque con precisión degradada respecto al base.
- Generación de código y respuesta a instrucciones básicas, por herencia del ajuste instructivo original.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo genera trazas largas pero sin evaluación de uso agéntico.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: el modelo produce trazas de razonamiento extensas, pero no se documentan etiquetas think explícitas ni un modo de pensamiento conmutable.

## Casos de uso

- Estudio de degradación por long CoT: replicar el experimento y analizar por qué el ajuste sobre trazas de DeepSeek-R1 reduce la precisión en MATH-500 en un modelo de 0,5B. Es el uso principal declarado por el autor.
- Referencia negativa en investigación de destilación: comparar este resultado con otros ajustes sobre OpenR1-Math-220k para aislar el efecto del tamaño del modelo y de la longitud de las trazas.
- Análisis de presupuesto de tokens: el 28,2% de las respuestas de MATH-500 no terminaron en 16.384 tokens, lo que permite estudiar la relación entre longitud de generación y precisión en modelos pequeños.
- Docencia sobre fine-tuning: ejemplo reproducible de full fine-tuning con hiperparámetros documentados (learning rate, épocas, batch, semilla) para cursos de ajuste de modelos.
- Auditoría de datasets de razonamiento: usar las generaciones publicadas en longcot-noise-floor-generations para inspeccionar cómo un modelo de 0,5B imita trazas de un modelo mucho mayor.
- Pruebas de infraestructura de inferencia: modelo pequeño (1 GB de repo) útil para validar pipelines de transformers y TGI antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs. base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,0% | -1,2 [-3,3; +0,0] puntos |
| amc23 | 8 | 4,7% | -4,7 [-8,4; -1,2] puntos |
| math500 | 4 | 14,8% | -16,1 [-18,7; -13,4] puntos |

Evaluación con temperatura 0,6 y top-p 0,95, top-k y penalización por repetición desactivados, y hasta 16.384 tokens nuevos. El 28,2% de las respuestas de MATH-500 no finalizaron dentro de ese límite.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB de pesos más caché KV; cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: NVIDIA A40 (usada en entrenamiento), RTX 3060 12 GB, RTX 4060, RTX 4090, A100 o H100 para despliegues con mucho batch.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 4 GB de VRAM; también puede ejecutarse en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (el tag endpoints_compatible está presente), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d1-t1 | 494 M | no disponible | 14,8% | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | 32.768 tokens (según la documentación de Qwen2.5) | ~30,9% (implícito: +16,1 puntos sobre el ajustado) | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |

La comparación relevante es con su propio modelo base, que supera al ajustado en los tres benchmarks evaluados. No se dispone de datos de otros ajustes sobre OpenR1-Math-220k en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en matemáticas: -16,1 puntos en MATH-500, -4,7 en amc23 y -1,2 en aime24. No debe usarse como sustituto del base para tareas matemáticas.
- El autor lo declara explícitamente como artefacto de investigación no apto para uso fuera del estudio.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los del modelo base Qwen2.5.
- Riesgo de alucinación: elevado en razonamiento matemático, dado que el 28,2% de las respuestas de MATH-500 no terminan en 16.384 tokens y la precisión es muy baja.
- Limitación de idioma: solo inglés según la model card.
- Licencia Apache-2.0 permite uso comercial, pero el propio autor desaconseja su uso en producción por el deterioro de capacidades.
- Las trazas de entrenamiento provienen de DeepSeek-R1 (licencia MIT) y NuminaMath 1.5 (Apache-2.0 sin licencia por fuente), lo que conviene revisar si se redistribuye el modelo en contextos corporativos.
- Sin cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con herramientas específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d1-t1
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Código, preregistro y fuente del paper: https://github.com/bartuonder/longcot-noise-floor
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset origen de los problemas: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo que generó las trazas: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Informe técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

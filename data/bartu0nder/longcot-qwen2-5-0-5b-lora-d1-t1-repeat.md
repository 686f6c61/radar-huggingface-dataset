# Bartu0nder/longcot-qwen2.5-0.5b-lora-d1-t1-repeat

## Resumen

longcot-qwen2.5-0.5b-lora-d1-t1-repeat es un adaptador LoRA de investigación entrenado sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba Cloud. Lo desarrolla Bartu Önder y su propósito declarado no es el uso práctico, sino el estudio del efecto de las trazas de razonamiento largas (long chain-of-thought) en modelos pequeños. El adaptador se entrena sobre 8.000 trazas del dataset open-r1/OpenR1-Math-220k, generadas originalmente por DeepSeek-R1, y se evalúa en problemas de matemáticas de competición.

El resultado documentado por el autor es negativo: el fine-tuning degrada de forma clara la precisión del modelo base en MATH-500 (14,4 % frente a una línea base superior, con una caída de 16,4 puntos), y un 38,1 % de las respuestas no terminan dentro del límite de 16.384 tokens. El modelo se publica como artefacto de investigación reproducible, con preregistro, código y paper asociados, no como un modelo listo para producción.

Por su tamaño (0,5B parámetros) y su naturaleza de adaptador PEFT, es relevante para quienes investigan el equilibrio entre longitud de razonamiento y precisión en modelos pequeños, y como ejemplo de resultado negativo publicado de forma rigurosa. No debe confundirse con un modelo instructivo utilizable: el propio autor advierte que no está pensado para uso más allá de su estudio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre el modelo base |
| Parámetros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA añade un subconjunto no especificado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó longitud máxima 16.384) |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct en la revisión `7ae557604adf67be50417f59c2c2f167def9a775`, un transformer decoder-only de 0,5B parámetros. El método es LoRA con rango 64 y alpha 128, learning rate 2e-4, 4 épocas, batch global 8 y longitud máxima de 16.384 tokens. El entrenamiento se ejecutó en una GPU NVIDIA A40 con semilla 1 y el subconjunto de datos 1 (commit de código `0b52f1cc620cb3f04460de255bddee0827364be6`).

Los datos son 8.000 trazas de open-r1/OpenR1-Math-220k (revisión `e4e141ec9dea9f8326f4d347be56105859b2bd68`), cuyos identificadores se publican en `training_ids.csv` con hash sha256 verificable. Esas trazas fueron generadas por DeepSeek-R1 y los problemas provienen de NuminaMath 1.5. No se documenta RLHF ni DPO; el objetivo del experimento es medir el efecto de imitar trazas de razonamiento largas en un modelo pequeño, y el resultado es una caída de precisión respecto al base.

## Capacidades

- Generación de texto y razonamiento matemático en inglés, heredadas del modelo base Qwen2.5-0.5B-Instruct.
- Producción de trazas de razonamiento largas (long chain-of-thought) como consecuencia del entrenamiento, si bien con frecuencia no concluyen dentro de 16.384 tokens.
- No se documenta soporte de tool calling ni function calling específico del adaptador.
- No se documenta soporte de agentes ni razonamiento multi-paso fiable; el autor señala que el modelo no está pensado para uso práctico.
- Capacidades multilingües limitadas al inglés según la model card.
- No dispone de visión ni audio.

## Casos de uso

- Estudio de resultados negativos en fine-tuning: el adaptador sirve para reproducir y analizar por qué imitar trazas largas degrada la precisión en modelos de 0,5B, usando el preregistro y el código publicados.
- Investigación sobre longitud de razonamiento: permite medir la proporción de respuestas que no terminan dentro de un límite de tokens (38,1 % en MATH-500) y estudiar el fenómeno de "noise floor".
- Reproducibilidad de experimentos: el hash de los identificadores de entrenamiento y la revisión exacta del modelo base permiten replicar el entrenamiento y la evaluación.
- Análisis de datos sintéticos de razonamiento: útil para evaluar la calidad y utilidad de las trazas de DeepSeek-R1 en modelos pequeños.
- Docencia y formación: ejemplo didáctico de configuración LoRA, evaluación con múltiples muestras por pregunta y reporte de intervalos de confianza.
- Comparación de metodologías de destilación: punto de referencia para contrastar con otras estrategias de entrenamiento sobre el mismo dataset y modelo base.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia respecto al base [IC 95 %] |
|---|---|---|---|
| aime24 | 8 | 0,4 % | -0,8 [-2,5; +0,0] puntos |
| amc23 | 8 | 2,8 % | -6,6 [-10,9; -2,8] puntos |
| math500 | 4 | 14,4 % | -16,4 [-19,0; -13,8] puntos |

Evaluación con temperatura 0,6 y top-p 0,95, top-k y penalización por repetición desactivados, y hasta 16.384 tokens nuevos. El 38,1 % de las respuestas de MATH-500 no finalizaron dentro de ese límite. Las generaciones están publicadas en el dataset longcot-noise-floor-generations.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en bfloat16 para el modelo base de 0,5B; el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; el autor entrenó en una NVIDIA A40.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia con cuantización.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF, y vLLM o TGI tras fusionar los pesos.
- Latencia y throughput: no disponibles en la información proporcionada; la generación de hasta 16.384 tokens por respuesta implica latencias altas en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d1-t1-repeat | 0,5B + LoRA | no disponible (entrenado a 16.384) | 14,4 % | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (según el modelo base) | superior al adaptador (diferencia de +16,4 puntos) | Apache-2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 4.096 tokens (según el modelo base) | no disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparación directa más relevante es con su propio modelo base, que supera al adaptador en todos los benchmarks reportados. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que es un resultado de investigación y no está pensado para uso más allá de su estudio.
- Degrada la precisión del modelo base: -16,4 puntos en MATH-500, -6,6 en AMC23 y -0,8 en AIME24.
- Un 38,1 % de las respuestas de MATH-500 no terminan dentro de 16.384 tokens, lo que provoca latencias altas y respuestas truncadas.
- Solo soporta inglés según la model card.
- Riesgo de alucinación y de trazas de razonamiento largas sin conclusión, inherente a modelos de 0,5B entrenados sobre trazas de un modelo mucho mayor.
- Licencia Apache-2.0, que permite uso comercial, pero el autor desaconseja explícitamente su uso en producción.
- Depende de una revisión concreta del modelo base; usar otra revisión puede alterar el comportamiento.
- Los datos de entrenamiento derivan de DeepSeek-R1 y NuminaMath 1.5, con las condiciones de licencia de cada fuente original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d1-t1-repeat
- Dataset de generaciones: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Repositorio de código y preregistro: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Código (DOI): https://doi.org/10.5281/zenodo.25068432
- Informe técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Dataset NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

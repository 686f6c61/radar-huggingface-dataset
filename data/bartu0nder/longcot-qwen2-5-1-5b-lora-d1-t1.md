# Bartu0nder/longcot-qwen2.5-1.5b-lora-d1-t1

## Resumen

longcot-qwen2.5-1.5b-lora-d1-t1 es un adaptador LoRA de investigación entrenado por Bartu Önder sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. El adaptador se ha afinado con 8.000 trazas de razonamiento largo del dataset open-r1/OpenR1-Math-220k, generadas originalmente por DeepSeek-R1, con el objetivo declarado de estudiar el efecto del entrenamiento con cadenas de pensamiento extensas sobre el rendimiento matemático. El resultado es un artefacto de investigación, no un modelo listo para producción: el propio autor advierte que el fine-tuning degradó la precisión en MATH-500 muy por debajo de la del modelo base.

Técnicamente es un adaptador PEFT de rango 64 y alpha 128, entrenado 4 épocas con una longitud máxima de 16.384 tokens sobre una NVIDIA A40. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador en safetensors, por lo que requiere cargar el modelo base Qwen2.5-1.5B-Instruct en una revisión concreta (989aa7980e4cf806f80c7fef2b1adb7bc71aa306) para funcionar.

Su relevancia es metodológica: documenta un caso de "suelo de ruido" (noise floor) en el que el entrenamiento con trazas largas de razonamiento no mejora, sino que perjudica, la exactitud en benchmarks matemáticos estándar. Es útil para investigadores que estudien los límites del entrenamiento con cadenas de pensamiento largas y para quienes necesiten reproducir experimentos negativos con preregistro y código público.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parámetros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un número no disponible de parámetros entrenables |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens usados en entrenamiento y evaluación; la ventana nativa del base Qwen2.5-1.5B-Instruct es de 32.768 tokens |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en bfloat16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros con atención causal estándar y RoPE. El ajuste es un LoRA de rango 64 y alpha 128, con tasa de aprendizaje 2e-4, 4 épocas, batch global 8, longitud máxima 16.384 y semilla 1, ejecutado en una NVIDIA A40. El código corresponde al commit 0b52f1cc620cb3f04460de255bddee0827364be6.

Los datos de entrenamiento son 8.000 trazas del subconjunto open-r1/OpenR1-Math-220k en la revisión e4e141ec9dea9f8326f4d347be56105859b2bd68, cuyos identificadores se listan en training_ids.csv (sha256 de la lista: ea0e4391a4ca7324065635fccf1f7223f741bb8c710894120c66b8703aba8446). Las trazas provienen de DeepSeek-R1 y los problemas de NuminaMath 1.5. No se documenta RLHF ni DPO adicional; el entrenamiento es supervisado sobre trazas largas de razonamiento. La innovación metodológica es precisamente el diseño de experimento controlado (preregistro, subconjunto de datos, semilla fija) para medir el efecto del razonamiento largo sobre la exactitud.

## Capacidades

- Generación de texto y razonamiento paso a paso en inglés, heredadas del base Qwen2.5-1.5B-Instruct.
- Razonamiento matemático con cadenas de pensamiento largas (hasta 16.384 tokens generados), aunque con precisión degradada respecto al base.
- Generación de código y matemáticas básicas propias del base, no evaluadas específicamente en este adaptador.
- Soporte de tool calling y function calling heredado del base Qwen2.5-Instruct (no reentrenado en este adaptador).
- Capacidades multilingües limitadas al inglés según la model card, aunque el base soporta más idiomas.
- No incluye visión, audio ni modo thinking explícito con etiquetas think; el razonamiento largo se produce como texto plano.

## Casos de uso

- Investigación sobre el efecto del razonamiento largo: reproducir el experimento de "noise floor" comparando la exactitud del adaptador con la del base en MATH-500, AIME24 y AMC23 usando las generaciones publicadas.
- Estudio de degradación por sobreentrenamiento: analizar por qué 4 épocas sobre 8.000 trazas largas reducen la precisión en 12,6 puntos en MATH-500 y qué relación tiene con el 30,6% de respuestas que no terminan en 16.384 tokens.
- Auditoría de datasets de razonamiento: usar el adaptador como sonda para evaluar la calidad y utilidad de las trazas de OpenR1-Math-220k en modelos pequeños.
- Docencia y formación: ejemplo práctico de fine-tuning LoRA con PEFT, configuración de hiperparámetros y evaluación reproducible con preregistro.
- Reproducibilidad de experimentos negativos: el código, preregistro y paper en Zenodo permiten replicar el pipeline completo en una sola GPU A40.
- Análisis de longitud de generación: estudiar la distribución de longitudes de respuesta y la tasa de truncamiento en tareas matemáticas con modelos de 1,5B.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Exactitud del adaptador | Diferencia vs. base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 1,2% | -0,4 [-1,7; +0,8] puntos |
| amc23 | 8 | 18,1% | -4,4 [-9,7; +0,6] puntos |
| math500 | 4 | 42,7% | -12,6 [-15,3; -9,8] puntos |

Evaluación con temperatura 0,6, top-p 0,95, top-k y penalización por repetición desactivados, y hasta 16.384 tokens nuevos. El 30,6% de las respuestas de MATH-500 no terminaron dentro de ese límite. Las generaciones están en el dataset Bartu0nder/longcot-noise-floor-generations.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en bfloat16 para el modelo base de 1,5B más el adaptador; en cuantización de 8 bits, unos 2 GB; en 4 bits, alrededor de 1,5 GB.
- GPU recomendadas: NVIDIA A40 (usada en el entrenamiento), A100, H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090, RTX 4080 para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM (RTX 3060, RTX 4060 Ti, etc.).
- Opciones de despliegue: transformers + peft (recomendado por el autor), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp y Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles. La generación de hasta 16.384 tokens implica latencias altas en GPU de consumo; se recomienda limitar max_new_tokens en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-1.5b-lora-d1-t1 | 1,5B + LoRA | 16.384 (entrenamiento) | 42,7% | Apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 | 55,3% (implícito: 42,7% + 12,6) | Apache-2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 4.096 | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 | no disponible en la información proporcionada | MIT | Hugging Face |

La comparación directa más fiable es con el base, ya que el autor reporta la diferencia de -12,6 puntos en MATH-500. Para el resto de alternativas no se dispone de cifras verificadas en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que es un resultado de investigación y no está pensado para uso más allá de su estudio.
- Degrada la precisión del base en los tres benchmarks evaluados: -12,6 puntos en MATH-500, -4,4 en AMC23 y -0,4 en AIME24.
- El 30,6% de las respuestas de MATH-500 no terminan dentro de los 16.384 tokens, lo que indica una tendencia a generar cadenas excesivamente largas.
- Solo declara inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior al del base.
- Riesgo de alucinación heredado del base y potencialmente amplificado por cadenas de razonamiento largas sin verificación.
- Requiere cargar el modelo base en una revisión concreta; no es un modelo autónomo.
- Licencia Apache-2.0 permite uso comercial, pero las trazas derivan de DeepSeek-R1 (MIT) y NuminaMath 1.5 (Apache-2.0 sin licencia por fuente), lo que conviene revisar antes de un uso comercial.
- No hay datos de sesgos específicos ni evaluaciones de seguridad publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-1.5b-lora-d1-t1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Código y preregistro: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Código (DOI): https://doi.org/10.5281/zenodo.25068432
- Qwen2.5 Technical Report: https://arxiv.org/abs/2412.15115
- NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

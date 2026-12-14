# Bartu0nder/longcot-qwen2.5-0.5b-lora-d2-t2

## Resumen

longcot-qwen2.5-0.5b-lora-d2-t2 es un adaptador LoRA de investigación entrenado por Bartu Önder sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El objetivo del experimento era estudiar el efecto del entrenamiento con trazas de razonamiento largas (long chain-of-thought) sobre un modelo pequeño de 0,5 mil millones de parámetros, empleando 8.000 trazas del conjunto de datos open-r1/OpenR1-Math-220k, generadas originalmente por DeepSeek-R1.

El resultado es un caso de estudio negativo: según la propia model card, el ajuste fino degradó la precisión del modelo en MATH-500 muy por debajo de su base (14,1 % frente a una caída de 16,7 puntos porcentuales), y un 40,7 % de las respuestas no terminaron dentro del límite de 16.384 tokens. El autor lo declara explícitamente como un artefacto de investigación, no apto para uso más allá de su estudio.

Por tanto, esta ficha describe un adaptador PEFT de pequeño tamaño (0,1 GB) pensado para reproducir y analizar el fenómeno del "suelo de ruido" en el entrenamiento con cadenas de razonamiento largas, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (rango 64, alpha 128) |
| Parámetros totales | 0,5 mil millones (modelo base); el adaptador añade un número de parámetros no disponible en la información |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible explícitamente; el entrenamiento usó longitud máxima de 16.384 tokens y la evaluación permitió hasta 16.384 tokens nuevos |
| Tipos de cuantización | no disponible en la información (el adaptador se carga en bfloat16 según el ejemplo de uso) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros. El ajuste se realizó mediante LoRA con rango 64 y alpha 128, tasa de aprendizaje 2e-4, 4 épocas, batch global de 8 y longitud máxima de 16.384 tokens, con semilla de entrenamiento 2 y subconjunto de datos 2. El entrenamiento se ejecutó en una GPU NVIDIA A40 (commit de código 0b52f1cc620cb3f04460de255bddee0827364be6).

Los datos de entrenamiento son 8.000 trazas del dataset open-r1/OpenR1-Math-220k (revisión e4e141ec9dea9f8326f4d347be56105859b2bd68), cuyos identificadores se listan en training_ids.csv. Según la model card, esos problemas provienen de NuminaMath 1.5 y las trazas fueron producidas por DeepSeek-R1. No se menciona el uso de RLHF o DPO; el entrenamiento es un ajuste supervisado sobre trazas de razonamiento largas. La innovación metodológica del trabajo es precisamente el estudio del efecto de estas trazas largas sobre un modelo pequeño, con preregistro y código publicados.

## Capacidades

- Generación de texto en inglés sobre la base de Qwen2.5-0.5B-Instruct.
- Razonamiento matemático con cadenas de pensamiento largas (el propósito del ajuste), aunque con rendimiento degradado respecto al base.
- Herencia de las capacidades del modelo base (Qwen2.5-0.5B-Instruct), no detalladas en la información disponible.
- Soporte de tool calling o function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking: el adaptador está entrenado sobre trazas de razonamiento largas con etiquetas think, pero no se documenta un modo de activación explícito.

## Casos de uso

- Estudio académico del efecto del long chain-of-thought en modelos pequeños: reproducir el experimento y analizar por qué el ajuste degrada la precisión en MATH-500, usando el código y el preregistro publicados.
- Análisis del "suelo de ruido" en el entrenamiento: comparar las generaciones del adaptador con las del base mediante el dataset longcot-noise-floor-generations para estudiar fallos de terminación y respuestas incompletas.
- Investigación sobre longitud de generación y presupuesto de tokens: el 40,7 % de respuestas que no terminan en 16.384 tokens lo convierte en un caso útil para estudiar control de longitud y truncamiento.
- Docencia y formación en ajuste fino con PEFT: ejemplo realista de configuración LoRA (rango, alpha, épocas, batch) sobre un modelo de 0,5B en una sola GPU A40.
- Reproducibilidad de experimentos: servir como referencia para validar pipelines de evaluación con temperatura 0,6, top-p 0,95 y top-k desactivado.
- Estudio de linaje de datos: analizar el impacto de trazas generadas por DeepSeek-R1 sobre modelos pequeños, dado el origen documentado de los datos.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia frente al base [IC 95 %] |
|---|---|---|---|
| aime24 | 8 | 0,0 % | -1,2 [-3,3, +0,0] puntos |
| amc23 | 8 | 4,7 % | -4,7 [-8,4, -1,2] puntos |
| math500 | 4 | 14,1 % | -16,7 [-19,5, -14,0] puntos |

Evaluación con temperatura 0,6, top-p 0,95, top-k y penalización por repetición desactivados, y hasta 16.384 tokens nuevos. El 40,7 % de las respuestas de MATH-500 no finalizaron dentro de ese límite. Las generaciones están publicadas en el dataset Bartu0nder/longcot-noise-floor-generations.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en bfloat16 ocupa aproximadamente 1 GB de pesos; con el adaptador y el contexto de 16.384 tokens, la VRAM necesaria depende de la caché KV y no está cuantificada en la información disponible.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A40; para inferencia basta con una GPU consumer moderna.
- Cabe en GPU consumer: sí, cualquier GPU con al menos 4-8 GB de VRAM debería poder cargar el modelo en bfloat16 o cuantizado.
- Opciones de despliegue: carga mediante transformers y peft (según el ejemplo de la model card); el uso con vLLM, llama.cpp, Ollama o TGI no está documentado para este adaptador.
- Latencia y throughput estimados: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d2-t2 | 0,5B + LoRA | hasta 16.384 tokens en entrenamiento/evaluación | 14,1 % | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en la información | 30,8 % (inferido de la diferencia de -16,7 puntos) | Apache-2.0 | Hugging Face |
| Otros adaptadores long-CoT sobre modelos pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base es la más relevante: el adaptador pierde 16,7 puntos en MATH-500, 4,7 en AMC23 y 1,2 en AIME24 respecto a Qwen2.5-0.5B-Instruct. No se dispone de datos de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que es un resultado de investigación y no está pensado para uso más allá de su estudio.
- Degrada la precisión matemática respecto al modelo base en los tres benchmarks evaluados.
- Un 40,7 % de las respuestas de MATH-500 no terminan dentro de 16.384 tokens, lo que provoca truncamientos y respuestas incompletas.
- Solo soporta inglés según la etiqueta de idioma.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero heredados del modelo base y del dataset de trazas.
- La licencia Apache-2.0 permite uso comercial, pero el rendimiento degradado hace desaconsejable su uso en producción.
- El adaptador requiere cargar el modelo base Qwen2.5-0.5B-Instruct en la revisión 7ae557604adf67be50417f59c2c2f167def9a775; usar otra revisión puede romper la compatibilidad.
- La configuración de generación del base (top-k 20 y penalización 1,1) debe desactivarse para reproducir la evaluación, según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d2-t2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Código, preregistro y fuente del paper: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Código (DOI): https://doi.org/10.5281/zenodo.25068432
- Informe técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Dataset NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

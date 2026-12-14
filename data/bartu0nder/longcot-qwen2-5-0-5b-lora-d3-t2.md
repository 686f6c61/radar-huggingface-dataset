# Bartu0nder/longcot-qwen2.5-0.5b-lora-d3-t2

## Resumen

longcot-qwen2.5-0.5b-lora-d3-t2 es un adaptador LoRA de investigación entrenado por Bartu Önder sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El objetivo del experimento es estudiar el efecto del entrenamiento con trazas de razonamiento largas (long chain-of-thought) en un modelo pequeño, empleando para ello 8.000 trazas del conjunto open-r1/OpenR1-Math-220k generadas originalmente por DeepSeek-R1. El adaptador se publica como resultado de investigación y el propio autor advierte de que no está pensado para uso fuera del estudio académico.

El resultado principal del trabajo es negativo: el ajuste fino sobre trazas largas degrada de forma notable la precisión en matemáticas respecto al modelo base. En MATH-500 la exactitud cae hasta el 13,5 %, 17,3 puntos por debajo del base, y un 41,4 % de las respuestas no terminan dentro del límite de 16.384 tokens generados. En AIME24 la precisión es del 0,0 % y en AMC23 del 4,7 %. El modelo es, por tanto, relevante como evidencia empírica sobre los límites del entrenamiento con cadenas de razonamiento extensas en modelos de muy pequeño tamaño (0,5B parámetros), no como herramienta de producción.

Técnicamente se trata de un adaptador PEFT de rango 64 y alpha 128, con licencia Apache-2.0 y pesos en safetensors, que requiere cargar el modelo base Qwen2.5-0.5B-Instruct en la revisión exacta indicada por el autor. El repositorio ocupa 0,1 GB y solo contiene los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base; el adaptador LoRA añade un número de parámetros no especificado en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-0.5B-Instruct según la documentación de Qwen; el entrenamiento usó longitud máxima 16.384 |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantización estándar de transformers/PEFT) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el base en safetensors o bfloat16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros con atención causal estándar y RoPE. El ajuste se realizó con LoRA de rango 64 y alpha 128, tasa de aprendizaje 2e-4, 4 épocas, batch global de 8 y longitud máxima de 16.384 tokens, con semilla 2 y el subconjunto de datos número 3. El entrenamiento se ejecutó en una GPU NVIDIA A40.

Los datos son 8.000 trazas de open-r1/OpenR1-Math-220k (revisión e4e141ec9dea9f8326f4d347be56105859b2bd68), un conjunto de problemas matemáticos procedentes de NuminaMath 1.5 cuyas trazas de razonamiento fueron generadas por DeepSeek-R1. Los identificadores exactos de las muestras usadas están en training_ids.csv, con hash sha256 de la lista d8084c0bcd88e2aba539cf9face25e69db94cbabf3021e515f234d9790e215f9. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna innovación de decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento matemático en inglés, heredadas del modelo base Qwen2.5-0.5B-Instruct.
- Producción de cadenas de razonamiento largas (long chain-of-thought), que es precisamente el comportamiento inducido por el ajuste.
- Seguimiento de instrucciones básico, limitado por el tamaño de 0,5B del modelo base.
- Soporte de tool calling y function calling: no documentado para este adaptador; el base Qwen2.5-Instruct lo soporta de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: solo inglés declarado; el base soporta más idiomas pero el adaptador no los declara.
- Modo thinking explícito: no confirmado; el adaptador induce trazas largas pero la model card no documenta etiquetas think.
- Visión y audio: no disponibles.

## Casos de uso

- Estudio académico del efecto del long chain-of-thought en modelos pequeños: el adaptador sirve como punto de comparación controlado frente al base para medir cómo las trazas largas afectan a la precisión en MATH-500, AIME24 y AMC23.
- Reproducción de experimentos de investigación: el autor publica código, preregistro y paper, de modo que el adaptador permite replicar el pipeline completo de entrenamiento y evaluación con los mismos hiperparámetros y semilla.
- Análisis de la "noise floor" en el razonamiento matemático: el nombre del experimento (longcot-noise-floor) sugiere estudiar el ruido de fondo en la generación de cadenas largas; el adaptador es el artefacto central de ese análisis.
- Docencia sobre ajuste fino con PEFT: por su tamaño reducido (0,1 GB de adaptador y base de 0,5B), es un ejemplo didáctico manejable para explicar LoRA, rango, alpha y evaluación con muestreo múltiple.
- Evaluación de estrategias de truncamiento y presupuesto de tokens: el dato de que el 41,4 % de las respuestas de MATH-500 no terminan en 16.384 tokens permite estudiar políticas de parada y su impacto en la precisión.
- Comparación de datasets de destilación: permite contrastar el efecto de OpenR1-Math-220k frente a otros conjuntos de trazas en modelos de escala 0,5B dentro de un marco experimental reproducible.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs. base [IC 95%] |
|---|---|---|---|
| AIME24 | 8 | 0,0 % | -1,2 [-3,3, +0,0] puntos |
| AMC23 | 8 | 4,7 % | -4,7 [-9,1, -0,6] puntos |
| MATH-500 | 4 | 13,5 % | -17,3 [-19,9, -14,8] puntos |

Evaluación con temperatura 0,6, top-p 0,95, top-k y penalización por repetición desactivados, y un máximo de 16.384 tokens nuevos. El 41,4 % de las respuestas de MATH-500 no finalizaron dentro de ese límite. Las generaciones están publicadas en el dataset Bartu0nder/longcot-noise-floor-generations.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en bfloat16 ocupa aproximadamente 1 GB de pesos; con el adaptador y overhead de inferencia, cabe holgadamente en 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es suficiente; el entrenamiento documentado usó una NVIDIA A40.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers + PEFT (método documentado por el autor), llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF, y vLLM/TGI tras fusionar los pesos.
- Latencia y throughput: no disponibles en la información proporcionada; la generación de hasta 16.384 tokens nuevos implica latencias altas en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d3-t2 | 0,5B + LoRA | 32.768 (base) | 13,5 % | Apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | ~30,8 % (implícito: 13,5 % + 17,3 puntos) | Apache-2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 4.096 | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 | no disponible en esta ficha | MIT | Hugging Face |

La comparación directa con el base es la más relevante: el adaptador pierde 17,3 puntos en MATH-500, 4,7 en AMC23 y 1,2 en AIME24. No se dispone de cifras verificadas de los otros modelos en la información proporcionada, por lo que se indican como no disponibles.

## Limitaciones y advertencias

- El propio autor declara que es un resultado de investigación y no está pensado para uso más allá de su estudio.
- Degrada la precisión matemática del modelo base de forma significativa: -17,3 puntos en MATH-500, -4,7 en AMC23 y -1,2 en AIME24.
- El 41,4 % de las respuestas de MATH-500 no terminan dentro del límite de 16.384 tokens, lo que indica un problema de control de longitud en las cadenas de razonamiento.
- Solo declara inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación y de cadenas de razonamiento largas que no convergen a una respuesta correcta, especialmente en problemas matemáticos.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct también es Apache-2.0 y las trazas de OpenR1-Math-220k derivan de NuminaMath 1.5 y DeepSeek-R1 (MIT); conviene revisar las condiciones de cada fuente antes de un uso derivado.
- Requiere cargar el modelo base en la revisión exacta 7ae557604adf67be50417f59c2c2f167def9a775 para reproducir los resultados.
- No hay datos publicados sobre sesgos específicos del adaptador; los sesgos del base Qwen2.5-0.5B-Instruct son aplicables.
- No apto para producción: precisión muy baja en benchmarks matemáticos y sin soporte documentado de tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d3-t2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset original de problemas: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo generador de trazas: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Código, preregistro y fuente del paper: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Código (DOI): https://doi.org/10.5281/zenodo.25068432
- Informe técnico Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

# Bartu0nder/longcot-qwen2.5-0.5b-lora-d3-t2

## Resumen

longcot-qwen2.5-0.5b-lora-d3-t2 es un adaptador LoRA de investigacion entrenado por Bartu Önder sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El objetivo del experimento era estudiar el efecto del fine-tuning sobre trazas de razonamiento largas (long chain-of-thought) en un modelo pequeno, empleando 8.000 trazas del dataset open-r1/OpenR1-Math-220k. El resultado, segun el propio autor, es un modelo que rinde notablemente peor que su base en tareas de matematicas, por lo que se publica como material de estudio y no como modelo utilizable en produccion.

El adaptador tiene rango 64 y alpha 128, se entreno durante 4 epochs con una tasa de aprendizaje de 2e-4 y una longitud maxima de 16.384 tokens, sobre una GPU NVIDIA A40. El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only de 0,5 mil millones de parametros con ventana de contexto de 32.768 tokens nativa (ampliable), disenado por Alibaba Cloud para instrucciones generales y conversacion.

La relevancia de esta ficha es fundamentalmente metodologica: documenta un caso de "suelo de ruido" (noise floor) en el que el fine-tuning con cadenas de razonamiento largas degrada el rendimiento en MATH-500 en 17,3 puntos porcentuales respecto al base, y en el que el 41,4% de las respuestas no terminan dentro del limite de 16.384 tokens generados. Es util como referencia negativa para quien disene experimentos de destilacion de razonamiento en modelos de menos de 1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (no confirmado para el adaptador); entrenamiento con longitud maxima 16.384 |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de transformers/PEFT) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base Qwen/Qwen2.5-0.5B-Instruct en bfloat16 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, RoPE y capas de normalizacion RMSNorm, segun la arquitectura publica de la familia Qwen2.5. El adaptador tiene rango 64 y alpha 128, y se entreno con tasa de aprendizaje 2e-4, 4 epochs, batch global 8 y longitud maxima de 16.384 tokens, con semilla 2 y el subconjunto de datos 3. El entrenamiento se ejecuto en una NVIDIA A40 y el codigo corresponde al commit `0b52f1cc620cb3f04460de255bddee0827364be6`.

Los datos de entrenamiento son 8.000 trazas del dataset open-r1/OpenR1-Math-220k (revision `e4e141ec9dea9f8326f4d347be56105859b2bd68`), cuyos identificadores se publican en `training_ids.csv`. Segun la model card, esas trazas fueron producidas por DeepSeek-R1 y los problemas provienen de NuminaMath 1.5. No se menciona RLHF ni DPO; el entrenamiento es un fine-tuning supervisado sobre cadenas de razonamiento. La innovacion tecnica declarada no es arquitectonica sino experimental: el autor enmarca el trabajo como un estudio de "suelo de ruido" con pre-registro publico en su repositorio de GitHub.

## Capacidades

- Generacion de texto y razonamiento matematico en ingles, heredadas del modelo base Qwen2.5-0.5B-Instruct.
- Generacion de cadenas de razonamiento largas (long chain-of-thought), que es precisamente lo que se entreno, aunque con resultados degradados en MATH-500.
- Soporte de instrucciones conversacionales multi-turno, propio del base Instruct.
- Soporte de tool calling y function calling: no confirmado en esta ficha; el base Qwen2.5-Instruct lo soporta, pero el adaptador no documenta evaluacion al respecto.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card; el base Qwen2.5 soporta multiples idiomas, pero el adaptador solo declara `en`.
- Modo thinking: no se documenta un modo explicito; el modelo genera trazas largas de forma implicita.

## Casos de uso

- Estudio academico de degradacion por fine-tuning: el adaptador sirve como referencia negativa para medir como el entrenamiento con trazas largas afecta a un modelo de 0,5B; se usaria comparando sus salidas con las del base en el mismo benchmark y con la misma configuracion de muestreo.
- Analisis de longitud de respuesta y truncamiento: con un 41,4% de respuestas de MATH-500 sin terminar en 16.384 tokens, es util para estudiar la relacion entre longitud de cadena de razonamiento y precision en modelos pequenos.
- Reproducibilidad de experimentos: el pre-registro, los identificadores de datos y las generaciones publicadas permiten replicar el pipeline completo en una sola GPU A40 o equivalente.
- Docencia sobre PEFT y LoRA: el adaptador es un ejemplo minimo y bien documentado de como cargar un LoRA con `peft` sobre Qwen2.5 y evaluar con vLLM o transformers.
- Investigacion sobre destilacion de razonamiento: permite contrastar la hipotesis de que destilar trazas de DeepSeek-R1 en modelos de 0,5B mejora el rendimiento matematico, con evidencia de que en esta configuracion no lo hace.
- Auditoria de datos de entrenamiento: el `training_ids.csv` y el hash de la lista de identificadores facilitan estudios de contaminacion o de sesgo de subconjunto en OpenR1-Math-220k.

## Benchmarks y rendimiento

Resultados publicados en la model card, con muestreo a temperatura 0,6, top-p 0,95, sin top-k ni penalizacion por repeticion, y hasta 16.384 tokens nuevos generados:

| Benchmark | Muestras por pregunta | Precision | Diferencia vs base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,0% | -1,2 [-3,3, +0,0] puntos |
| amc23 | 8 | 4,7% | -4,7 [-9,1, -0,6] puntos |
| math500 | 4 | 13,5% | -17,3 [-19,9, -14,8] puntos |

El 41,4% de las respuestas de MATH-500 no finalizaron dentro del limite de 16.384 tokens. Las generaciones completas estan en el dataset Bartu0nder/longcot-noise-floor-generations. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en bfloat16 ocupa aproximadamente 1 GB de pesos; el adaptador LoRA anade una cantidad marginal. En la practica, con cache KV para 16.384 tokens de contexto la VRAM necesaria puede situarse en el rango de 4-8 GB, dependiendo del backend y del batch.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM es suficiente para el modelo base; el autor entreno en una NVIDIA A40, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y equivalentes.
- Opciones de despliegue: transformers con `peft` (metodo documentado en la model card), vLLM con soporte LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La generacion de hasta 16.384 tokens por respuesta implica latencias altas incluso en GPU consumer, y explica en parte el truncamiento observado en MATH-500.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d3-t2 | 0,5B + LoRA | 32.768 (base) | 13,5% | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | 30,8% (implicito: 13,5% + 17,3 puntos) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 (aprox.) | no disponible en esta ficha | MIT | Hugging Face |

La comparacion directa mas relevante es con el propio modelo base: el adaptador pierde 17,3 puntos en MATH-500, 4,7 en AMC23 y 1,2 en AIME24. Frente a destilados mayores de la familia DeepSeek-R1 (1,5B o 7B), el adaptador parte de una base mucho mas pequena y no se han publicado resultados comparables en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento degradado: el autor declara explicitamente que el fine-tuning lowering la precision en MATH-500 muy por debajo del base; no debe usarse como sustituto del modelo base en tareas matematicas.
- Proposito de investigacion: la model card indica "Research output, not intended for use beyond studying it".
- Truncamiento frecuente: el 41,4% de las respuestas de MATH-500 no terminan en 16.384 tokens, lo que invalida muchas generaciones en produccion.
- Idioma: solo se declara ingles; no hay evaluacion en castellano ni en otros idiomas.
- Sesgos: no documentados por el autor; hereda los sesgos del base Qwen2.5-0.5B-Instruct y de las trazas de DeepSeek-R1 usadas para el entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en modelos de 0,5B con cadenas largas el riesgo es estructuralmente alto.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento tienen sus propias condiciones (Qwen2.5 Apache-2.0, OpenR1-Math-220k Apache-2.0, NuminaMath 1.5 Apache-2.0 sin licencia por fuente, DeepSeek-R1 MIT). El autor advierte que NuminaMath 1.5 no especifica licencia por fuente.
- Reproducibilidad: depende de la revision exacta del base (`7ae557604adf67be50417f59c2c2f167def9a775`) y del dataset (`e4e141ec9dea9f8326f4d347be56105859b2bd68`); usar otras revisiones puede alterar los resultados.
- Sin pipeline declarado ni descargas: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d3-t2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de generaciones: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de problemas: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo que genero las trazas: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Codigo, pre-registro y fuente del paper: https://github.com/bartuonder/longcot-noise-floor
- Informe tecnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del base Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE

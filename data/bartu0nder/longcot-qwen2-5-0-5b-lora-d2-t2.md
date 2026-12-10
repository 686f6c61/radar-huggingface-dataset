# Bartu0nder/longcot-qwen2.5-0.5b-lora-d2-t2

## Resumen

longcot-qwen2.5-0.5b-lora-d2-t2 es un adaptador LoRA de investigacion entrenado sobre Qwen/Qwen2.5-0.5B-Instruct por Bartu Önder. El objetivo del experimento es estudiar el efecto del entrenamiento con trazas de razonamiento largas (long chain-of-thought) sobre un modelo pequeno de 0,5 mil millones de parametros, utilizando 8.000 trazas del dataset open-r1/OpenR1-Math-220k, generadas originalmente por DeepSeek-R1. El autor lo publica explicitamente como material de estudio, no como modelo para uso productivo.

El resultado principal del trabajo es negativo: el ajuste con cadenas de razonamiento largas degrada de forma severa la precision en matematicas respecto al modelo base. En MATH-500 la exactitud cae hasta el 14,1%, 16,7 puntos por debajo del base, y ademas el 40,7% de las respuestas no terminan dentro del limite de 16.384 tokens generados. En AIME 2024 la exactitud es del 0,0%.

Se trata, por tanto, de una ficha de interes fundamentalmente metodologico: documenta un caso de "suelo de ruido" (noise floor) en el que el entrenamiento con trazas largas no aporta capacidad de razonamiento al modelo, sino que la destruye parcialmente. La relevancia actual esta en servir de referencia para quienes disenan experimentos de destilacion de razonamiento en modelos pequenos y necesitan lineas base y resultados negativos bien documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (rank 64, alpha 128) |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso longitud maxima de 16.384 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct en la revision 7ae557604adf67be50417f59c2c2f167def9a775, un transformer decoder-only de 0,5 mil millones de parametros. El metodo de ajuste es LoRA con rank 64 y alpha 128, tasa de aprendizaje 2e-4, 4 epocas, batch global de 8 y longitud maxima de secuencia de 16.384 tokens. El entrenamiento se ejecuto en una GPU NVIDIA A40 con semilla 2 y el subconjunto de datos 2.

Los datos de entrenamiento son 8.000 trazas de razonamiento del dataset open-r1/OpenR1-Math-220k (revision e4e141ec9dea9f8326f4d347be56105859b2bd68), cuyos identificadores se publican en training_ids.csv. Segun la model card del dataset, los problemas provienen de NuminaMath 1.5 y las trazas fueron generadas por DeepSeek-R1. No se menciona en la informacion disponible el uso de RLHF, DPO ni ninguna innovacion de decodificacion; el autor documenta una evaluacion con temperatura 0,6, top-p 0,95, top-k y penalizacion por repeticion desactivados, y hasta 16.384 tokens nuevos por respuesta.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matematico con cadenas de pensamiento largas, aunque con precision muy degradada respecto al base.
- Capacidad de seguir el formato de traza larga aprendido del dataset de entrenamiento.
- Soporte de tool calling y function calling heredado del modelo base (no validado en esta ficha).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking nativo mas alla de las trazas largas.

## Casos de uso

- Estudio de resultados negativos en destilacion de razonamiento: sirve como referencia empirica de como el ajuste con trazas largas puede degradar a un modelo pequeno, util para disenar experimentos controlados.
- Analisis de suelo de ruido (noise floor): el autor publica las generaciones en un dataset aparte, lo que permite analizar donde falla el modelo y por que no termina las respuestas.
- Reproducibilidad de experimentos: el repositorio de GitHub incluye codigo, preregistro y fuente del paper, lo que facilita replicar el pipeline LoRA sobre Qwen2.5-0.5B.
- Docencia sobre PEFT y LoRA: ejemplo real de configuracion de adaptador (rank, alpha, learning rate, longitud de secuencia) sobre un modelo pequeno.
- Comparacion de estrategias de evaluacion: util para estudiar el efecto de limites de generacion (16.384 tokens) y de parametros de muestreo en benchmarks matematicos.
- Investigacion sobre cadenas de pensamiento largas en modelos de menos de 1B: permite contrastar hipotesis sobre si la longitud de la traza aporta capacidad o solo coste computacional.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Exactitud | Diferencia vs base [IC 95%] |
|---|---|---|---|
| AIME 2024 | 8 | 0,0% | -1,2 [-3,3; +0,0] puntos |
| AMC 2023 | 8 | 4,7% | -4,7 [-8,4; -1,2] puntos |
| MATH-500 | 4 | 14,1% | -16,7 [-19,5; -14,0] puntos |

Muestreo con temperatura 0,6 y top-p 0,95, hasta 16.384 tokens nuevos. El 40,7% de las respuestas de MATH-500 no terminaron dentro de ese limite.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en bfloat16 ocupa aproximadamente 1 GB de pesos; con el adaptador LoRA el incremento es minimo. En cuantizacion de 4 bits cabria en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; el entrenamiento se realizo en una NVIDIA A40.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: transformers con PEFT (metodo documentado por el autor), llama.cpp y Ollama tras fusionar el adaptador con el base, vLLM y TGI tras la fusion.
- Latencia y throughput: no disponibles en la informacion proporcionada; el limite de 16.384 tokens nuevos por respuesta implica un coste de generacion elevado para un modelo de este tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d2-t2 | 0,5B + LoRA | no disponible | 14,1% | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (segun Qwen2.5) | 30,8% (derivado de la diferencia publicada) | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens (segun Qwen2.5) | no disponible en la informacion proporcionada | MIT | Hugging Face |

La comparativa se limita a lo que permite la informacion disponible; no se han publicado en ella resultados de otros modelos pequenos de razonamiento con los que contrastar directamente.

## Limitaciones y advertencias

- El propio autor indica que es una salida de investigacion no pensada para uso mas alla del estudio.
- Degrada la precision matematica respecto al modelo base en los tres benchmarks evaluados (AIME 2024, AMC 2023 y MATH-500).
- El 40,7% de las respuestas de MATH-500 no terminan dentro de los 16.384 tokens, lo que indica problemas de terminacion y coste elevado.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion y de trazas de razonamiento incoherentes o incompletas, especialmente en problemas matematicos.
- No se documentan sesgos especificos; al derivar de Qwen2.5 y de trazas de DeepSeek-R1, hereda los sesgos de ambos.
- Licencia Apache-2.0 permite uso comercial del adaptador, pero el modelo base y los datos de entrenamiento tienen sus propias condiciones (Qwen2.5 Apache-2.0; OpenR1-Math-220k Apache-2.0; NuminaMath 1.5 Apache-2.0 sin licencia por fuente; DeepSeek-R1 MIT).
- No debe usarse como sustituto del modelo base en produccion sin una evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d2-t2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluacion: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Codigo, preregistro y paper: https://github.com/bartuonder/longcot-noise-floor
- NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Qwen2.5 Technical Report: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

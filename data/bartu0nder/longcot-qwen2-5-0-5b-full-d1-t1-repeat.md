# Bartu0nder/longcot-qwen2.5-0.5b-full-d1-t1-repeat

## Resumen

longcot-qwen2.5-0.5b-full-d1-t1-repeat es un ajuste fino completo (full fine-tuning) del modelo Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder como artefacto de investigación. El objetivo del experimento era estudiar el efecto de entrenar sobre trazas de razonamiento largo (long chain-of-thought) destiladas de DeepSeek-R1, en concreto sobre un subconjunto de 8.000 trazas del dataset open-r1/OpenR1-Math-220k. El modelo resultante tiene 494 millones de parámetros y conserva la arquitectura transformer decoder-only de la familia Qwen2.5.

El resultado del experimento es negativo y el propio autor lo declara explícitamente: el ajuste con trazas largas degrada la precisión en matemáticas respecto al modelo base. En MATH-500 cae 17,2 puntos porcentuales (hasta el 13,6 % de acierto), y además el 29,4 % de las respuestas no terminan dentro del límite de 16.384 tokens generados. En AIME 2024 la precisión es del 0,0 % y en AMC 2023 del 5,6 %.

Por tanto, no es un modelo pensado para producción ni para uso general, sino una pieza de evidencia empírica sobre los límites del entrenamiento con cadenas de razonamiento largas en modelos pequeños. Su interés es metodológico: código, preregistro y paper están publicados en un repositorio de GitHub, y las generaciones completas se liberan como dataset para su replicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con longitud maxima de 16.384 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct en la revision 7ae557604adf67be50417f59c2c2f167def9a775 y aplica un ajuste fino completo (no LoRA) con learning rate 5e-5, 4 epocas, batch global de 8 y longitud maxima de 16.384 tokens, sobre una GPU NVIDIA A40. La semilla de entrenamiento es 1 y el subconjunto de datos es el 1. El commit de codigo asociado es 0b52f1cc620cb3f04460de255bddee0827364be6.

Los datos de entrenamiento son 8.000 trazas del dataset open-r1/OpenR1-Math-220k (revision e4e141ec9dea9f8326f4d347be56105859b2bd68), cuyos identificadores se publican en training_ids.csv con hash sha256 ea0e4391a4ca7324065635fccf1f7223f741bb8c710894120c66b8703aba8446. Segun la model card, los problemas provienen de NuminaMath 1.5 y las trazas fueron generadas por DeepSeek-R1. No se menciona RLHF, DPO ni ninguna innovación arquitectónica adicional: el experimento consiste en inyectar trazas de razonamiento largo mediante supervisión directa sobre un modelo pequeño.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matematico con cadenas de razonamiento largas: el modelo fue entrenado especificamente para producir trazas extensas, aunque su precision medida es inferior a la del base.
- Generacion de cadenas de pensamiento de hasta 16.384 tokens (limite usado en la evaluacion).
- Capacidades multilingues limitadas: la model card solo declara ingles.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.
- No se documenta modo thinking explicito con etiquetas think en la model card; el razonamiento largo se induce por los datos de entrenamiento.

## Casos de uso

- Estudio de degradacion por sobreentrenamiento en razonamiento: sirve para analizar por que un modelo de 0,5B empeora en MATH-500 al entrenarse con trazas largas, comparando sus generaciones con las del base.
- Reproduccion de experimentos: el preregistro, el codigo y los identificadores de datos permiten replicar el ajuste y verificar los resultados publicados.
- Analisis de longitudes de generacion: el 29,4 % de respuestas truncadas en MATH-500 lo convierte en un caso de estudio sobre presupuestos de tokens y criterios de parada en cadenas de razonamiento.
- Investigacion sobre destilacion de DeepSeek-R1: permite examinar como se transfieren las trazas de un modelo grande a uno de 0,5B y donde falla la transferencia.
- Benchmarking de pipelines de evaluacion: util para validar arneses de evaluacion en matematicas (AIME, AMC, MATH-500) con muestreo multiple y limites de tokens.
- Docencia y divulgacion: ejemplo concreto y reproducible de resultado negativo en investigación de IA, con datos y generaciones publicados.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precision | Diferencia vs. base [IC 95 %] |
|---|---|---|---|
| AIME 2024 | 8 | 0,0 % | -1,2 [-3,3, +0,0] puntos |
| AMC 2023 | 8 | 5,6 % | -3,8 [-6,9, -0,9] puntos |
| MATH-500 | 4 | 13,6 % | -17,2 [-19,8, -14,6] puntos |

Muestreo con temperatura 0,6 y top-p 0,95, sin top-k ni penalizacion por repeticion, y hasta 16.384 tokens nuevos. El 29,4 % de las respuestas de MATH-500 no terminaron dentro de ese limite.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 (494 M parametros), y menos de 1 GB en cuantizaciones de 8 o 4 bits si se generan.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor entreno en una NVIDIA A40.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag endpoints_compatible); llama.cpp u Ollama requeririan conversion a GGUF no publicada por el autor.
- Latencia y throughput: no disponible en la informacion proporcionada; con contexto de hasta 16.384 tokens la generacion puede ser lenta en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d1-t1-repeat | 494 M | no disponible | 13,6 % | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | ~30,8 % (derivado de la diferencia publicada) | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.540 M | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |

La comparacion directa mas relevante es con su modelo base, que supera al ajustado en 17,2 puntos en MATH-500. No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es una salida de investigacion no destinada a uso mas alla de su estudio.
- Degradacion medible frente al modelo base en todos los benchmarks evaluados, con caida de 17,2 puntos en MATH-500.
- Alto porcentaje de respuestas truncadas (29,4 % en MATH-500) por cadenas de razonamiento excesivamente largas.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion inherente a un modelo de 0,5B, agravado por el entrenamiento en trazas largas de un modelo mucho mayor.
- No se documentan evaluaciones de sesgo, seguridad ni robustez.
- Aunque la licencia es Apache-2.0, las trazas de entrenamiento derivan de DeepSeek-R1 (MIT) y NuminaMath 1.5 (Apache-2.0 en su card, sin licencia por fuente), lo que conviene revisar antes de cualquier uso derivado.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d1-t1-repeat
- Generaciones de evaluacion: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Codigo, preregistro y paper: https://github.com/bartuonder/longcot-noise-floor
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Informe tecnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

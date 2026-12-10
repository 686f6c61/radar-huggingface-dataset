# Bartu0nder/longcot-qwen2.5-0.5b-lora-d2-t1

## Resumen

longcot-qwen2.5-0.5b-lora-d2-t1 es un adaptador LoRA de investigación desarrollado por Bartu Önder sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador se entrena sobre 8.000 trazas de razonamiento largo del dataset open-r1/OpenR1-Math-220k, con el objetivo declarado de estudiar el efecto de las cadenas de razonamiento extensas (long chain-of-thought) en modelos de muy pequeño tamano. No es un modelo pensado para producción: el propio autor lo describe como un resultado de investigación cuyo único fin es su estudio.

El resultado principal del trabajo es negativo y así se documenta en la model card: el fine-tuning sobre trazas largas degrada de forma sustancial la precisión en matemáticas respecto al modelo base. En MATH-500 la precisión cae 17,6 puntos porcentuales (hasta el 13,2 %), en AMC23 baja 3,8 puntos (5,6 %) y en AIME24 se queda en el 0,0 % (-1,2 puntos). Además, el 38,6 % de las respuestas a MATH-500 no terminan dentro del límite de 16.384 tokens nuevos, lo que apunta a un problema de verbosidad y de gestión del presupuesto de generación.

El interés del artefacto es, por tanto, metodológico: sirve como caso controlado (con preregistro, semilla fija y subconjunto de datos identificado) para estudiar cuándo y por qué el entrenamiento con trazas largas perjudica a modelos pequenos. El adaptador tiene rango 64, alpha 128 y se distribuye en formato safetensors mediante PEFT, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5B en el modelo base; el adaptador LoRA se suma sobre él (tamano del repo: 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso longitud maxima 16.384 y la evaluacion permitio hasta 16.384 tokens nuevos |
| Tipos de cuantizacion | no disponible (el adaptador se carga en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El entrenamiento se realizo con LoRA de rango 64 y alpha 128, tasa de aprendizaje 2e-4, 4 epocas, batch global 8 y longitud maxima de 16.384 tokens, con semilla 1 y el subconjunto de datos identificado como "data subset 2". El entrenamiento se ejecuto en una GPU NVIDIA A40 y el codigo corresponde al commit 0b52f1cc620cb3f04460de255bddee0827364be6.

Los datos de entrenamiento son 8.000 trazas del dataset open-r1/OpenR1-Math-220k (revision e4e141ec9dea9f8326f4d347be56105859b2bd68), cuyos identificadores se publican en training_ids.csv con hash sha256 de la lista. Segun la model card, esas trazas fueron generadas por DeepSeek-R1 a partir de problemas de NuminaMath 1.5. No se menciona en la informacion disponible el uso de RLHF o DPO; el metodo es fine-tuning supervisado sobre trazas de razonamiento.

La innovacion metodologica del trabajo no esta en la arquitectura, sino en el diseno experimental: preregistro, semilla fija, identificacion exacta de los datos y evaluacion con parametros de muestreo controlados (temperatura 0,6, top-p 0,95, top-k y penalizacion por repeticion desactivados, hasta 16.384 tokens nuevos). El resultado es una "cota de ruido" (noise floor) que documenta el dano de entrenar con trazas largas en un modelo de 0,5B.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matematico con cadenas de pensamiento largas, aunque con precision muy degradada respecto al base (ver benchmarks).
- Generacion de trazas de razonamiento extensas: el adaptador tiende a producir respuestas muy largas, hasta agotar el limite de 16.384 tokens en el 38,6 % de los casos de MATH-500.
- Soporte de tool calling y function calling: heredado del modelo base, no validado en la informacion disponible para el adaptador.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: no disponibles.

## Casos de uso

- Estudio del efecto de las trazas largas en modelos pequenos: el adaptador sirve como condicion experimental controlada para medir como el long chain-of-thought afecta a la precision y a la verbosidad en un modelo de 0,5B.
- Reproduccion de resultados: con el preregistro, la semilla, los identificadores de datos y las generaciones publicadas, se puede reproducir la evaluacion y contrastar la caida de precision reportada.
- Analisis de verbosidad y presupuesto de generacion: las generaciones publicadas permiten estudiar por que el 38,6 % de las respuestas a MATH-500 no terminan dentro del limite y como se distribuye la longitud de las trazas.
- Investigacion sobre destilacion de razonamiento: al derivar de trazas de DeepSeek-R1, el adaptador permite estudiar la transferencia de trazas de un modelo grande a uno muy pequeno.
- Docencia y formacion: ejemplo realista de un resultado negativo bien documentado, util para ensenar buenas practicas de evaluacion y reporte en fine-tuning.
- Baseline para experimentos de mitigacion: punto de partida para probar tecnicas de control de longitud, penalizaciones o filtrado de datos que reviertan la degradacion observada.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precision | Diferencia vs. base [IC 95%] |
|---|---|---|---|
| AIME24 | 8 | 0,0 % | -1,2 [-3,3, +0,0] puntos |
| AMC23 | 8 | 5,6 % | -3,8 [-6,6, -0,9] puntos |
| MATH-500 | 4 | 13,2 % | -17,6 [-20,3, -15,0] puntos |

Muestreo con temperatura 0,6 y top-p 0,95, hasta 16.384 tokens nuevos. El 38,6 % de las respuestas a MATH-500 no terminaron dentro de ese limite. Las generaciones estan publicadas en el dataset Bartu0nder/longcot-noise-floor-generations.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB; el modelo base de 0,5B en bfloat16 requiere aproximadamente 1 GB de pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para el modelo completo; el entrenamiento se realizo en una NVIDIA A40.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para pruebas.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card); llama.cpp, Ollama o vLLM requeririan fusionar el adaptador con el base y convertir los pesos, no documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La generacion de hasta 16.384 tokens nuevos implica latencias altas en el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d2-t1 | 0,5B + LoRA | no disponible | 13,2 % | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en la informacion proporcionada | 30,8 % (inferido de la diferencia de -17,6 puntos) | Apache-2.0 | Hugging Face |
| Alternativas de razonamiento matematico de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa disponible es con el modelo base, que supera al adaptador en los tres benchmarks evaluados. No se dispone de datos de otros adaptadores de razonamiento del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa en matematicas: pierde 17,6 puntos en MATH-500, 3,8 en AMC23 y 1,2 en AIME24 respecto al modelo base.
- Verbosidad excesiva: el 38,6 % de las respuestas a MATH-500 no terminan en 16.384 tokens, lo que lo hace poco practico con presupuestos de generacion acotados.
- Resultado de investigacion: el autor indica explicitamente que no esta pensado para uso mas alla de su estudio.
- Idiomas: solo ingles; no se reporta soporte multilingue.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base y los de las trazas de DeepSeek-R1.
- Riesgo de alucinacion: no evaluado en la informacion disponible; las trazas largas pueden aumentar la probabilidad de razonamientos incorrectos no verificados.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base, los datos y las trazas tienen sus propias condiciones (Qwen2.5 Apache-2.0, OpenR1-Math-220k Apache-2.0, NuminaMath 1.5 Apache-2.0, DeepSeek-R1 MIT); conviene revisar la cadena completa antes de cualquier uso.
- Sin traccion: 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d2-t1
- Generaciones de evaluacion: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Codigo, preregistro y fuente del paper: https://github.com/bartuonder/longcot-noise-floor
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de problemas original: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo generador de las trazas: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

# arsenelemoigne/qwen3-0.6b-lupin

## Resumen

qwen3-0.6b-lupin es un ajuste fino de Qwen3-0.6B desarrollado por arsenelemoigne para el reto abierto ThinkingCap-Test de BottleCap AI. El objetivo del modelo es reducir la longitud de las trazas de razonamiento (thinking) manteniendo la precision del modelo original. Se trata de un modelo denso de 596 millones de parametros, derivado del transformer decoder-only de Qwen3-0.6B, con una ventana de contexto heredada del modelo base.

La innovacion principal es de eficiencia computacional: en la evaluacion oficial del reto (2.759 preguntas, 8 respuestas por pregunta, thinking activado), el modelo genera un 58,6 % menos de tokens con un cambio de precision de +0,07 puntos respecto a Qwen3-0.6B. Esto lo hace relevante para despliegues donde el coste por token de salida o la latencia del razonamiento son criticos, especialmente en entornos con recursos limitados.

El modelo se distribuye con licencia Apache 2.0, esta orientado al ingles y se publica como pesos fusionados (originales mas un adaptador LoRA de rango 16), con el adaptador disponible por separado. No incorpora vision ni audio: es un modelo puramente de generacion de texto con capacidades de razonamiento y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF no confirmada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado) y adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parametros. El ajuste se realiza mediante Online DPO en 22 rondas: en cada ronda el modelo actual responde unas 780 preguntas nuevas de entrenamiento 8 veces, y se construyen pares de preferencia a partir de sus propias respuestas (una respuesta correcta mas corta frente a una correcta mas larga, una correcta frente a una incorrecta, y pares de recuperacion). Se aplican un minimo de longitud por tarea y un freno por tarea que detienen el entrenamiento antes de que la precision de esa tarea se degrade. El modelo original actua como referencia DPO fija durante todo el proceso.

Los datos de entrenamiento combinan conjuntos de matematicas (openai/gsm8k, meta-math/MetaMathQA), codigo (KodCode/KodCode-V1), tool calling (Team-ACE/ToolACE, glaiveai/glaive-function-calling-v2, NousResearch/hermes-function-calling-v1) e instrucciones (argilla/ifeval-like-data). El resultado es un adaptador LoRA de rango 16 fusionado con los pesos originales. La innovacion tecnica central no es arquitectonica sino de comportamiento: el modelo aprende a emitir trazas de razonamiento mas cortas sin perder precision, usando etiquetas think como en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable, igual que Qwen3-0.6B.
- Razonamiento matematico: 87,2 % de precision en SVAMP con thinking activado.
- Generacion de codigo: 52,3 % de precision en MBPP+ con thinking activado.
- Seguimiento de instrucciones: 60,6 % de precision en IFEval.
- Tool calling / function calling: 81,1 % de precision en BFCL (simple, multiple e irrelevance agrupados).
- Razonamiento multi-paso y recuperacion de errores (pares de recuperacion en el entrenamiento).
- Capacidades multilingues limitadas: el modelo declara unicamente ingles.
- Eficiencia de tokens: reduccion del 48-70 % en el numero de tokens generados en benchmarks no vistos durante el entrenamiento.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Razonamiento matematico en produccion con coste controlado: para pipelines de resolucion de problemas aritmeticos o de word problems, el modelo mantiene la precision de Qwen3-0.6B (87,2 % en SVAMP) generando un 61 % menos de tokens, lo que reduce directamente el coste de salida y la latencia.
- Agentes con tool calling en entornos con presupuesto de tokens: con 81,1 % en BFCL y un 60 % menos de tokens en llamadas a funciones, es adecuado para asistentes que encadenan varias llamadas a APIs por turno y necesitan minimizar el consumo de contexto.
- Generacion de codigo asistida en CI/CD: con 52,3 % en MBPP+ y soporte de function calling, puede integrarse en pipelines de revision o generacion de parches donde el coste por token generado importa, aunque requiere validacion con tests.
- Clasificacion y extraccion con instrucciones estrictas: el 60,6 % en IFEval y la mejora de +1,8 puntos en instrucciones lo hacen util para tareas de formateo, extraccion estructurada y transformacion de datos con formato fijo.
- Despliegue en hardware de consumo: con menos de 600 millones de parametros, cabe en GPUs consumer y en CPU, lo que permite ejecutar razonamiento local en portatiles o dispositivos edge sin depender de la nube.
- Evaluacion y experimentacion en investigacion sobre eficiencia de razonamiento: sirve como linea base reproducible para estudiar la relacion entre longitud de la traza y precision, dado que el autor publica el analisis y el adaptador por separado.
- Atencion al cliente automatizada de bajo coste: conversaciones multi-turno en ingles donde la latencia por respuesta es critica y el volumen de peticiones es alto, aprovechando la reduccion de tokens de salida.

## Benchmarks y rendimiento

Resultados declarados por el autor (8 muestras por pregunta, thinking activado, fuente: BottleCap ThinkingCap-Test evaluate.py). No verificados de forma independiente.

| Benchmark | Precision | Cambio de precision vs. Qwen3-0.6B | Tokens ahorrados |
|---|---|---|---|
| SVAMP (matematicas) | 87,2 % | −1,5 puntos | 61 % |
| MBPP+ (codigo) | 52,3 % | −0,1 puntos | 56 % |
| IFEval (instrucciones) | 60,6 % | +1,8 puntos | 58 % |
| BFCL (tool calls, agrupado) | 81,1 % | +0,0 puntos | 60 % |

Resultado agregado en la evaluacion oficial del reto: 58,6 % menos tokens (intervalo 57,6-59,7) con +0,07 puntos de precision (intervalo −0,69 a +0,86).

Desglose de BFCL: una funcion −4,3 puntos (55 % menos tokens), varias funciones −1,7 puntos (57 %), "ninguna funcion encaja" +8,5 puntos (69 %).

Benchmarks no usados en entrenamiento:

| Benchmark | Cambio de precision (puntos) |
|---|---|
| ARC-Challenge | −2,0 |
| CommonsenseQA | −1,3 |
| MMLU | +2,4 |
| HumanEval | −0,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16/bf16 (tamano del repo), en torno a 0,6 GB en cuantizacion de 8 bits y 0,3-0,4 GB en 4 bits (estimaciones segun el numero de parametros; no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100 o H100 para despliegues de alta concurrencia, aunque el modelo es pequeno para aprovecharlas.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (soporte nativo, libreria declarada), text-generation-inference (tag del repo), endpoints compatibles; llama.cpp, Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. La reduccion del 58,6 % en tokens de salida deberia traducirse en una mejora proporcional en latencia de decodificacion, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen3-0.6b-lupin | 596 M | no disponible | Apache 2.0 | Trazas de razonamiento un 58,6 % mas cortas con precision equivalente |
| Qwen3-0.6B (base) | 596 M | no disponible | Apache 2.0 | Modelo de referencia; mismas capacidades, trazas mas largas |
| Qwen2.5-0.5B | 494 M | 32.768 tokens (segun especificaciones publicas de Qwen) | Apache 2.0 | Alternativa de tamano similar sin modo thinking nativo |
| SmolLM2-360M / 1.7B | 360 M / 1,7 B | 8.192 tokens (segun especificaciones publicas) | Apache 2.0 | Alternativas de Hugging Face para despliegue en edge |

No se dispone de comparaciones de rendimiento publicadas entre lupin y estos modelos en los mismos benchmarks; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Precision estable en promedio, pero aproximadamente 10 de cada 100 respuestas cambian entre correcta e incorrecta respecto al modelo original: no es una mejora estrictamente dominante.
- El coste real se concentra en llamadas a una sola funcion: el modelo omite un argumento con mas frecuencia (−4,3 puntos en esa categoria de BFCL).
- Solo se ha evaluado en los cuatro benchmarks del reto y otros cuatro adicionales; no hay pruebas fuera de ese conjunto.
- Las preguntas de entrenamiento se ajustaron a las tareas del reto, lo que puede introducir sesgo hacia esos formatos.
- Idioma limitado al ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion propio de un modelo de 0,6 mil millones de parametros: no es adecuado para tareas que exijan alta fiabilidad factual sin verificacion.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-0.6B y de los datasets de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsenelemoigne/qwen3-0.6b-lupin
- Analisis del autor sobre el modelo: https://arsenelemoigne.eu/posts/thinkingcap/
- Repositorio de evaluacion ThinkingCap-Test: https://github.com/BottleCapAI/ThinkingCap-Test
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B

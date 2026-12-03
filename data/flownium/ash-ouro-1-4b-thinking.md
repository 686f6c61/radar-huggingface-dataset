# Flownium/ASH-Ouro-1.4B-Thinking

## Resumen

ASH Ouro-1.4B-Thinking es una distribucion cuantizada y calibrada del modelo ByteDance/Ouro-1.4B-Thinking, publicada por el usuario Flownium bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue que anade un mecanismo denominado Activation Snapshot Halting (ASH), cuyo objetivo es decidir dinamicamente cuantos pasos de recurrencia ejecutar por cada token generado en lugar de usar siempre la profundidad maxima.

El modelo base Ouro-1.4B-Thinking es un transformer recurrente de 1.434.652.673 parametros con modo de razonamiento (thinking). ASH envuelve ese modelo con un modulo de control que, tras cada pasada, decide si detener la computacion o realizar otra iteracion, apoyandose en una calibracion de compuertas incluida en el repositorio. El resultado practico es una reduccion del numero medio de pasadas (de 4 a aproximadamente 3,2 en texto retenido) con una perplexity practicamente identica.

La relevancia del lanzamiento es fundamentalmente de eficiencia de inferencia: el motor ASH reporta 23,0 ms/token en decodificacion de profundidad fija frente a 58,7 ms/token del `generate()` nativo, y reducciones de latencia del 14 % (batch 1) y 20 % (batch 8 con prompt repetido) al activar el gating. El repositorio incluye pesos GPTQ int4 (group size 128) y GGUF Q8_0 y Q4_0, ademas del codigo de carga via el paquete `ash-halting`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (Ouro) con envoltorio de halting adaptativo ASH |
| Parametros totales | 1.434.652.673 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ int4 (group size 128), GGUF Q8_0, GGUF Q4_0, BF16 (checkpoint de referencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GPTQ, GGUF |

## Arquitectura y entrenamiento

El modelo base Ouro-1.4B-Thinking es un transformer recurrente: en lugar de una pila fija de capas, reutiliza un bloque computacional durante varias pasadas sobre el mismo estado oculto. ASH (Activation Snapshot Halting) se situa por encima de ese bucle y, mediante compuertas calibradas, decide en cada token cuantas pasadas ejecutar. La calibracion se distribuye como `ash_calibration.json` en el caso GPTQ y embebida en los ficheros GGUF. El modo automatico usa un preset `fast` que toma una decision cada 4 tokens y existe un preset `conservative` pensado para generaciones largas.

Los pesos publicados son cuantizaciones del checkpoint original; no se ha realizado un entrenamiento adicional del modelo base. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La innovacion tecnica destacable es el halting adaptativo por token, que reduce el numero medio de pasadas a 3,21 de 4 sin degradar la perplexity (factor x0,999). Los loaders incluidos expanden los pesos GGUF a BF16 en PyTorch, por lo que el tamano en disco y el consumo de VRAM no coinciden.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (thinking) heredado del modelo base.
- Razonamiento matematico de varios pasos: el modelo base alcanza 49/64 en GSM8K 4-shot a profundidad completa.
- Generacion de codigo: 23/32 en HumanEval pass@1 a profundidad completa.
- Control dinamico de profundidad de computo por token mediante el modulo ASH.
- Presets de halting configurables (`fast`, `conservative`) y modo fijo (`ash_mode: off`).
- Carga en CUDA con PyTorch y Transformers 4.54.1; soporte de CUDA graphs desactivado para GPTQ.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue de razonamiento matematico en produccion: con 49/64 en GSM8K 4-shot a profundidad completa, el modelo sirve para resolver problemas aritmeticos de varios pasos en entornos con presupuesto de GPU limitado, usando el preset `conservative` para no truncar cadenas de razonamiento largas.
- Generacion de codigo en pipelines de CI/CD: HumanEval pass@1 de 23/32 a profundidad completa permite integrarlo en tareas de autocompletado o generacion de funciones, aunque con el preset `fast` baja a 19/32, por lo que conviene fijar profundidad completa o el preset conservador.
- Servicio de inferencia interactivo de baja latencia: en batch 1 el gating reduce la latencia un 14 % (19,6 frente a 22,8 ms/token), adecuado para asistentes conversacionales donde cada milisegundo cuenta.
- Prototipado en GPU de consumo: los GGUF Q4_0 y Q8_0 con calibracion embebida permiten probar el modelo en estaciones de trabajo sin infraestructura dedicada, expandiendo a BF16 en memoria.
- Investigacion sobre computo adaptativo: el repositorio incluye resultados de precision y re-timing, lo que lo convierte en una base reproducible para estudiar halting dinamico en modelos recurrentes.
- Evaluacion comparativa de cuantizaciones: al ofrecer GPTQ int4 y GGUF Q8_0/Q4_0 del mismo checkpoint con la misma calibracion, sirve para medir el impacto de la cuantizacion en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor con el checkpoint BF16 en una NVIDIA RTX PRO 6000 Blackwell, decodificacion greedy. Los ficheros cuantizados no fueron cronometrados ni evaluados en tareas.

| Tarea | Profundidad completa | ASH con gating | Pasadas medias (gating) |
|---|---:|---:|---:|
| GSM8K, 4-shot, primeros 64 problemas | 49/64 (76,6 %) | 47/64 (73,4 %) | 2,99 de 4 |
| HumanEval pass@1, primeros 32 problemas | 23/32 (71,9 %) | 19/32 (59,4 %) | 2,93 de 4 |

| Batch | Profundidad completa | ASH con gating | Reduccion de latencia |
|---:|---:|---:|---:|
| 1 | 22,8 ms/token | 19,6 ms/token | 14 % |
| 8 (prompt repetido) | 113,9 ms/token | 90,6 ms/token | 20 % |

En decodificacion a profundidad fija (4 pasadas, gating desactivado), el motor ASH alcanza 23,0 ms/token frente a 58,7 ms/token del `generate()` nativo (2,55x). En una NVIDIA H200 con ocho prompts distintos el ahorro en batch 8 desaparece (0,5 % mas lento que profundidad completa) y el ahorro en batch 1 se reduce al 1,1 %. El autor advierte que las evaluaciones usan conjuntos pequenos (64 problemas GSM8K, 32 HumanEval, una sola ejecucion greedy), por lo que diferencias de uno o dos problemas estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1.434.652.673 parametros, BF16 requiere aproximadamente 2,9 GB solo para pesos, GPTQ int4 alrededor de 0,8 GB y GGUF Q4_0 en torno a 0,8 GB, sin contar overhead de activaciones y del motor ASH.
- GPU validadas por el autor: NVIDIA RTX PRO 6000 Blackwell (mediciones principales) y NVIDIA H200 (re-timing).
- GPU de consumo: los GGUF Q4_0 y Q8_0 son la via practica para GPUs consumer, aunque el loader expande a BF16 en PyTorch y el consumo real de memoria sera mayor que el tamano del fichero.
- Despliegue: paquete `ash-halting[hf]` instalado desde el repositorio Git de itsflownium, con `transformers==4.54.1`, `gguf` y PyTorch con CUDA. No se documenta soporte para vLLM, TGI, llama.cpp u Ollama.
- Latencia: 19,6 ms/token en batch 1 con gating en RTX PRO 6000; 90,6 ms/token en batch 8 con prompt repetido. Para serving por lotes se recomienda profundidad fija o batch size 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Formato |
|---|---:|---|---:|---:|---|---|
| ASH Ouro-1.4B-Thinking (este) | 1,43 B | No disponible | 76,6 % (4-shot, 64 problemas) | 71,9 % pass@1 (32 problemas) | Apache 2.0 | safetensors, GPTQ, GGUF |
| ByteDance/Ouro-1.4B-Thinking (base) | 1,43 B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | safetensors |
| Alternativas de ~1,5 B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa cuantitativa se limita al modelo base.

## Limitaciones y advertencias

- El preset `fast` degrada HumanEval de 23/32 a 19/32; para codigo o razonamiento largo debe usarse el preset `conservative`, cuyo efecto no ha sido medido por el autor.
- El ahorro de latencia desaparece en serving por lotes con prompts distintos: en H200 el batch 8 con gating resulta un 0,5 % mas lento que profundidad completa.
- Las evaluaciones son preliminares: conjuntos pequenos (64 y 32 problemas), una sola ejecucion greedy y unas 10 horas de GPU en una unica maquina.
- Los ficheros cuantizados no fueron cronometrados ni evaluados en tareas; su rendimiento real es desconocido.
- El loader GGUF expande los pesos a BF16, por lo que el consumo de VRAM no se corresponde con el tamano del fichero.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingue o ventanas largas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a un modelo de 1,4 B con razonamiento generativo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo ASH deben verificarse por separado antes de un despliegue en produccion.
- Dependencia de una version concreta de Transformers (4.54.1) y de un commit especifico del repositorio `ash`, lo que complica la reproducibilidad a medio plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Flownium/ASH-Ouro-1.4B-Thinking
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Repositorio del runtime ASH: https://github.com/itsflownium/ash/tree/a4aac553b164c41d7cc746823912ed55755e5786
- Resultados de precision: https://github.com/itsflownium/ash/blob/6b2db219c997062ff22245bf1ef3d76707f49a3f/results/accuracy_Ouro-1.4B-Thinking.json
- Resultados de re-timing: https://github.com/itsflownium/ash/blob/6b2db219c997062ff22245bf1ef3d76707f49a3f/results/retime_Ouro-1.4B-Thin

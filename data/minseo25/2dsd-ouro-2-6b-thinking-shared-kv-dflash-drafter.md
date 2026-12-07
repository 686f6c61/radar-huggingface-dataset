# minseo25/2dsd-ouro-2.6b-thinking-shared-kv-dflash-drafter

## Resumen

El 2DSD DFlash drafter es un modelo auxiliar (drafter) de decodificacion especulativa disenado para acelerar la inferencia de Ouro-2.6B-Thinking, un modelo de lenguaje con arquitectura de capas en bucle (looped language model). Lo desarrolla el SqueezeAILab en el marco del trabajo 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models), y se publica bajo licencia Apache 2.0. Su proposito no es generar texto de forma autonoma, sino proponer tokens candidatos que el modelo objetivo verifica, reduciendo el coste por token generado.

El drafter tiene 378.561.792 parametros (unos 379 millones) y se apoya en el modelo objetivo minseo25/2dsd-ouro-2.6b-thinking-shared-kv, una variante de Ouro-2.6B-Thinking con comparticion de KV del ultimo bucle (W = 64). Emplea una arquitectura DFlash condicionada por profundidad: cinco capas Transformer con el ancho oculto del objetivo (2048) y un tamano de bloque k = 16. Un unico drafter sirve para todas las profundidades de bucle r = 1, ..., R con R = 4.

Su relevancia actual reside en que ataca un cuello de botella concreto: la decodificacion autoregresiva de modelos con bucles recurrentes es lenta, y este drafter logra aceleraciones de entre 5,7x y 9,2x segun la tarea, manteniendo la distribucion de salida del modelo objetivo. Es, por tanto, una pieza de infraestructura de inferencia mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash drafter (5 capas Transformer, ancho oculto 2048), condicionado por profundidad de bucle |
| Parametros totales | 378.561.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo objetivo | minseo25/2dsd-ouro-2.6b-thinking-shared-kv (Ouro-2.6B-Thinking con KV compartida del ultimo bucle, W = 64) |
| Tamano de bloque (k) | 16 |
| Profundidades de bucle (R) | 4 |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

El drafter es un modelo DFlash de cinco capas Transformer con el mismo ancho oculto que el modelo objetivo (2048) y tamano de bloque k = 16. La innovacion clave es el condicionamiento por profundidad: un unico drafter sirve para todas las profundidades de bucle r = 1, ..., R (con R = 4). Para ello recibe entradas de contexto de bucle procedentes de cinco capas del objetivo por cada bucle (indices de capa 0-based 1, 12, 23, 34 y 45 de un total de 48). Al redactar en el bucle r, el contexto combina caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en vuelo. Reutiliza los embeddings congelados y la cabeza LM del objetivo; solo el embedding de mascara es aprendido.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas, con tamano de bloque 16 y profundidades de entrenamiento r en {1, 2, 3, 4} muestreadas con probabilidades (0,5; 0,125; 0,125; 0,25). La decodificacion es voraz por defecto, con opcion de muestreo mediante temperatura 0,6 y top-p 0,95. Como 2DSD verifica con el ultimo bucle, se preservan las salidas voraces y la distribucion de muestreo del modelo objetivo.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos en bloques de 16 que el modelo objetivo verifica, acelerando la generacion.
- Condicionamiento por profundidad de bucle: un unico drafter cubre las cuatro profundidades del modelo objetivo.
- Preservacion de la distribucion: mantiene las salidas voraces y la distribucion de muestreo del objetivo.
- Compatibilidad con tareas de razonamiento, matematicas y codigo, segun los benchmarks reportados (GSM8K, MATH-500, HumanEval+, MBPP+, AIME24/25, GPQA-Diamond, OlympiadBench).
- No es un modelo autonomo: no genera texto por si mismo ni soporta tool calling, agentes o vision de forma directa.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia en produccion para Ouro-2.6B-Thinking: el drafter se integra en el pipeline de decodificacion especulativa para reducir el coste por token generado, con aceleraciones de 5,7x a 9,2x segun la tarea.
- Servicio de razonamiento matematico de baja latencia: en tareas tipo GSM8K o MATH-500, el drafter eleva el throughput de 64,2 a 367,7 tok/s y de 60,6 a 416,8 tok/s respectivamente, adecuado para asistentes interactivos.
- Generacion de codigo en pipelines de CI/CD: con HumanEval+ y MBPP+ alcanzando 462,9 y 576,9 tok/s, resulta apropiado para autocompletado o generacion masiva de tests donde la latencia importa.
- Evaluacion de modelos con bucles recurrentes: sirve como componente de referencia para reproducir los resultados del paper 2DSD en entornos de investigacion.
- Despliegue en hardware H100 NVL: los datos de throughput se midieron en H100 NVL con concurrencia 1 y decodificacion voraz, lo que orienta su uso en servidores con GPU de datacenter.
- Reduccion de costes en batch de razonamiento: al mantener la distribucion del objetivo, permite sustituir la decodificacion autoregresiva en tareas de GPQA-Diamond u OlympiadBench sin cambiar la calidad de salida.

## Benchmarks y rendimiento

Throughput de decodificacion en tok/s de salida (aceleracion frente a autoregresivo), con respuestas repetitivas filtradas, concurrencia 1, decodificacion voraz, R = 4 y GPU H100 NVL. Autoregresivo corresponde al modelo base (Ouro-2.6B-Thinking, KV por bucle) en vLLM; 2DSD ejecuta el objetivo con KV compartida y r1 = 1, r2 = 2.

| Tarea | Autoregresivo (tok/s) | 2DSD (tok/s) | Aceleracion |
|---|---:|---:|---:|
| GSM8K | 64,2 | 367,7 | 5,73x |
| MATH-500 | 60,6 | 416,8 | 6,88x |
| HumanEval+ | 63,5 | 462,9 | 7,29x |
| MBPP+ | 62,6 | 576,9 | 9,21x |
| AIME24/25 | 49,7 | 436,4 | 8,79x |
| GPQA-Diamond | 52,6 | 396,5 | 7,53x |
| OlympiadBench | 53,5 | 463,1 | 8,65x |
| Media | 58,1 | 445,8 | 7,64x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K en porcentaje de acierto) para el drafter en la informacion disponible; los datos anteriores son exclusivamente de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,8 GB en safetensors; con 379 millones de parametros, la inferencia en precision completa requiere aproximadamente 1,5 GB solo para pesos, mas el coste del modelo objetivo Ouro-2.6B-Thinking, que domina el consumo total.
- GPU recomendadas: los datos de throughput se midieron en H100 NVL. No se dispone de mediciones en otras GPU.
- Cabe en GPU de consumo: el drafter por si solo si (379 M de parametros), pero el sistema completo requiere cargar el modelo objetivo de 2,6B, por lo que el conjunto es viable en GPU consumer con VRAM suficiente para el objetivo.
- Opciones de despliegue: el repositorio SqueezeAILab/2DSD, mediante el script scripts/generate.py con el flag --model ouro-2.6b-thinking. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks; media de 445,8 tok/s en H100 NVL con concurrencia 1.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros drafters de decodificacion especulativa ni con modelos de tamano similar.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo minseo25/2dsd-ouro-2.6b-thinking-shared-kv y el codigo de 2DSD para funcionar.
- Dependencia de la version del objetivo: esta entrenado especificamente para la variante con KV compartida del ultimo bucle (W = 64); no es intercambiable con otras variantes de Ouro-2.6B-Thinking.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Ouro-2.6B-Thinking, hereda los sesgos del modelo base.
- Riesgo de alucinacion: el drafter no genera contenido propio verificable de forma independiente; la calidad final depende del modelo objetivo, que verifica los tokens propuestos.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, la misma que Ouro-2.6B-Thinking (ByteDance/Ouro-2.6B-Thinking), del que deriva; incluye una copia de la cabeza LM del objetivo. El texto completo esta en el archivo LICENSE del repositorio.
- Caveat para produccion: las mediciones de throughput son con concurrencia 1 y decodificacion voraz en H100 NVL; el rendimiento en otros entornos o con mayor concurrencia no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-shared-kv-dflash-drafter
- Modelo base (objetivo): https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-shared-kv
- Modelo original Ouro-2.6B-Thinking: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo 2DSD: https://github.com/SqueezeAILab/2DSD

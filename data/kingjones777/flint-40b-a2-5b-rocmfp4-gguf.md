# kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint 40B-A2.5B es un modelo de lenguaje de tipo mezcla de expertos (MoE) disenado especificamente para tareas de codigo y agentes, desarrollado por RecursiveSI. Con 39.785.299.488 parametros totales y aproximadamente 2.500 millones de parametros activos por token, el modelo emplea una arquitectura poco convencional de 49 capas que combina 14 capas de atencion completa sin codificacion posicional y 35 capas de ventana deslizante de 513 tokens con RoPE, ademas de attention sinks aprendidos en cada capa. El repositorio aqui descrito es una cuantizacion de 4 bits en formato ROCmFP4 (4.5 bits de doble escala) producida por kingjones777, optimizada para ejecutarse en hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) bajo ROCm 7.2.4.

La relevancia de esta publicacion radica en que demuestra la viabilidad de ejecutar un modelo MoE de casi 40.000 millones de parametros en un unico SoC con memoria unificada de 128 GiB, alcanzando velocidades de generacion de 50-70 tokens por segundo y procesamiento de prompt de hasta 3.300 tokens por segundo. El autor ha medido cada cifra publicada en el propio hardware, sin estimaciones heredadas del modelo base, e incluye tanto una cuantizacion ROCmFP4 de 23,43 GB como una conversion BF16 sin perdidas de 79,63 GB.

El modelo base, RecursiveSI/flint (y su version post-entrenada flint-v1.1), esta orientado a generacion de codigo, razonamiento multi-paso y tool calling. La cuantizacion emplea una receta denominada COHERENT-PAS que protege en Q8_0 la capa de embedding, la cabeza de salida, toda la atencion, las capas 0-1 y los expertos compartidos, mientras que los expertos enrutados se cuantizan a ROCmFP4. Esta proteccion es critica porque la primera capa del modelo casi cancela el embedding de tokens (la norma del estado oculto pasa de 4,7 a 1,0 tras la capa 0), amplificando cualquier error de redondeo en esa zona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida: 49 capas (14 de atencion completa sin codificacion posicional, 35 de ventana deslizante de 513 tokens con RoPE), attention sinks aprendidos, 256 expertos con enrutamiento sigmoide y un experto compartido sin compuerta |
| Parametros totales | 39.785.299.488 (39,8B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | No disponible de forma explicita; las capas de ventana deslizante operan a 513 tokens y el autor recomienda un presupuesto de salida de al menos 32.768 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits de doble escala) para expertos enrutados; Q8_0 para embedding, salida, atencion, capas 0-1 y expertos compartidos; BF16 sin perdidas disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arquitectura `flint`, tipos de tensor ROCmFP4 >= 100) |

## Arquitectura y entrenamiento

La arquitectura declarada en el header GGUF es `flint`, una variante MoE que no existe en llama.cpp estandar. Consta de 49 capas: 14 capas de atencion completa sin codificacion posicional y 35 capas de ventana deslizante de 513 tokens con RoPE. Cada capa incorpora attention sinks aprendidos. La capa MoE contiene 256 expertos con enrutamiento sigmoide y un experto compartido sin compuerta, lo que explica la relacion entre 39,8B parametros totales y solo ~2,5B activos por token.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La version flint-v1.1 se describe como "nuevamente post-entrenada" sobre la misma arquitectura y base preentrenada que Flint, con el mismo tokenizador y plantilla de chat. La innovacion tecnica mas destacable del repositorio es la receta de cuantizacion COHERENT-PAS, que protege en 8 bits las partes sensibles del modelo: sin esta proteccion, el error del estado oculto tras la capa 0 alcanza el 36 % y la concordancia con la referencia BF16 cae a 28/48 en continuacion de codigo; con COHERENT-PAS el error se reduce al 1,6 % y la concordancia sube a 46/48.

## Capacidades

- Generacion de codigo: continuacion de funciones y completado de fragmentos, con concordancia medida de 43/48 tokens en la continuacion de `def fibonacci(n):` frente a la referencia BF16.
- Razonamiento conversacional con modo de razonamiento extendido: la version 1.1 razona mas tiempo que la 1.0 (una peticion de poema de cuatro lineas no termino su razonamiento tras 3.000 tokens a temperatura 0).
- Tool calling y function calling: el formato de llamada a herramientas es el de Flint, definido en la plantilla de chat del modelo base.
- Capacidades de agente y razonamiento multi-paso, segun los tags del repositorio (`agent`, `tool-calling`).
- Generacion de texto conversacional multi-turno: reutilizacion del 98 % de los tokens de prompt en un turno de seguimiento sobre una conversacion de 3.028 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre hardware AMD Strix Halo: el modelo cabe en 23,43 GB y se sirve mediante Super ROC con `superroc serve llm -m FILE --recipe tuned`, lo que permite autocompletado y generacion de funciones en un portatil o mini-PC con Ryzen AI Max+ 395 sin GPU dedicada.
- Agente de tool calling en pipelines de CI/CD: el soporte de function calling y el formato de llamada de Flint permiten integrar el modelo en flujos que consultan APIs, ejecutan tests o crean pull requests, con la ventaja de que todo el procesamiento ocurre en hardware local.
- Razonamiento multi-paso con presupuesto amplio de salida: el autor recomienda al menos 32.768 tokens de salida, adecuado para tareas de planificacion, depuracion compleja o analisis de repositorios donde el modelo necesita encadenar pasos intermedios.
- Atencion al cliente tecnica automatizada: la ventana de contexto efectiva y la reutilizacion del 98 % de tokens en conversaciones multi-turno permiten mantener dialogos largos con historial sin reprocesar todo el prompt.
- Prototipado de agentes en entornos con memoria unificada: con 128 GiB de memoria unificada en Strix Halo, el modelo ROCmFP4 convive con el sistema operativo y otras cargas, lo que facilita desplegar agentes de codigo en estaciones de trabajo sin servidores dedicados.
- Evaluacion e investigacion de cuantizacion en hardware AMD: el repositorio incluye la conversion BF16 sin perdidas (79,63 GB) como fuente para re-cuantizacion, util para estudiar el impacto de distintas recetas de cuantizacion sobre un MoE de 40B.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de calidad frente a una implementacion de referencia en float32 PyTorch sobre los pesos BF16, y mediciones de velocidad en un Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB de memoria unificada) con Super ROC 0.22.0 y `--recipe tuned`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Calidad (concordancia teacher-forced con la referencia, token a token / una pasada de prompt):

| Prueba | Flint 1.1 ROCmFP4 | Referencia BF16 |
|---|---:|---:|
| Continuacion Python `def fibonacci(n):` (48 tokens) | 43/48 / 43/48 | referencia |
| Respuesta de chat con razonamiento (160 tokens) | 146/160 / 149/160 | referencia |
| Continuacion de prosa `The capital of France is` (48 tokens) | 31/48 / 33/48 | referencia |
| Perplejidad en texto tecnico mixto (2 x 1024 tokens) | 410,97 / 410,94 | 442,25 |

Velocidad (servidor HTTP, 128 tokens greedy, 2 ejecuciones):

| Tokens de prompt | Procesamiento de prompt | Generacion |
|---:|---:|---:|
| 425 | 2.080 / 2.088 tok/s | 65,1 / 64,4 tok/s |
| 3.859 | 3.267 / 3.266 tok/s | 62,0 / 62,0 tok/s |
| 15.969 | 2.676 / 2.667 tok/s | 50,7 / 50,7 tok/s |

`superroc bench -m FILE -p 512,4096 -n 128`: pp512 2.478 tok/s, pp4096 3.313 tok/s, tg128 69,6 tok/s.

## Requisitos de hardware

- VRAM/memoria estimada: 23,43 GB para el archivo ROCmFP4; 79,63 GB para la conversion BF16 sin perdidas.
- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con 128 GiB de memoria unificada y ROCm 7.2.4.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el repositorio esta construido y medido exclusivamente para gfx1151.
- Cabe en GPU de consumo: si, en el SoC Strix Halo con memoria unificada; no se documenta su funcionamiento en GPUs de consumo discretas.
- Motor de despliegue: Super ROC 0.22.0 o superior (`superroc serve llm -m FILE --recipe tuned`). llama.cpp estandar no soporta la arquitectura `flint` ni los tipos de tensor ROCmFP4 (>= 100).
- Latencia y throughput: 50-70 tok/s de generacion y 2.000-3.300 tok/s de procesamiento de prompt segun la longitud, medidos en el hardware de referencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria, y las unicas filas comparativas de la model card corresponden a variantes de cuantizacion del propio Flint (por ejemplo, la variante ligera con atencion de las capas 2-48 en 4 bits, que decodificaba un 9-13 % mas rapido pero concordaba con la referencia en menos posiciones: 40/48, 130/160 y 27/48).

## Limitaciones y advertencias

- Requiere un motor de inferencia especifico: llama.cpp estandar no reconoce la arquitectura `flint` ni los tipos ROCmFP4; sin Super ROC 0.22.0 o superior el modelo no funciona.
- La version 1.1 con `--recipe tuned` en versiones anteriores a 0.22.0 devuelve logits no finitos en algunos prompts largos, porque los productos de expertos enrutados alcanzan 1,2 millones y superan el rango F16; sin `--recipe tuned` los resultados son correctos pero el procesamiento de prompt es mas lento.
- Perplejidad alta en prosa cruda (410,97 frente a 442,25 de la referencia BF16): el modelo es de chat/agente y la referencia misma deriva en texto sin plantilla; las respuestas a traves de la plantilla de chat son normales.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- La version 1.1 razona durante mas tokens que la 1.0, lo que puede agotar presupuestos de salida cortos; se recomienda un minimo de 32.768 tokens de salida y temperatura 1.0, top-p 0.95, top-k 20.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion ni sobre el cumplimiento de requisitos regulatorios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF
- Modelo base Flint: https://huggingface.co/RecursiveSI/flint
- Modelo base Flint 1.1: https://huggingface.co/RecursiveSI/flint-v1.1
- Motor de inferencia Super ROC: https://github.com/kingjones30/superroc

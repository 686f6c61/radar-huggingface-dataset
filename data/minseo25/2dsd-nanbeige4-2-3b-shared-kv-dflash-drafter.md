# minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash-drafter

## Resumen

El 2DSD DFlash drafter para Nanbeige4.2-3B es un modelo auxiliar de decodificacion especulativa desarrollado por el grupo SqueezeAILab, publicado por el usuario minseo25, que acelera la inferencia del modelo objetivo Nanbeige4.2-3B. Se trata de un drafter DFlash de 5 capas Transformer con un total de 1.273.271.552 parametros, que predice tokenes en bloques de tamano k = 16 para que el modelo objetivo verifique en paralelo.

El modelo no sustituye al objetivo, sino que se acopla a su variante de KV compartido (`minseo25/2dsd-nanbeige4.2-3b-shared-kv`) y sirve a todos los niveles de profundidad de bucle simulados (r = 1 y r = 2). Con un promedio de 380,3 tok/s frente a los 153,4 tok/s del autoregresivo en H100 NVL, reporta una aceleracion media de 2,48x manteniendo exactamente la distribucion de salida del modelo objetivo.

Es relevante ahora porque los modelos con bucles de computo oculta (looped language models) requieren decodificacion especulativa especifica para eficiencia practica, y este drafter demuestra una aproximacion DFlash reutilizable entre profundidades de bucle. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash drafter: 5 capas Transformer con ancho oculto 3072 (ancho del objetivo) |
| Parametros totales | 1.273.271.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter DFlash consta de 5 capas Transformer con el ancho oculto del modelo objetivo (3072) y un tamano de bloque k = 16. Un unico drafter sirve para cada profundidad de bucle r = 1, ..., R (con R = 2). Recibe como contexto las caracteristicas de cinco capas del objetivo por bucle (indices 0-based 1, 6, 10, 14 y 19 de 22); al redactar en el bucle r, combina caracteristicas del bucle R de los token que ya se han comprometido con caracteristicas del bucle r de los token en vuelo. Reutiliza los embeddings y el LM head congelados del objetivo, mientras que el mask embedding es entrenado.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas, con tamano de bloque 16 y profundidades de entrenamiento r en {1, 2} muestreadas uniformemente. La verificacion se realiza con el ultimo bucle (R = 2), de modo que se preservan las salidas greedy y la distribucion de muestreo del objetivo.

## Capacidades

- Decodificacion especulativa con bloques de k = 16 tokenes como modelo auxiliar (drafter) del objetivo Nanbeige4.2-3B con KV compartido.
- Soporte de multiples profundidades de bucle (r = 1 y r = 2) con un unico drafter.
- Preservacion exacta de las salidas greedy del objetivo y de la distribucion de muestreo durante la verificacion.
- Inferencia greedy por defecto, con opcion de muestreo (`--temperature 0.6 --top-p 0.95`).
- No es un modelo de generacion autonoma: no tiene capacidades propias de texto, codigo, vision, tool calling ni multilingues fuera del objetivo al que sirve.

## Casos de uso

- Aceleracion de inferencia en produccion del modelo Nanbeige4.2-3B: integrado mediante el repositorio 2DSD, reduce la latencia de decodificacion en tareas de razonamiento y codigo con un factor medio de 2,48x.
- Servicio de razonamiento matematico con baja latencia: en GSM8K y MATH-500 se alcanzan 389,3 y 435,3 tok/s respectivamente, adecuado para aplicaciones interactivas.
- Generacion de codigo asistida: HumanEval+ y MBPP+ aceleran a 437,4 y 374,6 tok/s, util en completado de codigo de baja latencia.
- Evaluacion de modelos looped con decodificacion especulativa: el drafter permite investigar los efectos de distintas profundidades de bucle sin sacrificar throughput.
- Despliegue con requisitos estrictos de fidelidad de salida: al verificar con el ultimo bucle, garantiza las mismas salidas greedy que el modelo base, apto para entornos donde la reproducibilidad es critica.
- Despliegue en H100 NVL con concurrencia 1: escenario de referencia para comparar configuraciones de decodificacion especulativa frente a vLLM autoregresivo.

## Benchmarks y rendimiento

Throughput de decodificacion en token/s (aceleracion frente a autoregresivo), con respuestas repetitivas filtradas, media geometrica sobre siete tareas, concurrencia 1, decodificacion greedy, R = 2, H100 NVL:

| Tarea | Autoregresivo | 2DSD |
|---|---:|---:|
| GSM8K | 158,1 | 389,3 (2,46x) |
| MATH-500 | 156,3 | 435,3 (2,78x) |
| HumanEval+ | 159,5 | 437,4 (2,74x) |
| MBPP+ | 159,7 | 374,6 (2,35x) |
| AIME24/25 | 146,8 | 379,0 (2,58x) |
| GPQA-Diamond | 148,6 | 298,8 (2,01x) |
| OlympiadBench | 145,4 | 365,7 (2,51x) |
| Promedio | 153,4 | 380,3 (2,48x) |

El autoregresivo corresponde al modelo base Nanbeige4.2-3B (KV por bucle) en vLLM; 2DSD ejecuta el objetivo de KV compartido con r1 = 1.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el modelo requiere ejecutarse junto al objetivo Nanbeige4.2-3B, por lo que el consumo total supera al del drafter solo (1.273 millones de parametros, repo de 2,5 GB).
- GPU utilizada en las mediciones: H100 NVL, con concurrencia 1.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio SqueezeAILab/2DSD mediante `scripts/generate.py`; el autoregresivo de referencia se ejecuta en vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 380,3 tok/s de media en H100 NVL (rango 298,8–437,4 tok/s segun la tarea), frente a 153,4 tok/s del autoregresivo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Notas |
|---|---|---:|---|---|
| DFlash drafter (este) | Drafter DFlash | 1.273.271.552 | Apache 2.0 | 5 capas, k = 16, sirve r = 1 y r = 2 |
| DFlash-2 drafter | Drafter DFlash-2 | no disponible | no disponible | Version mas nueva del mismo objetivo segun la model card |
| Nanbeige4.2-3B | Modelo objetivo | no disponible | Apache 2.0 | Autoregresivo de referencia en vLLM |

No se dispone de datos comparativos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo hereda los sesgos del objetivo Nanbeige4.2-3B sobre el que se entreno.
- Riesgo de alucinacion: el modelo no genera de forma autonoma; su verificacion con el ultimo bucle del objetivo preserva la distribucion y las salidas greedy del objetivo, pero cualquier alucinacion proviene del modelo base.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0; al estar derivado de Nanbeige4.2-3B y distribuir una copia de su LM head, las condiciones del modelo base aplican en la practica.
- Advertencia de despliegue: no funciona de forma independiente; requiere el objetivo `minseo25/2dsd-nanbeige4.2-3b-shared-kv` y el codigo de 2DSD, y las mediciones de throughput corresponden a concurrencia 1, decodificacion greedy y R = 2 en H100 NVL.
- Existe un drafter mas nuevo (DFlash-2) para el mismo objetivo; sin `--drafter-type dflash`, el repositorio utiliza por defecto ese drafter.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash-drafter)
- [Modelo objetivo con KV compartido](https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv)
- [Drafter DFlash-2 para el mismo objetivo](https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash2-drafter)
- [Repositorio de codigo SqueezeAILab/2DSD](https://github.com/SqueezeAILab/2DSD)
- [Paper 2DSD (PDF)](https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf)
- [Nanbeige/Nanbeige4.2-3B](https://huggingface.co/Nanbeige/Nanbeige4.2-3B)
- arXiv:2612.35772

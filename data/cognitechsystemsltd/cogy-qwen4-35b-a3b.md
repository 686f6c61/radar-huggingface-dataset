# CogniTechSystemsLTD/Cogy-Qwen4-35B-A3B

## Resumen

Cogy-Qwen4-35B-A3B es una cuantizacion a 4 bits del modelo multimodal Qwen4-35B-A3B de Qwen, preparada por CogniTechSystemsLTD para ejecutarse en Macs con Apple silicon mediante el motor Cogy Inference. Convierte el lanzamiento original, de 114 GB, en un repositorio de 34,7 GB que ocupa aproximadamente 22 GB en memoria, manteniendo el pipeline image-text-to-text (texto e imagenes) y siguiendo el mismo empaquetado que MLX.

La propuesta es relevante porque acerca un modelo MoE de 35.000 millones de parametros totales (3.000 millones activos segun el identificador A3B) a hardware consumer de Apple, con una calidad de decodificacion medida muy cercana al original: el 92,4 % de coincidencia en el siguiente token y el 99,8 % cuando el original tiene mas de un 60 % de confianza. La cuantizacion es heterogenea: expertos y tabla de embeddings n-grama a 4 bits, cabeza de salida a 6 bits y resto de capas de lenguaje a 8 bits, con la torre de vision sin cuantizar.

El modelo esta pensado para inferencia local en macOS 15 o superior, con Rust y el motor Cogy Inference, y admite decodificacion especulativa mediante un modelo borrador DFlash2 de RadixArk. No se han publicado mediciones de contextos largos ni de puntuaciones de tareas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B, multimodal texto-imagen |
| Parametros totales | 35B (según denominacion del modelo base) |
| Parametros activos | 3B (según denominacion A3B) |
| Longitud de contexto | 65.536 tokens en el ejemplo de despliegue; el modelo base se menciona con conversaciones de hasta 261K tokens en pruebas de velocidad |
| Tipos de cuantizacion | 4-bit heterogenea: expertos y tabla n-grama 4-bit, cabeza de salida 6-bit, capas de lenguaje 8-bit, torre de vision sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen); el motor Cogy Inference usa MIT + NO CLAUDE 1.0 |
| Formato de pesos | Empaquetado tipo MLX (no probado en otro software) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion del modelo Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de unos 35.000 millones de parametros totales y 3.000 millones activos, con capacidad multimodal de entrada de texto e imagen. El autor no detalla composicion del dataset, numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base Qwen y no estan incluidos en la informacion proporcionada.

La innovacion principal de esta version es la cuantizacion por capas: los expertos y la tabla de embeddings n-grama se almacenan a 4 bits, la cabeza de salida a 6 bits y el resto de capas de lenguaje a 8 bits, dejando la torre de vision sin cuantizar. Incluye una tabla n-grama en SSD de 12,8 GB. El empaquetado sigue el formato de MLX y el autor indica que no se ha probado en otros motores. Opcionalmente se puede combinar con el modelo borrador RadixArk DFlash2 para decodificacion especulativa y acelerar la generacion.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Comprension de imagenes y texto (pipeline image-text-to-text): descripcion, preguntas sobre imagenes y tareas visuales basicas.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4.
- Decodificacion especulativa opcional con modelo borrador DFlash2.
- Ejecucion local en Apple silicon sin necesidad de servidor adicional (CogyServer no es necesario).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en macOS: con 65.536 tokens de contexto en el ejemplo de despliegue y una velocidad de 95,4 tok/s de media en M2 Ultra, permite sesiones de codigo largas sin salir del equipo.
- Analisis de documentos e imagenes en local: el pipeline image-text-to-text permite procesar capturas, diagramas o capturas de pantalla junto a texto en un flujo puramente local, adecuado para datos sensibles que no deben abandonar la maquina.
- Automatizacion de desarrolladores en portatil: instalacion con Hugging Face Hub y compilacion de Cogy Inference en Rust, util para entornos sin GPU NVIDIA.
- Prototipado de agentes multimedia: como modelo de vision y lenguaje que puede servir de base para experimentos de razonamiento visual con contexto extenso.
- Evaluacion de modelos cuantizados: con metricas publicadas de perplejidad (5,529 frente a 5,489 del original) y coincidencia en el siguiente token, sirve para estudiar el impacto de la cuantizacion heterogenea en MoE.
- Sustitucion de servicios en la nube en equipos M2 Ultra o superiores: reduce costes de inferencia y latencia de red al mantener el modelo en memoria (unos 22 GB) y la conversacion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad frente al modelo original y medidas de velocidad.

| Metrica | Valor |
|---|---|
| Coincidencia del siguiente token | 92,4 % |
| Coincidencia cuando el original tiene >60 % de confianza | 99,8 % |
| Eleccion original en el top 5 | 99,8 % |
| Perplejidad | 5,529 (original 5,489) |
| Decodificacion media (M2 Ultra, 60-core GPU, 64 GB, 262.923 tokens) | 95,4 tok/s |
| Decodificacion en respuesta de 11.888 tokens a 166K de contexto | 122,6 tok/s |
| Prefill de 84.607 tokens | 1.317 tok/s |

Las medidas de fidelidad se hicieron sobre 4.358 tokens de codigo y documentos en textos de menos de 400 tokens. No se midieron contextos largos ni puntuaciones de tareas.

## Requisitos de hardware

- VRAM/unificacion de memoria: unos 22 GB en memoria, ademas del motor y la conversacion; 34,7 GB en disco y una tabla n-grama de 12,8 GB en SSD.
- Hardware probado: Mac con Apple silicon, macOS 15 o posterior y 64 GB de memoria (M2 Ultra de GPU de 60 nucleos). Solo se ha probado con 64 GB.
- GPU consumer: disenado para Apple silicon, no para GPUs CUDA; no se ha probado en otras plataformas ni software.
- Despliegue: Cogy Inference (compilado desde Rust, comando `serve` con `--model`, `--context`, `--host` y `--port`); opcionalmente con `--draft` para el modelo DFlash2. El autor indica que no es necesario CogyServer y no menciona vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 95,4 tok/s de media en decodificacion y 1.317 tok/s de prefill segun las mediciones del autor en M2 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cogy-Qwen4-35B-A3B | 35B totales / 3B activos | 65.536 tokens en el ejemplo (hasta 261K en pruebas) | 95,4 tok/s en M2 Ultra; 92,4 % de coincidencia con el original | Apache 2.0 | Hugging Face, solo Apple silicon |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face, 114 GB |
| RadixArk/Qwen4-35B-A3B-Dflash2 | modelo borrador de decodificacion especulativa | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo probado en Apple silicon (macOS 15+) con 64 GB de memoria y con el motor Cogy Inference; el empaquetado tipo MLX no se ha probado en otro software.
- La cuantizacion heterogenea introduce una perplejidad algo mayor (5,529 frente a 5,489) y un 7,6 % de discrepancias en el siguiente token frente al original.
- No se han medido el rendimiento ni la calidad en contextos largos ni en tareas especificas.
- Idiosincrasia y sesgos: no disponibles en la informacion proporcionada; al derivar del modelo base Qwen, hereda sus sesgos y riesgos de alucinacion, aunque no se detallan.
- Idiomas soportados no especificados.
- La licencia Apache 2.0 permite uso comercial del modelo, pero el motor Cogy Inference tiene su propia licencia MIT + NO CLAUDE 1.0, con restricciones adicionales que deben revisarse antes de produccion.
- El repositorio no tiene descargas ni likes, y el modelo fue creado el 2027-01-01, por lo que se trata de un lanzamiento muy reciente sin validacion externa.
- No se contemplan funcionalidades de tool calling, agentes o modo thinking en la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CogniTechSystemsLTD/Cogy-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia: https://github.com/CogyCode/cogy-inference
- Modelo borrador RadixArk DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Rust (requisito de compilacion): https://rustup.rs

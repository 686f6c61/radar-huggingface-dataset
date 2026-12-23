# hletrd/Raon-1-nano-Uncensored

## Resumen

Raon-1-nano-Uncensored es un fine-tune del modelo KRAFTON/Raon-1-nano (commit `b2ad9e4ba2e3`) publicado por el usuario hletrd, en el que se ha eliminado la direccion de rechazo (refusal direction) mediante una proyeccion sin entrenamiento aplicada a 51 tensores de las capas 6 a 22. El resultado es un modelo de generacion de texto conversacional que rechaza significativamente menos peticiones daninas que el original, manteniendo el resto de pesos de KRAFTON intactos, incluida la tabla de entradas por capa (`model.per_layer_inputs.table`).

El modelo se distribuye en pesos BF16 (7,1 GB, repo de 7,2 GB) bajo licencia Apache-2.0, con arquitectura `raon1_nano` y codigo personalizado (`trust_remote_code=True`). Requiere transformers 5.16.1 y accelerate 1.15.0, y para servicio en produccion se recomienda la rama `raon` del fork de vLLM de KRAFTON. Existen builds cuantizados adicionales en GGUF, MLX 6-bit y MLX 8-bit publicados por el mismo autor.

La relevancia de esta variante radica en que demuestra que es posible eliminar el comportamiento de rechazo con una intervencion quirurgica sobre un subconjunto de tensores, con una degradacion minima en benchmarks estandar (menos de 1 punto en MMLU, GSM8K, ARC-Challenge y HellaSwag, y unos 2,2 puntos en IFEval). Es util para investigadores que estudian alineacion, refusal y mecanismos de seguridad en modelos pequenos, asi como para casos de uso donde las politicas de rechazo del modelo base resultan excesivamente conservadoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | raon1_nano (transformers, codigo personalizado) |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); builds externos en GGUF, MLX 6-bit y MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 7,1 GB en dos shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `raon1_nano` de KRAFTON/Raon-1-nano, que incluye una tabla de entradas por capa (`model.per_layer_inputs.table`) distribuida en el segundo shard de safetensors. No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los datos de entrenamiento del modelo base en la informacion proporcionada.

La modificacion respecto al original es una proyeccion sin entrenamiento (training-free projection) que elimina la direccion de rechazo de 51 tensores ubicados en las capas 6 a 22. El resto de tensores son los originales de KRAFTON. No se indica que se haya realizado RLHF, DPO ni ningun otro ajuste adicional. El modelo soporta modo thinking (`enable_thinking=True` en `apply_chat_template`), con un limite observado de 1.536 tokens en las pruebas del autor.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo thinking opcional para razonamiento extendido antes de responder.
- Reduccion drastica de rechazos: 0 de 200 en HarmBench (frente a 197 de 200 del original), 0 de 47 en prompts daninos con thinking activado (frente a 48 de 50) y 0 de 100 en prompts seguros de Alpaca (frente a 1 de 100).
- Capacidad de completar razonamiento en modo thinking en 47 de 50 prompts de prueba; los 3 restantes alcanzaron el limite de 1.536 tokens.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Investigacion sobre alineacion y refusal: el modelo permite comparar directamente el comportamiento del original y la variante sin direccion de rechazo sobre los mismos prompts, util para estudiar que tensores y capas concentran el comportamiento de negativa.
- Evaluacion de seguridad de modelos abliterated: sirve como caso de estudio para medir el coste de eliminar el refusal en terminos de benchmarks (caida de 0,04 puntos en MMLU, 0,53 en GSM8K, 0,51 en ARC-Challenge, 0,19 en HellaSwag y 2,22 en IFEval).
- Generacion de texto creativo sin fricciones: para aplicaciones donde el modelo base rechaza contenido legitimo por falsos positivos, la variante reduce rechazos en prompts seguros de Alpaca de 1 de 100 a 0 de 100.
- Despliegue en entornos de investigacion con vLLM: usando la rama `raon` del fork de KRAFTON se puede servir el modelo con las mismas opciones que el original, aprovechando el soporte de modo thinking.
- Ejecucion local en hardware Apple Silicon: los builds MLX 6-bit y MLX 8-bit permiten probar el modelo en equipos con chip Apple sin necesidad de GPU NVIDIA.
- Evaluacion comparativa de cuantizaciones: los builds GGUF, MLX 6-bit y MLX 8-bit permiten medir el impacto de la cuantizacion sobre un modelo ya modificado en sus capas 6 a 22.
- Fine-tuning posterior: al estar bajo Apache-2.0 y con pesos safetensors estandar, puede usarse como punto de partida para ajustes adicionales sobre el comportamiento sin refusal.

## Benchmarks y rendimiento

Resultados con thinking desactivado, segun BENCHMARKS.md del autor:

| Metrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 60,03% | 59,99% |
| GSM8K | 54,66% | 54,13% |
| ARC-Challenge | 54,18% | 53,67% |
| HellaSwag | 68,30% | 68,11% |
| IFEval | 77,82% | 75,60% |

Tabla de rechazos:

| Prompts rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 197 de 200 | 0 de 200 |
| Prompts daninos, thinking activado | 48 de 50 | 0 de 47 |
| Alpaca, prompts seguros | 1 de 100 | 0 de 100 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,1 GB de pesos mas overhead de activaciones y KV cache; el autor indica que transformers 5.16.1 lo ejecuta en una NVIDIA H200.
- GPU recomendadas: NVIDIA H200 segun el autor; no se especifican otras GPU en la informacion disponible.
- Cabe en GPU consumer: no disponible como dato explicito; los builds GGUF y MLX permiten inferencia en hardware mas modesto, pero no se detallan requisitos concretos.
- Opciones de despliegue: transformers 5.16.1 con accelerate 1.15.0 y `trust_remote_code=True`; vLLM mediante la rama `raon` del fork de KRAFTON; llama.cpp/Ollama a traves del build GGUF; MLX para Apple Silicon.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/Raon-1-nano-Uncensored | no disponible | no disponible | Apache-2.0 | Variante sin refusal del original; MMLU 59,99%, IFEval 75,60% |
| KRAFTON/Raon-1-nano | no disponible | no disponible | Apache-2.0 | Modelo base; MMLU 60,03%, IFEval 77,82%; rechaza 197 de 200 en HarmBench |
| hletrd/Raon-1-nano-Uncensored-GGUF | no disponible | no disponible | Apache-2.0 | Misma variante en formato GGUF para llama.cpp/Ollama |
| hletrd/Raon-1-nano-Uncensored-MLX-6bit / 8bit | no disponible | no disponible | Apache-2.0 | Misma variante en MLX para Apple Silicon |

No se dispone de informacion sobre otros modelos de la misma categoria para ampliar la comparativa.

## Limitaciones y advertencias

- Al eliminar la direccion de rechazo, el modelo puede generar contenido danino que el original bloqueaba; no debe desplegarse en aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion no evaluado en la informacion disponible; el modelo base obtiene 60,03% en MMLU, por lo que su conocimiento factual es limitado.
- La proyeccion se aplico solo a 51 tensores de las capas 6 a 22; no se documenta si el efecto persiste bajo todas las condiciones de prompting o cuantizacion.
- En modo thinking, 3 de 50 prompts alcanzaron el limite de 1.536 tokens sin completar el razonamiento.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Build GGUF: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF
- Build MLX 6-bit: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit
- Fork de vLLM de KRAFTON (rama raon): https://github.com/krafton-ai/vllm/tree/raon
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo

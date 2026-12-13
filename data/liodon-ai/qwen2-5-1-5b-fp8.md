# liodon-ai/Qwen2.5-1.5B-FP8

## Resumen

Qwen2.5-1.5B-FP8 es una cuantizacion en FP8 del modelo Qwen2.5-1.5B, desarrollado originalmente por Alibaba Qwen y cuantizado por Liodon AI. Se trata de un modelo de lenguaje de tipo transformer decoder-only con 1.543.714.304 parametros, pensado para generacion de texto conversacional y tareas generales de procesamiento de lenguaje natural. La version FP8 reduce el peso de 3,1 GB a 1,8 GB manteniendo los pesos en formato E4M3 por canal y las activaciones en FP8 dinamico por token.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue mas ligera del modelo base, orientada a inferencia en GPU con soporte nativo de FP8 (compute capability >= 8.9). Al emplear el esquema FP8_DYNAMIC de llm-compressor, no requiere dataset de calibracion, por lo que los pesos cuantizados son esencialmente una conversion directa del original sin sesgo de calibracion. El modelo esta publicado en Hugging Face bajo licencia "other" y con 0 descargas en el momento de la consulta.

Es importante senalar que esta ficha se basa en la informacion disponible en la model card y en los metadatos del Hub; los datos no presentes se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) con esquema FP8_DYNAMIC; pesos por canal, activaciones por token; lm_head sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B es un transformer decoder-only de la familia Qwen2, con 1.543.714.304 parametros. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base. La innovacion tecnica de esta version es la cuantizacion FP8: los pesos se convierten a FP8 (E4M3) por canal de forma anticipada y las activaciones se cuantizan dinamicamente por token en tiempo de inferencia. El esquema FP8_DYNAMIC no necesita dataset de calibracion, y la capa lm_head se deja sin cuantizar, practica estandar por su impacto desproporcionado en la calidad frente a su tamano reducido.

La cuantizacion se realizo con llm-compressor del proyecto vLLM. La ejecucion en FP8 requiere una GPU NVIDIA con compute capability >= 8.9 (Ada, Hopper o Blackwell: RTX 40-series, L4/L40S, H100/H200, B100/B200/GB10). En GPUs anteriores, vLLM y TGI de-cuantizan para ejecutar, perdiendo la ventaja de velocidad y memoria.

## Capacidades

- Generacion de texto conversacional en el marco del modelo base Qwen2.5-1.5B.
- Razonamiento general y respuesta a instrucciones (heredado del modelo base).
- Generacion de codigo y matematicas basicas (capacidad del modelo base, no verificada en esta version cuantizada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta version.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue de bajo coste en GPU Ada/Hopper: al ocupar 1,8 GB en FP8, el modelo cabe en GPUs de gama media como L4 o RTX 40-series, permitiendo servir generacion de texto con menor huella de memoria que la version de 3,1 GB.
- Prototipado rapido de asistentes conversacionales: util para validar pipelines de chat multi-turno antes de escalar a modelos mayores, gracias a su tamano reducido y despliegue sencillo con vLLM o TGI.
- Servicio de generacion de texto en entornos con VRAM limitada: la cuantizacion FP8 permite ejecutar el modelo junto a otros servicios en la misma GPU, optimizando el uso de memoria.
- Generacion de texto por lotes (batch) en pipelines de datos: la cuantizacion FP8 acelera el throughput en GPUs compatibles, adecuado para tareas de clasificacion, resumen o extraccion a escala moderada.
- Base para fine-tuning ligero o experimentacion: al ser una conversion directa sin sesgo de calibracion, sirve como punto de partida reproducible para experimentos que requieran menor huella de memoria.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de FP8 frente al modelo base en tareas de generacion, dado que el esquema no introduce sesgo de calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB para los pesos en FP8; el consumo total depende de la longitud de contexto y del tamano de lote.
- GPU recomendadas: NVIDIA con compute capability >= 8.9 para ejecucion FP8 nativa (RTX 40-series, L4/L40S, H100/H200, B100/B200/GB10).
- En GPUs anteriores, vLLM/TGI de-cuantizan, perdiendo la ventaja de memoria y velocidad.
- Cabe en GPU de consumo como RTX 40-series (por ejemplo, RTX 4090) en FP8; en GPUs mas antiguas se ejecutaria de-cuantizado.
- Opciones de despliegue: vLLM (`vllm serve liodon-ai/Qwen2.5-1.5B-FP8`), Text Generation Inference (TGI) y SGLang.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/Qwen2.5-1.5B-FP8 | 1.543.714.304 | no disponible | FP8 (E4M3) | other | Hugging Face |
| Qwen/Qwen2.5-1.5B (base) | 1.543.714.304 | no disponible | BF16/FP16 | no disponible | Hugging Face |
| Alternativas de ~1,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; deben evaluarse en el modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no cuantificado en la informacion disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la licencia es "other"; es necesario revisar los terminos del modelo base Qwen2.5-1.5B antes de uso comercial.
- La ejecucion FP8 nativa requiere GPU con compute capability >= 8.9; en GPUs anteriores se pierde la ventaja de rendimiento.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria.
- La cuantizacion puede introducir degradacion de calidad frente al modelo base; no se han publicado evaluaciones comparativas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/liodon-ai/Qwen2.5-1.5B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Organizacion Liodon AI: https://huggingface.co/liodon-ai
- llm-compressor: https://github.com/vllm-project/llm-compressor

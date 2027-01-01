# liodon-ai/Marlin-9B-FP8

## Resumen
Marlin-9B-FP8 es la version cuantizada en FP8 del modelo SimeronAI/Marlin-9B, publicada por liodon-ai el 1 de enero de 2027. Se ha generado con la libreria llm-compressor mediante el esquema `FP8_DYNAMIC`, que convierte los pesos a FP8 (E4M3) por canal y cuantiza las activaciones dinamicamente por token en tiempo de inferencia, sin necesidad de dataset de calibracion. El resultado reduce el tamano de pesos de 17,9 GB a 11,0 GB y el repositorio ocupa 11,0 GB.

El modelo base tiene 8.953.803.264 parametros y emplea el tag de arquitectura `qwen3_5_text`, por lo que es un transformer de texto de aproximadamente 9.000 millones de parametros. El head `lm_head` se mantiene sin cuantizar, como es habitual, para preservar la calidad de la generacion. El modelo esta pensado para despliegue en servidores de inferencia que soporten FP8, como vLLM, TGI o SGLang.

La relevancia actual radica en que permite ejecutar un modelo de 9B con pesos en FP8 en GPUs NVIDIA con compute capability 8.9 o superior (Ada, Hopper, Blackwell), reduciendo el consumo de memoria y mejorando el rendimiento respecto a la version bf16. Se ha publicado el 1 de enero de 2027 y no registra descargas ni likes en el momento de la redaccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | transformer para texto (tag `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dynamic (E4M3, pesos por canal, activaciones por token), `lm_head` sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la del modelo base) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion FP8 del modelo base SimeronAI/Marlin-9B. El proceso se realizo con llm-compressor bajo el esquema `FP8_DYNAMIC`: los pesos se convierten a FP8 (E4M3) por canal de antemano y las activaciones se cuantizan a FP8 por token de forma dinamica durante la inferencia. Al no requerir dataset de calibracion, los pesos cuantizados son un cast directo de los originales, sin sesgo derivado de un conjunto de calibracion. El head `lm_head` se deja sin cuantizar.

No se dispone en la informacion proporcionada de datos sobre la arquitectura interna del modelo base (tipo de atencion, composicion del dataset de entrenamiento, numero de tokens, si hubo RLHF o DPO) ni de innovaciones tecnicas adicionales del modelo base.

## Capacidades
- Generacion de texto conversacional (pipeline `text-generation`).
- Cuantizacion FP8 optimizada para inferencia de alto rendimiento en GPUs NVIDIA modernas.
- Compatibilidad con servidores de inferencia vLLM, TGI y SGLang.
- Formato `compressed-tensors` con soporte en el ecosistema transformers.
- No se documentan en la informacion disponible capacidades especificas de razonamiento, codigo, matematicas, vision, tool calling, agentes u otras modalidades.
- El soporte multilingue no esta detallado en la informacion proporcionada.

## Casos de uso
- Despliegue de un modelo de 9B en produccion con menor huella de memoria: al reducir los pesos de 17,9 GB a 11,0 GB en FP8, cabe en GPUs con menos VRAM y libera recursos para la cache KV en escenarios de atencion al cliente o chatbots de uso intensivo.
- Inferencia de alto rendimiento en servidores con vLLM: la combinacion de FP8 dynamic y vLLM permite aumentar el throughput por GPU en comparacion con el modelo en bf16, adecuado para APIs que atienden muchas peticiones concurrentes.
- Evaluacion rapida de calidad frente a la version bf16 del modelo base: sirve como referencia para comparar la degradacion introducida por la cuantizacion FP8 en tareas de generacion de texto.
- Integracion en pipelines con SGLang o TGI: los comandos documentados permiten arrancar el modelo como servicio HTTP compatible con OpenAI en entornos con GPU Ada, Hopper o Blackwell.
- Investigacion sobre cuantizacion dynamic: el esquema `FP8_DYNAMIC` sin calibracion se puede usar como caso de estudio para medir el impacto de cuantizar pesos y activaciones en modelos de 9B.
- Despliegue en entornos con GPUs L4 o L40S para tareas de generacion de texto moderada, aprovechando la compatibilidad de FP8 con compute capability 8.9.
- Uso como base cuantizada para experimentos de ajuste o evaluacion en el ecosistema compressed-tensors.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 11,0 GB solo para pesos en FP8; ademas hay que sumar la cache KV y el overhead de ejecucion, por lo que se recomienda al menos 16 GB de VRAM para uso con contexto moderado.
- GPU recomendadas: NVIDIA con compute capability 8.9 o superior (Ada, Hopper o Blackwell), como RTX 40-series, L4, L40S, H100, H200, B100, B200 y GB10.
- En GPUs anteriores a compute capability 8.9, vLLM y TGI descomprimen el modelo a un formato mayor, perdiendo las ventajas de velocidad y memoria de FP8.
- Opciones de despliegue documentadas: vLLM (`vllm serve liodon-ai/Marlin-9B-FP8`), TGI (imagen oficial `ghcr.io/huggingface/text-generation-inference`) y SGLang (`python -m sglang.launch_server --model-path liodon-ai/Marlin-9B-FP8`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/Marlin-9B-FP8 | 8.953.803.264 | no disponible | FP8, safetensors, compressed-tensors | other | Hugging Face |
| SimeronAI/Marlin-9B (modelo base) | no disponible | no disponible | safetensors (17,9 GB) | other | Hugging Face |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La licencia es `other` y heredada del modelo base; hay que consultar las condiciones de SimeronAI/Marlin-9B antes de cualquier uso comercial.
- El modelo requiere GPU con compute capability 8.9 o superior para aprovechar FP8; en GPUs antiguas se descomprime y se pierden los beneficios de memoria y velocidad.
- Riesgo de alucinacion: no se proporcionan datos sobre evaluaciones de fidelidad o seguridad del modelo base.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idiomas: no disponibles.
- No se documentan capacidades de vision, audio, tool calling o agentes.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de uso en produccion.
- La cuantizacion FP8 puede degradar la calidad respecto al modelo en bf16; no se han publicado evaluaciones comparativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/liodon-ai/Marlin-9B-FP8
- Modelo base: https://huggingface.co/SimeronAI/Marlin-9B
- Organizacion liodon-ai: https://huggingface.co/liodon-ai
- llm-compressor: https://github.com/vllm-project/llm-compressor

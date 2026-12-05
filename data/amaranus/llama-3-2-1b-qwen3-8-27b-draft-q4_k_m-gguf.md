# amaranus/Llama-3.2-1B-Qwen3.8-27B-Draft-Q4_K_M-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF en formato Q4_K_M del modelo `nvidia/Llama-3.2-1B-Qwen3.8-27B-Draft`, un modelo borrador (draft model) disenado para decodificacion especulativa. El modelo original lo desarrolla NVIDIA y combina la arquitectura base de Llama 3.2 1B con un proceso de destilacion o alineamiento orientado a predecir los tokens que generaria un modelo mayor denominado Qwen3.8-27B. La conversion a GGUF la ha realizado el usuario `amaranus` mediante el espacio `gguf-my-repo` de ggml.ai sobre llama.cpp.

El objetivo de este tipo de modelos no es la generacion autonoma de texto de alta calidad, sino servir como modelo auxiliar rapido que propone tokens candidatos que un modelo verificador de mayor tamano valida en paralelo. Esto permite acelerar la inferencia del modelo grande sin alterar su distribucion de salida, siempre que el borrador acierte con suficiente frecuencia.

El checkpoint cuenta con 1.481.705.504 parametros (aproximadamente 1,48 mil millones) y un peso de repositorio de 1,0 GB en cuantizacion Q4_K_M. Es relevante para desarrolladores que despliegan modelos de 27B en produccion y buscan reducir la latencia por token mediante decodificacion especulativa con llama.cpp, aunque la informacion publica disponible sobre el modelo original es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 1B), configurada como modelo borrador para decodificacion especulativa |
| Parametros totales | 1.481.705.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (este repositorio); el modelo base admite otras cuantizaciones GGUF generadas con llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-agreement (etiquetada como `license: other`) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de 1,48 mil millones de parametros, heredado de Llama 3.2 1B. El modelo ha sido adaptado por NVIDIA como draft model para un modelo objetivo de 27B (denominado Qwen3.8-27B en el nombre del checkpoint). La funcion del borrador es generar secuencias cortas de tokens candidatos que el modelo verificador evalua en una sola pasada, aceptando el prefijo correcto y corrigiendo en el primer token discrepante.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Tampoco se detalla si el alineamiento con el modelo objetivo se realizo mediante destilacion de distribuciones, entrenamiento supervisado sobre salidas del modelo grande o una combinacion. La innovacion principal es precisamente el uso como borrador especulativo, que exige una alta tasa de aceptacion de tokens para aportar ganancia neta de velocidad.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa junto a un modelo verificador de mayor tamano.
- Prediccion de continuaciones alineadas con la distribucion del modelo objetivo Qwen3.8-27B (segun el nombre del checkpoint).
- Generacion de texto basica como modelo de 1,5B, aunque no es su proposito principal.
- Compatibilidad con llama.cpp, incluidos los modos CLI y servidor con el flag `-md` para especificar el modelo borrador.
- Soporte de cuantizacion GGUF para despliegue en hardware de consumo.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Aceleracion de inferencia en produccion: usar este modelo como borrador junto a un Qwen3.8-27B cuantizado en llama.cpp para reducir la latencia por token mediante decodificacion especulativa, aprovechando que el borrador de 1,5B es mucho mas rapido de evaluar que el verificador.
- Despliegue en estaciones de trabajo con GPU unica: al ocupar solo 1,0 GB en Q4_K_M, el borrador se puede cargar junto al modelo grande en la misma GPU sin agotar la VRAM, lo que permite activar la decodificacion especulativa en entornos con recursos ajustados.
- Servidores de chat interactivo: reducir el tiempo hasta el primer token percibido y el tiempo por token en asistentes conversacionales desplegados con `llama serve`, donde la latencia es critica para la experiencia de usuario.
- Evaluacion comparativa de tecnicas de aceleracion: servir como referencia para medir la tasa de aceptacion y la ganancia real de velocidad frente a la decodificacion autoregresiva estandar en distintos prompts y dominios.
- Prototipado e investigacion: experimentar con decodificacion especulativa en hardware de consumo (por ejemplo, una RTX 4090) sin necesidad de infraestructura de centro de datos, dado el reducido tamano del borrador.
- Pipelines de generacion por lotes: en tareas de resumen o extraccion donde el modelo objetivo de 27B se ejecuta repetidamente, el borrador puede amortizar su coste si la tasa de aceptacion es alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de datos de tasa de aceptacion de tokens, speedup frente a decodificacion autoregresiva, MMLU, HumanEval ni GSM8K para este checkpoint ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB para los pesos en Q4_K_M, mas overhead de contexto y buffers de llama.cpp (estimacion tipica de 1,5 a 2,5 GB en total segun longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre, ya que debe convivir con el modelo verificador de 27B. Habitualmente se combina con A100, H100, L40S o RTX 4090/3090 para el modelo grande.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 12 GB o superior) junto al modelo objetivo si este ultimo cabe en la VRAM restante.
- Opciones de despliegue: llama.cpp (CLI con `llama cli`, servidor con `llama serve` y flag `-md`), asi como cualquier frontend compatible con llama.cpp que soporte modelos borrador.
- Latencia y throughput: no disponibles. La ganancia depende de la tasa de aceptacion del borrador, que no se ha documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amaranus/Llama-3.2-1B-Qwen3.8-27B-Draft-Q4_K_M-GGUF | 1,48B | no disponible | Borrador especulativo para Qwen3.8-27B | nvidia-open-model-agreement | Hugging Face (GGUF) |
| nvidia/Llama-3.2-1B-Qwen3.8-27B-Draft | 1,48B | no disponible | Borrador especulativo (original) | nvidia-open-model-agreement | Hugging Face (safetensors) |
| Llama 3.2 1B Instruct | 1,24B | 128K | Modelo generalista pequeno | Llama 3.2 Community License | Hugging Face, Ollama, llama.cpp |
| Modelos borrador EAGLE/Medusa para Llama | variable | no disponible | Decodificacion especulativa | variable | Repositorios de investigacion |

La comparativa directa con otros borradores especulativos es limitada porque las tasas de aceptacion dependen del modelo verificador concreto y del dominio de los prompts.

## Limitaciones y advertencias

- El modelo no esta pensado para uso autonomo: su calidad como generador de texto es la de un modelo de 1,5B y su valor reside en la decodificacion especulativa.
- Solo es util si se empareja con el modelo verificador para el que fue entrenado (Qwen3.8-27B); con otros modelos la tasa de aceptacion puede degradarse y anular la ganancia de velocidad.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo original.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos; en modo borrador los tokens rechazados se corrigen, pero en uso autonomo el riesgo persiste.
- La licencia `nvidia-open-model-agreement` impone condiciones especificas para uso comercial; es necesario revisar el acuerdo antes de desplegar en produccion.
- No se han documentado los idiomas soportados ni la longitud de contexto; conviene validar ambos empiricamente antes de usarlo en produccion.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en safetensors, lo que puede reducir la tasa de aceptacion del borrador.
- El repositorio tiene muy poca traccion (276 descargas, 1 like) y fue creado en noviembre de 2026; no hay garantias de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amaranus/Llama-3.2-1B-Qwen3.8-27B-Draft-Q4_K_M-GGUF
- Modelo base original: https://huggingface.co/nvidia/Llama-3.2-1B-Qwen3.8-27B-Draft
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Libreria ggml: https://github.com/ggml-org/ggml
- Perfil del autor en GitHub: https://github.com/amaranus
- Perfil del autor en X: https://x.com/amaranusx

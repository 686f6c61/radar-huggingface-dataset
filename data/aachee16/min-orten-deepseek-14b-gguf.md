# aachee16/min-orten-deepseek-14b-gguf

## Resumen

Min Orten DeepSeek 14B es un ajuste fino (fine-tuning) del modelo `huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated`, orientado a conversacion en sueco coloquial, concretamente en la variante conocida como *ortensvenska* (jerga callejera sueca). Lo publica el usuario `aachee16` en Hugging Face bajo licencia Apache 2.0 y se distribuye unicamente en formato GGUF cuantizado a Q4_K_M, con un tamano de repositorio de 9,0 GB.

El modelo hereda la base de DeepSeek-R1-Distill-Qwen-14B, una destilacion de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2 de 14B parametros, que a su vez fue sometida a un proceso de *abliteration* (eliminacion de mecanismos de rechazo) por parte de `huihui-ai`. Sobre esa base, el autor aplica un ajuste adicional para adaptar el registro linguistico al sueco informal, manteniendo capacidades conversacionales en ingles.

Es relevante por su nicho muy especifico: modelos de conversacion dialectal o coloquial para sueco son escasos, y este ofrece una via de despliegue local sencilla (via Ollama o llama.cpp) con un tamano manejable en GPUs de consumo. No obstante, la informacion publicada por el autor es minima: no hay detalles sobre el dataset de ajuste, hiperparametros ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), heredada de DeepSeek-R1-Distill-Qwen-14B |
| Parametros totales | 14.770.033.664 (~14,77 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (no declarada en la model card; la base Qwen2 soporta hasta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | Q4_K_M (unica publicada, ~9 GB) |
| Idiomas soportados | sueco (sv) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de tipo Qwen2 con aproximadamente 14,77 mil millones de parametros, procedente de la destilacion de DeepSeek-R1 sobre Qwen2-14B. El pipeline original de DeepSeek-R1-Distill incluye entrenamiento supervisado sobre trazas de razonamiento generadas por el modelo profesor, lo que dota al modelo base de capacidad de razonamiento en cadena (chain-of-thought) y modo de "pensamiento" antes de responder.

Sobre esa base, `huihui-ai` aplico *abliteration*, una tecnica que modifica los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento, reduciendo las negativas del modelo a ciertas peticiones. Posteriormente, el autor `aachee16` realizo un ajuste fino adicional orientado a *ortensvenska*, presumiblemente mediante LoRA o QLoRA (la etiqueta `unsloth` sugiere el uso de esa libreria), aunque no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica propia mas alla de la cuantizacion a Q4_K_M.

## Capacidades

- Generacion de texto conversacional en sueco coloquial (*ortensvenska*) e ingles.
- Razonamiento multi-paso heredado de la destilacion de DeepSeek-R1 (capacidad de generar cadenas de pensamiento antes de la respuesta final).
- Conversacion multi-turno con registro informal y jerga callejera sueca.
- Capacidad de respuesta en ingles, aunque el foco del ajuste es el sueco.
- Soporte de *tool calling* / *function calling*: no documentado en la model card; la base Qwen2 lo soporta parcialmente, pero no se confirma para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo *thinking* explicito: heredado potencialmente de la base DeepSeek-R1-Distill, pero no documentado por el autor.

## Casos de uso

- **Prototipado de asistentes conversacionales en sueco informal**: util para construir chatbots dirigidos a publico joven urbano sueco, dado que el ajuste esta especializado en jerga callejera y registro coloquial.
- **Investigacion sociolinguistica y NLP dialectal**: permite generar corpus sinteticos de *ortensvenska* para estudios de variacion linguistica o para aumentar datasets de entrenamiento de otros modelos en sueco informal.
- **Moderacion y analisis de contenido en redes sociales suecas**: el modelo puede interpretar y reformular mensajes en jerga urbana, util para sistemas de clasificacion o resumen de conversaciones informales.
- **Generacion de dialogos para videojuegos o ficcion ambientada en Suecia**: permite producir lineas de dialogo con registro callejero de forma local y sin dependencia de API, con coste marginal cero.
- **Despliegue local en estaciones de trabajo sin GPU dedicada de gama alta**: al estar cuantizado a Q4_K_M (~9 GB), puede ejecutarse en GPUs de consumo como RTX 3090 o 4090, o incluso en CPU con llama.cpp, lo que facilita prototipos offline.
- **Traduccion y adaptacion de registro informal ingles-sueco**: puede emplearse para adaptar contenido en ingles a un registro coloquial sueco, manteniendo el tono.
- **Base para ajustes adicionales en otras jergas nordicas**: al ser Apache 2.0 y estar en GGUF, sirve como punto de partida para fine-tunings sobre dialectos noruegos o daneses coloquiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 9-10 GB con la cuantizacion Q4_K_M publicada (tamano del archivo ~9 GB mas overhead de contexto).
- **GPU recomendadas**: RTX 3090 (24 GB), RTX 4090 (24 GB), A10G (24 GB), L4 (24 GB). Cabe con holgura en GPUs de 12 GB si se reduce el contexto o se usa una cuantizacion menor (no publicada).
- **Cabe en GPU de consumo**: si, en RTX 3060 12 GB (con contexto reducido), RTX 4070 Ti, RTX 4080, RTX 4090. En GPUs de 8 GB requeriria cuantizaciones Q3 o Q2 no publicadas por el autor.
- **Opciones de despliegue**: Ollama (`ollama run hf.co/aachee16/min-orten-deepseek-14b-gguf`), llama.cpp, y cualquier runtime compatible con GGUF (LM Studio, text-generation-webui, KoboldCpp). Compatible con endpoints (tag `endpoints_compatible`).
- **Latencia y throughput estimados**: no disponible (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Min Orten DeepSeek 14B (este) | 14,77 B | no disponible | sv, en | Apache 2.0 | GGUF (Q4_K_M) | Ajuste en jerga sueca sobre base abliterada |
| huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated | 14,77 B | 32.768 (heredado de Qwen2, segun base) | en, zh, multilingue | Apache 2.0 | safetensors, GGUF | Base sin ajuste en sueco; abliterada |
| DeepSeek-R1-Distill-Qwen-14B (original) | 14,77 B | 32.768 | multilingue | MIT (modelo original DeepSeek) | safetensors | Base de razonamiento destilado, con alineamiento intacto |
| Qwen2.5-14B-Instruct | 14,7 B | 32.768 | multilingue | Apache 2.0 | safetensors, GGUF | Alternativa generalista sin especializacion en sueco |

La comparativa se limita a la estirpe directa del modelo, ya que no se dispone de benchmarks que permitan contrastar rendimiento. La principal diferencia frente a sus antecesores es la especializacion en *ortensvenska* y la ausencia de mecanismos de rechazo heredada de la abliteration.

## Limitaciones y advertencias

- **Sesgos conocidos**: al estar entrenado sobre jerga callejera, puede reproducir estereotipos asociados a determinados barrios o grupos sociales suecos. No se documenta ninguna mitigacion.
- **Riesgo de alucinacion**: elevado, como en toda la familia DeepSeek-R1-Distill; el modo de razonamiento puede producir cadenas plausibles pero incorrectas, especialmente en tareas factuales.
- **Abliteration**: la eliminacion de mecanismos de rechazo implica que el modelo puede generar contenido que la base original rechazaria. No es apto para despliegues publicos sin moderacion externa.
- **Limitaciones de idioma**: el ajuste se centra en sueco coloquial; el rendimiento en sueco formal, en otras lenguas nordicas o en ingles tecnico puede degradarse respecto a la base.
- **Contexto no documentado**: no se confirma la longitud de contexto efectiva tras el ajuste; asumir 32.768 tokens puede ser arriesgado en produccion.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia de la base original (DeepSeek-R1-Distill-Qwen-14B se distribuye bajo MIT, y la version abliterada bajo Apache 2.0).
- **Documentacion minima**: no hay informacion sobre dataset, hiperparametros, evaluaciones ni limitaciones declaradas por el autor, lo que dificulta la validacion en produccion.
- **Madurez**: 141 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aachee16/min-orten-deepseek-14b-gguf
- Modelo base (abliterado): https://huggingface.co/huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Unsloth (libreria de ajuste fino): https://github.com/unslothai/unsloth
- Ollama: https://ollama.com

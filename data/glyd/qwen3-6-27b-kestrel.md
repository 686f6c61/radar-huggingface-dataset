# glyd/Qwen3.6-27B-kestrel

## Resumen

Qwen3.6-27B-kestrel es una cuantización de 6,5 bits por peso del modelo Qwen/Qwen3.6-27B, publicada por el usuario glyd bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero, sino de un checkpoint comprimido una sola vez a partir de los pesos bf16 originales de Qwen, con un tamaño de repositorio de 22,0 GB frente a los 53,8 GB del original (un 59% menos). La relación con el modelo base es explícitamente de cuantización, no de destilación ni de fine-tuning.

El interés de esta ficha reside en que introduce un formato de compresión propietario del ecosistema Glyd (denominado kestrel) que prioriza el ahorro de memoria a costa de una pérdida controlada de fidelidad: la divergencia KL respecto a bf16 medida sobre WikiText-2 es de 0,0137. El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5` en el Hub), con 26.895.998.464 parámetros declarados por el autor, aunque el recuento real de safetensors empaquetados es de 21.884.158.770.

La relevancia actual es doble: por un lado, permite ejecutar un modelo de clase 27B en una única GPU de 24 GB (RTX 4090) con contextos de hasta 4k tokens; por otro, ejemplifica una tendencia de cuantizaciones "lossy" con métricas de fidelidad publicadas, algo poco habitual en el ecosistema GGUF/AWQ. La contrapartida es que requiere el motor Glyd (versión 0.33.0 o superior) y no es compatible todavía con vLLM ni con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 declarados por el autor; 21.884.158.770 en safetensors empaquetados |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k tokens en L40S y RTX A6000; 4k en RTX 4090 (limitado por VRAM, no por el modelo) |
| Tipos de cuantizacion | Kestrel a ~6,5 bits por peso (formato propio de Glyd); el Hub lo etiqueta como "8-bit" por contar bytes empaquetados |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache-2.0 (pesos y motor Glyd) |
| Formato de pesos | safetensors empaquetados, ejecutables solo con el motor Glyd; no compatible con GGUF, vLLM ni transformers |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo Qwen/Qwen3.6-27B en su commit `6a9e13bd`, realizada una única vez desde los pesos bf16 originales. No hay información pública sobre la arquitectura interna del modelo base más allá del tag `qwen3_5`, que lo sitúa en la familia Qwen3.5 de Alibaba. Tampoco se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del corpus ni si hubo fases de RLHF o DPO.

La innovación técnica destacable es el esquema de compresión kestrel, que alcanza ~6,5 bits por peso con una divergencia KL de 0,0137 frente a bf16 sobre WikiText-2. El autor publica una comparativa interna con otros niveles de su propia familia: penguin (lossless, 37,0 GB, KL 0), kestrel (22,0 GB, KL 0,0137) y swift (18,6 GB, KL 0,0302). Esto permite elegir el punto de la curva tamaño/fidelidad. El motor de ejecución, Glyd, es de código abierto bajo Apache-2.0 en GitHub.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: heredadas del modelo base Qwen3.6-27B, aunque no se publican evaluaciones específicas tras la cuantización.
- Generación de código: capacidad presumible del modelo base, no verificada en esta ficha.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (la model card no lista idiomas).
- Modo thinking: no disponible en la información proporcionada.
- Visión: **no incluida**. El autor indica explícitamente que la parte de visión del modelo base no está presente en este checkpoint; es solo texto.

## Casos de uso

- **Inferencia local en GPU de consumo**: con 24,1 GB de VRAM en una RTX 4090 a 4k de contexto y 40 tok/s, permite desplegar un modelo de clase 27B en una estación de trabajo con una sola tarjeta, algo imposible con el bf16 original (53,8 GB).
- **Prototipado de asistentes conversacionales**: el pipeline `text-generation` con tag `conversational` y contextos de 32k en L40S/A6000 lo hace adecuado para chatbots multi-turno con historial largo en entornos de desarrollo.
- **Servicio de inferencia en servidores con L40S o A6000**: 31 y 30 tok/s respectivamente con soporte de 32k de contexto, útil para backends de generación de texto en producción donde el coste por GPU importa.
- **Evaluación comparativa de cuantizaciones**: la métrica KL publicada (0,0137) permite integrarlo en estudios de degradación por compresión frente a penguin y swift del mismo autor.
- **Generación de documentación técnica y resúmenes**: tareas de texto de dominio general que toleran la pérdida de fidelidad de una cuantización lossy, con latencia de primer token de 475 ms en RTX 4090.
- **Investigación sobre formatos de compresión**: el par motor Glyd + formato kestrel sirve como caso de estudio de cuantizaciones alternativas a GGUF/AWQ con métricas de divergencia explícitas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo publica métricas de fidelidad y de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Divergencia KL vs bf16 (WikiText-2) | 0,0137 |
| Tamano del repositorio | 22,0 GB (59% menor que bf16) |
| Throughput en RTX 4090 (4k contexto) | 40 tok/s |
| Throughput en L40S (4k contexto) | 31 tok/s |
| Throughput en RTX A6000 (4k contexto) | 30 tok/s |
| Primer token en RTX 4090 | 475 ms |
| Primer token en L40S | 426 ms |
| Primer token en RTX A6000 | 736 ms |
| Memoria en uso a 4k (RTX 4090) | 24,1 GB |
| Memoria en uso a 4k (L40S) | 24,2 GB |
| Memoria en uso a 4k (RTX A6000) | 24,0 GB |

## Requisitos de hardware

- **VRAM estimada**: ~24,0-24,2 GB a 4k de contexto en las tres GPU medidas; el peso de los ficheros es de 22,0 GB.
- **GPU recomendadas**: L40S y RTX A6000 para contexto completo de 32k; RTX 4090 solo hasta 4k de contexto (el autor indica explícitamente que no soporta 32k en esta tarjeta).
- **Cabe en GPU de consumo**: sí, en RTX 4090 a 4k de contexto. No se han publicado medidas para tarjetas con menos de 24 GB.
- **Opciones de despliegue**: exclusivamente el motor Glyd (`glyd run Qwen/Qwen3.6-27B:kestrel`), versión 0.33.0 o superior, sobre Linux con GPU NVIDIA y driver 580 o superior. **No compatible con vLLM, transformers, llama.cpp, Ollama ni TGI** según la model card.
- **Latencia y throughput**: 40 tok/s y 475 ms al primer token en RTX 4090; 31 tok/s y 426 ms en L40S; 30 tok/s y 736 ms en RTX A6000 (medido con Glyd 0.29.4 en octubre de 2026).

## Comparativa con modelos similares

El propio autor publica una comparativa interna de niveles de cuantización del mismo modelo base:

| Modelo | Tamano | Reduccion vs bf16 | KL vs bf16 | RTX 4090 |
|---|---|---|---|---|
| bf16 (original) | 53,8 GB | – | 0 | no |
| Qwen FP8 | 29,5 GB | 45% | no disponible | no disponible |
| penguin (lossless) | 37,0 GB | 31% | 0 | no disponible |
| **kestrel (este repo)** | **22,0 GB** | **59%** | **0,0137** | **40 tok/s** |
| swift | 18,6 GB | 65% | 0,0302 | 46 tok/s |

No se dispone de comparación con cuantizaciones de otros ecosistemas (GGUF Q4_K_M, AWQ, GPTQ) del mismo modelo base en la información proporcionada, ni con modelos alternativos de tamaño similar.

## Limitaciones y advertencias

- **Cuantización lossy**: la divergencia KL de 0,0137 implica una desviación medible en las probabilidades de siguiente token frente a bf16; no es un checkpoint sin pérdida (a diferencia de penguin).
- **Sin visión**: la parte multimodal del modelo base está excluida; solo procesa texto.
- **Compatibilidad restringida**: requiere el motor Glyd y no funciona con vLLM, transformers, llama.cpp, Ollama ni TGI. Esto limita la integración en pipelines existentes y ata el despliegue a un único runtime.
- **Requisitos de plataforma**: Linux con GPU NVIDIA y driver 580 o superior; no hay soporte documentado para otras plataformas.
- **Contexto limitado en RTX 4090**: 4k tokens frente a los 32k en L40S/A6000; en la tarjeta de consumo no cabe el contexto completo.
- **Discrepancia en el recuento de parámetros**: el autor declara 26.895.998.464 parámetros, mientras que safetensors reporta 21.884.158.770 empaquetados; conviene verificar antes de dimensionar infraestructura.
- **Idiomas no declarados**: la model card no lista idiomas soportados, por lo que el rendimiento multilingüe no está garantizado.
- **Madurez y adopción**: 40 descargas y 1 like en el momento de la consulta, con un único mantenedor (glyd); no hay benchmarks de calidad publicados ni validación independiente.
- **Riesgo de alucinación y sesgos**: no documentados por el autor; se heredan los del modelo base Qwen3.6-27B, no evaluados en esta ficha.
- **Licencia**: Apache-2.0 tanto en pesos como en motor, lo que permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen subyacente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glyd/Qwen3.6-27B-kestrel
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.6-27B/tree/6a9e13bd6fc8f0983b9b99948120bc37f49c13e9
- Cuantización lossless del mismo autor: https://huggingface.co/glyd/Qwen3.6-27B-penguin
- Cuantización de 18,6 GB del mismo autor: https://huggingface.co/glyd/Qwen3.6-27B-swift
- Motor Glyd (GitHub): https://github.com/surya-koritala/Glyd
- Instalador de Glyd: https://getglyd.com/install.sh

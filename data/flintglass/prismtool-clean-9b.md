# flintglass/PrismTool-Clean-9B

## Resumen

PrismTool-Clean-9B es un ajuste fino del modelo Qwen/Qwen3.5-9B desarrollado por Flintglass Labs, especializado en function calling, uso de herramientas y abstención controlada ante peticiones no soportadas o con parametros obligatorios ausentes. El modelo parte de una base densa de aproximadamente 8.950 millones de parametros (8.953.803.264 segun los pesos en safetensors) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

La propuesta diferencial del modelo es su procedencia de datos completamente limpia: se entreno exclusivamente sobre el corpus sintetico flintglass/PrismTool-Clean-Corpus (5.000 tareas verificadas por esquema y por verificacion ciega), sin datos de terceros como Salesforce xLAM ni contenido con licencias no comerciales o con acceso restringido. Esto lo hace atractivo para equipos que necesitan trazabilidad legal completa en pipelines de agentes.

El ajuste se realizo mediante LoRA con rango 64 sobre todas las capas lineales, fusionado posteriormente a BF16 limpio. El modelo esta orientado a despliegues de agentes y edge AI donde la fiabilidad del formato JSON y la decision correcta de abstenerse son criticas, y declara soporte unicamente para ingles. Existe una version cuantizada en GGUF (Q4_K_M, Q5_K_M, Q8_0) en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag qwen3_5_text) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0; pesos base en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3.5-9B y se obtiene mediante un ajuste fino con LoRA de rango 64 aplicado a todas las capas lineales, cuyos adaptadores se fusionan en los pesos base para producir un checkpoint BF16 limpio. El entrenamiento utiliza exclusivamente el corpus flintglass/PrismTool-Clean-Corpus, compuesto por 5.000 tareas sinteticas verificadas por esquema y por verificacion ciega, distribuidas en cinco categorias: llamada unica, llamadas paralelas, desambiguacion con distractores, abstencion por parametro obligatorio ausente y abstencion por accion no soportada.

La seleccion del checkpoint se realizo estrictamente sobre el conjunto de validacion (n = 500), eligiendo la epoca 3, que alcanzo un 100,00% de exactitud en validacion. La evaluacion final se hizo sobre un conjunto de test (n = 500) con dominios disjuntos respecto a train y validacion, aunque generados por la misma pipeline sintetica de generador de pesos abiertos. Tanto el modelo base como el ajustado se evaluaron con decodificacion greedy identica (temperature=0.0, max_tokens=512, enable_thinking=False). No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Function calling y tool use: genera llamadas a funciones en JSON valido, incluyendo llamadas unicas y llamadas paralelas.
- Abstención controlada: detecta parametros obligatorios ausentes y acciones no soportadas, y responde con abstención en lugar de inventar una llamada.
- Desambiguacion con distractores: selecciona la herramienta correcta entre opciones similares.
- Generacion de JSON estructurado con alta tasa de validez (100,00% en el conjunto de test reportado).
- Razonamiento multi-paso orientado a agentes: el modelo esta etiquetado para uso en agentes.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: la evaluacion se realizo con enable_thinking=False, lo que sugiere que la base dispone de etiquetas think, aunque el ajuste se valido sin ellas.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Orquestacion de agentes con herramientas: el modelo decide que funcion invocar y con que argumentos en flujos de agente, gracias a su entrenamiento especifico en llamadas unicas y paralelas y a su alta exactitud en JSON valido.
- Integracion en pipelines de CI/CD para generacion de codigo asistida por herramientas: puede emitir llamadas estructuradas a APIs internas de build, test o despliegue con formato predecible.
- Atencion al cliente automatizada con backend de funciones: al abstenerse cuando falta un parametro obligatorio, evita ejecutar acciones incompletas y puede solicitar al usuario los datos que faltan.
- Despliegue en edge AI: con 8,95 mil millones de parametros y cuantizaciones GGUF Q4_K_M, es viable en hardware de gama consumer y en dispositivos con recursos limitados.
- Enrutamiento de intenciones y seleccion de herramientas: su capacidad de desambiguacion con distractores lo hace adecuado para clasificar peticiones y elegir la herramienta correcta en sistemas con catalogos amplios.
- Cumplimiento y trazabilidad legal: al entrenarse solo con datos sinteticos Apache-2.0 y sin xLAM ni datos gated, encaja en organizaciones que exigen procedencia limpia de los datos de entrenamiento.
- Evaluacion de robustez en abstención: util como componente de referencia para medir la tendencia de un sistema a rechazar acciones no soportadas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test sintetico (n = 500, cuatro dominios disjuntos), con decodificacion greedy identica (temperature=0.0, max_tokens=512, enable_thinking=False):

| Modelo | Overall exact | Tool call exact | Abstention exact | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | 90,80% | 91,85% | 88,95% | 98,40% | 114,9 |
| flintglass/PrismTool-Clean-9B | 99,40% | 99,37% | 99,45% | 100,00% | 72,8 |
| Delta frente a base | +8,60 pts | +7,52 pts | +10,50 pts | +1,60 pts | -42,1 (-36,6%) |

Baselines de referencia sin ajustar (via OpenRouter, n = 500):

| Modelo | Overall exact | Tool call exact | Abstention exact | JSON valido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (referencia) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (referencia) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B (referencia) | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 (referencia) | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B (referencia) | 93,60% | 94,04% | 92,82% | 96,40% |

Nota: Gemma-4-31B-IT genero el corpus y GPT-OSS-120B lo verifico de forma ciega, por lo que ambas referencias no son comparaciones independientes. El conjunto de test comparte pipeline de generacion con train y validacion, aunque con dominios disjuntos.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 17,9 GB para los pesos (tamano del repositorio), mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para inferencia comoda.
- VRAM estimada en GGUF Q8_0: en torno a 9-10 GB; Q5_K_M: en torno a 6-7 GB; Q4_K_M: en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para BF16 en una sola GPU; RTX 3090 y RTX 4080 para cuantizaciones Q8_0 y Q5_K_M.
- Cabe en GPU consumer: si, especialmente en las cuantizaciones GGUF Q4_K_M y Q5_K_M, que pueden ejecutarse incluso en GPUs con 8-12 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para los pesos safetensors en BF16; no se confirma soporte especifico en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo reporta una reduccion del 36,6% en tokens medios generados frente a la base (72,8 frente a 114,9), lo que implica menor coste por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall exact (test sintetico) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismTool-Clean-9B | 8,95B | no disponible | 99,40% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-9B (base) | 8,95B | no disponible | 90,80% | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 98,00% | no disponible | OpenRouter (referencia) |
| DeepSeek-V3.2 | no disponible | no disponible | 95,80% | no disponible | OpenRouter (referencia) |

La comparacion con modelos de mayor tamano no es directamente equivalente: las cifras de referencia se obtuvieron via API de OpenRouter y no con la misma configuracion de decodificacion que el modelo ajustado, segun la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: el rendimiento en castellano u otros idiomas no esta garantizado.
- El conjunto de evaluacion es 100% sintetico y comparte pipeline de generacion con train y validacion (aunque con dominios disjuntos); los resultados pueden no transferirse a trafico real.
- El corpus lo genero Gemma-4-31B-IT y lo verifico GPT-OSS-120B, por lo que las referencias de comparacion no son independientes.
- Riesgo de alucinacion en herramientas o parametros fuera de la distribucion sintetica del entrenamiento; la abstención esta calibrada sobre categorias concretas (parametro ausente, accion no soportada).
- No se documenta la longitud de contexto soportada, lo que dificulta planificar despliegues con conversaciones largas.
- No se declaran capacidades de vision, audio ni multilingues.
- Aunque la licencia Apache-2.0 permite uso comercial, la ausencia de datos de rendimiento en dominios reales recomienda validacion propia antes de produccion.
- Cero descargas y cero likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTool-Clean-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismTool-Clean-9B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B

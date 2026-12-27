# ada-ai-org/swissai-apertus-v1p5-8b-turbo-o2

## Resumen

`swissai-apertus-v1p5-8b-turbo-o2` es una cuantizacion W4A16 (GPTQ, formato Marlin, `group_size=64`) del modelo `swiss-ai/Apertus-v1.5-8B`, publicada por el usuario `ada-ai-org` bajo licencia Apache 2.0. El checkpoint combina poda de anchura Minitron sobre la capa feed-forward (`FFN: 21504 -> 18432`, una reduccion del 14,3 %) con un proceso de curacion (healing) mediante destilacion de conocimiento multilingue y orientada a modo thinking, entrenado con LoRA de rango `r=96` durante 2000 pasos.

La pieza diferencial es el empaquetado conjunto de los pesos cuantizados y un drafter EAGLE-3 (`v15_bn1_hass_think_multi/final`) para decodificacion especulativa, pensado para acelerar la inferencia en el runtime `rill-flow`. Segun la model card, el checkpoint cuantizado obtiene perplejidad inferior al baseline denso en BF16 tanto en el conjunto EN (`4.5313` frente a `4.5705`) como en el conjunto W15 (`3.8172` frente a `4.1483`), con un MSE medio de GPTQ 7,3 veces menor que RTN (`0.0842` frente a `0.6125`).

Es relevante para desarrolladores que necesitan desplegar un modelo de 8B en hardware con VRAM limitada y con latencia reducida, siempre que acepten depender de un runtime especifico (`rill-flow`) y de un stack de cuantizacion concreto (Marlin W4A16). El repositorio ocupa 20,5 GB y registra 81 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base `swiss-ai/Apertus-v1.5-8B`), con poda de anchura Minitron en FFN (`21504 -> 18432`) |
| Parametros totales | 8B nominales en el modelo base; 2.739.417.152 parametros reportados en los metadatos del Hub para los pesos del checkpoint |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 GPTQ (`noact`), Marlin, `group_size=64`, `sym=True`, 192 capas cuantizadas; cabecera LM en W8 (`RILL_FLOW_MARLIN_LM_HEAD=w8`) |
| Idiomas soportados | no disponibles de forma oficial; la model card menciona evaluacion multilingue en aleman, frances, italiano y romanche, ademas de ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`, `quant_layers.json`), tokenizer completo y `chat_template.jinja`; drafter EAGLE-3 en `drafter/` |

## Arquitectura y entrenamiento

El modelo parte de `swiss-ai/Apertus-v1.5-8B`, un transformer denso de 8B de parametros. Sobre esa base se aplica una poda de anchura tipo Minitron que reduce la dimension de la capa feed-forward de 21504 a 18432 (14,3 % menos), seguida de una fase de recuperacion de calidad mediante destilacion de conocimiento multilingue y orientada a razonamiento. Esa recuperacion se realiza con adaptadores LoRA de rango 96 durante 2000 pasos y se etiqueta en la model card como "Healed BF16 (step 2000)", con perplejidad EN de `4.2985` y `top1_agree` de `0.8750` frente al baseline denso.

Posteriormente se cuantiza a W4A16 con GPTQ en modo `noact`, kernels Marlin, `group_size=64` y cuantizacion simetrica, afectando a 192 capas. El checkpoint se distribuye junto a un drafter EAGLE-3 de la generacion Wave-15 (`v15_bn1_hass_think_multi/final`), entrenado para modo multilingue y thinking, que habilita decodificacion especulativa con arbol de verificacion (`RILL_FLOW_EAGLE3_TREE=16:6:3:4`) y reranking global. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de conversacion incluida (`chat_template.jinja`).
- Razonamiento con modo thinking: la model card indica que el drafter y la curacion cubren la dimension de thinking, y la puerta de calidad reporta `think=True`.
- Generacion de codigo: la puerta de calidad de 6 prompts reporta `code=True`.
- Capacidad multilingue: verificada en la puerta de calidad con salida en aleman, frances, italiano y romanche (`euro=True`), ademas de chino (`zh=True`) e ingles.
- Decodificacion especulativa con EAGLE-3 integrada en el mismo repositorio (`drafter/`), con verificacion en grafo y arbol de especulacion configurable.
- Inferencia con pesos cuantizados W4A16 y kernels Marlin, compatible con el runtime `rill-flow` (PR #1636).
- Soporte de tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de gama media con VRAM limitada: el formato W4A16 reduce el peso de los pesos a aproximadamente 4 bits por parametro, lo que permite ejecutar un modelo de 8B en tarjetas consumer con 8-12 GB de VRAM siempre que el runtime soporte Marlin W4A16.
- Servicio de chat multilingue en Europa: la evaluacion multilingue cubre aleman, frances, italiano y romanche, lo que lo hace adecuado para atencion al usuario en entornos suizos o europeos con requisitos de varios idiomas.
- Generacion de codigo asistida: la puerta de calidad reporta `code=True`; puede integrarse en asistentes de IDE o pipelines de revision siempre que se valide con tests propios, ya que no hay benchmarks publicados de HumanEval.
- Razonamiento en modo thinking: util en tareas que requieren trazas de razonamiento intermedias (analisis de problemas, planificacion de tareas), con la salvedad de que el modelo emite etiquetas think que el cliente debe gestionar.
- Inferencia de baja latencia con decodificacion especulativa: el drafter EAGLE-3 incluido permite acelerar la generacion en entornos interactivos, con arbol de verificacion configurable (`16:6:3:4`).
- Evaluacion comparativa de tecnicas de compresion: el checkpoint sirve como referencia reproducible de Minitron + GPTQ Marlin frente al baseline BF16, con perplejidad y `top1_agree` publicados.
- Prototipado de cuantizacion en produccion: el paquete incluye `quant_layers.json`, tokenizer y drafter, lo que facilita reproducir el pipeline de cuantizacion y comparar con RTN.

## Benchmarks y rendimiento

| Etapa | EN PPL (7.909 tok) | EN `top1_agree` | W15 PPL (11.057 tok) | W15 `top1_agree` |
|---|---:|---:|---:|---:|
| Dense BF16 baseline | 4.5705 | 1.0000 | 4.1483 | 1.0000 |
| Healed BF16 (step 2000) | 4.2985 | 0.8750 | — | — |
| W4A16 GPTQ Marlin (`gs=64`) | 4.5313 | 0.8573 | 3.8172 | 0.9090 |

- GPTQ frente a RTN, MSE medio: `0.0842` frente a `0.6125` (7,3 veces menor).
- Puerta de calidad en 6 prompts en vivo, con 0 caracteres de reemplazo: `391=True`, `think=True`, `code=True`, `euro=True` (`allemand, français, italien, romanche`), `zh=True`.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos W4A16 de 4 bits y un checkpoint de aproximadamente 20,5 GB en el repositorio (incluyendo el drafter), los pesos efectivos rondan los 4-5 GB; sumando cache KV y overhead del runtime, se estima un rango de 6-10 GB de VRAM para contexto moderado. No hay cifras oficiales en la informacion disponible.
- GPU recomendadas: no disponible de forma especifica; el uso de kernels Marlin sugiere GPUs NVIDIA con soporte de instrucciones tensor core modernas (Ampere o posteriores).
- GPU consumer: previsiblemente cabe en RTX 3090/4090 (24 GB) y en tarjetas de 12 GB, aunque no hay validacion oficial reportada.
- Opciones de despliegue: runtime `rill-flow` (PR #1636) con variables de entorno `RILL_FLOW_W4A16=1`, `RILL_FLOW_MARLIN_LM_HEAD=w8`, `RILL_FLOW_EAGLE3_GRAPH=1` y `RILL_FLOW_EAGLE3_TREE=16:6:3:4`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la decodificacion especulativa EAGLE-3 esta habilitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ada-ai-org/swissai-apertus-v1p5-8b-turbo-o2` | 8B nominales (2.739.417.152 en metadatos del checkpoint) | no disponible | PPL EN 4.5313, PPL W15 3.8172 | Apache 2.0 | Hugging Face, runtime `rill-flow` |
| `swiss-ai/Apertus-v1.5-8B` (modelo base) | 8B | no disponible | PPL EN 4.5705 (BF16) | no disponible en esta ficha; el derivado es Apache 2.0 | Hugging Face |
| Otras cuantizaciones W4A16 de modelos 8B | 8B | no disponible | no disponible | Apache 2.0 | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas de terceros; la unica comparacion documentada es frente al baseline denso BF16 del propio modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo base con datos multilingues, se esperan sesgos del corpus original.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad; el modo thinking puede incrementar la longitud de las respuestas sin garantizar mayor exactitud.
- Contexto e idioma: la longitud de contexto no esta disponible; el soporte multilingue verificado se limita a aleman, frances, italiano, romanche, chino e ingles en una prueba de 6 prompts, no en un benchmark completo.
- Dependencia de runtime: el checkpoint esta empaquetado para `rill-flow` y usa kernels Marlin W4A16; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `swiss-ai/Apertus-v1.5-8B` y respetar las atribuciones.
- Produccion: el repositorio registra 81 descargas y 0 likes; la calidad solo se valida con perplejidad y una puerta de 6 prompts, sin benchmarks estandar, por lo que se recomienda evaluacion propia antes de desplegar.
- El checkpoint incluye un drafter EAGLE-3 y configuraciones de arbol de especulacion; un uso incorrecto de esas variables puede degradar la fidelidad de la salida.

## Enlaces

- Hugging Face: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o2
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Referencia al runtime mencionada en la model card: Rill PR #1636 (sin URL directa en la informacion disponible)

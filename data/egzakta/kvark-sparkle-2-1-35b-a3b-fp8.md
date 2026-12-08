# Egzakta/Kvark-Sparkle-2.1-35B-A3B-FP8

## Resumen

Kvark-Sparkle-2.1-35B-A3B-FP8 es la distribucion oficial de pesos en FP8 con escalado por bloques del modelo Kvark-Sparkle-2.1-35B-A3B, desarrollado por Egzakta. Se trata de un modelo de arquitectura MoE (mezcla de expertos) derivado de Qwen4-35B-A3B, orientado a agentes de programacion y razonamiento eficiente, con capacidad multimodal image-text-to-text. La variante FP8 esta pensada para servir el modelo en vLLM y SGLang con un coste de memoria reducido (55 GB en disco) y sin perdida de re-cuantizacion respecto a la version FP8 de referencia de Qwen.

El modelo declara 35B de parametros totales con 3B activos por token (segun la nomenclatura A3B), aunque el recuento real de safetensors asciende a 56.823.261.843 parametros en estos pesos. Emplea decodificacion especulativa mediante multi-token prediction (MTP) y soporta un modo de razonamiento configurable mediante el parametro reasoning_effort, con valores off, low, high y xhigh. Su ventana de contexto alcanza los 131.072 tokens en la configuracion de servicio recomendada.

Es relevante ahora porque combina un rendimiento declarado practicamente identico al de Qwen4-35B-A3B-FP8 (78,6 % frente a 78,4 % de precision) con una reduccion del 42 % en tokens de razonamiento y un 40 % menos de coste de API en agentes, lo que lo posiciona como alternativa eficiente para pipelines de agentes de codigo en produccion. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), etiqueta qwen4_moe; multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (recuento real de safetensors); 35B segun nomenclatura del modelo |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens (max-model-len recomendado en vLLM) |
| Tipos de cuantizacion | FP8 con escalado por bloques (block-scaled); existe build GGUF separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con mezcla de expertos (MoE), identificada con la etiqueta qwen4_moe, lo que indica que deriva de la familia Qwen4. Con 35B de parametros totales y 3B activos por token, el coste computacional por token se mantiene bajo en comparacion con un modelo denso del mismo tamano. Incorpora capacidad multimodal image-text-to-text, por lo que procesa tanto texto como imagenes de entrada. Los pesos FP8 usan escalado por bloques (block-scaled), tecnica que reduce el error de cuantizacion frente al escalado por tensor.

El modelo integra multi-token prediction (MTP), empleado como mecanismo de decodificacion especulativa: en la configuracion de vLLM se activa con num_speculative_tokens igual a 3, lo que segun el autor eleva el throughput de decodificacion por lotes a 3.202 tok/s en una H200 (batch 16), un 1,41x respecto a MTP desactivado. Dispone de un modo de razonamiento configurable (reasoning_effort con valores off, low, high y xhigh) y de parsers dedicados en vLLM para razonamiento y tool calling (reasoning-parser y tool-call-parser qwen4). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo configurable (off, low, high, xhigh) y etiquetas think para el contenido de razonamiento.
- Razonamiento eficiente: reduce un 42 % los tokens de pensamiento medianos frente a Qwen4-35B-A3B-FP8 segun el autor.
- Programacion y agentes de codigo: etiquetado explicitamente como coding-agents, con soporte para flujos multi-paso.
- Tool calling / function calling nativo, con parser qwen4 en vLLM y auto tool choice.
- Capacidad multimodal image-text-to-text (entrada de imagenes y texto).
- Decodificacion especulativa MTP para acelerar la inferencia.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Compatible con endpoints (etiqueta endpoints_compatible) y despliegue en vLLM y SGLang.

## Casos de uso

- Agentes de programacion en produccion: el modelo esta optimizado para coding agents y declara un 1,40x mas de velocidad y un 39 % menos de coste de API en agentes; se integraria en pipelines de CI/CD o asistentes de codigo que requieren multiples llamadas a herramientas.
- Razonamiento con coste controlado: gracias a reasoning_effort configurable, se puede usar high o xhigh en tareas complejas y low u off en consultas simples, reduciendo el consumo de tokens de pensamiento.
- Atencion al cliente automatizada: con 131.072 tokens de contexto puede gestionar conversaciones multi-turno largas e incorporar capturas o imagenes del usuario gracias a su entrada multimodal.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios combinados con texto en un mismo prompt.
- Servicio de alto throughput en una sola GPU: con 55 GB en disco y KV cache FP8 cabe en una GPU de 80 GB o superior, lo que permite desplegar un endpoint con decodificacion especulativa MTP (3.202 tok/s en H200, batch 16).
- Automatizacion de tareas con tool calling: integrable en orquestadores de agentes que necesitan llamar a APIs externas, bases de datos o funciones, con parser qwen4 para tool calls.
- Evaluacion e investigacion en razonamiento eficiente: util para estudiar el equilibrio entre precision y tokens de pensamiento, dado su rendimiento cercano a Qwen4 con menos tokens.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes:

| Metrica | Kvark-Sparkle-2.1-35B-A3B-FP8 | Qwen4-35B-A3B-FP8 |
|---|---|---|
| Precision (accuracy) | 78,6 % | 78,4 % |
| Tokens de pensamiento medianos | 42 % menos | referencia |
| Velocidad en agentes de codigo | 1,40x | referencia |
| Coste de API en agentes | 39 % menor | referencia |

| Metrica de inferencia | Valor |
|---|---|
| Throughput decodificacion por lotes (1x H200, batch 16, MTP=3) | 3.202 tok/s |
| Mejora frente a MTP=0 | 1,41x |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan aproximadamente 55 GB en disco; con KV cache en FP8 y contexto de 131.072 tokens se recomienda una GPU de 80 GB o superior.
- GPU recomendadas: H200 (medicion oficial de 3.202 tok/s con batch 16 y MTP=3); cualquier GPU con 80 GB o mas (A100 80GB, H100, H200) para el contexto maximo.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en FP8; para esos entornos existe el build GGUF cuantizado del mismo modelo.
- Opciones de despliegue: vLLM (recomendado, con reasoning-parser qwen4, tool-call-parser qwen4 y speculative-config MTP con 3 tokens) y SGLang; tambien transformers.
- Latencia y throughput: 3.202 tok/s en decodificacion por lotes (batch 16, H200, MTP=3), un 1,41x sobre MTP desactivado.
- Parametros de muestreo recomendados: temperatura 1.0, top_p 0.95 y top_k 20 para tareas generales; temperatura 0.6 con reasoning_effort high en agentes de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.1-35B-A3B-FP8 | 35B totales / 3B activos (56,8B en safetensors) | 131.072 | 78,6 % | Apache 2.0 | Hugging Face (FP8 y GGUF) |
| Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | no disponible | 78,4 % | no disponible | Hugging Face |
| Kvark-Sparkle-2.1-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Idiomas: la model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad ni de tasas de alucinacion.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Contexto: aunque se sirve con 131.072 tokens, no se detalla el contexto nativo de entrenamiento ni su degradacion en longitudes extremas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 del que deriva.
- Despliegue: requiere GPU de 80 GB o superior en FP8; para entornos con menos VRAM hay que recurrir al build GGUF.
- Modelo reciente y con pocas senales de adopcion (0 descargas, 1 like en el momento de la consulta); los benchmarks son los declarados por el autor y no estan verificados de forma independiente.
- El recuento real de parametros (56,8B) difiere de la nomenclatura 35B, algo a tener en cuenta al planificar memoria.

## Enlaces

- Modelo FP8 en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-FP8
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Build GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF

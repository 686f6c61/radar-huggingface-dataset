# mradermacher/ThinkingCap-Qwen4-35B-A3B-i1-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base ThinkingCap-Qwen4-35B-A3B, publicado por bottlecapai. No se trata de un modelo entrenado desde cero por mradermacher, sino de una redistribucion optimizada para inferencia local mediante llama.cpp y derivados, usando cuantizacion con imatrix (matriz de importancia) para preservar mejor la calidad en tasas de compresion agresivas.

El modelo base pertenece a la familia Qwen4 y emplea una arquitectura de mezcla de expertos (MoE) con 35B parametros nominales y aproximadamente 3B activos por token, segun indica el nombre. El repositorio declara 56.376.690.560 parametros totales en safetensors, un dato que no coincide con la denominacion comercial de 35B, por lo que conviene tratar esa cifra con cautela y verificar el config del modelo base antes de dimensionar el despliegue.

La relevancia de esta ficha es doble: por un lado, ofrece una via practica para ejecutar un modelo MoE de gran tamano en hardware de consumo o servidores modestos gracias a la cuantizacion; por otro, la escasez de metadatos publicos (licencia, idiomas, benchmarks, pipeline) obliga a validar el modelo en el caso de uso concreto antes de llevarlo a produccion. El repo ocupa 89,3 GB y contiene 24 variantes de cuantizacion, desde IQ1_S hasta Q6_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la denominacion del modelo base; detalles no disponibles |
| Parametros totales | 56.376.690.560 (safetensors declarados); el nombre comercial indica 35B |
| Parametros activos | aproximadamente 3B por token (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de lo que sugiere el nombre: una variante Qwen4 con arquitectura MoE de 35B parametros totales y unos 3B activos. Los metadatos del repositorio de cuantizacion no incluyen config.json, numero de capas, dimension de atencion ni tipo de atencion (completa, lineal o hibrida), por lo que estos datos deben consultarse en el repositorio original de bottlecapai.

Respecto al entrenamiento, no se han publicado en la informacion proporcionada datos sobre volumen de tokens, composicion del dataset, fases de RLHF o DPO, ni innovaciones tecnicas especificas. Lo unico verificable es el proceso de cuantizacion: mradermacher ha generado cuantizaciones ponderadas con imatrix (etiqueta "imatrix" y "weighted/imatrix quants"), una tecnica que estima la importancia de cada tensor a partir de un corpus de calibracion para minimizar la perdida de calidad en bits bajos. El campo quantize_version: 2 indica el uso de la version 2 del pipeline de cuantizacion de llama.cpp.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio sugiere un ajuste orientado a dialogo multi-turno, aunque no se detalla el formato de prompt ni las plantillas de chat.
- Razonamiento: el nombre "ThinkingCap" apunta a un modelo con modo de razonamiento extendido (etiquetas think), pero no se confirma en la informacion disponible.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que el formato GGUF es compatible con la infraestructura de Inference Endpoints de Hugging Face.
- Ejecucion local: al estar en GGUF, soporta inferencia en CPU y GPU mediante llama.cpp, Ollama, LM Studio y bindings similares.
- Tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Despliegue en estaciones de trabajo sin GPU de datacenter: con cuantizaciones Q4_K_M o IQ4_XS, el modelo puede ejecutarse en una sola GPU de consumo de 24 GB o en configuraciones CPU+GPU, lo que permite probar un MoE de gran tamano sin infraestructura dedicada.
- Prototipado de asistentes conversacionales: la orientacion conversacional del modelo base y su formato GGUF facilitan montar un chatbot local con Ollama o llama.cpp para validar flujos de dialogo antes de invertir en servedores.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes, lo que permite medir la degradacion de calidad entre IQ1_S y Q6_K sobre el mismo conjunto de prompts y elegir el punto optimo entre VRAM y fidelidad.
- Inferencia en entornos con restricciones de red o privacidad: al ejecutarse localmente, los datos no salen de la maquina, lo que encaja en escenarios con requisitos de confidencialidad.
- Investigacion sobre modelos MoE: util para estudiar el comportamiento de un modelo con aproximadamente 3B parametros activos y comparar su latencia y calidad frente a modelos densos del mismo orden.
- Servicio de generacion de texto en CPU: las variantes Q2_K e IQ2 permiten desplegar el modelo en servidores sin GPU, con throughput limitado pero suficiente para tareas por lotes no interactivas.
- Base para fine-tuning o destilacion: aunque el GGUF no es el formato ideal para reentrenar, sirve como referencia de calidad para comparar adaptaciones posteriores sobre el modelo original en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Una Q4_K_M de un modelo de ~35B suele situarse en el entorno de 20-22 GB, mientras que Q6_K se aproxima a 28-30 GB y las variantes IQ1/IQ2 pueden bajar de 12 GB. Estas cifras son estimaciones por tamano y deben confirmarse con el tamano real de cada archivo del repo (89,3 GB en total para las 24 variantes).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M e inferiores; A100 40/80 GB o H100 para Q5_K_M, Q6_K y despliegues con contexto largo; RTX 3090 y 4080 como alternativas de 24 GB y 16 GB respectivamente.
- Cabe en GPU de consumo: si, en las cuantizaciones Q4 e inferiores con 24 GB; en 16 GB solo las variantes IQ2/IQ3 con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este caso, por lo que requeririan el modelo en safetensors.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, la latencia por token deberia ser inferior a la de un denso de 35B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B (este) | 35B nominales / 56,4B declarados | ~3B | no disponible | no disponible | GGUF |
| Qwen2.5-32B-Instruct | 32B | 32B (denso) | 128K (segun model card publica) | Apache 2.0 (segun model card publica) | safetensors, GGUF |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K (segun model card publica) | Apache 2.0 (segun model card publica) | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7B | 2,4B | 32K (segun model card publica) | licencia propia (segun model card publica) | safetensors |

La comparativa es orientativa: los datos de los modelos alternativos provienen de sus model cards publicas y no de una evaluacion conjunta. Para este modelo no hay benchmarks ni licencia confirmados, lo que impide una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base en bottlecapai/ThinkingCap-Qwen4-35B-A3B antes de cualquier despliegue productivo.
- Discrepancia de parametros: el nombre indica 35B pero los safetensors declaran 56,4B; hay que verificar el config real para dimensionar VRAM y costes.
- Sin benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, por lo que la calidad real del modelo es desconocida.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluacion publicada no se puede acotar su magnitud.
- Perdida por cuantizacion: las variantes IQ1 e IQ2 pueden degradar notablemente el razonamiento y la coherencia; para tareas sensibles se recomienda Q4_K_M o superior.
- Idiomas no declarados: no se confirma el soporte de castellano ni de otros idiomas distintos del ingles.
- Contexto desconocido: sin longitud de contexto publicada, no se deben asumir ventanas largas en produccion.
- Repositorio de cuantizacion, no modelo original: los problemas de calidad deben reportarse contra el modelo base; mradermacher solo redistribuye.
- Sin pipeline declarado: la ausencia de pipeline en Hugging Face puede afectar a la integracion automatica con Inference Endpoints.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ThinkingCap-Qwen4-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
- llama.cpp (motor de inferencia GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (despliegue local): https://ollama.com

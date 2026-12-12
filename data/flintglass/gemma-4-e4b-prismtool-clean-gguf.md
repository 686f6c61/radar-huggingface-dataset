# flintglass/Gemma-4-E4B-PrismTool-Clean-GGUF

## Resumen

Flintglass Gemma-4-E4B-PrismTool-Clean es un ajuste fino del modelo Gemma-4-E4B-IT de Google, desarrollado por Flintglass Labs y orientado especificamente a function calling, tool use y abstencion controlada en entornos de agentes. El modelo parte de una base de aproximadamente 7.460 millones de parametros totales y se distribuye en este repositorio exclusivamente en formato GGUF, con tres niveles de cuantizacion verificados para `llama.cpp`: Q4_K_M, Q5_K_M y Q8_0.

El objetivo del ajuste es mejorar la fiabilidad estructural de las llamadas a herramientas: que el modelo emita JSON valido, invoque la funcion correcta con los argumentos correctos y, cuando la peticion no sea resoluble con las herramientas disponibles, se abstenga de forma explicita en lugar de alucinar una llamada. Segun la model card, el entrenamiento se realizo estrictamente sobre el corpus propio `flintglass/PrismTool-Clean-Corpus`, con licencia Apache-2.0 y sin datos de Salesforce xLAM.

La relevancia del modelo reside en su perfil de licencia permisiva (Apache-2.0) combinado con un tamano contenido que permite despliegue en hardware modesto, y con unas cifras declaradas de exactitud en tool calling y abstencion muy altas sobre el conjunto de test sintetico del autor. No obstante, esas metricas proceden de una evaluacion interna del propio autor sobre dominios sinteticos, por lo que deben tomarse como indicativas y no como validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma-4-E4B-IT; detalles de atencion no disponibles) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos BF16 completos en el repositorio base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint `google/gemma-4-e4b-it`, por lo que hereda la arquitectura transformer de la familia Gemma 4 en su variante E4B, con 7.463.013.674 parametros totales segun los safetensors del modelo base. La model card no detalla la configuracion interna de capas, cabezas de atencion ni mecanismos especificos (atencion lineal, decodificacion especulativa u otros), por lo que esos extremos quedan como no disponibles.

El entrenamiento se realizo sobre el corpus `flintglass/PrismTool-Clean-Corpus`, descrito por el autor como 100% Apache-2.0 y sin datos de Salesforce xLAM. El checkpoint seleccionado corresponde a la epoca 1, elegida estrictamente sobre el conjunto de validacion (n = 500, exactitud de validacion del 100,00%). La evaluacion del modelo fusionado en BF16 se hizo una unica vez sobre test (n = 500) con decodificacion greedy identica (`temperature=0.0`, `max_tokens=512`, `enable_thinking=False`). No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantillas de chat.
- Function calling y tool use: emision de llamadas a herramientas en JSON estructurado.
- Abstencion explicita: el modelo esta entrenado para no inventar llamadas cuando la peticion no encaja con las herramientas disponibles.
- Salida JSON valida como formato prioritario en escenarios de herramientas.
- Uso en pipelines de agentes y razonamiento multi-paso basado en herramientas.
- Modo de pensamiento desactivable mediante el parametro `enable_thinking`; la model card menciona etiquetas think, aunque la evaluacion se realizo con ese modo desactivado.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del repositorio.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de back-office: el modelo recibe un catalogo de funciones (consultas a bases de datos, creacion de tickets, envio de correos) y devuelve la llamada estructurada en JSON, con abjuracion cuando la peticion cae fuera del catalogo. Su entrenamiento especifico en abstencion reduce el riesgo de ejecutar acciones no solicitadas.
- Integracion en pipelines de CI/CD y orquestadores: al emitir JSON valido de forma consistente (99,80% declarado en test), encaja como nodo de decision en flujos donde un parseo fallido rompe la cadena. Se puede servir con `llama.cpp` o `llama-server` con salida compatible con endpoints.
- Enrutamiento de intenciones en atencion al cliente: clasificar la consulta del usuario y mapearla a la herramienta adecuada (consulta de pedido, cambio de direccion, escalado a humano), con abjuracion cuando la intencion no esta cubierta.
- Despliegue en edge o hardware de gama consumer: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en equipos con GPU modesta o incluso en CPU, lo que habilita asistentes de herramientas locales sin dependencia de API externa.
- Extraccion de parametros estructurados: convertir texto libre en argumentos tipados para APIs internas (fechas, identificadores, importes), aprovechando la tasa declarada de JSON valido.
- Evaluacion y prototipado de sistemas de agentes: al ser Apache-2.0 y de tamano contenido, sirve como modelo de referencia para comparar estrategias de prompting de herramientas y de politicas de abstencion antes de escalar a modelos mayores.
- Filtrado y validacion de llamadas en produccion: usar el modelo como segundo verificador que decide si una llamada propuesta por otro sistema es plausible o debe rechazarse.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre test sintetico (n = 500, 4 dominios disjuntos, decodificacion greedy identica, `max_tokens=512`, `enable_thinking=False`). Las cifras del modelo ajustado se midieron sobre el BF16 fusionado antes de la cuantizacion.

| Modelo | Overall exact | Tool call exact | Abstention exact | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| google/gemma-4-e4b-it (base) | 79,80% | 84,01% | 72,38% | 85,00% | 89,0 |
| Flintglass Gemma-4-E4B-PrismTool-Clean | 99,20% | 99,06% | 99,45% | 99,80% | 75,1 |
| Delta vs base | +19,40 pts | +15,05 pts | +27,07 pts | +14,80 pts | -13,9 (-15,6%) |

Baselines de referencia sin ajustar, medidos por el autor via OpenRouter API (n = 500):

| Modelo | Overall exact | Tool call exact | Abstention exact | JSON valido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (referencia) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (referencia) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B (referencia) | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 (referencia) | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B (referencia) | 93,60% | 94,04% | 92,82% | 96,40% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (7,46 mil millones de parametros), Q8_0 ronda los 8 GB de pesos, Q5_K_M en torno a 5,5 GB y Q4_K_M aproximadamente 4,5 GB, a los que hay que sumar la cache KV segun contexto.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o RTX 4080 (16 GB) cubren cualquier cuantizacion publicada con holgura; A100 y H100 son sobredimensionadas para este modelo salvo despliegue agregado.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para Q4_K_M y Q5_K_M; Q8_0 requiere alrededor de 10-12 GB contando overhead.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), `llama-server` con endpoints compatibles, Ollama y otros runners compatibles con GGUF. vLLM y TGI no son la via natural para estos pesos GGUF.
- Latencia y throughput: no disponibles. La model card solo indica que Q4_K_M paso una prueba de humo en `llama-cli`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Flintglass Gemma-4-E4B-PrismTool-Clean | 7,46 B | no disponible | Function calling y abstencion | Apache-2.0 | GGUF |
| google/gemma-4-e4b-it (base) | 7,46 B | no disponible | Generacion general | Licencia Gemma (segun modelo base) | safetensors |
| Qwen3.6-35B-A3B | 35 B (MoE) | no disponible | Generacion y agentes | no disponible en la informacion | no disponible |
| GPT-OSS-120B | 120 B | no disponible | Generacion y agentes | no disponible en la informacion | no disponible |

En la comparativa declarada por el autor, el modelo ajustado supera a su base en todas las metricas de tool calling y abstencion, y se situa en el rango de modelos mucho mayores en el conjunto sintetico evaluado. Esa comparacion no constituye una validacion independiente y no cubre tareas generales fuera del dominio de herramientas.

## Limitaciones y advertencias

- Las metricas de rendimiento proceden de un test sintetico interno del autor (n = 500) sobre dominios disenados por el propio autor; no hay evaluacion independiente ni benchmarks estandar publicados.
- El modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta validado y previsiblemente degrada la calidad de las llamadas y la abjuracion.
- Al estar especializado en tool calling, su rendimiento en generacion abierta, redaccion o conocimiento general puede ser inferior al del modelo base; el ajuste puede haber estrechado su distribucion de salidas.
- Riesgo de alucinacion persistente fuera del dominio de herramientas: la abjuracion entrenada cubre el escenario de funciones no disponibles, no la veracidad factual de los argumentos generados.
- Riesgo de sobreajuste al formato del corpus de entrenamiento: plantillas de herramientas muy distintas a las vistas en entrenamiento pueden degradar la tasa de JSON valido.
- La licencia Apache-2.0 del ajuste es permisiva para uso comercial, pero conviene verificar la licencia del modelo base Gemma-4-E4B-IT de Google, ya que las condiciones de la familia Gemma pueden imponer restricciones adicionales sobre los derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni auditoria por parte de la comunidad.
- No se documentan sesgos conocidos, longitud de contexto ni regimen de entrenamiento (RLHF/DPO) en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismTool-Clean-GGUF
- Modelo base del ajuste (BF16): https://huggingface.co/flintglass/Gemma-4-E4B-PrismTool-Clean
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Modelo original de Google: https://huggingface.co/google/gemma-4-e4b-it
- `llama.cpp`: https://github.com/ggml-org/llama.cpp

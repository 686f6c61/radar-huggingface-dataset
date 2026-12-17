# mradermacher/Qwen4-35B-A3B-Korean-i1-GGUF

## Resumen

Qwen4-35B-A3B-Korean-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo ZETIC-ai/Qwen4-35B-A3B-Korean, una variante afinada al coreano del modelo Qwen4-35B-A3B. El nombre indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque los metadatos del Hub reflejan 56.376.690.560 parametros en los pesos completos, cifra que no coincide con la nomenclatura del nombre.

El repositorio se distribuye exclusivamente en formato GGUF con cuantizaciones de tipo imatrix, pensadas para ejecucion local en CPU, GPU consumer y entornos con memoria limitada mediante llama.cpp, Ollama o servidores compatibles con la API de OpenAI. El tamaño del repositorio es de 54,1 GB, coherente con la suma de multiples variantes de cuantizacion.

La relevancia actual de este repositorio es practica: permite desplegar un modelo conversacional en coreano de gran tamano en hardware asequible sin depender de infraestructura de servidor. No obstante, la informacion publica disponible es muy escasa: no consta licencia, no consta model card descriptiva y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre "35B-A3B"); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; el nombre indica 35B (discrepancia no aclarada) |
| Parametros activos | aproximadamente 3B segun el nombre; no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (lista extraida de los tags de la model card) |
| Idiomas soportados | no disponible; el sufijo "Korean" sugiere especializacion en coreano |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix/weighted) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Por el nombre del modelo y por el prefijo del repositorio origen (ZETIC-ai/Qwen4-35B-A3B-Korean) se deduce que se trata de una arquitectura transformer de mezcla de expertos con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, ajustada al coreano. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas.

La unica informacion tecnica explicita procede de los comentarios de la model card: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y `tags: nicoboss`. Esto indica que las cuantizaciones se generaron con la version 2 del pipeline de cuantizacion a partir de pesos en formato Hugging Face, aplicando cuantizacion ponderada con imatrix ("weighted/imatrix quants"). No se indica que se haya omitido el proyector multimodal (`skip_mmproj` vacio).

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repositorio.
- Compatibilidad con endpoints de tipo OpenAI, segun el tag `endpoints_compatible`.
- Especializacion probable en coreano por el sufijo del nombre; no se detallan capacidades multilingues adicionales.
- No hay informacion sobre soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso, modo de pensamiento (etiquetas think), vision, audio ni matematicas avanzadas.
- No se documentan capacidades de generacion de codigo.

## Casos de uso

- Asistente conversacional en coreano en local: el modelo puede desplegarse con llama.cpp u Ollama para mantener conversaciones en coreano sin enviar datos a servicios externos, usando cuantizaciones Q4_K_M o Q5_K_M segun la memoria disponible.
- Prototipado de aplicaciones con API compatible con OpenAI: el tag `endpoints_compatible` permite conectarlo a clientes que esperan el esquema de la API de OpenAI, facilitando la integracion en aplicaciones existentes sin reescribir el cliente.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de veinte variantes GGUF, lo que permite medir el compromiso entre calidad y memoria en un mismo modelo con Q2_K, IQ3_M, Q4_K_M, Q5_K_M y Q6_K.
- Despliegue en hardware consumer: las cuantizaciones de baja precision (Q2_K, IQ2, IQ3) permiten ejecutar el modelo en equipos con 16-24 GB de VRAM o en CPU con memoria RAM suficiente, aunque con perdida de calidad.
- Procesamiento de textos en coreano en entornos aislados: util para tareas de resumen, reescritura o clasificacion en organizaciones que requieren ejecucion on-premise por requisitos de confidencialidad.
- Banco de pruebas para investigacion en cuantizacion: el conjunto de variantes imatrix sirve para estudiar el efecto de la cuantizacion ponderada en modelos MoE de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el repositorio completo ocupa 54,1 GB; una cuantizacion Q4_K_M de un modelo de 35B suele situarse en torno a 20-22 GB y una Q6_K en torno a 28-30 GB, pero estas cifras son estimaciones basadas en el tamano nominal y no en datos publicados del repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, las cuantizaciones bajas podrian caber en RTX 4090 (24 GB) y las altas requeririan A100 40/80 GB o H100.
- GPU consumer: no confirmado; las variantes Q2_K, IQ2 e IQ3 serian las candidatas para GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con la API de OpenAI, segun los tags del repositorio. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base, por lo que no es posible establecer una comparativa rigurosa con alternativas. Como referencia estructural, los modelos MoE de la familia Qwen con nomenclatura A3B (aproximadamente 3B activos) y los modelos de 30-35B totales en GGUF son las categorias comparables, pero no se aportan cifras verificables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-i1-GGUF | 56,4B segun metadatos (35B-A3B nominal) | no disponible | no disponible | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el repositorio origen ZETIC-ai/Qwen4-35B-A3B-Korean antes de cualquier despliegue en produccion.
- Discrepancia entre el nombre (35B) y los metadatos del Hub (56,4B parametros): conviene verificar el tamano real antes de planificar memoria.
- No hay model card descriptiva: se desconocen sesgos, datos de entrenamiento, idiomas soportados y comportamiento en tareas fuera del coreano.
- Riesgo de alucinacion no evaluado: no existen benchmarks publicados en la informacion disponible.
- Las cuantizaciones de muy baja precision (Q2_K, IQ1, IQ2) pueden degradar notablemente la calidad, especialmente en modelos MoE.
- El repositorio no registra descargas ni likes, lo que impide valorar su adopcion o validacion por la comunidad.
- La fecha de creacion indicada (2026-12-17) es posterior a la fecha habitual de consulta; debe tratarse con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Korean-i1-GGUF
- Modelo origen: https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean

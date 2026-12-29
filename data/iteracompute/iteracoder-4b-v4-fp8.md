# IteraCompute/IteraCoder-4B-v4-FP8

## Resumen

IteraCoder-4B-v4-FP8 es la version cuantizada en FP8 con bloques de 128x128 del modelo IteraCoder-4B-v4, desarrollada por IteraCompute sobre la base de Qwen/Qwen3.5-4B. Se trata de un modelo de 4,66 mil millones de parametros orientado a generacion de codigo, uso de herramientas (tool use) y conversacion multimodal imagen-texto, distribuido en formato safetensors con licencia Apache 2.0.

El modelo resuelve el problema de desplegar un asistente de codigo y agentes en infraestructura con VRAM limitada: la cuantizacion FP8 reduce el peso a 5,36 GiB, un 38,2 % menos que BF16, manteniendo una calidad medida de 31,55 dB de SQNR y un 63,89 % de Pass@1 segun la model card. Es relevante ahora porque permite ejecutar un modelo con capacidad de razonamiento, vision y tool calling en GPUs de gama media y en pilas de inferencia como vLLM o SGLang.

La publicacion tiene un alcance reducido (53 descargas y 0 likes en el momento de la consulta) y pertenece a una familia mas amplia de releases de IteraCompute que cubre desde 0,8B hasta un MoE de 35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto), tipo Qwen3.5; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 blockwise 128x128 (release FP8); el modelo base esta disponible en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,8 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer multimodal de la familia Qwen3.5, con un total de 4,66 mil millones de parametros y pipeline declarado como image-text-to-text, lo que implica soporte de entrada de imagenes junto a texto. El modelo base es IteraCompute/IteraCoder-4B-v4, a su vez derivado de Qwen/Qwen3.5-4B, y esta version FP8 aplica una cuantizacion por bloques de 128x128 sobre ese modelo base.

Segun la documentacion del ecosistema de IteraCompute, la familia IteraCoder se entrena con un pipeline de tres fases: SFT, seguido de ORPO y de KL-RLVR (refuerzo con verificacion y regularizacion KL). El modelo base incluye capacidades de vision y de prediccion multi-token (MTP) citadas para otras variantes de la familia. No se dispone de datos concretos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la distribucion de datos para esta variante FP8.

## Capacidades

- Generacion de codigo y tareas de programacion en general, con un Pass@1 declarado del 63,89 % en la evaluacion de la model card.
- Razonamiento y modo "thinking": la evaluacion oficial se ejecuta con thinking activado por defecto, mediante las etiquetas think.
- Tool calling y function calling, con soporte declarado para uso de herramientas en tareas de agente.
- Capacidades multimodales imagen-texto: el pipeline declarado es image-text-to-text, por lo que puede procesar imagenes junto a texto.
- Conversacion multi-turno.
- Capacidades de agente y razonamiento en varios pasos, orientadas a flujos de codigo y herramientas.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado y generacion de codigo en IDE: el modelo, con 4,66B de parametros y cuantizacion FP8 de 5,36 GiB, puede servirse en una GPU de gama media o en local, lo que lo hace adecuado para asistentes de copiloto con baja latencia y datos que no salen del entorno.
- Agentes de codigo con tool calling: la combinacion de soporte de function calling y reasoning en varios pasos permite construir agentes que consultan APIs, ejecutan comandos y verifican resultados en pipelines de desarrollo.
- Revision de codigo y analisis de imagenes tecnicas: al aceptar entrada imagen-texto, puede revisar capturas de pantalla de errores, diagramas o interfaces junto con el codigo asociado.
- Integracion en pipelines de CI/CD: su licencia Apache 2.0 y su formato safetensors compatible con transformers y vLLM permiten desplegarlo en entornos de integracion para tareas de revision automatica, generacion de pruebas o analisis de logs.
- Atencion al cliente tecnica y soporte a desarrolladores: la naturaleza conversacional y el soporte de tool calling permiten chatbots que consulten documentacion o tickets mediante herramientas externas.
- Despliegue en el borde o en equipos sin GPU de alta gama: la reduccion de tamano del 38,2 % frente a BF16 facilita ejecutar el modelo en estaciones de trabajo y en servidores con GPU de 8-16 GB de VRAM, aunque el contexto maximo no esta documentado.
- Prototipado de aplicaciones multimodales: por su pipeline image-text-to-text y su tamano moderado, sirve para pruebas rapidas de flujos que combinan imagenes y texto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card declara los siguientes datos propios de la cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano del modelo | 5,36 GiB |
| Reduccion frente a BF16 | -38,2 % |
| SQNR | 31,55 dB |
| Pass@1 | 63,89 % |

La model card menciona ademas una evaluacion oficial con decodificacion greedy determinista (do_sample=False, max_new_tokens=4096, vllm_half sobre Tesla T4, thinking activado por defecto) sobre benchmarks de terceros, con los JSON de resultados archivados en official_benchmark_comparison.json. Los valores detallados de esos benchmarks no aparecen en la informacion proporcionada, por lo que no se incluyen comparativas numericas (MMLU, HumanEval, GSM8K) en esta ficha.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 5,36 GiB de pesos en FP8, por lo que se recomienda un margen de 7-9 GB de VRAM segun la longitud de contexto y el tamaño de lote.
- GPUs recomendadas: Tesla T4 (usada en la evaluacion oficial), GPUs Ampere y Ada con soporte de FP8 o bfloat16, como A100, H100 o RTX 4090.
- GPU de consumo: cabe en GPUs de 8 GB o superiores (RTX 3070/4060 Ti de 16 GB, RTX 4080, RTX 4090) con vLLM y gpu-memory-utilization en 0.90; el repositorio ocupa 5,8 GB en disco.
- Opciones de despliegue: vLLM (comando documentado: vllm serve IteraCompute/IteraCoder-4B-v4-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90), SGLang segun las etiquetas del autor, y transformers con safetensors. No consta una version GGUF especifica de esta variante FP8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-v4-FP8 | 4,66B | No disponible | Pass@1 63,89 %, SQNR 31,55 dB | Apache 2.0 | Hugging Face (53 descargas) |
| IteraCoder-4B-v4 (BF16) | 4,66B | No disponible | Base de la version FP8 | Apache 2.0 | Hugging Face |
| IteraCoder-2B-v3 | ~2B | No disponible | 86,1 % de cierre, 1,33x mas rapido | No disponible en la informacion | GGUF, 1,23 GiB |
| IteraCoder-9B-v3 | ~9B | No disponible | 100 % de tool-use en presupuesto ajustado, 1,26x mas rapido | No disponible en la informacion | GGUF, 5,43 GiB |

El modelo base Qwen/Qwen3.5-4B aparece citado como origen, pero no se han proporcionado sus especificaciones de contexto ni sus resultados de benchmarks en esta informacion.

## Limitaciones y advertencias

- El modelo tiene un tamaño de 4,66B y una tasa de Pass@1 del 63,89 %, insuficiente para tareas complejas de codigo en produccion sin validacion humana o ejecucion de pruebas.
- No se han publicado datos sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- No se han proporcionado datos sobre idiomas soportados, por lo que el soporte multilingue fuera del ingles no esta garantizado.
- La cuantizacion FP8 introduce una perdida medida de 31,55 dB de SQNR; puede afectar a tareas sensibles a la precision numerica.
- El modo "thinking" activado por defecto incrementa el numero de tokens generados y la latencia si no se controla el presupuesto de razonamiento.
- No consta soporte de GGUF para esta variante FP8, lo que limita su uso en Ollama o llama.cpp sin convertir o buscar variantes alternativas de la familia.
- El volumen de adopcion es muy bajo (53 descargas, 0 likes) y la fecha de creacion es reciente (26 de diciembre de 2026), por lo que la validacion comunitaria de la cuantizacion es escasa.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base Qwen/Qwen3.5-4B.

## Enlaces

- [Hugging Face: IteraCompute/IteraCoder-4B-v4-FP8](https://huggingface.co/IteraCompute/IteraCoder-4B-v4-FP8)
- [Modelo base: IteraCompute/IteraCoder-4B-v4](https://huggingface.co/IteraCompute/IteraCoder-4B-v4)
- [Modelo origen: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [IteraCompute Platform](https://iteracompute.com/)
- [Catalogo de modelos de IteraCompute](https://iteracompute.com/models/)
- [Documentacion de la API](https://iteracompute.com/docs.html)
- [IteraBot](https://iteracompute.com/harness/)
- [Repo: qwen4-35b-a3b-quant](https://github.com/IteraCompute/qwen4-35b-a3b-quant)
- [Repo: iteracoder-4b-adaptive](https://github.com/IteraCompute/iteracoder-4b-adaptive)
- [Repo: agent-skills-mcp](https://github.com/IteraCompute/agent-skills-mcp)
- [Coleccion IteraCoder Adaptive Family](https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb)

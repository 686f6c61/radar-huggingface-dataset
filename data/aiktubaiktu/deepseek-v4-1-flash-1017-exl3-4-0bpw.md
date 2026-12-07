# aiktubaiktu/DeepSeek-V4.1-Flash-1017-EXL3-4.0bpw

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-4.0bpw es una cuantizacion EXL3 de 4.0 bits por peso del modelo DeepSeek-V4.1-Flash-1017, desarrollado por DeepSeek. La cuantizacion la realiza BertholomusAI y este repositorio es un fork/mirror exacto (verificado por sha256) subido por el usuario aiktubaiktu para poder reconstruir un despliegue TensorFold TP4 en caso de que el original desaparezca. El modelo base es un transformer multimodal (pipeline image-text-to-text) con 144.126.313.810 parametros totales y capacidad de contexto de hasta 1M tokens, segun los datos de servicio del autor.

El interes de esta ficha reside en que es una version empaquetada para inferencia en hardware modesto de clase workstation (GB10 / DGX Spark) mediante tensor parallel 4 sobre RDMA, con velocidades de decodificacion de entre 79 y 187 tokens por segundo segun el tipo de contenido y el numero de streams. La cuantizacion reduce el peso de los pesos a unos 275 GB (4,02 bpw efectivos sobre los pesos cuantizados), lo que permite servir un modelo de 144B parametros en cuatro nodos de 128 GB de memoria unificada.

El modelo esta publicado bajo licencia MIT, lo que facilita su uso comercial, y conserva en 16 bits las partes sensibles (embeddings, torre de vision y tablas Engram) mientras cuantiza a 6 bpw la atencion, expertos compartidos, compresor de KV e indexer. Es una opcion relevante para quienes quieren evaluar un modelo de gran tamano con contexto de 1M tokens en infraestructura de gama alta pero no de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 144.126.313.810 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (segun pruebas de needles del autor) |
| Tipos de cuantizacion | EXL3 4.0 bpw (expertos enrutados, capas MTP/DSpark drafter); EXL3 6 bpw (atencion, expertos compartidos, compresor KV, indexer, cabeza de salida); 16 bits (embeddings, torre de vision, tablas Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1017 mas alla de que es un transformer multimodal con pipeline image-text-to-text y que incorpora componentes especificos: expertos enrutados y compartidos, un compresor de KV, un indexer, capas MTP/DSpark drafter (probablemente para decodificacion especulativa) y tablas Engram. La presencia de expertos enrutados y compartidos sugiere una arquitectura de mezcla de expertos (MoE), aunque no se especifica el numero de parametros activos ni el numero total de expertos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion se realizo con ExLlamaV3 1.6.0 (codebook mul1) y una calibracion de 128 filas por 2048 tokens. La innovacion tecnica destacable del empaquetado es el uso de TensorFold con tensor parallel 4 sobre RDMA para servir el modelo en cuatro nodos GB10, con pruebas de validacion que incluyen chat exacto 71/71, tool calls, comparacion drafted vs serial, rafagas de 16 peticiones, vision y needles de contexto 1M (3/3).

## Capacidades

- Generacion de texto y conversacion multi-turno (prueba de chat exacto 71/71 superada).
- Razonamiento y respuesta a preguntas con contexto largo (needles de 1M tokens, 3/3).
- Soporte de tool calling / function calling (validado en el despliegue del autor).
- Capacidades multimodales de imagen a texto (torre de vision conservada en 16 bits).
- Decodificacion especulativa mediante capas MTP/DSpark drafter (validado que drafted == serial).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana de contexto, lo que permite mantener historiales extensos de cliente sin truncar.
- Analisis de documentos largos con imagenes: al ser image-text-to-text, puede procesar informes, facturas o capturas junto con texto extenso en una sola pasada, adecuado para extraccion de datos estructurados.
- Generacion de codigo en produccion: el soporte validado de tool calling permite integrarlo en pipelines de CI/CD para tareas de refactorizacion, generacion de tests o revision automatica de parches.
- Agentes multi-paso: la combinacion de tool calling, contexto de 1M tokens y decodificacion especulativa lo hace apto para agentes que encadenan varias llamadas a herramientas manteniendo el estado en contexto.
- Despliegue en hardware de clase workstation: con cuatro nodos GB10 y TensorFold TP4 se obtienen 136 tok/s en decodificacion de codigo y 2.793 tok/s de prefill a 8K, lo que permite servir un modelo de 144B en infraestructura no de centro de datos.
- Procesamiento por lotes de rafagas: las pruebas de 16 peticiones simultaneas y 4 streams sostenidos (183 tok/s) indican viabilidad para cargas de trabajo con concurrencia moderada en entornos de investigacion.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de EXL3 4.0 bpw frente al modelo nativo en tareas de razonamiento, vision o contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica que la divergencia KL frente al modelo nativo 1017 aun no se ha medido. Los unicos datos de rendimiento son los de servicio:

| Metrica (HTTP, tok/s) | TP4, 4 x GB10 |
|---|---|
| Decodificacion, 1 stream: codigo / prosa / estructurado | 136 / 79 / 187 |
| 2 streams / 4 streams | 102 / 142 |
| 4 streams sostenidos | 183 |
| Prefill 8K / 128K | 2.793 / 2.679 |
| Decodificacion tras prompt de 128K | 140 |

## Requisitos de hardware

- VRAM/memoria estimada: unos 275 GB de pesos cuantizados, mas overhead de KV cache; el despliegue de referencia usa cuatro nodos GB10 (DGX Spark class) con 128 GB de memoria unificada cada uno.
- GPU recomendadas: el autor valida cuatro GB10 en tensor parallel 4 sobre RDMA; no se documentan pruebas en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en una unica GPU de consumo; requiere un minimo de cuatro nodos GB10 segun la configuracion validada.
- Opciones de despliegue: ExLlamaV3 (libreria exllamav3) y el motor TensorFold con TP4 sobre RDMA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 79 a 187 tok/s segun contenido y concurrencia; prefill de 2.679 a 2.793 tok/s; 140 tok/s de decodificacion tras un prompt de 128K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-EXL3-4.0bpw (este) | 144,1B | 1M | EXL3 4.0 bpw | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | nativa (sin cuantizar) | MIT | Hugging Face |
| bertholomus/DeepSeek-V4.1-Flash-1017-EXL3-4.0bpw (original) | 144,1B | 1M | EXL3 4.0 bpw | MIT | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La divergencia KL frente al modelo nativo no se ha medido; el impacto de la cuantizacion 4.0 bpw en calidad es desconocido.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K) que permitan comparar con el modelo base u otras alternativas.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento multilingue concreto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- El despliegue validado requiere cuatro nodos GB10 con RDMA; no hay pruebas en GPUs de centro de datos convencionales.
- Es un fork/mirror sin afiliacion ni respaldo de DeepSeek; la responsabilidad del mantenimiento recae en el autor del reupload.
- Aunque la licencia es MIT, conviene revisar la licencia del modelo base enlazada en la model card para confirmar terminos de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aiktubaiktu/DeepSeek-V4.1-Flash-1017-EXL3-4.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio original cuantizado: https://huggingface.co/bertholomus/DeepSeek-V4.1-Flash-1017-EXL3-4.0bpw
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/blob/main/LICENSE

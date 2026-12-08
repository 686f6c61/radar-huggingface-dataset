# geoffsym/ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt

## Resumen

ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt es un empaquetado en formato Basalt del modelo cuantizado ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF, que a su vez deriva del modelo original Qwen/Qwen3.8-Flash-Next. El autor del empaquetado es el usuario de Hugging Face geoffsym, mientras que el modelo base procede de Qwen y la cuantizacion GGUF IQ3_S del laboratorio ISTA-DASLab. El modelo es de tipo MoE (mixture of experts) con capacidades multimodales de imagen a texto, tal y como indica su pipeline image-text-to-text.

El problema que resuelve este artefacto es la portabilidad del modelo cuantizado a un motor de inferencia especifico, Basalt, que permite servir el modelo con contexto largo (hasta 262.144 tokens) en hardware consumer de gama alta. El pack incluye el proyector de vision, el tokenizador y la seccion del drafter MTP copiados desde jesdga/Qwen3.8-Flash-Next-Basalt, lo que habilita decodificacion especulativa y entrada visual dentro del mismo contenedor.

La relevancia de esta ficha es acotada: se trata de un artefacto de distribucion (un pack de 81,62 GiB) y no de un modelo nuevo. Requiere Basalt 0.6.0 o superior sobre NVIDIA Blackwell (sm_120), lo que restringe su uso a GPUs de esa generacion. La informacion publica sobre el modelo subyacente (parametros totales y activos, composicion del dataset, benchmarks academicos) no esta disponible en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con modulo de vision; transformer multimodal, segun tags del repo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuracion de ejemplo con `--max-context 262144`) |
| Tipos de cuantizacion | IQ3_S (GGUF de origen), KV cache en int8 en el ejemplo de serving |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (el modelo base Qwen/Qwen3.8-Flash-Next queda bajo Qwen Community License 1.0) |
| Formato de pesos | Basalt pack (`.basalt`), derivado de GGUF IQ3_S en dos shards |
| Tamano del repo | 87,6 GB (81,62 GiB; 87.643.882.716 bytes) |
| SHA-256 del pack | 50c01a3cf10e70e66ad61e8ef6347f87fa40c1948868b5ef3676e2bcc4716253 |
| Libreria / motor | Basalt 0.6.0+ (probado con 0.7.1.126.g8935b540a) |
| Hardware requerido | NVIDIA Blackwell (sm_120) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE y multimodal (image-text-to-text), con un proyector de vision y un drafter MTP (multi-token prediction) integrados en el pack. El proceso de construccion copia las secciones de vision, tokenizador y drafter desde jesdga/Qwen3.8-Flash-Next-Basalt mediante la opcion `--sections-from`, mientras que los pesos del lenguaje provienen de los dos shards GGUF IQ3_S de ISTA-DASLab. Esto implica que la cuantizacion a 3 bits (IQ3_S) se realizo aguas arriba y este repositorio solo la reempaqueta para el motor Basalt.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo original empleo RLHF, DPO u otras tecnicas de alineacion. La innovacion tecnica documentada en este artefacto es la integracion del drafter MTP para decodificacion especulativa (con una tasa de aceptacion del 77,6% medida en el benchmark del autor) y la posibilidad de repartir parte del prefill a CPU (`--prefill-cpu-share 0.55`), lo que permite ejecutar un modelo de este tamano en una GPU de 16 GB apoyandose en RAM del sistema.

## Capacidades

- Generacion de texto y razonamiento: el modelo subyacente es un modelo de lenguaje de la familia Qwen3.8, segun la nomenclatura del repositorio.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text y el pack incluye proyector de vision.
- Decodificacion especulativa: incorpora un drafter MTP que acelera la generacion (46,9 t/s medidos en el benchmark del autor).
- Contexto largo: configurado para 262.144 tokens en el ejemplo de serving.
- Vision dinamica: el flag `--vision dynamic` sugiere resolucion de vision ajustable en tiempo de ejecucion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 262.144 tokens de contexto combinando texto e imagenes, lo que permite ingerir informes completos con graficos y tablas en una sola pasada.
- Asistencia sobre capturas y diagramas tecnicos: gracias al proyector de vision, se puede usar para describir, resumir o extraer informacion de diagramas de arquitectura, esquemas y capturas de pantalla en flujos de documentacion tecnica.
- Despliegue en estaciones de trabajo con GPU consumer Blackwell: el ejemplo de serving demuestra que cabe en una RTX 5060 Ti de 16 GB con 53,18 GiB de RAM del sistema, lo que habilita prototipado local de un modelo multimodal grande sin cluster.
- Procesamiento por lotes de imagen y texto en local: con 442,3 t/s de prefill y 46,9 t/s de decode, es viable para tareas de extraccion de informacion sobre lotes moderados de documentos escaneados.
- Evaluacion comparativa de cuantizaciones: al ser un pack IQ3_S reproducible (SHA-256 publicado y comando de build documentado), sirve para comparar calidad y velocidad frente a otras cuantizaciones del mismo modelo base en el motor Basalt.
- Investigacion sobre decodificacion especulativa: la integracion del drafter MTP con una tasa de aceptacion del 77,6% lo convierte en un banco de pruebas para estudiar el equilibrio entre velocidad de decode y calidad en modelos MoE multimodales.
- Servicio de chat multimodal de baja concurrencia: para un unico usuario o pocos usuarios simultaneos en hardware local, el modelo puede sostener conversaciones multi-turno con contexto largo e imagenes intercaladas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones de serving del autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.126.g8935b540a:

| Contexto | KV | Prompt depth | Prefill (t/s) | Decode (t/s) | Aceptacion del draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | int8 | 2.048 | 442,3 | 46,9 | 77,6% | 14,17 | 53,18 | `--vision dynamic --prefill-cpu-share 0.55` |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,17 GiB medidos en la configuracion de referencia con contexto de 262.144 tokens y KV en int8, reservando 1.024 MiB adicionales (`--vram-reserve-mib 1024`).
- RAM del sistema: 53,18 GiB en la configuracion medida, necesaria por el reparto de prefill a CPU (`--prefill-cpu-share 0.55`).
- GPU recomendadas: NVIDIA Blackwell (sm_120) es requisito del motor; el benchmark se realizo en una RTX 5060 Ti de 16 GB. Otras GPUs Blackwell con al menos 16 GB de VRAM son candidatas, aunque no hay mediciones publicadas para ellas.
- Cabe en GPU consumer: si, en RTX 5060 Ti de 16 GB con 64 GB de RAM DDR4, segun la medicion del autor. No cabe en GPUs sin soporte sm_120.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`), version 0.6.0 o superior. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este pack.
- Latencia y throughput: prefill de 442,3 t/s y decode de 46,9 t/s a profundidad de prompt de 2.048 tokens y contexto de 262.144, con KV int8 y decodificacion especulativa activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| geoffsym/ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt (este) | no disponible (MoE) | 262.144 | Apache 2.0 (pack); Qwen Community License 1.0 (base) | Basalt, solo sm_120 | Pack de 81,62 GiB, vision + MTP |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible (MoE) | no disponible | Apache 2.0 | GGUF IQ3_S en dos shards | Origen de los pesos de lenguaje |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible (MoE) | no disponible | no disponible | Basalt | Fuente de vision, tokenizador y drafter |
| Qwen/Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | Qwen Community License 1.0 | safetensors (presumible) | Modelo original sin cuantizar |

No se dispone de datos de rendimiento academico ni de parametros para establecer una comparacion cuantitativa con alternativas de la misma categoria. La comparativa se limita a linaje, formato y licencia.

## Limitaciones y advertencias

- Restriccion de hardware severa: requiere GPU NVIDIA Blackwell (sm_120) y Basalt 0.6.0 o superior; no es desplegable en arquitecturas anteriores ni en motores alternativos.
- Cuantizacion agresiva: IQ3_S a 3 bits puede degradar la calidad respecto al modelo original sin cuantizar; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Dependencia de RAM del sistema: la configuracion de referencia necesita 53,18 GiB de RAM ademas de la VRAM, lo que limita el despliegue a equipos con 64 GB o mas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-08; no hay evidencia de uso en produccion ni validacion independiente.
- Licencia mixta: el pack es Apache 2.0, pero el modelo base Qwen/Qwen3.8-Flash-Next esta bajo Qwen Community License 1.0, cuyos terminos pueden imponer restricciones adicionales al uso comercial. Es necesario revisar ambas licencias antes de desplegar.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue ni el comportamiento en castellano.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplica el riesgo habitual de los modelos generativos, sin datos de mitigacion publicados.
- Sesgos: no documentados.
- Sin benchmarks academicos: las unicas metricas son de velocidad de serving, no de calidad, por lo que no se puede verificar el rendimiento en tareas de razonamiento, codigo o matematicas.
- Capacidades de tool calling y agente no confirmadas: no aparecen en la model card.

## Enlaces

- Repositorio del pack: https://huggingface.co/geoffsym/ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt
- Modelo base cuantizado (GGUF): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Pack Basalt de referencia (vision, tokenizador, drafter): https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md

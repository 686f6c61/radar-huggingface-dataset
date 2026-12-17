# Diffuspace/Clover-35B-A3B-Preview-GGUF

## Resumen

Clover-35B-A3B-Preview es el primer modelo publicado por DiffuSpace y se presenta como un modelo de lenguaje de difusion de codigo abierto con arquitectura de mezcla de expertos (MoE). Combina un backbone de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones de parametros activos por token, generacion por difusion en bloques y una ventana de contexto de 128K tokens (131.072 exactamente).

Este repositorio contiene las cuantizaciones oficiales en formato GGUF para inferencia local mediante una integracion especifica en llama.cpp (PR #31306). Las variantes de 8 y 4 bits permiten decodificacion autoespeculativa con un unico modelo, sin necesidad de pesos de un modelo borrador separado, lo que reduce el coste de despliegue en equipos locales.

Su relevancia actual radica en que es una de las primeras implementaciones practicas de un modelo de difusion de gran escala con MoE disponible en GGUF, lo que permite ejecutarlo en hardware de consumo y en entornos sin GPU dedicada, algo poco habitual en esta categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet (GDN) / atencion completa, con backbone MoE y generacion por difusion en bloques |
| Parametros totales | 34.661.350.848 (aproximadamente 35B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 131.072 tokens (128K), incluyendo prompt y respuesta |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

Clover emplea un backbone hibrido que combina Gated DeltaNet (GDN) con capas de atencion completa, integradas en una arquitectura de mezcla de expertos. Los parametros GDN aprendidos adicionales permiten atencion bidireccional dentro de los bloques de difusion, manteniendo al mismo tiempo un prefijo causal. La generacion se realiza por difusion en bloques, un paradigma distinto de la decodificacion autorregresiva clasica.

La innovacion tecnica mas destacable en esta integracion es la decodificacion autoespeculativa mediante la opcion `draft-self` de llama.cpp: el modelo propone tokens aprovechando su capacidad de difusion en bloques y los verifica con su propia ruta de decodificacion causal, sin requerir un modelo borrador independiente. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional, con formato de chat basado en etiquetas tipo `<|im_start|>`.
- Razonamiento y tareas de tipo agente, segun los benchmarks de la model card (resultados de benchmarks agenticos publicados en el blog de lanzamiento).
- Generacion por difusion en bloques con decodificacion autoespeculativa integrada en llama.cpp.
- Ventana de contexto de 128K tokens para prompts largos y conversaciones multi-turno extensas.
- Ejecucion local en CPU y GPU mediante llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia conversacional local: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens, lo que permite mantener historiales largos o documentos de referencia extensos sin truncar, ejecutandose en equipos sin conexion a la nube.
- Despliegue en estaciones de trabajo sin GPU de datacenter: con las variantes Q4_0 (18,24 GiB) o Q4_K_M (21,42 GiB), el modelo cabe en equipos con 24-32 GB de memoria, usando la build de CPU o GPU de consumo de llama.cpp.
- Prototipado de agentes con razonamiento multi-paso: la model card reporta resultados en benchmarks agenticos, por lo que es adecuado para experimentar con flujos de agentes en local antes de escalar a infraestructura mayor.
- Investigacion sobre modelos de difusion para lenguaje: al ser un modelo de difusion MoE con pesos abiertos y GGUF, sirve como base para estudiar decodificacion no autorregresiva y autoespeculativa en entornos academicos.
- Evaluacion de cuantizacion en modelos de difusion: el repositorio ofrece tres niveles de cuantizacion (Q8_0, Q4_K_M, Q4_0) que permiten medir el impacto de la cuantizacion en calidad y velocidad en un modelo de difusion.
- Integracion en pipelines de generacion de texto offline: mediante `llama-speculative-simple` y el servidor de llama.cpp, puede integrarse en herramientas internas que requieran generacion de texto sin dependencia de APIs externas.

## Benchmarks y rendimiento

La model card indica que el modelo alcanza "state-of-the-art performance among open-source diffusion language models at release" en los benchmarks reportados en el blog de lanzamiento, con resultados de benchmarks agenticos mostrados en una imagen enlazada. Sin embargo, los valores numericos concretos no estan disponibles en la informacion proporcionada. Tampoco hay evaluaciones separadas de las cuantizaciones GGUF; la model card advierte explicitamente que la cuantizacion y los ajustes de inferencia pueden afectar a la calidad y la velocidad.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el tamano del archivo no es la memoria total de inferencia; hay que sumar cache de atencion, estado recurrente y buffers de computo. Como referencia de pesos: Q8_0 ocupa 35,26 GiB, Q4_K_M 21,42 GiB y Q4_0 18,24 GiB. Con contexto largo, el consumo adicional crece.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. La model card muestra una build con CUDA (`-DGGML_CUDA=ON`) y una build solo CPU (`-DGGML_CUDA=OFF`, `-ngl 0`).
- Cabe en GPU de consumo: las variantes Q4_0 y Q4_K_M son las candidatas para GPUs de consumo con 24 GB o mas, aunque el margen para contexto largo es reducido; Q8_0 requiere mas memoria.
- Opciones de despliegue: llama.cpp con la integracion del PR #31306, usando el ejemplo `llama-speculative-simple` para decodificacion autoespeculativa. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card indica que la velocidad depende del hardware, la cuantizacion, la longitud del prompt y el numero de tokens borrador aceptados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clover-35B-A3B-Preview (GGUF) | 35B totales / ~3B activos | 128K | Apache 2.0 | GGUF en llama.cpp (PR #31306) y BF16 en Hugging Face |
| Modelos de difusion de lenguaje open source comparables | No disponible | No disponible | No disponible | No disponible |
| Otros MoE de ~35B con ~3B activos | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye modelos comparables concretos ni datos de rendimiento de alternativas, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La evaluacion de benchmarks corresponde al modelo original; no hay evaluaciones independientes de las cuantizaciones GGUF y la cuantizacion puede degradar la calidad.
- El tamano del archivo no refleja la memoria total de inferencia: hay que prever memoria adicional para cache de atencion, estado recurrente y buffers de computo, especialmente con contextos largos.
- La decodificacion autoespeculativa requiere la integracion especifica de llama.cpp (PR #31306); no funciona con builds estandar de llama.cpp ni con otros runtimes no mencionados.
- El ejemplo `llama-speculative-simple` lee el prompt en bruto, por lo que el formato de chat debe incluirse manualmente.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del ingles sin evaluacion propia.
- Soporte de tool calling y function calling no disponible en la informacion proporcionada; no asumir su funcionamiento en produccion sin verificar.
- Riesgo de alucinacion y sesgos conocidos: no se documentan en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y de la integracion de llama.cpp.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview-GGUF
- Modelo base BF16: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.24636
- Blog de lanzamiento: https://diffuspace.ai/blog/clover-35b/
- Codigo: https://github.com/DiffuSpace/Clover-35B-A3B-Preview
- Integracion llama.cpp (PR #31306): https://github.com/ggml-org/llama.cpp/pull/31306
- Web de DiffuSpace: https://diffuspace.ai/

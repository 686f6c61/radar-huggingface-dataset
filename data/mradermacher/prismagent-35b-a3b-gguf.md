# mradermacher/PrismAgent-35B-A3B-GGUF

## Resumen

PrismAgent-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por flintglass, especializado en tareas de agente: function calling, tool use, generacion de JSON conforme a esquema, salida estructurada y text-to-SQL. Con 35.505.251.456 parametros totales y la designacion A3B (aproximadamente 3.000 millones de parametros activos por token), se posiciona como un modelo pensado para integrarse en pipelines de agentes que necesitan invocar herramientas de forma fiable y devolver estructuras de datos validas.

La version aqui documentada es la cuantizacion GGUF publicada por mradermacher, que permite ejecutar el modelo en llama.cpp y derivados (Ollama, LM Studio, etc.) en hardware de consumo, con un rango de cuantizaciones que va desde Q2_K (13,3 GB) hasta Q8_0 (37,9 GB). El modelo base se distribuye bajo licencia Apache 2.0 y soporta varios idiomas: ingles, chino, coreano, espanol, frances, aleman, japones y multilingue en general.

El modelo se entreno mediante RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO sobre el dataset flintglass/PrismAgent-RLVR-Dataset, una aproximacion que premia salidas verificables (por ejemplo, JSON valido o SQL ejecutable) y que explica su orientacion hacia tareas estructuradas. Su relevancia actual radica en que cubre un nicho concreto: agentes que necesitan tool calling robusto y salida estructurada, no solo generacion de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia qwen3_5_moe |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3B (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, ko, es, fr, de, ja, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el modelo base |
| Tamano del repo | 244,4 GB |
| Modelo base | flintglass/PrismAgent-35B-A3B |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) de la familia qwen3_5_moe, con 35.505 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte multimodal en la version GGUF, aunque la model card no detalla la naturaleza exacta de esa modalidad.

El entrenamiento se basa en RLVR (Reinforcement Learning with Verifiable Rewards) combinado con GRPO, aplicado sobre el dataset flintglass/PrismAgent-RLVR-Dataset. Este enfoque optimiza el modelo frente a recompensas comprobables automaticamente, lo que encaja con tareas como generar JSON valido conforme a un esquema, producir SQL ejecutable o invocar herramientas con argumentos correctos. La model card no especifica el volumen de tokens de preentrenamiento, la composicion del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Function calling y tool use: invocacion de herramientas con argumentos estructurados.
- Salida estructurada conforme a JSON Schema.
- Generacion de SQL a partir de lenguaje natural (text-to-SQL).
- Generacion de codigo.
- Razonamiento orientado a agentes y ejecucion multi-paso.
- Capacidades multilingues en ingles, chino, coreano, espanol, frances, aleman y japones.
- Soporte multimodal declarado mediante ficheros mmproj en la distribucion GGUF (alcance no detallado en la model card).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Agentes de automatizacion con herramientas: el modelo puede decidir que funcion invocar y construir los argumentos conforme al esquema JSON definido, lo que lo hace adecuado para orquestadores de agentes que encadenan APIs externas.
- Asistentes de bases de datos: dado su entrenamiento en text-to-SQL, puede traducir preguntas en lenguaje natural a consultas SQL ejecutables, util en herramientas de analitica interna o BI conversacional.
- Integracion en pipelines de CI/CD para generacion de codigo: su capacidad de generar codigo y salidas estructuradas permite automatizar la creacion de scripts o parches que luego se validan automaticamente.
- Extraccion de datos estructurados: convertir texto libre (correos, contratos, tickets) en JSON validado contra un esquema, aprovechando el entrenamiento con recompensas verificables.
- Backend de agentes conversacionales: gestion de dialogos multi-turno en los que el modelo alterna conversacion y llamadas a herramientas, con soporte en varios idiomas europeos y asiaticos.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (21,8 GB) y Q4_K_S (20,5 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de 24 GB, util para prototipado y entornos con requisitos de privacidad.
- Automatizacion de tareas de oficina con salida estructurada: generacion de informes o formularios en JSON que se consumen directamente por otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~13,3 GB; Q3_K_S ~15,6 GB; Q3_K_M ~17,3 GB; Q3_K_L ~18,7 GB; IQ4_XS ~19,5 GB; Q4_K_S ~20,5 GB; Q4_K_M ~21,8 GB; Q5_K_S ~24,7 GB; Q5_K_M ~25,4 GB; Q6_K ~29,3 GB; Q8_0 ~37,9 GB. Los ficheros mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16) si se usa la modalidad multimodal.
- GPU recomendadas: para Q8_0 se necesita una GPU de 40-48 GB (A100 40GB, A6000, L40S); para Q4_K_M cabe en RTX 4090 (24 GB) o A5000; las cuantizaciones Q2-Q3 pueden ejecutarse en GPUs de 16-20 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q4_K_S y en GPUs de 16 GB con cuantizaciones Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio y otros frontends compatibles con GGUF. Para los pesos originales en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismAgent-35B-A3B | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en agentes, tool calling y salida estructurada |
| Qwen3 MoE (familia base) | variable | no disponible | variable | safetensors, GGUF | Familia de la que deriva la arquitectura qwen3_5_moe; no se dispone de datos concretos de version comparable |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks que permitan validar el rendimiento real frente a modelos comparables.
- La longitud de contexto no esta documentada; conviene verificarla en el modelo base antes de disenar flujos con ventanas largas.
- El modelo esta optimizado para tareas de agente y salida estructurada; su rendimiento en generacion creativa o conversacion abierta no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en la generacion de SQL o JSON que puede parecer valido pero ser semanticamente incorrecto; se recomienda validacion automatica en produccion.
- Aunque la licencia es Apache 2.0, las cuantizaciones GGUF son obra de mradermacher; conviene revisar los terminos del modelo base y del publicador de las cuantizaciones.
- El soporte multilingue declarado no garantiza calidad uniforme en todos los idiomas; no hay evaluaciones publicadas por idioma.
- El tag qwen3_5_moe sugiere herencia de la familia Qwen, pero no se detallan los sesgos especificos del entrenamiento RLVR.
- El tamano del repo (244,4 GB) implica que la descarga completa es costosa; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismAgent-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAgent-35B-A3B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/PrismAgent-35B-A3B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Pagina de resumen del modelo: https://hf.tst.eu/model#PrismAgent-35B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
